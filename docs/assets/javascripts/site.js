(() => {
  "use strict";

  const initializeSearchLauncher = () => {
    const launcher = document.querySelector("[data-ms-search-launcher]");
    const searchToggle = document.getElementById("__search");
    if (!launcher || !searchToggle || launcher.dataset.searchReady === "true") return;

    launcher.dataset.searchReady = "true";
    launcher.addEventListener("click", (event) => {
      event.preventDefault();
      searchToggle.click();
      window.requestAnimationFrame(() => {
        document.querySelector("[data-md-component='search-query']")?.focus();
      });
    });
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeSearchLauncher);
  } else {
    initializeSearchLauncher();
  }
})();
