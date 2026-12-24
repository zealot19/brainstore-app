/* ============================================================
   Brainstore Administration — couche client (adaptée du moteur du prototype)
   Le serveur rend tout ; ce script ouvre les feuilles, menus et dialogues,
   soumet les formulaires en fetch et gère thème, ⌘K et verrouillage d'écran.
   ============================================================ */
(function () {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = v => String(v == null ? "" : v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const body = document.body;
  const companyURL = path => (body.dataset.companyPrefix || "").replace(/\/$/, "") + path;
  const CSRF = () => body.dataset.csrf || (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] || "";
  const P = { check: "M5 12l5 5 9-11", x: "M6 6l12 12M18 6L6 18", trash: "M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3", refresh: "M20 11a8 8 0 0 0-14.9-3M4 4v4h4M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4", lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4", unlock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 7.5-2", arrow: "M5 12h14M13 6l6 6-6 6", key: "M15 7a4 4 0 1 1-3.9 5H3v3h3v3h3v-3h2.1A4 4 0 0 1 15 7zM16 10h.01", mail: "M4 6h16v12H4zM4 7l8 6 8-6", down: "M12 4v12M6 10l6 6 6-6M4 20h16", up: "M12 20V8M6 14l6-6 6 6M4 4h16", bolt: "M13 2L4 14h7l-1 8 9-12h-7l1-8z", sun: "M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4", moon: "M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z", dleft: "M18 6l-6 6 6 6M11 6l-6 6 6 6", dright: "M6 6l6 6-6 6M13 6l6 6-6 6", chev: "M9 6l6 6-6 6", code: "M8 6l-6 6 6 6M16 6l6 6-6 6", send: "M22 2L11 13M22 2l-7 20-4-9-9-4z", edit: "M4 20h4L19 9l-4-4L4 16v4zM14 6l4 4", undo: "M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3", copy: "M9 9h11v11H9zM5 15H4V4h11v1", sliders: "M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6", hdd: "M3 12h18l-2-7H5zM3 12v6h18v-6M7 15h.01", clip: "M21 11l-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 7" };
  const ic = (n, st = "") => `<svg ${st ? `style="${st}"` : ""} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${P[n] || P.check}"/></svg>`;
  const E = window.BS = { companyURL };

  /* ---------------- langues : textes produits par le navigateur ----------------
     Le serveur traduit les pages ; ce traducteur couvre ce que JavaScript écrit ensuite (toasts, dialogues,
     éditeurs). Les copies d'impression (.i18n-prt) gardent la langue des documents. */
  const I18N = window.BS_I18N || null;
  const T = (() => {
    if (!I18N || I18N.lang === "fr") return s => s;
    const pats = I18N.patterns.map(([p, t, c, q]) => { try { return [new RegExp(p, "s"), t, c || null, q || []]; } catch (e) { return null; } }).filter(Boolean);
    const UNITS = new Set(["kg", "km", "min", "mm", "cm", "px", "ml", "mo", "go", "ko", "xaf", "eur", "usd", "sms"]);
    const STOP = new Set(["de", "du", "des", "la", "le", "les", "et", "au", "aux", "en", "sur", "pour", "par", "un", "une", "dans", "avec"]);
    const EN = new Set([...Object.values(I18N.exact), ...pats.map(p => p[1])].flatMap(v => (v.match(/[A-Za-z]{2,}/g) || []).map(w => w.toLowerCase())));
    const prose = v => { const w = (v.match(/(?<![\p{L}\d_])[a-zàâçéèêëîïôûùüÿœ]{2,}(?![\p{L}\d_])/gu) || []).filter(x => !UNITS.has(x) && (!EN.has(x) || STOP.has(x)));
      return w.length > 0 && (w.length >= 2 || w.some(x => STOP.has(x)) || w.some(x => /[^\x00-\x7f]/.test(x))); };
    // Textes déjà traduits par le serveur (fragments insérés dans un dialogue) : ne pas retraduire (« Balance » → « Trial balance »)
    const done = new Set(Object.values(I18N.exact));
    // Nombres français → anglais. « 2,000 » (virgule + 3 chiffres) est déjà au format anglais (texte traduit par le serveur).
    const num = s => /\d/.test(s) ? s.replace(/(^|[^\d.,\/:])(?<!\d-)(\d{1,3}(?:[   ]\d{3})+(?:,\d+)?|\d+,(?:\d{1,2}|\d{4,}))(?![\d\/:]|,\d)/g, (_, a, n) => a + n.replace(",", ".").replace(/[   ]/g, ","))
      .replace(/(\d) %/g, "$1%") : s;
    const one = (s, ctx) => { const k = s.replace(/\s+/g, " ");
      for (const c of ctx) if ((k + "|" + c) in I18N.exact) return I18N.exact[k + "|" + c];
      if (k in I18N.exact) return I18N.exact[k];
      if (done.has(k)) return s;
      for (const [rx, t, pc, q] of pats) { if (pc && !ctx.includes(pc)) continue; const m = k.match(rx); if (!m || m.slice(1).some(g => / · | — /.test(g || ""))) continue;
        const vals = m.slice(1).map(g => one(g || "", ctx)); if (m.slice(1).some((g, i) => !q.includes(i) && vals[i] === g && (prose(g || "") || (/^[a-zàâçéèêëîïôûùüÿœ]/.test(g || "") && !EN.has((g || "").split(/[\s,.;:]/)[0]))))) continue;
        return t.replace(/\{(\d+)\}/g, (_, i) => vals[+i] ?? ""); }
      for (const sep of [" · ", " — ", " : "]) if (k.includes(sep)) { const p = k.split(sep), q = p.map(x => one(x, ctx));
        if (q.some((x, i) => x !== p[i]) && !p.some((x, i) => x === q[i] && /^[a-zàâçéèêëîïôûùüÿœ]/.test(x) && prose(x))) return q.join(sep === " : " ? ": " : sep); }
      return num(s); };
    return (s, ctx) => { if (typeof s !== "string" || !s.trim()) return s; const c = s.trim(), o = one(c, ctx || []); return o === c ? s : s.replace(c, o); };
  })();
  const ctxOf = el => { const out = []; for (let e = el; e && e.getAttribute; e = e.parentElement) { const c = e.getAttribute("data-ctx"); if (c) out.push(...c.split(/\s+/)); } return out; };
  E.t = T;
  if (I18N && I18N.lang !== "fr" && window.MutationObserver) {
    const ZONE = ".i18n-prt,[translate=no]";
    const tr = node => {
      if (node.nodeType === 3) { const p = node.parentElement; if (p && !p.closest("script,style,textarea," + ZONE)) { const v = T(node.nodeValue, ctxOf(p)); if (v !== node.nodeValue) node.nodeValue = v; } return; }
      if (node.nodeType !== 1 || node.closest(ZONE) || /^(SCRIPT|STYLE|TEXTAREA)$/.test(node.tagName)) return;
      const attrs = el => ["placeholder", "title", "aria-label"].forEach(a => { if (el.hasAttribute(a)) { const v = T(el.getAttribute(a), ctxOf(el)); if (v !== el.getAttribute(a)) el.setAttribute(a, v); } });
      attrs(node); node.querySelectorAll("[placeholder],[title],[aria-label]").forEach(el => { if (!el.closest(ZONE)) attrs(el); });
      const w = document.createTreeWalker(node, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) tr(n);
    };
    new MutationObserver(ms => ms.forEach(m => { if (m.type === "characterData") tr(m.target); else m.addedNodes.forEach(tr); }))
      .observe(document.documentElement, { childList: true, subtree: true, characterData: true });
  }

  /* ---------------- îlot (toast) ---------------- */
  let islandT;
  E.toast = (msg, icon = "check") => {
    msg = T(msg);
    let el = $("#island"); if (!el) { el = document.createElement("div"); el.id = "island"; el.className = "island"; el.setAttribute("role", "status"); body.appendChild(el); }
    el.innerHTML = `<i>${ic(icon)}</i><span>${esc(msg)}</span>`; el.classList.remove("show"); void el.offsetWidth; el.classList.add("show");
    clearTimeout(islandT); islandT = setTimeout(() => el.classList.remove("show"), 3200);
  };
  try { JSON.parse(body.dataset.messages || "[]").forEach((m, i) => setTimeout(() => E.toast(m.t, m.l === "error" ? "x" : (m.i || "check")), 120 + i * 1400)); } catch (e) { }

  /* ---------------- couches modales ---------------- */
  const layer = () => $("#layer") || body.appendChild(Object.assign(document.createElement("div"), { id: "layer" }));
  function openModal(html, onClose) {
    const opener = document.activeElement;
    const s = document.createElement("div"); s.className = "scrim"; s.innerHTML = html; layer().appendChild(s);
    s.tabIndex = -1;
    let closed = false;
    const focusable = () => $$("button:not([disabled]),a[href],input:not([disabled]):not([type=hidden]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex='-1'])", s).filter(el => el.getClientRects().length && !el.closest("[hidden],[inert]"));
    const close = () => {
      if (closed) return; closed = true;
      const wasTop = s === layer().lastElementChild;
      s.remove(); document.removeEventListener("keydown", kd);
      if (wasTop && opener && opener.isConnected) opener.focus();
      onClose && onClose();
    };
    const kd = e => {
      if (s !== layer().lastElementChild || $(".lock-screen") || $(".pop")) return;
      if (e.key === "Escape") { e.preventDefault(); close(); }
      if (e.key === "Tab") {
        const items = focusable(), first = items[0], last = items[items.length - 1];
        if (!first) { e.preventDefault(); s.focus(); }
        else if (!s.contains(document.activeElement) || (e.shiftKey ? document.activeElement === first : document.activeElement === last)) {
          e.preventDefault(); (e.shiftKey ? last : first).focus();
        }
      }
    };
    document.addEventListener("keydown", kd);
    s.addEventListener("mousedown", e => { if (e.target === s) close(); });
    s._close = close;
    setTimeout(() => { if (s.isConnected && s === layer().lastElementChild) (focusable()[0] || s).focus(); }, 0);
    return s;
  }
  E.openModal = openModal;
  E.alert = ({ title, text, ok = "Confirmer", cancel = "Annuler", input, select }) => new Promise(res => {
    title = T(title); text = T(text); ok = T(ok); cancel = T(cancel); input = T(input);
    const s = openModal(`<div class="alert" role="alertdialog" aria-modal="true" aria-label="${esc(title)}"><div class="ab"><h4>${esc(title)}</h4><p>${esc(text || "")}</p>
      ${input ? `<div class="ai"><input class="in" id="al-in" placeholder="${esc(input)}" aria-label="${esc(input)}"></div>` : ""}
      ${select ? `<div class="ai"><select class="in" id="al-sel" aria-label="${esc(select.label)}">${select.options.map(o => `<option value="${esc(o[0])}">${esc(o[1])}</option>`).join("")}</select></div>` : ""}
      </div><div class="af">${cancel ? `<button data-r="0">${esc(cancel)}</button>` : ""}<button data-r="1">${esc(ok)}</button></div></div>`, () => res(null));
    const f = $("#al-in", s) || $("#al-sel", s) || $("[data-r='1']", s); setTimeout(() => f.focus(), 30);
    const go = v => { res(v); s._close(); };
    $$("[data-r]", s).forEach(b => b.onclick = () => {
      if (b.dataset.r !== "1") return go(null);
      const v = input ? $("#al-in", s).value.trim() : select ? $("#al-sel", s).value : true;
      if (input && !v) { $("#al-in", s).classList.add("err"); return; } go(v);
    });
    const inp = $("#al-in", s); if (inp) inp.onkeydown = e => { if (e.key === "Enter") { e.preventDefault(); $("[data-r='1']", s).click(); } };
  });

  /* ---------------- réponses serveur ---------------- */
  async function handle(resp, sheetScrim) {
    const ct = resp.headers.get("Content-Type") || "";
    if (resp.status === 423) { showLock(); return; }
    if (ct.includes("application/json")) {
      const d = await resp.json();
      if (d.redirect && resp.status === 401) { location.href = d.redirect; return; }
      if (d.redirect) { location.href = keepListState(d.redirect); return; }
      if (d.reload) { location.reload(); return; }
      if (d.sheet) { if (sheetScrim) sheetScrim._close(); openSheet(d.sheet); }
      if (d.toast) E.toast(d.toast, d.icon || "check");
      if (d.error) E.toast(d.error, "x");
      else if (!resp.ok && !d.message && !d.toast) E.toast("Action impossible (" + resp.status + ")", "x");
      if (d.message && !d.error && !d.toast) E.toast(d.message, "x");
      return d;
    }
    const html = await resp.text();
    if (sheetScrim) { fillSheet(sheetScrim, html); if (resp.status >= 400) E.toast("Vérifiez les champs signalés", "x"); }
    else if (resp.status >= 400) E.toast(resp.status === 422 ? "Vérifiez les champs signalés" : "Action impossible (" + resp.status + ")", "x");
    return html;
  }
  /* Retour vers la liste courante : on garde q / filter / sort / per / page de l'URL actuelle. */
  function keepListState(target) {
    const t = new URL(target, location.href);
    if (t.origin !== location.origin || t.pathname !== location.pathname) return target;
    const cur = new URLSearchParams(location.search);
    ["q", "filter", "sort", "per", "page", "folder", "user", "mod", "st"].forEach(k => { if (cur.has(k) && !t.searchParams.has(k)) t.searchParams.set(k, cur.get(k)); });
    return t.pathname + "?" + t.searchParams.toString();
  }
  E.keepListState = keepListState;
  E.post = async (url, data = {}, scrim) => {
    const fd = data instanceof FormData ? data : new FormData(); if (!(data instanceof FormData)) Object.entries(data).forEach(([k, v]) => Array.isArray(v) ? v.forEach(x => fd.append(k, x)) : fd.append(k, v));
    try { const r = await fetch(url, { method: "POST", body: fd, headers: { "X-CSRFToken": CSRF(), "X-Requested-With": "fetch" }, credentials: "same-origin" });
      return await handle(r, scrim);
    } catch (err) { E.toast("Réponse indisponible. Vérifiez le résultat de l’action avant de réessayer.", "x"); }
  };

  /* ---------------- feuilles (sheets) ---------------- */
  async function openSheet(url, s) {
    s = s || openModal(`<div class="sheet"><div class="sheet-loading">Chargement…</div></div>`);
    const load = {}; s._sheetLoad = load;
    s.innerHTML = `<div class="sheet"><div class="sheet-loading" role="status">Chargement…</div></div>`;
    const ctl = new AbortController(), timer = setTimeout(() => ctl.abort(), 20000);
    try {
      const r = await fetch(url, { headers: { "X-Requested-With": "fetch" }, credentials: "same-origin", signal: ctl.signal });
      if (!s.isConnected || s._sheetLoad !== load) return;
      if (r.status === 423) { s._close(); showLock(); return; }
      if ((r.headers.get("Content-Type") || "").includes("application/json")) { const result = await handle(r); s._close(); return result; }
      if (!r.ok) { s._close(); E.toast(r.status === 403 ? "Vous n'avez pas le droit d'effectuer cette action" : "Chargement impossible (" + r.status + ")", "x"); return; }
      const html = await r.text();
      if (s.isConnected && s._sheetLoad === load) fillSheet(s, html); return s;
    } catch (err) {
      if (s.isConnected && s._sheetLoad === load) sheetFailed(s, url, err && err.name === "AbortError" ? "Le serveur ne répond pas." : "Serveur injoignable.");
    } finally { clearTimeout(timer); }
  }
  E.openSheet = openSheet;
  /* échec de chargement : on sort de « Chargement… », on explique, on propose de réessayer ou de fermer */
  function sheetFailed(s, url, why) {
    s.innerHTML = `<div class="sheet narrow" role="alertdialog" aria-modal="true" aria-labelledby="sf-t"><div class="sh-b"><div class="empty" style="padding:28px 12px"><b id="sf-t">Le formulaire n'a pas pu être chargé</b>${why} Vérifiez la connexion puis réessayez.</div></div><div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" data-close>Fermer</button><button type="button" class="btn btn-p" data-retry>Réessayer</button></div></div>`;
    const b = $("[data-retry]", s);
    b.onclick = () => { s.innerHTML = `<div class="sheet"><div class="sheet-loading">Chargement…</div></div>`; openSheet(url, s); };
    b.focus();
  }
  function fillSheet(s, html) {
    s.innerHTML = html;
    $$("script", s).filter(x => !x.type || x.type === "text/javascript").forEach(old => { const n = document.createElement("script"); n.textContent = old.textContent; old.replaceWith(n); });
    initWidgets(s); initWizard(s);
    const f = $("input.in:not([type=hidden]):not([readonly]),select.in,textarea.in", s); f && setTimeout(() => f.focus(), 60);
    s.dispatchEvent(new CustomEvent("sheet:ready", { bubbles: true }));
  }

  /* formulaires en fetch */
  document.addEventListener("submit", async e => {
    const f = e.target; if (!f.matches("form[data-ajax]")) return;
    e.preventDefault();
    if (f._busy) return;
    if (f.dataset.startStep !== undefined && f._wizard && !f._wizard.validateAll()) return;
    if (!f.noValidate && !(e.submitter && e.submitter.formNoValidate) && !f.reportValidity()) return;
    f._busy = true;
    const buttons = [...f.elements].filter(el => el.type === "submit" || (el.tagName === "BUTTON" && !el.type));
    const states = buttons.map(b => [b, b.disabled]);
    const busy = f.getAttribute("aria-busy");
    try {
      if (f.dataset.submitConfirm && !await E.alert({ title: f.dataset.submitConfirm, text: f.dataset.submitText || "", ok: f.dataset.submitOk || "Confirmer" })) return;
      const fd = new FormData(f, e.submitter || undefined);
      if (!fd.has("_request_key")) {
        if (!f._requestKey) f._requestKey = window.crypto.randomUUID ? window.crypto.randomUUID() : Array.from(window.crypto.getRandomValues(new Uint8Array(16)), b => b.toString(16).padStart(2, "0")).join("");
        fd.append("_request_key", f._requestKey);
      }
      buttons.forEach(b => b.disabled = true); f.setAttribute("aria-busy", "true");
      const result = await E.post(f.getAttribute("action") || location.href, fd, f.closest(".scrim"));
      const inlineError = $("[data-form-error]", f);
      if(inlineError)inlineError.textContent = result && typeof result === "object" ? (result.error || result.message || "") :
        result === undefined ? "Réponse indisponible. Vérifiez le résultat avant de réessayer." : "";
      if (result && typeof result === "object" && (result.error || result.errors)) delete f._requestKey;
      // A page form (not a sheet) re-renders in place with the fields the server marked.
      if (typeof result === "string" && f.matches("[data-inline]") && f.isConnected) {
        const t = document.createElement("template"); t.innerHTML = result;
        const next = t.content.querySelector("form");
        if (next) { delete f._requestKey; f.replaceWith(next); initWidgets(next); const bad = $(".in.err,.ferr", next); if (bad) bad.scrollIntoView({ block: "center" }); }
      }
    } finally {
      f._busy = false; states.forEach(([b, disabled]) => b.disabled = disabled);
      if (busy === null) f.removeAttribute("aria-busy"); else f.setAttribute("aria-busy", busy);
    }
  });

  // Native POSTs keep browser validation and serialize the clicked button before disabling.
  const nativePending = new Map();
  document.addEventListener("submit", e => {
    const f = e.target;
    if (e.defaultPrevented || f.matches("form[data-ajax],[data-soft-form],[data-download-form]") || (f.method || "get").toLowerCase() !== "post") return;
    if (f._busy) { e.preventDefault(); return; }
    f._busy = true;
    const states = [...f.elements].filter(el => el.type === "submit").map(b => [b, b.disabled]);
    nativePending.set(f, [states, f.getAttribute("aria-busy")]); f.setAttribute("aria-busy", "true");
    setTimeout(() => { if (f._busy) states.forEach(([b]) => b.disabled = true); }, 0);
  });
  addEventListener("pageshow", () => {
    nativePending.forEach(([states, busy], f) => {
      f._busy = false; states.forEach(([b, disabled]) => b.disabled = disabled);
      if (busy === null) f.removeAttribute("aria-busy"); else f.setAttribute("aria-busy", busy);
    });
    nativePending.clear();
  });

  /* ---------------- widgets ---------------- */
  function initWidgets(root) {
    if(window.initHtmlEditor){if(root.id==='tpl-ed')window.initHtmlEditor(root);const editor=root.querySelector('#tpl-ed');if(editor)window.initHtmlEditor(editor);}
    if(window.BSPrint)window.BSPrint.init(root);
    if(window.initCourierEntry)window.initCourierEntry(root);
    $$("[data-seg]", root).forEach(seg => {
      const hid = seg.nextElementSibling;
      $$("button", seg).forEach(b => b.onclick = () => { $$("button", seg).forEach(x => x.classList.toggle("on", x === b)); hid.value = b.dataset.v; hid.dispatchEvent(new Event("change", { bubbles: true })); });
    });
    $$("[data-chips]", root).forEach(ch => {
      const name = ch.dataset.chips, boxes = $$(`input[type=checkbox][name="${name}"]`, ch.parentNode);
      $$("button", ch).forEach(b => b.onclick = () => { const box = boxes.find(x => x.value === b.dataset.v); box.checked = !box.checked; b.classList.toggle("on", box.checked); box.dispatchEvent(new Event("change", { bubbles: true })); });
    });
    $$("label.tg input.sw", root).forEach(sw => sw.addEventListener("change", () => { const l = $("[data-tg-label]", sw.closest("label")); if (l) l.textContent = sw.checked ? "Oui" : "Non"; }));
    // OR groups contain AND conditions; a single pipe remains a value alternative.
    const condOn = (form, expr) => expr.split("||").some(group => group.split("&&").every(condition => {
      const eq = condition.indexOf("=");
      if (eq < 1) return false;
      const k = condition.slice(0, eq), v = condition.slice(eq + 1);
      const inp = $$(`[name="${k}"]`, form).find(x => x.type !== "checkbox" || x.checked) || $(`[name="${k}"]`, form);
      const cur = inp ? (inp.type === "checkbox" ? (inp.checked ? "on" : "") : inp.value) : "";
      return v.split("|").includes(cur);
    }));
    $$("[data-show-if]", root).forEach(el => {
      const form = el.closest("form") || root;
      const upd = () => { el.hidden = !condOn(form, el.dataset.showIf); };
      form.addEventListener("change", upd); upd();
    });
    /* astérisque « obligatoire » conditionnel : visible seulement quand la condition est remplie */
    $$("[data-req-if]", root).forEach(el => {
      const form = el.closest("form") || root;
      const upd = () => { el.hidden = !condOn(form, el.dataset.reqIf); };
      form.addEventListener("change", upd); upd();
    });
    $$("[data-autosubmit]", root).forEach(i => i.onchange = () => i.form.requestSubmit());
    $$("input[style*='uppercase']", root).forEach(i => i.addEventListener("input", () => { const p = i.selectionStart; i.value = i.value.toUpperCase(); i.setSelectionRange(p, p); }));
    $$("[data-strength]", root).forEach(i => { const bar = $(i.dataset.strength), txt = $(i.dataset.strengthText), min = +i.dataset.min || 8; i.oninput = () => { const v = i.value; const sc = (v.length >= min) + /\d/.test(v) + /[A-Z]/.test(v) + /[^\w]/.test(v); bar.style.width = sc * 25 + "%"; txt.textContent = ["Très faible", "Faible", "Moyen", "Bon", "Excellent"][sc]; }; });
    mapping(root);
    $$("form[data-calc]", root).forEach(f => {
      const box = $("[data-calc-box]", f); if (!box || f._calcReady) return; f._calcReady = true;
      let t, version = 0, controller;
      box.setAttribute("aria-live", "polite"); box.setAttribute("role", "status");
      const go = async () => {
        const current = ++version;
        if (controller) controller.abort(); controller = new AbortController();
        box.setAttribute("aria-busy", "true");
        try {
          const r = await fetch(f.dataset.calc, { method: "POST", body: new FormData(f), headers: { "X-CSRFToken": CSRF(), "X-Requested-With": "fetch" }, signal: controller.signal });
          if (current !== version) return;
          if (r.status === 423) { showLock(); return; }
          if (!r.ok) throw new Error("calculation");
          const html = await r.text(); if (current === version) box.innerHTML = html;
        } catch (err) {
          if (current === version && err.name !== "AbortError") box.innerHTML = `<span>${esc(T("Calcul indisponible. Les totaux affichés doivent être vérifiés."))}</span><button type="button" class="btn btn-s btn-sm" data-calc-retry>${esc(T("Réessayer"))}</button>`;
        } finally { if (current === version) box.removeAttribute("aria-busy"); }
      };
      const schedule = delay => { ++version; if (controller) controller.abort(); clearTimeout(t); t = setTimeout(go, delay); };
      box.addEventListener("click", e => { if (e.target.closest("[data-calc-retry]")) go(); });
      f.addEventListener("input", () => schedule(350)); f.addEventListener("change", () => schedule(120)); go();
    });
  }
  E.initWidgets = initWidgets;
  /* correspondance colonne -> champ (routines d'import) */
  function mapping(root) {
    $$("[data-mapping]", root).forEach(box => {
      const list = $("[data-map-lines]", box), tplRow = () => `<div class="mapline"><input class="in" name="map_col" aria-label="Colonne du fichier"><span class="tiny">→</span><input class="in mono" name="map_field" aria-label="Champ cible"><input class="in mono tr" name="map_tr" placeholder="transformation" aria-label="Transformation"><button type="button" class="icon-btn" data-rm aria-label="Retirer">${ic("x")}</button></div>`;
      box.addEventListener("click", e => {
        const rm = e.target.closest("[data-rm]"); if (rm) { rm.closest(".mapline").remove(); return; }
        if (e.target.closest("[data-map-add]")) { list.insertAdjacentHTML("beforeend", tplRow()); const t = $("[name=main_table]", box.closest("form")); const last = list.lastElementChild; $("[name=map_field]", last).value = (t && t.value || "table") + "."; return; }
        if (e.target.closest("[data-map-gen]")) {
          const form = box.closest("form"), heads = ($("[name=headers]", form).value || "").split(/[,;]/).map(x => x.trim()).filter(Boolean), t = ($("[name=main_table]", form).value || "table");
          list.innerHTML = ""; heads.forEach(h => { list.insertAdjacentHTML("beforeend", tplRow()); const l = list.lastElementChild; $("[name=map_col]", l).value = h; $("[name=map_field]", l).value = t + "." + h.toLowerCase(); });
        }
      });
    });
  }

  /* ---------------- assistant par étapes ---------------- */
  function initWizard(root) {
    $$("form[data-ajax]", root).forEach(f => {
      const panes = $$("[data-pane]", f); if (panes.length < 2) return;
      let step = +f.dataset.startStep || 0;
      const steps = $$("[data-step]", f), lab = $("[data-step-label]", f), prev = $("[data-prev]", f), next = $("[data-next]", f), save = $("[data-save]", f);
      const paint = () => {
        panes.forEach((p, i) => p.hidden = i !== step);
        steps.forEach((s, i) => s.className = i < step ? "done" : i === step ? "on" : "");
        if (lab) lab.textContent = `Étape ${step + 1} sur ${panes.length} · ${panes[step].dataset.title}`;
        prev.hidden = step === 0; next.hidden = step === panes.length - 1; save.hidden = step !== panes.length - 1;
        const fi = $("input.in:not([type=hidden]),select.in,textarea.in", panes[step]); fi && fi.focus();
      };
      const validate = i => {
        let ok = true;
        $$("[data-req]", panes[i]).forEach(inp => { const wrap = inp.closest(".f"); if (wrap && wrap.closest("[hidden]") && wrap.closest("[hidden]") !== panes[i]) return; const bad = !String(inp.value || "").trim(); inp.classList.toggle("err", bad); let fe = $(".ferr", wrap); if (bad) { if (!fe) { fe = document.createElement("div"); fe.className = "ferr"; wrap.appendChild(fe); } fe.textContent = "Ce champ est requis"; ok = false; } else if (fe && fe.textContent === "Ce champ est requis") fe.remove(); });
        if (!ok) { E.toast("Vérifiez les champs signalés", "x"); const b = $(".in.err", panes[i]); b && b.focus(); }
        return ok;
      };
      f._wizard = { validateAll: () => { for (let i = 0; i < panes.length; i++) if (!validate(i)) { step = i; paint(); return false; } return true; } };
      next.onclick = () => { if (validate(step)) { step++; paint(); } };
      prev.onclick = () => { step--; paint(); };
      steps.forEach((s, i) => s.onclick = () => { if (i < step || validate(step)) { step = i; paint(); } });
      paint();
    });
  }

  /* ---------------- menus contextuels ---------------- */
  function popMenu(anchor, html) {
    $$(".pop").forEach(p => p.remove());
    const m = document.createElement("div"); m.className = "pop"; m.setAttribute("role", "menu"); m.innerHTML = html; body.appendChild(m);
    m._anchor = anchor;
    const r = anchor.getBoundingClientRect(); const w = m.offsetWidth, h = m.offsetHeight;
    // clientWidth/Height exclude classic (Windows) scrollbars, which innerWidth includes.
    const vw = document.documentElement.clientWidth, vh = document.documentElement.clientHeight;
    let left = Math.max(8, Math.min(vw - w - 8, r.right - w)); let top = r.bottom + 6; if (top + h > vh - 8) top = Math.max(8, r.top - h - 6);
    m.style.left = left + "px"; m.style.top = top + "px";
    m.addEventListener("click", () => setTimeout(() => m.remove(), 0));
    setTimeout(() => document.addEventListener("mousedown", function h(e) { if (!m.contains(e.target)) { m.remove(); document.removeEventListener("mousedown", h); } }), 0);
    const fb = $("button:not([disabled])", m); fb && fb.focus();
    return m;
  }
  E.popMenu = popMenu;

  /* ---------------- actions déléguées ---------------- */
  async function runPost(el) {
    if (el._busy) return;
    el._busy = true;
    const disabled = el.disabled;
    try {
      let note = "";
      const d = el.dataset;
      if (d.ask) { note = await E.alert({ title: d.confirm || el.textContent.trim(), text: d.text || "", input: d.ask, ok: d.ok || "Confirmer" }); if (!note) return; }
      else if (d.confirm && !await E.alert({ title: d.confirm, text: d.text || "", ok: d.ok || "Confirmer" })) return;
      const data = { note };
      Object.keys(d).filter(k => k.startsWith("field")).forEach(k => data[k.slice(5).toLowerCase()] = d[k]);
      const scrim = el.closest(".scrim");
      el.disabled = true; el.setAttribute("aria-busy", "true");
      await E.post(d.post, data, scrim && d.inSheet ? scrim : null);
    } finally { el._busy = false; el.disabled = disabled; el.removeAttribute("aria-busy"); }
  }
  document.addEventListener("click", e => {
    const t = e.target.closest("[data-sheet],[data-post],[data-href],[data-download],[data-menu],[data-close],[data-soft-href],[data-lock-now],[data-reset],tr[data-detail],[data-exp],[data-print]");
    if (!t || t.disabled) return;
    if (t.dataset.print !== undefined) { e.preventDefault(); if (window.BSPrint) window.BSPrint.printElement(t); else window.print(); return; }
    if (t.matches("tr[data-detail]")) { if (e.target.closest("input,button,a,label")) return; openSheet(t.dataset.detail); return; }
    if (t.dataset.exp !== undefined && t.dataset.exp) { const app = $(".app"); if (app.classList.contains("mini") && !matchMedia("(max-width:900px)").matches) { location.href = t.dataset.first; return; } const sg = t.closest(".sg"); const on = !sg.classList.contains("exp"); sg.classList.toggle("exp", on); t.setAttribute("aria-expanded", on); return; }
    if (t.dataset.menu) { e.stopPropagation(); const tpl = document.getElementById(t.dataset.menu); if (tpl) popMenu(t, tpl.innerHTML); return; }
    if (t.dataset.close !== undefined) { const s = t.closest(".scrim"); s && s._close(); return; }
    if (t.dataset.reset !== undefined) { const f = $("form[data-ajax]", layer().lastElementChild || document); if (f) { f.reset(); $$("[data-seg]", f).forEach(seg => { const h = seg.nextElementSibling; $$("button", seg).forEach(b => b.classList.toggle("on", b.dataset.v === h.defaultValue)); }); $$("[data-chips]", f).forEach(ch => $$("button", ch).forEach(b => { const box = $(`input[name="${ch.dataset.chips}"][value="${CSS.escape(b.dataset.v)}"]`, f); b.classList.toggle("on", box && box.checked); })); E.toast("Formulaire réinitialisé", "refresh"); } return; }
    if (t.dataset.lockNow !== undefined) { lockScreen(); return; }
    if (t.dataset.sheet) { e.preventDefault(); const s = t.closest(".scrim"); if (s && !t.closest(".pop")) s._close(); else if (t.closest(".pop")) { const os = t.closest(".pop")._anchor && t.closest(".pop")._anchor.closest(".scrim"); if (os) os._close(); } openSheet(t.dataset.sheet); return; }
    if (t.dataset.post) { e.preventDefault(); runPost(t); return; }
    if (t.dataset.href) { location.href = t.dataset.href; return; }
    if (t.dataset.download) { location.href = t.dataset.download; return; }
    if (t.dataset.softHref) { softNav(t.dataset.softHref, t.dataset.toast); return; }
  });

  /* ---------------- navigation douce des listes ---------------- */
  let navVersion = 0;
  async function softNav(url, toast) {
    const current = ++navVersion;
    const u = new URL(url, location.href);
    try {
      const r = await fetch(u, { credentials: "same-origin" });
      if (current !== navVersion) return;
      if (r.status === 423) return showLock();
      if (!r.ok) throw new Error("navigation");
      const html = await r.text(); if (current !== navVersion) return;
      const doc = new DOMParser().parseFromString(html, "text/html");
      const nm = $("#main", doc); if (!nm) { location.href = u; return; }
      u.searchParams.delete("flash");
      const q = $("#q"); const hadFocus = q && document.activeElement === q; const caret = q ? q.selectionStart : 0;
      $("#main").replaceWith(nm); history.replaceState(null, "", u);
      initPage(nm); runScripts(nm, doc);
      if (hadFocus) { const nq = $("#q"); if (nq) { nq.focus(); nq.setSelectionRange(caret, caret); } }
      if (toast) E.toast(toast, "refresh");
    } catch (err) {
      if (current === navVersion) E.toast("Chargement impossible. Vérifiez la connexion puis réessayez.", "x");
    }
  }
  E.softNav = softNav;
  /* un DOMParser n'exécute pas les scripts : on relance ceux de la page (contenu + bloc scripts) pour rebrancher les handlers */
  const inline = x => !x.src && (!x.type || x.type === "text/javascript");
  function runScripts(nm, doc) {
    const page = $$("body > script", doc).filter(inline).map(x => x.textContent);
    $$("script", nm).filter(inline).forEach(old => { const n = document.createElement("script"); n.textContent = old.textContent; old.replaceWith(n); });
    $$("body > script", document).filter(inline).forEach(x => x.remove());
    page.forEach(t => { const n = document.createElement("script"); n.textContent = t; document.body.appendChild(n); });
  }
  let qT;
  document.addEventListener("input", e => {
    if (e.target.id === "q" && e.target.closest("[data-soft-form]")) { clearTimeout(qT); const f = e.target.form; qT = setTimeout(() => { const p = new URLSearchParams(new FormData(f)); [...p.keys()].forEach(k => !p.get(k) && p.delete(k)); softNav("?" + p.toString()); }, 300); }
  });
  document.addEventListener("submit", e => { if (e.target.matches("[data-soft-form]")) { e.preventDefault(); const p = new URLSearchParams(new FormData(e.target)); softNav("?" + p.toString()); } });
  document.addEventListener("change", e => {
    if (e.target.matches("[data-per]")) { const u = new URL(location.href); u.searchParams.set("per", e.target.value); u.searchParams.delete("page"); softNav(u.toString()); }
    if (e.target.matches("[data-nav-select]")) { const u = new URL(location.href); if (e.target.value) u.searchParams.set(e.target.name, e.target.value); else u.searchParams.delete(e.target.name); u.searchParams.delete("page"); softNav(u.toString()); }
  });

  /* ---------------- sélection multiple ---------------- */
  function initBulk(root) {
    const card = $("[data-list]", root); if (!card) return;
    const acts = JSON.parse(card.dataset.bulk || "[]"), url = card.dataset.bulkUrl, box = $("#bulk", card), all = $("#ck-all", card);
    const sel = () => $$("[data-ck]", card).filter(c => c.checked);
    const paint = () => {
      const s = sel(); $$("tbody tr", card).forEach(tr => { const c = $("[data-ck]", tr); tr.classList.toggle("sel", !!(c && c.checked)); });
      if (!s.length || !acts.length) { box.innerHTML = ""; return; }
      box.innerHTML = `<div class="bulk"><span class="num">${s.length} sélectionné${s.length > 1 ? "s" : ""}</span>${acts.map(a => `<button type="button" data-ba="${esc(a.id)}">${esc(a.label)}</button>`).join("")}<button type="button" data-ba="__clr" aria-label="Effacer la sélection">${ic("x", "width:12px;height:12px")}</button></div>`;
      $$("[data-ba]", box).forEach(b => b.onclick = async () => {
        const id = b.dataset.ba; if (id === "__clr") { $$("[data-ck]", card).forEach(c => c.checked = false); all && (all.checked = false); return paint(); }
        const a = acts.find(x => x.id === id); const n = sel().length;
        if (!await E.alert({ title: `${a.label} — ${n} élément(s)`, text: a.confirm || "", ok: a.label })) return;
        E.post(url, { action: id, ids: sel().map(c => c.dataset.ck) });
      });
    };
    $$("[data-ck]", card).forEach(c => c.onchange = paint);
    if (all) all.onchange = () => { $$("[data-ck]", card).forEach(c => c.checked = all.checked); paint(); };
  }

  /* ---------------- palette ⌘K ---------------- */
  let palData = null;
  async function palette() {
    if ($(".pal")) return;
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, un utilisateur, un profil…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
    if (!palData) { try { palData = await (await fetch(companyURL("/ui/palette/"), { headers: { "X-Requested-With": "fetch" } })).json(); } catch (e) { palData = { items: [] }; } }
    const actions = [{ g: T("Actions"), t: T("Verrouiller l'écran"), k: "Verrouiller l'écran", run: () => lockScreen() }, { g: T("Actions"), t: T("Changer de thème"), k: "Changer de thème", run: () => theme.toggle() }];
    const all = palData.items.map(x => ({ ...x, run: () => x.sheet ? (location.href = x.url + (x.url.includes("?") ? "&" : "?") + "open=" + encodeURIComponent(x.sheet)) : (location.href = x.url) })).concat(actions);
    let i = 0, list = [];
    const paint = q => { q = (q || "").toLowerCase(); list = all.filter(x => !q || (x.t + " " + (x.sub || "") + " " + (x.k || "")).toLowerCase().includes(q)).slice(0, 40); i = Math.max(0, Math.min(i, list.length - 1)); let g = ""; $("#pl", m).innerHTML = list.map((x, k) => (x.g !== g ? `<div class="pal-g">${esc(g = x.g)}</div>` : "") + `<button class="${k === i ? "on" : ""}" data-k="${k}">${esc(x.t)}<small>${esc(x.sub || "")}</small></button>`).join("") || '<div class="empty">Aucun résultat</div>'; $$("[data-k]", m).forEach(b => b.onclick = () => { m._close(); list[+b.dataset.k].run(); }); };
    const inp = $("#pi", m); inp.oninput = () => { i = 0; paint(inp.value); };
    inp.onkeydown = e => { if (e.key === "ArrowDown") { i = Math.min(list.length - 1, i + 1); paint(inp.value); e.preventDefault(); } if (e.key === "ArrowUp") { i = Math.max(0, i - 1); paint(inp.value); e.preventDefault(); } if (e.key === "Enter" && list[i]) { m._close(); list[i].run(); } };
    paint(""); setTimeout(() => inp.focus(), 30);
  }
  document.addEventListener("keydown", e => { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); palette(); } });

  /* ---------------- thème & barre latérale ---------------- */
  const theme = { get: () => document.documentElement.getAttribute("data-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"), toggle() { const n = this.get() === "dark" ? "light" : "dark"; document.documentElement.setAttribute("data-theme", n); try { localStorage.setItem("hrp-theme", n); } catch (e) { } paintTheme(); } };
  const paintTheme = () => { const b = $("#b-theme"); if (b) b.innerHTML = ic(theme.get() === "dark" ? "sun" : "moon"); };
  const isMobile = () => matchMedia("(max-width: 900px)").matches;
  let mini = false; try { mini = localStorage.getItem("hrp-mini") === "1"; } catch (e) { }
  const paintMini = () => { const a = $(".app"); if (!a) return; a.classList.toggle("mini", mini && !isMobile()); const b = $("#b-mini"); if (b) { b.innerHTML = ic(mini ? "dright" : "dleft"); b.title = T((mini ? "Déployer" : "Réduire") + " la barre latérale"); b.setAttribute("aria-label", b.title); } };
  function initShell() {
    paintTheme(); paintMini();
    const on = (id, fn) => { const el = $(id); if (el) el.onclick = fn; };
    on("#b-theme", () => theme.toggle());
    on("#b-pal", palette); on("#b-pal2", palette);
    on("#b-mini", () => { mini = !mini; try { localStorage.setItem("hrp-mini", mini ? "1" : "0"); } catch (e) { } paintMini(); });
    on("#b-menu", () => { if (isMobile()) $(".app").classList.toggle("open"); else { mini = !mini; paintMini(); } });
    on("#sscrim", () => $(".app").classList.remove("open"));
    on("#b-lock", () => lockScreen());
    on("#b-notif", async e => { const b = e.currentTarget; const r = await fetch(b.dataset.notif, { headers: { "X-Requested-With": "fetch" } }); if (r.status === 423) return showLock(); const m = popMenu(b, await r.text()); m.classList.add("nlist"); const em = $("em", b); if (em) em.remove(); });
    addEventListener("resize", paintMini);
  }

  /* ---------------- verrouillage d'écran ---------------- */
  const LOCK = +body.dataset.lock || 0;
  let lockLeft = LOCK, lockTimer, lastBeat = Date.now(), active = false;
  const fmt = s => String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  function lockTick() {
    clearInterval(lockTimer); if (!LOCK) return;
    lockTimer = setInterval(() => {
      lockLeft--; const b = $("#b-lock span"); if (b) b.textContent = fmt(Math.max(0, lockLeft));
      if (lockLeft <= 0) lockScreen();
      // battement d'activité : garde la session serveur éveillée tant que l'utilisateur travaille
      if (active && Date.now() - lastBeat > 240000) { lastBeat = Date.now(); active = false; fetch(companyURL("/moi/session/etat/?actif=1"), { headers: { "X-Requested-With": "fetch" } }).then(r => { if (r.status === 423) showLock(); }); }
    }, 1000);
  }
  ["mousemove", "keydown", "click", "scroll"].forEach(ev => document.addEventListener(ev, () => { if (!$(".lock-screen")) { lockLeft = LOCK; active = true; } }, { passive: true }));
  async function lockScreen() {
    if ($(".lock-screen")) return;
    try { await fetch(companyURL("/moi/session/verrouiller/"), { method: "POST", headers: { "X-CSRFToken": CSRF(), "X-Requested-With": "fetch" } }); } catch (e) { }
    showLock();
  }
  function showLock() {
    clearInterval(lockTimer); if ($(".lock-screen")) return;
    const u = body.dataset.user ? JSON.parse(body.dataset.user) : { n: "", i: "" };
    const d = document.createElement("div"); d.className = "lock-screen"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Écran verrouillé");
    const now = new Date(); const date = now.toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long" });
    d.innerHTML = `<div class="lock-in"><div class="lock-time" id="lk-t"></div><div class="lock-date">${esc(date.charAt(0).toUpperCase() + date.slice(1))}</div><span class="avatar">${esc(u.i)}</span><b>${esc(u.n)}</b><form id="lk-f"><input class="in" type="password" id="lk-p" placeholder="Mot de passe" aria-label="Mot de passe" autocomplete="current-password"><button class="icon-btn" aria-label="Déverrouiller">${ic("arrow")}</button></form><span class="tiny" id="lk-m">Session verrouillée. Saisissez votre mot de passe pour reprendre.</span><a class="btn btn-l btn-sm" href="#" id="lk-out">Changer d'utilisateur</a></div>`;
    body.appendChild(d); const t = () => { const x = $("#lk-t"); if (x) x.textContent = new Date().toTimeString().slice(0, 5); }; t(); const ti = setInterval(t, 1000);
    $("#lk-p").focus();
    $("#lk-out").onclick = e => { e.preventDefault(); E.post(companyURL("/deconnexion/"), {}); };
    $("#lk-f").onsubmit = async e => {
      e.preventDefault(); const p = $("#lk-p"); if (!p.value) { p.classList.add("err"); return; }
      const fd = new FormData(); fd.append("password", p.value);
      const r = await fetch(companyURL("/moi/session/deverrouiller/"), { method: "POST", body: fd, headers: { "X-CSRFToken": CSRF(), "X-Requested-With": "fetch" } });
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.ok) { clearInterval(ti); d.classList.add("out"); setTimeout(() => d.remove(), 500); lockLeft = LOCK; lockTick(); E.toast("Session déverrouillée", "unlock"); if (body.dataset.lockedPage) location.reload(); }
      else if (j.redirect) location.href = j.redirect;
      else { p.value = ""; p.classList.add("err"); $("#lk-m").textContent = j.message || "Mot de passe incorrect"; }
    };
  }
  E.showLock = showLock; E.lockScreen = lockScreen; E.T = T;

  /* ---------------- page ---------------- */
  function initPage(root = document) {
    initWidgets(root); initBulk(root);
    $$("[data-settings-form]", root).forEach(settingsForm);
    $$("tr[data-hx]", root).forEach(tr => tr.onclick = () => { const n = tr.nextElementSibling; if (n && n.classList.contains("hx")) n.hidden = !n.hidden; });
    $$("[data-run]", root).forEach(b => b.addEventListener("click", () => { const bar = $(b.dataset.run); if (bar) { bar.style.width = "8%"; let w = 8; const t = setInterval(() => { w = Math.min(92, w + 6); bar.style.width = w + "%"; }, 160); b._t = t; } }));
  }
  function settingsForm(f) {
    const save = $("[data-settings-save]"), snap = () => new URLSearchParams(new FormData(f)).toString(); const orig = snap();
    const dirty = () => { if (save) save.disabled = snap() === orig && !$$("input[type=file]", f).some(i => i.files.length); };
    f.addEventListener("input", dirty); f.addEventListener("change", dirty); dirty();
    if (save) save.onclick = () => f.requestSubmit();
    const rst = $("[data-settings-reset]"); if (rst) rst.onclick = () => location.reload();
    $$("[data-sec]").forEach(b => b.onclick = () => { $$("[data-sec]").forEach(x => x.classList.toggle("on", x === b)); $("#" + b.dataset.sec).scrollIntoView({ behavior: "smooth" }); });
  }
  initShell(); initPage(); lockTick();
  if (body.dataset.lockedPage) showLock();
  const open = new URLSearchParams(location.search).get("open");
  if (open && open.startsWith("/")) { const u = new URL(location.href); u.searchParams.delete("open"); history.replaceState(null, "", u); openSheet(open); }
})();
