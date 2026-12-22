"use strict";
document.querySelector("[data-copy-pairing]")?.addEventListener("click", async (event) => {
  const input=document.getElementById("pairing-code");
  if (!input) return;
  try { await navigator.clipboard.writeText(input.value); event.currentTarget.textContent="Code copié"; }
  catch { input.focus(); input.select(); event.currentTarget.textContent="Sélectionné · Ctrl+C pour copier"; }
});
