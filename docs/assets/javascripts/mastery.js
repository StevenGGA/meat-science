(() => {
  "use strict";

  const STORAGE_KEY = "meat-science:bbq-mastery:v1";

  function readProgress(validStepIds) {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return new Set();

      const parsed = JSON.parse(raw);
      const storedIds = Array.isArray(parsed) ? parsed : parsed.completed;
      if (!Array.isArray(storedIds)) return new Set();

      return new Set(storedIds.filter((id) => validStepIds.has(id)));
    } catch (_error) {
      return new Set();
    }
  }

  function writeProgress(completed) {
    try {
      window.localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({ version: 1, completed: [...completed] })
      );
      return true;
    } catch (_error) {
      return false;
    }
  }

  function announce(status, message) {
    if (!status) return;
    status.textContent = "";
    window.requestAnimationFrame(() => {
      status.textContent = message;
    });
  }

  function initializeMasteryRoute(root) {
    if (root.dataset.masteryReady === "true") return;

    const route = root.querySelector("[data-mastery-route]");
    const panel = root.querySelector("[data-mastery-panel]");
    const progress = root.querySelector("[data-mastery-progress]");
    const count = root.querySelector("[data-mastery-count]");
    const next = root.querySelector("[data-mastery-next]");
    const reset = root.querySelector("[data-mastery-reset]");
    const status = root.querySelector("[data-mastery-status]");
    const steps = route ? [...route.querySelectorAll("[data-mastery-step]")] : [];

    if (!route || !panel || !progress || !count || !next || !reset || steps.length === 0) {
      return;
    }

    const validStepIds = new Set(steps.map((step) => step.dataset.masteryStep));
    let completed = readProgress(validStepIds);

    function render() {
      let firstIncomplete = null;

      steps.forEach((step, index) => {
        const stepId = step.dataset.masteryStep;
        const isComplete = completed.has(stepId);
        const toggle = step.querySelector("[data-mastery-toggle]");

        step.dataset.mastered = String(isComplete);
        delete step.dataset.current;

        if (!isComplete && !firstIncomplete) firstIncomplete = step;

        if (toggle) {
          toggle.hidden = false;
          toggle.setAttribute("aria-pressed", String(isComplete));
          toggle.textContent = isComplete ? "已掌握" : "标记掌握";
          toggle.setAttribute(
            "aria-label",
            isComplete
              ? `撤销第 ${index + 1} 站“${step.dataset.stepTitle}”的掌握标记`
              : `将第 ${index + 1} 站“${step.dataset.stepTitle}”标记为已掌握`
          );
        }
      });

      const completedCount = completed.size;
      progress.value = completedCount;
      progress.textContent = `${completedCount} / ${steps.length}`;
      count.textContent = `已掌握 ${completedCount} / ${steps.length} 站`;
      reset.disabled = completedCount === 0;

      if (firstIncomplete) {
        firstIncomplete.dataset.current = "true";
        const heading = firstIncomplete.querySelector("h2[id]");
        next.hidden = false;
        next.href = heading ? `#${heading.id}` : "#";
        next.textContent = `下一站：${firstIncomplete.dataset.stepTitle}`;
      } else {
        next.hidden = false;
        next.href = "#mastery-graduation";
        next.textContent = "七站已标记完成，进入毕业项目";
      }
    }

    steps.forEach((step) => {
      const toggle = step.querySelector("[data-mastery-toggle]");
      if (!toggle) return;

      toggle.addEventListener("click", () => {
        const stepId = step.dataset.masteryStep;
        const wasComplete = completed.has(stepId);

        if (wasComplete) completed.delete(stepId);
        else completed.add(stepId);

        const saved = writeProgress(completed);
        render();
        announce(
          status,
          `${step.dataset.stepTitle}已${wasComplete ? "取消掌握标记" : "标记为已掌握"}${
            saved ? "" : "；浏览器未能保存，本次页面内仍然有效"
          }。`
        );
      });
    });

    reset.addEventListener("click", () => {
      completed.clear();
      const saved = writeProgress(completed);
      render();
      announce(status, saved ? "七站自我进度已清除。" : "本页进度已清除，但浏览器存储不可用。");
    });

    root.__refreshMasteryProgress = () => {
      completed = readProgress(validStepIds);
      render();
    };

    panel.hidden = false;
    root.dataset.masteryReady = "true";
    render();
  }

  function initializeAllMasteryRoutes() {
    document.querySelectorAll("[data-mastery-root]").forEach(initializeMasteryRoute);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeAllMasteryRoutes, { once: true });
  } else {
    initializeAllMasteryRoutes();
  }

  if (typeof window.document$ !== "undefined") {
    window.document$.subscribe(initializeAllMasteryRoutes);
  }

  window.addEventListener("storage", (event) => {
    if (event.key !== STORAGE_KEY) return;
    document.querySelectorAll("[data-mastery-root]").forEach((root) => {
      if (typeof root.__refreshMasteryProgress === "function") {
        root.__refreshMasteryProgress();
      }
    });
  });
})();
