(() => {
  "use strict";
  const status = document.querySelector("[data-licence-copy-status]");
  document.querySelectorAll("[data-copy-licence]").forEach((button) => {
    button.addEventListener("click", async () => {
      const field = document.getElementById(button.dataset.copyLicence);
      if (!field) return;
      let copied = false;
      try {
        if (navigator.clipboard?.writeText) {
          await navigator.clipboard.writeText(field.value);
          copied = true;
        }
      } catch (_) { /* Selection below also works without Clipboard permission. */ }
      if (!copied) {
        field.focus();
        field.select();
        try { copied = document.execCommand("copy"); } catch (_) { /* Keep selected for manual copy. */ }
      }
      if (status) status.textContent = copied ? "Licence copiée." : "Code sélectionné : appuyez sur Ctrl+C ou Cmd+C.";
    });
  });
})();
