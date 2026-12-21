(() => {
  "use strict";
  const proof = document.getElementById("id_activation_token") || document.getElementById("id_support_token");
  if (proof && location.hash.length > 1) {
    proof.value = location.hash.slice(1);
    history.replaceState(null, "", location.pathname + location.search);
  }
  const copy = document.querySelector("[data-copy-owner-link], [data-copy-support-link]");
  if (copy) copy.addEventListener("click", async () => {
    const link = document.getElementById(copy.hasAttribute("data-copy-owner-link") ? "owner-link" : "support-link");
    link.select();
    try { await navigator.clipboard.writeText(link.value); copy.textContent = "Lien copié"; }
    catch (_) { link.focus(); link.select(); }
  });
})();
