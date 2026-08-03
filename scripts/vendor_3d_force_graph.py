#!/usr/bin/env python3
"""Vendor the pinned 3d-force-graph browser bundle from its npm tarball."""

from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import tarfile
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "1.80.0"
TARBALL_URL = (
    "https://registry.npmjs.org/3d-force-graph/-/"
    f"3d-force-graph-{VERSION}.tgz"
)
TARBALL_SHA256 = "1b146925a2b994e339fbdf383f50196a64e56dfd8a2a1ed3d89da0079e56893f"
JAVASCRIPT_SHA256 = "d96e738edcca580edd524730c1c6b05ed2efce028c23ca95db1bf43033a72e42"
LICENSE_SHA256 = "7262e566e874d1ce8cfadace01d4f635f8d704b6bdf7b4345cc028e5faeafded"

PACKAGE_MEMBER = "package/package.json"
JAVASCRIPT_MEMBER = "package/dist/3d-force-graph.min.js"
LICENSE_MEMBER = "package/LICENSE"
VENDOR_DIR = ROOT / "docs" / "assets" / "vendor" / "3d-force-graph" / VERSION
JAVASCRIPT_PATH = VENDOR_DIR / "3d-force-graph.min.js"
LICENSE_PATH = VENDOR_DIR / "LICENSE"
NOTICES_PATH = VENDOR_DIR / "THIRD_PARTY_NOTICES.txt"
LICENSE_LOCK_PATH = ROOT / "scripts" / "vendor_3d_force_graph_licenses.json"

