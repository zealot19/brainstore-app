(() => {
  "use strict";
  const proof = document.getElementById("id_activation_token");
  if (proof && location.hash.length > 1) {
    proof.value = location.hash.slice(1);
    history.replaceState(null, "", location.pathname + location.search);
  }
  const copy = document.querySelector("[data-copy-owner-link]");
  if (copy) copy.addEventListener("click", async () => {
    const link = document.getElementById("owner-link");
    link.select();
    try { await navigator.clipboard.writeText(link.value); copy.textContent = "Lien copié"; }
    catch (_) { link.focus(); link.select(); }
  });
})();
