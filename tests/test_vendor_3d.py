import hashlib
import importlib.util
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "vendor_3d_force_graph.py"
VENDOR_DIR = ROOT / "docs" / "assets" / "vendor" / "3d-force-graph" / "1.80.0"
EXPECTED_JAVASCRIPT_SHA256 = (
    "d96e738edcca580edd524730c1c6b05ed2efce028c23ca95db1bf43033a72e42"
)
EXPECTED_LICENSE_SHA256 = (
    "7262e566e874d1ce8cfadace01d4f635f8d704b6bdf7b4345cc028e5faeafded"
)


def load_vendor_script() -> ModuleType:
    spec = importlib.util.spec_from_file_location("vendor_3d_force_graph", SCRIPT_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_vendored_javascript_has_fixed_hash_and_version() -> None:
    path = VENDOR_DIR / "3d-force-graph.min.js"
    assert path.is_file()
    assert digest(path) == EXPECTED_JAVASCRIPT_SHA256
    assert path.stat().st_size == 1_313_897
    assert path.read_bytes().startswith(b"// Version 1.80.0 3d-force-graph")


def test_vendored_license_and_notices_are_present() -> None:
    license_path = VENDOR_DIR / "LICENSE"
    notices_path = VENDOR_DIR / "THIRD_PARTY_NOTICES.txt"
    assert digest(license_path) == EXPECTED_LICENSE_SHA256
    assert "MIT License" in license_path.read_text(encoding="utf-8")

    notices = notices_path.read_text(encoding="utf-8")
    assert "3d-force-graph@1.80.0 — MIT" in notices
    assert "three@0.183.2 — MIT" in notices
    assert "Copyright © 2010-2026 three.js authors" in notices
    assert "d3-array@3.2.4 — ISC" in notices
    assert "Copyright 2010-2023 Mike Bostock" in notices
    assert "ngraph.graph@20.1.2 — BSD-3-Clause" in notices
    assert "Redistribution and use in source and binary forms" in notices
    assert "THE SOFTWARE IS PROVIDED" in notices


def test_vendor_script_pins_source_and_reproduces_notices() -> None:
    module = load_vendor_script()
    assert module.VERSION == "1.80.0"
    assert module.TARBALL_URL.endswith("3d-force-graph-1.80.0.tgz")
    assert module.TARBALL_SHA256 == (
        "1b146925a2b994e339fbdf383f50196a64e56dfd8a2a1ed3d89da0079e56893f"
    )
    records = module.load_license_lock()
    assert len(records) == len(module.BUNDLED_COMPONENTS) == 35
    assert all(record["tarball_integrity"].startswith("sha512-") for record in records)
    assert (VENDOR_DIR / "THIRD_PARTY_NOTICES.txt").read_bytes() == module.render_notices()