# Exact production dependency versions resolved by the upstream v1.80.0 yarn.lock.
# This inventory is intentionally explicit so upgrades require a fresh license audit.
BUNDLED_COMPONENTS = (
    ("3d-force-graph", "1.80.0", "MIT", "https://github.com/vasturiano/3d-force-graph"),
    ("@babel/runtime", "7.29.2", "MIT", "https://github.com/babel/babel"),
    ("@tweenjs/tween.js", "25.0.0", "MIT", "https://github.com/tweenjs/tween.js"),
    ("accessor-fn", "1.5.3", "MIT", "https://github.com/vasturiano/accessor-fn"),
    ("d3-array", "3.2.4", "ISC", "https://github.com/d3/d3-array"),
    ("d3-binarytree", "1.0.2", "MIT", "https://github.com/vasturiano/d3-binarytree"),
    ("d3-color", "3.1.0", "ISC", "https://github.com/d3/d3-color"),
    ("d3-dispatch", "3.0.1", "ISC", "https://github.com/d3/d3-dispatch"),
    ("d3-force-3d", "3.0.6", "MIT", "https://github.com/vasturiano/d3-force-3d"),
    ("d3-format", "3.1.2", "ISC", "https://github.com/d3/d3-format"),
    ("d3-interpolate", "3.0.1", "ISC", "https://github.com/d3/d3-interpolate"),
    ("d3-octree", "1.1.0", "MIT", "https://github.com/vasturiano/d3-octree"),
    ("d3-quadtree", "3.0.1", "ISC", "https://github.com/d3/d3-quadtree"),
    ("d3-scale", "4.0.2", "ISC", "https://github.com/d3/d3-scale"),
    (
        "d3-scale-chromatic",
        "3.1.0",
        "ISC",
        "https://github.com/d3/d3-scale-chromatic",
    ),
    ("d3-selection", "3.0.0", "ISC", "https://github.com/d3/d3-selection"),
    ("d3-time", "3.1.0", "ISC", "https://github.com/d3/d3-time"),
    ("d3-time-format", "4.1.0", "ISC", "https://github.com/d3/d3-time-format"),
    ("d3-timer", "3.0.1", "ISC", "https://github.com/d3/d3-timer"),
    (
        "data-bind-mapper",
        "1.0.3",
        "MIT",
        "https://github.com/vasturiano/data-bind-mapper",
    ),
    ("float-tooltip", "1.7.5", "MIT", "https://github.com/vasturiano/float-tooltip"),
    ("internmap", "2.0.3", "ISC", "https://github.com/mbostock/internmap"),
    ("kapsule", "1.16.3", "MIT", "https://github.com/vasturiano/kapsule"),
    ("lodash-es", "4.18.1", "MIT", "https://github.com/lodash/lodash"),
    ("ngraph.events", "1.4.0", "BSD-3-Clause", "https://github.com/anvaka/ngraph.events"),
    (
        "ngraph.forcelayout",
        "3.3.1",
        "BSD-3-Clause",
        "https://github.com/anvaka/ngraph.forcelayout",
    ),
    ("ngraph.graph", "20.1.2", "BSD-3-Clause", "https://github.com/anvaka/ngraph.graph"),
    ("ngraph.merge", "1.0.0", "MIT", "https://github.com/anvaka/ngraph.merge"),
    ("ngraph.random", "1.2.0", "BSD-3-Clause", "https://github.com/anvaka/ngraph.random"),
    ("polished", "4.3.1", "MIT", "https://github.com/styled-components/polished"),
    ("preact", "10.29.1", "MIT", "https://github.com/preactjs/preact"),
    ("three", "0.183.2", "MIT", "https://github.com/mrdoob/three.js"),
    (
        "three-forcegraph",
        "1.43.2",
        "MIT",
        "https://github.com/vasturiano/three-forcegraph",
    ),
    (
        "three-render-objects",
        "1.41.1",
        "MIT",
        "https://github.com/vasturiano/three-render-objects",
    ),
    ("tinycolor2", "1.6.0", "MIT", "https://github.com/bgrins/TinyColor"),
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def normalized_license_text(data: bytes) -> str:
    return data.decode("utf-8-sig").replace("\r\n", "\n").rstrip() + "\n"


def load_license_lock() -> list[dict[str, str]]:
    records = json.loads(LICENSE_LOCK_PATH.read_text(encoding="utf-8"))
    expected = list(BUNDLED_COMPONENTS)
    actual = [
        (record["name"], record["version"], record["license"], record["source"])
        for record in records
    ]
    if actual != expected:
        raise ValueError("license lock does not match the fixed production inventory")
    for record in records:
        text = record["license_text"]
        if not text.endswith("\n") or "Copyright" not in text:
            raise ValueError(f"incomplete license text for {record['name']}")
        actual_hash = sha256(text.encode("utf-8"))
        if actual_hash != record["license_sha256"]:
            raise ValueError(f"license text SHA-256 mismatch for {record['name']}")
        if not record["tarball_integrity"].startswith("sha512-"):
            raise ValueError(f"unsupported npm integrity for {record['name']}")
    return records


def render_notices() -> bytes:
    sections = []
    for record in load_license_lock():
        sections.append(
            "\n".join(
                [
                    "=" * 79,
                    f"{record['name']}@{record['version']} — {record['license']}",
                    f"Source: {record['source']}",
                    f"npm tarball: {record['tarball_url']}",
                    f"npm integrity: {record['tarball_integrity']}",
                    f"License member: {record['license_member']}",
                    f"License text SHA-256: {record['license_sha256']}",
                    "-" * 79,
                    record["license_text"].rstrip(),
                ]
            )
        )
    joined_sections = "\n\n".join(sections)
    text = f"""THIRD-PARTY NOTICES

This directory vendors the unmodified browser bundle from
3d-force-graph@{VERSION}. The inventory is fixed from the upstream production
dependency tree. Each npm tarball is pinned by Subresource Integrity in
scripts/vendor_3d_force_graph_licenses.json, and every complete component
license notice follows below. Preserve this file and LICENSE when
redistributing the bundle.

{joined_sections}
"""
    return text.encode("utf-8")


def fetch_tarball() -> bytes:
    request = urllib.request.Request(
        TARBALL_URL,
        headers={"User-Agent": "meat-science-vendor-script/1"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read()
    actual = sha256(data)
    if actual != TARBALL_SHA256:
        raise ValueError(
            f"tarball SHA-256 mismatch: expected {TARBALL_SHA256}, got {actual}"
        )
    return data


def read_member(archive: tarfile.TarFile, name: str) -> bytes:
    member = archive.getmember(name)
    if not member.isfile():
        raise ValueError(f"npm member is not a regular file: {name}")
    extracted = archive.extractfile(member)
    if extracted is None:
        raise ValueError(f"could not read npm member: {name}")
    return extracted.read()


def verify_component_license(record: dict[str, str]) -> None:
    request = urllib.request.Request(
        record["tarball_url"],
        headers={"User-Agent": "meat-science-vendor-script/1"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        tarball = response.read()

    algorithm, encoded_digest = record["tarball_integrity"].split("-", 1)
    actual_digest = base64.b64encode(
        hashlib.new(algorithm, tarball).digest()
    ).decode("ascii")
    if actual_digest != encoded_digest:
        raise ValueError(f"npm integrity mismatch for {record['name']}")

    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as archive:
        package = json.loads(read_member(archive, PACKAGE_MEMBER))
        license_text = normalized_license_text(
            read_member(archive, record["license_member"])
        )
    if package.get("name") != record["name"]:
        raise ValueError(f"unexpected npm package name for {record['name']}")
    if package.get("version") != record["version"]:
        raise ValueError(f"unexpected npm package version for {record['name']}")
    if license_text != record["license_text"]:
        raise ValueError(f"upstream license text mismatch for {record['name']}")


def unpack_and_verify(tarball: bytes) -> tuple[bytes, bytes]:
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as archive:
        package = json.loads(read_member(archive, PACKAGE_MEMBER))
        javascript = read_member(archive, JAVASCRIPT_MEMBER)
        license_text = read_member(archive, LICENSE_MEMBER)

    if package.get("name") != "3d-force-graph":
        raise ValueError(f"unexpected npm package name: {package.get('name')!r}")
    if package.get("version") != VERSION:
        raise ValueError(f"unexpected npm package version: {package.get('version')!r}")
    if package.get("license") != "MIT":
        raise ValueError(f"unexpected npm package license: {package.get('license')!r}")

    javascript_hash = sha256(javascript)
    if javascript_hash != JAVASCRIPT_SHA256:
        raise ValueError(
            "JavaScript SHA-256 mismatch: "
            f"expected {JAVASCRIPT_SHA256}, got {javascript_hash}"
        )
    license_hash = sha256(license_text)
    if license_hash != LICENSE_SHA256:
        raise ValueError(
            f"LICENSE SHA-256 mismatch: expected {LICENSE_SHA256}, got {license_hash}"
        )
    return javascript, license_text


def atomic_write_if_changed(path: Path, data: bytes) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        return False

    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    temporary_path = Path(temporary_name)
    try:
        with os.fdopen(file_descriptor, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_path, path)
    finally:
        temporary_path.unlink(missing_ok=True)
    return True


def verify_vendored_files() -> None:
    expected = {
        JAVASCRIPT_PATH: JAVASCRIPT_SHA256,
        LICENSE_PATH: LICENSE_SHA256,
    }
    for path, expected_hash in expected.items():
        if not path.is_file():
            raise ValueError(f"missing vendored file: {path.relative_to(ROOT)}")
        actual_hash = sha256(path.read_bytes())
        if actual_hash != expected_hash:
            raise ValueError(
                f"vendored SHA-256 mismatch for {path.name}: "
                f"expected {expected_hash}, got {actual_hash}"
            )
    if NOTICES_PATH.read_bytes() != render_notices():
        raise ValueError("THIRD_PARTY_NOTICES.txt is missing or stale")


def vendor() -> None:
    javascript, license_text = unpack_and_verify(fetch_tarball())
    records = load_license_lock()
    for record in records:
        verify_component_license(record)
        print(f"verified license: {record['name']}@{record['version']}")
    outputs = {
        JAVASCRIPT_PATH: javascript,
        LICENSE_PATH: license_text,
        NOTICES_PATH: render_notices(),
    }
    for path, data in outputs.items():
        action = "updated" if atomic_write_if_changed(path, data) else "verified"
        print(f"{action}: {path.relative_to(ROOT)}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify existing vendored files without network access",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.check:
        verify_vendored_files()
        print(f"vendored 3d-force-graph {VERSION} files verified")
    else:
        vendor()


if __name__ == "__main__":
    main()
