/* ============================================================
   Administration — prototype engine (no backend, in-memory)
   ============================================================ */
(function () {
  "use strict";
  const SCREENS = window.AD_SCREENS, MENUS = window.AD_MENUS, MOIS = window.AD_MOIS;
  const byId = Object.fromEntries(SCREENS.map(s => [s.id, s]));
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = v => String(v == null ? "" : v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const money = n => (Math.round(+n || 0)).toLocaleString("fr-FR").replace(/ | /g, " ");
  const fdate = d => { if (!d) return "—"; const t = new Date(d + (d.length === 10 ? "T00:00:00" : "")); return isNaN(t) ? d : t.toLocaleDateString("fr-FR", { day: "2-digit", month: "short", year: "numeric" }); };
  const TODAY = "2026-11-18";
  const uid = p => p + Math.random().toString(36).slice(2, 8);
  const initials = s => (s || "?").split(/\s+/).filter(Boolean).slice(0, 2).map(w => w[0]).join("").toUpperCase();
  const pkey = (y, m) => y + "-" + String(m).padStart(2, "0");
  const IN_FRAME = (() => { try { return window.self !== window.top; } catch (e) { return true; } })();

  /* ---------------- icons ---------------- */
  const P = {
    plus: "M12 5v14M5 12h14", search: "M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM21 21l-4.3-4.3", edit: "M4 20h4L19 9l-4-4L4 16v4zM14 6l4 4",
    trash: "M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3", more: "M5 12h.01M12 12h.01M19 12h.01", check: "M5 12l5 5 9-11", x: "M6 6l12 12M18 6L6 18",
    undo: "M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3", play: "M7 4l13 8-13 8V4z", pause: "M8 5v14M16 5v14", stop: "M6 6h12v12H6z",
    cash: "M3 7h18v10H3zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 10v.01M18 14v.01", doc: "M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6",
    clip: "M21 11l-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 7", clock: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2",
    user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0", list: "M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01",
    sliders: "M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6", bolt: "M13 2L4 14h7l-1 8 9-12h-7l1-8z",
    lock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4", unlock: "M6 11h12v10H6zM8 11V7a4 4 0 0 1 7.5-2",
    sun: "M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4",
    moon: "M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z", book: "M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14zM20 17v4H6.5A2.5 2.5 0 0 1 4 18.5",
    spark: "M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2 2-6z", chev: "M9 6l6 6-6 6", arrow: "M5 12h14M13 6l6 6-6 6", bell: "M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0",
    cake: "M4 21h16v-8H4zM4 16c2 0 2-1.5 4-1.5s2 1.5 4 1.5 2-1.5 4-1.5 2 1.5 4 1.5M12 13V9M12 6v.01", flag: "M4 21V4h12l-2 4 2 4H4",
    cal: "M4 5h16v16H4zM4 10h16M9 3v4M15 3v4", grid: "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z", down: "M12 4v12M6 10l6 6 6-6M4 20h16",
    copy: "M9 9h11v11H9zM5 15H4V4h11v1", refresh: "M20 11a8 8 0 0 0-14.9-3M4 4v4h4M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4", eye: "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
    filter: "M3 5h18l-7 8v6l-4 2v-8z", left: "M15 6l-6 6 6 6", right: "M9 6l6 6-6 6", dleft: "M18 6l-6 6 6 6M11 6l-6 6 6 6", dright: "M6 6l6 6-6 6M13 6l6 6-6 6",
    users: "M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM2 21a7 7 0 0 1 14 0M17 3a4 4 0 0 1 0 8M22 21a7 7 0 0 0-5-6.7", wand: "M15 4V2M15 10V8M11 6H9M21 6h-2M3 21l12-12"
  };
  const ic = (n, cls = "") => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${P[n] || P.spark}"/></svg>`;

  /* ---------------- state (Administration) ---------------- */
  const db = window.AD_SEED();
  const E = window.HRE = { db, view: {}, cur: null, period: { m: 11, y: 2026 } };
  const V = id => E.view[id] || (E.view[id] = { q: "", filter: "", sort: null, page: 1, sel: new Set(), per: 10 });
  const person = m => db.users.find(u => u.matricule === m || u.login === m);
  const pname = m => { const p = person(m); return p ? (p.nom + " " + p.prenom).trim() : m || "—"; };
  const contractOf = () => null;
  const posteL = c => c || "—";
  const agL = c => (db.agences.find(a => a.cigle === c) || {}).nom || c || "—";
  const modL = c => (db.modules.find(m => m.code === c) || {}).nom || c || "—";
  const scale = () => 0;
  const log = (r, txt) => { (r._log = r._log || []).unshift({ t: new Date().toLocaleString("fr-FR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }), u: "Admin", txt }); };
  const fdt = d => { if (!d) return "—"; const t = new Date(d.replace(" ", "T")); return isNaN(t) ? d : t.toLocaleDateString("fr-FR", { day: "2-digit", month: "short", year: "numeric" }) + " · " + t.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" }); };
  const daysTo = d => Math.round((Date.parse(d) - Date.parse(TODAY)) / 864e5);
  db.users.forEach(r => r._log = [{ t: "12 déc. 2016", u: "Admin", txt: "Créé" }]);
  E.hooks = {
    blank(s, r) {
      if (s.id === "sec-sauvegardes") { r.type = "Données"; }
      if (s.id === "sec-utilisateurs") { r.civilite = "M."; r.agences = []; r.profils = []; r.statut = "Actif"; r.agence = "SIEGE"; }
      if (s.id === "mail-serveurs") { r.protocole = "IMAP"; r.portIn = 993; r.typeOut = "Serveur SMTP"; r.portOut = 465; r.securisee = "Activée"; r.statut = "Non testé"; }
      if (s.id === "surv-declencheurs") { r.fonctions = ["create", "edit", "delete"]; r.replication = "Non"; r.statut = "Actif"; r.template = "{utilisateur} a exécuté {fonction} sur {action} #{id}"; }
      if (s.id === "conf-modeles") { r.largeur = 750; r.longueur = 1060; r.entete = "md0"; r.pied = "md1"; r.utilisateurs = []; }
      if (s.id === "sec-import-export") { r.champs = []; }
      if (s.id === "conf-devises") { r.locale = "Non"; }
      if (s.id === "perso-contacts") { r.portee = "Publique"; r.proprietaire = "admin"; }
      if (s.id === "sec-profils") { r.privileges = { modules: [], functions: {}, privileges: {} }; }
    },
    validate(s, r, errs, keys) {
      if (s.id === "sec-utilisateurs" && keys.includes("login") && r.login) { if (!/^[a-z0-9._-]{3,30}$/.test(r.login)) errs.login = "3 à 30 caractères : a-z, 0-9, . _ -"; else if (db.users.some(u => u.login === r.login && u.id !== r.id)) errs.login = "Cet identifiant existe déjà"; }
      if (s.id === "sec-utilisateurs" && keys.includes("motDePasse") && r.motDePasse && r.motDePasse.length < db.params.pwdMin) errs.motDePasse = "Au moins " + db.params.pwdMin + " caractères";
      if (s.id === "conf-devises" && keys.includes("taux") && r.taux !== "" && !(+r.taux > 0)) errs.taux = "Le taux doit être supérieur à 0";
      if (s.id === "conf-devises" && keys.includes("symbole") && r.symbole && db.devises.some(d => d.symbole === r.symbole && d.id !== r.id)) errs.symbole = "Cette devise existe déjà";
      if (s.id === "conf-agences" && keys.includes("cigle") && r.cigle && db.agences.some(d => d.cigle === r.cigle && d.id !== r.id)) errs.cigle = "Ce sigle existe déjà";
      if (s.id === "perso-contacts" && keys.includes("telPro") && !(r.emailPro || r.emailPerso || r.telPro || r.telPerso)) errs.emailPerso = "Renseignez au moins un e-mail ou un téléphone";
      if (s.id === "surv-declencheurs" && keys.includes("fonctions") && !(r.fonctions || []).length) errs.fonctions = "Cochez au moins une fonction";
    },
    afterSave(s, r, isNew) {
      if (s.id === "sec-utilisateurs") { if (r.agence && !r.agences.includes(r.agence)) r.agences.push(r.agence); if (isNew) { r.derniereConnexion = ""; r.echecs = 0; r.langue = "Français"; r.modulePrefere = "ADMIN"; } r.motDePasse = ""; }
      if (s.id === "conf-devises" && r.locale === "Oui") db.devises.forEach(d => { if (d !== r && d.locale === "Oui") d.locale = "Non"; });
      if (s.id === "sec-import-export" && isNew && !(r.champs || []).length) r.champs = r.entetes.split(",").filter(Boolean).map(h => ({ colonne: h.trim(), champ: r.table + "." + h.trim().toLowerCase() }));
      if (s.id === "sec-sauvegardes" && isNew) {
        const m = db.modules.find(x => x.code === r.module) || {};
        Object.assign(r, { date: TODAY + " " + new Date().toTimeString().slice(0, 5), version: m.version, taille: 0, origine: "Manuelle", statut: "En cours" });
        setTimeout(() => { r.statut = "Terminée"; r.taille = +(r.type === "Données" ? 5 + Math.random() * 60 : 40 + Math.random() * 120).toFixed(1); db.espaceUtilise = +(db.espaceUtilise + r.taille / 10).toFixed(2); log(r, "Sauvegarde terminée"); E.toast("Sauvegarde terminée · " + modL(r.module), "check"); if (E.cur === s) table(s, r.id); }, 2600);
      }
    }
  };
  const ADD_ICONS = { code: "M8 6l-6 6 6 6M16 6l6 6-6 6", key: "M15 7a4 4 0 1 1-3.9 5H3v3h3v3h3v-3h2.1A4 4 0 0 1 15 7zM16 10h.01", up: "M12 20V8M6 14l6-6 6 6M4 4h16", mail: "M4 6h16v12H4zM4 7l8 6 8-6", server: "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01", shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z", hdd: "M3 12h18l-2-7H5zM3 12v6h18v-6M7 15h.01", send: "M22 2L11 13M22 2l-7 20-4-9-9-4z", inbox: "M3 13h5l2 3h4l2-3h5M5 5h14l2 8v6H3v-6z", box: "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10" }; Object.assign(P, ADD_ICONS);
  /* ============================================================
     UI PRIMITIVES
     ============================================================ */
  let islandT;
  E.toast = (msg, icon = "check") => {
    let el = $("#island"); if (!el) { el = document.createElement("div"); el.id = "island"; el.className = "island"; el.setAttribute("role", "status"); document.body.appendChild(el); }
    el.innerHTML = `<i>${ic(icon)}</i><span>${esc(msg)}</span>`; el.classList.remove("show"); void el.offsetWidth; el.classList.add("show");
    clearTimeout(islandT); islandT = setTimeout(() => el.classList.remove("show"), 2600);
  };
  const layer = () => { let l = $("#layer"); if (!l) { l = document.createElement("div"); l.id = "layer"; document.body.appendChild(l); } return l; };
  const openModal = (html, cls = "", onClose) => {
    const s = document.createElement("div"); s.className = "scrim"; s.innerHTML = html; layer().appendChild(s);
    const close = () => { s.remove(); onClose && onClose(); document.removeEventListener("keydown", kd); };
    const kd = e => { if (e.key === "Escape" && s === layer().lastElementChild) close(); };
    document.addEventListener("keydown", kd);
    s.addEventListener("mousedown", e => { if (e.target === s) close(); });
    s._close = close; return s;
  };
  E.alert = ({ title, text, ok = "Confirmer", cancel = "Annuler", input, select }) => new Promise(res => {
    const s = openModal(`<div class="alert" role="alertdialog" aria-modal="true"><div class="ab"><h4>${esc(title)}</h4><p>${esc(text || "")}</p>
      ${input ? `<div class="ai"><input class="in" id="al-in" placeholder="${esc(input)}" aria-label="${esc(input)}"></div>` : ""}
      ${select ? `<div class="ai"><select class="in" id="al-sel" aria-label="${esc(select.label)}">${select.options.map(o => `<option>${esc(o)}</option>`).join("")}</select></div>` : ""}
      </div><div class="af">${cancel ? `<button data-r="0">${esc(cancel)}</button>` : ""}<button data-r="1">${esc(ok)}</button></div></div>`, "", () => res(null));
    const f = $("#al-in", s) || $("#al-sel", s) || $("[data-r='1']", s); setTimeout(() => f.focus(), 30);
    $$("[data-r]", s).forEach(b => b.onclick = () => {
      if (b.dataset.r === "1") { const v = input ? $("#al-in", s).value.trim() : select ? $("#al-sel", s).value : true; if (input && !v) { $("#al-in", s).classList.add("err"); return; } s.remove(); res(v); }
      else { s.remove(); res(null); }
    });
  });
  const popMenu = (anchor, items) => {
    $$(".pop").forEach(p => p.remove());
    const m = document.createElement("div"); m.className = "pop"; m.setAttribute("role", "menu");
    m.innerHTML = items.map((it, i) => it === "-" ? "<hr>" : it.h ? `<div class="pop-h">${esc(it.h)}</div>` : `<button role="menuitem" data-i="${i}" ${it.disabled ? "disabled" : ""}>${ic(it.icon || "chev")}<span>${esc(it.label)}</span></button>`).join("");
    document.body.appendChild(m);
    const r = anchor.getBoundingClientRect(); const w = m.offsetWidth, h = m.offsetHeight;
    let left = Math.min(window.innerWidth - w - 8, Math.max(8, r.right - w)); let top = r.bottom + 6; if (top + h > window.innerHeight - 8) top = Math.max(8, r.top - h - 6);
    m.style.left = left + "px"; m.style.top = top + "px";
    $$("button", m).forEach(b => b.onclick = e => { e.stopPropagation(); m.remove(); items[+b.dataset.i].run(); });
    setTimeout(() => document.addEventListener("mousedown", function h(e) { if (!m.contains(e.target)) { m.remove(); document.removeEventListener("mousedown", h); } }), 0);
    const fb = $("button", m); fb && fb.focus();
  };
  E.popMenu = popMenu;

  /* ---------------- options & formatting ---------------- */
  const opts = (f, r) => { let o = typeof f.options === "function" ? f.options(db, r) : f.options || []; return o.map(x => Array.isArray(x) ? x : [x, x]); };
  const optLabel = (f, v) => { const o = opts(f).find(x => String(x[0]) === String(v)); return o ? o[1] : v; };
  const STC = s => { const sc = s && s.status; return sc ? sc.map : {}; };
  const pill = (v, map) => `<span class="st st-${(map || {})[v] || "out"}">${esc(v)}</span>`;
  const cell = (col, r, s) => {
    let v = col.calc ? col.calc(r, db) : r[col.k];
    if (col.fmt) v = col.fmt(v, r, db);
    switch (col.type) {
      case "money": return `<td class="r num">${v === "" || v == null ? "—" : money(v)}</td>`;
      case "num": return `<td class="r num">${v === "" || v == null ? "—" : esc(v)}</td>`;
      case "date": return `<td class="num">${fdate(v)}</td>`;
      case "status": return `<td>${pill(v, STC(s))}</td>`;
      case "chip": return `<td><span class="chip">${esc(v)}</span></td>`;
      case "bool": return `<td>${v === "Oui" ? ic("check", "ok") : '<span class="tiny">—</span>'}</td>`;
      case "code": return `<td><span style="font-family:var(--mono);font-size:12.5px">${esc(v)}</span></td>`;
      case "datetime": return `<td class="num">${fdt(v)}</td>`;
      case "user": return `<td><div class="pname"><span class="avatar">${initials((r.nom || "") + " " + (r.prenom || r.nom || ""))}</span><div><b>${esc(((r.nom || "") + " " + (r.prenom || "")).trim())}${r.superAdmin === "Oui" ? ' <span class="chip" style="font-size:10.5px;padding:1px 6px">Super admin</span>' : ""}</b><span>${esc(r.fonction || "")}</span></div></div></td>`;
      case "progress": return `<td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:70px"><i style="width:${Math.round(v * 100)}%"></i></div><span class="tiny num">${Math.round(v * 100)} %</span></div></td>`;
      case "person": { const p = person(r.matricule) || {}; const c = contractOf(r.matricule); return `<td><div class="pname"><span class="avatar">${initials((p.nom || "") + " " + (p.prenom || ""))}</span><div><b>${esc(p.nom ? p.nom + " " + p.prenom : r.nom || r.matricule)}</b><span>${esc(c ? posteL(c.poste) : "")}</span></div></div></td>`; }
      default: return `<td class="${col.wrap ? "wrap" : ""}">${esc(v === "" || v == null ? "—" : v)}</td>`;
    }
  };
  const rowLabel = (s, r) => r.matricule && person(r.matricule) ? pname(r.matricule) : r.libelle || r.nom || r.intitule || r.motif || r.code || r.typeDepense || "Enregistrement";

  /* ============================================================
     SHELL
     ============================================================ */
  const root = document.getElementById("app");
  const theme = { get: () => document.documentElement.getAttribute("data-theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"), toggle() { const n = this.get() === "dark" ? "light" : "dark"; document.documentElement.setAttribute("data-theme", n); try { localStorage.setItem("hrp-theme", n); } catch (e) { } shell(); } };
  try { const t = localStorage.getItem("hrp-theme"); if (t) document.documentElement.setAttribute("data-theme", t); } catch (e) { }

  const MENU_IC = Object.fromEntries(MENUS.map(m => [m.id, m.icon]));
  const SB = E.side = { exp: {}, mini: false };
  try { SB.mini = localStorage.getItem("hrp-mini") === "1"; } catch (e) { }
  const isMobile = () => matchMedia("(max-width: 900px)").matches;
  function shell() {
    const s = E.cur || byId["tableau-de-bord"];
    const menu = MENUS.find(m => m.id === s.menu);
    SB.exp[s.menu] = true;
    const curId = s.id === "rh-dossier" ? "rh-personnel" : s.id;
    const app = $(".app"); app.classList.toggle("mini", SB.mini && !isMobile());
    $("#side").innerHTML = `
      <div class="side-top"><button class="brand" data-go="tableau-de-bord" aria-label="Brainstore, accueil"><img src="${window.HR_MARK || ""}" alt="" class="brand-img" width="34" height="34"><span class="brand-t"><b>Brainstore</b><small>Post Modern ERP</small></span></button></div>
      <div class="side-mod"><span>Module</span><b>Administration</b></div>
      <button class="side-search" id="b-pal" title="Rechercher (⌘K)">${ic("search")}<span>Rechercher</span><kbd class="kbd">⌘K</kbd></button>
      <nav class="side-nav" aria-label="Menus">${MENUS.map(m => {
        const subs = SCREENS.filter(x => x.menu === m.id && !x.hidden), single = subs.length === 1, on = m.id === s.menu, exp = !!SB.exp[m.id];
        return `<div class="sg ${on ? "on" : ""} ${exp ? "exp" : ""}"><button class="sg-h ${single && on ? "cur" : ""}" ${single ? `data-go="${subs[0].id}"` : `data-exp="${m.id}" aria-expanded="${exp}"`} title="${esc(m.label)}">${ic(MENU_IC[m.id])}<span>${esc(m.label)}</span>${m.id === "secu" && db.users.some(u => u.statut === "Verrouillé") ? `<em class="badge num" title="Comptes verrouillés">${db.users.filter(u => u.statut === "Verrouillé").length}</em>` : ""}${single ? "" : `<i class="sg-c">${ic("chev")}</i>`}</button>
        ${single ? "" : `<div class="sg-l"><div>${subs.map(x => `<button class="si ${x.id === curId ? "on" : ""}" data-go="${x.id}" ${x.id === curId ? 'aria-current="page"' : ""}>${esc(x.title)}</button>`).join("")}</div></div>`}</div>`;
      }).join("")}</nav>
      <div class="side-foot"><span class="avatar">AD</span><div class="sf-t"><b>Admin</b><span>Administrateur · Douala</span></div><button class="icon-btn" id="b-mini" title="${SB.mini ? "Déployer" : "Réduire"} la barre latérale" aria-label="Réduire la barre latérale">${ic(SB.mini ? "dright" : "dleft")}</button></div>`;
    $("#top").innerHTML = `<div class="top-in">
      <button class="icon-btn" id="b-menu" aria-label="Menu">${ic("list")}</button>
      <nav class="crumb" aria-label="Fil d'Ariane"><button data-go="${SCREENS.find(x => x.menu === s.menu && !x.hidden).id}">${esc(menu.label)}</button>${s.menu !== "dash" ? `${ic("chev")}<b>${esc(s.id === "rh-dossier" ? "Dossier salarié" : s.title)}</b>` : ""}</nav>
      <div class="top-sp"></div>
      <button class="icon-btn show-m" id="b-pal2" aria-label="Rechercher">${ic("search")}</button>
      <button class="lock-btn" id="b-lock" title="Verrouiller l'écran maintenant">${ic("lock")}<span>${E.lockLabel ? E.lockLabel() : "--:--"}</span></button>
      <button class="icon-btn" id="b-tour" title="Visite guidée" aria-label="Visite guidée">${ic("spark")}</button>
      <button class="icon-btn" id="b-theme" title="Thème" aria-label="Changer de thème">${ic(theme.get() === "dark" ? "sun" : "moon")}</button>
      <button class="spec-btn" id="b-spec" title="Référence de construction de cet écran">${ic("book")}<span>Spec</span></button></div>`;
    $$("[data-go]", app).forEach(b => b.onclick = () => go(b.dataset.go));
    $$("[data-exp]", app).forEach(b => b.onclick = () => { const id = b.dataset.exp; if (SB.mini && !isMobile()) return go(SCREENS.find(x => x.menu === id && !x.hidden).id); SB.exp[id] = !SB.exp[id]; b.parentNode.classList.toggle("exp", SB.exp[id]); b.setAttribute("aria-expanded", SB.exp[id]); });
    $("#b-pal").onclick = $("#b-pal2").onclick = palette; $("#b-tour").onclick = () => tour(0); $("#b-lock").onclick = () => lockScreen(); $("#b-theme").onclick = () => theme.toggle(); $("#b-spec").onclick = () => spec(E.cur);
    $("#b-mini").onclick = () => { SB.mini = !SB.mini; try { localStorage.setItem("hrp-mini", SB.mini ? "1" : "0"); } catch (e) { } shell(); };
    $("#b-menu").onclick = () => { if (isMobile()) app.classList.toggle("open"); else { SB.mini = !SB.mini; shell(); } };
    $("#sscrim").onclick = () => app.classList.remove("open");
  }

  function go(id, opt) {
    let s = byId[id];
    if (!s && id && id.startsWith("dossier-")) { E.dossierId = id.slice(8); s = byId["rh-dossier"]; }
    if (!s) s = byId["tableau-de-bord"];
    if (!E.cur || E.cur.menu !== s.menu) SB.exp = { [s.menu]: true };
    E.cur = s; if (opt && opt.filter != null) V(s.id).filter = opt.filter; const ap = $(".app"); if (ap) ap.classList.remove("open");
    const h = s.id === "rh-dossier" ? "dossier-" + E.dossierId : s.id;
    if (location.hash.slice(1) !== h) { try { history.replaceState(null, "", "#" + h); } catch (e) { location.hash = h; } }
    shell(); render(); window.scrollTo({ top: 0 });
  }
  E.go = go;

  function render() {
    const s = E.cur, main = $("#main");
    const R = { dashboard, settings, modules, history, replication, profile, mailbox, calendar }[s.kind] || crud;
    main.innerHTML = `<div class="page">${!["dashboard", "profile"].includes(s.kind) ? header(s) : ""}<div id="body"></div></div>`;
    R(s, $("#body"));
  }
  const header = (s, actions = "") => `<header class="ph"><div class="ph-txt"><div class="eyebrow">${esc(MENUS.find(m => m.id === s.menu).label)}</div><h1 class="h1">${esc(s.title)}</h1><p class="sub">${esc(s.subtitle || "")}</p></div><div class="ph-act" id="ph-act">${actions}</div></header>`;

  /* ============================================================
     GENERIC CRUD
     ============================================================ */
  function rowsOf(s) {
    const v = V(s.id); let rows = db[s.coll].slice();
    if (v.filter && (s.filter || s.status)) { const k = (s.filter || s.status).k; rows = rows.filter(r => String(r[k]) === v.filter); }
    if (v.q) { const q = v.q.toLowerCase(); rows = rows.filter(r => (JSON.stringify(r) + " " + (r.matricule ? pname(r.matricule) : "")).toLowerCase().includes(q)); }
    const sk = v.sort || (s.sort ? { k: s.sort, d: 1 } : null);
    if (sk) { const col = (s.columns || []).find(c => c.k === sk.k) || { k: sk.k }; const val = r => col.calc ? col.calc(r, db) : col.k === "_nom" ? pname(r.matricule) : r[col.k]; rows.sort((a, b) => { const x = val(a), y = val(b); return (typeof x === "number" && typeof y === "number" ? x - y : String(x).localeCompare(String(y), "fr", { numeric: true })) * sk.d; }); }
    return rows;
  }
  function crud(s, body) {
    const v = V(s.id);
    $("#ph-act").innerHTML = (s.toolbar || []).map(t => `<button class="btn btn-s" data-tb="${t.id}">${ic(t.icon)}${esc(t.label)}</button>`).join("") + `<button class="btn btn-p" id="b-new" data-tour="new">${ic("plus")}${esc(s.newLabel || "Nouveau")}</button>`;
    $("#b-new").onclick = () => form(s, null);
    $$("[data-tb]").forEach(b => b.onclick = () => RUN[(s.toolbar.find(t => t.id === b.dataset.tb)).run](s));
    const fk = s.filter || s.status;
    const fvals = s.filter ? s.filter.values : s.status ? Object.keys(s.status.map) : null;
    body.innerHTML = `<section class="card" aria-label="${esc(s.title)}">
      <div class="tb"><label class="search">${ic("search")}<input id="q" placeholder="Rechercher" value="${esc(v.q)}" aria-label="Rechercher"></label>
      ${fvals ? `<div class="seg" role="tablist" aria-label="Filtre">${["", ...fvals].map(x => `<button class="${v.filter === x ? "on" : ""}" data-f="${esc(x)}">${x ? esc((s.filter && s.filter.labels && s.filter.labels[x]) || x) + ` <span class="tiny num">${db[s.coll].filter(r => String(r[fk.k]) === x).length}</span>` : "Tout"}</button>`).join("")}</div>` : ""}
      <div class="tb-sp"></div><div id="bulk"></div>
      <button class="icon-btn" id="b-rel" title="Recharger" aria-label="Recharger">${ic("refresh")}</button></div>
      <div class="tw" id="tw"></div><div class="pager" id="pager"></div></section>`;
    const q = $("#q"); q.oninput = () => { v.q = q.value; v.page = 1; table(s); };
    $$("[data-f]").forEach(b => b.onclick = () => { v.filter = b.dataset.f; v.page = 1; v.sel.clear(); crud(s, body); });
    $("#b-rel").onclick = () => { table(s); E.toast("Liste rechargée", "refresh"); };
    table(s);
  }
  function table(s, flashId) {
    const v = V(s.id), rows = rowsOf(s), pages = Math.max(1, Math.ceil(rows.length / v.per)); v.page = Math.min(v.page, pages);
    const view = rows.slice((v.page - 1) * v.per, v.page * v.per);
    const cols = s.columns; const tot = cols.some(c => c.total);
    const allSel = view.length && view.every(r => v.sel.has(r.id));
    $("#tw").innerHTML = rows.length ? `<table class="t"><thead><tr><th class="ck"><input type="checkbox" class="ckb" id="ck-all" ${allSel ? "checked" : ""} aria-label="Tout sélectionner"></th>${cols.map(c => `<th class="sort ${["money", "num"].includes(c.type) ? "r" : ""}" data-s="${c.k}">${esc(c.label)}${v.sort && v.sort.k === c.k ? `<span class="ar">${v.sort.d > 0 ? "↑" : "↓"}</span>` : ""}</th>`).join("")}<th class="r">Actions</th></tr></thead>
      <tbody>${view.map(r => `<tr data-id="${r.id}" class="${v.sel.has(r.id) ? "sel" : ""} ${r.id === flashId ? "flash" : ""}"><td class="ck"><input type="checkbox" class="ckb" data-ck="${r.id}" ${v.sel.has(r.id) ? "checked" : ""} aria-label="Sélectionner"></td>${cols.map(c => cell(c, r, s)).join("")}
      <td><div class="ra"><button class="icon-btn" data-ed="${r.id}" title="Modifier" aria-label="Modifier">${ic("edit")}</button><button class="icon-btn" data-mo="${r.id}" title="Actions" aria-label="Actions" data-tour="rowmenu">${ic("more")}</button></div></td></tr>`).join("")}</tbody>
      ${tot ? `<tfoot><tr><td></td>${cols.map(c => c.total ? `<td class="r num">${money(rows.reduce((a, r) => a + (+(c.calc ? c.calc(r, db) : r[c.k]) || 0), 0))}</td>` : "<td></td>").join("")}<td class="tiny">XAF</td></tr></tfoot>` : ""}</table>`
      : `<div class="empty"><b>Aucun résultat</b>${v.q || v.filter ? "Modifiez la recherche ou le filtre." : "Créez le premier enregistrement avec « Nouveau »."}</div>`;
    $("#pager").innerHTML = `<span class="num">${rows.length ? `${(v.page - 1) * v.per + 1}–${Math.min(rows.length, v.page * v.per)} sur ${rows.length}` : "0 résultat"}</span>
      <div style="display:flex;gap:10px;align-items:center"><select class="in" id="per" style="height:30px;width:auto;font-size:12.5px" aria-label="Lignes par page">${[5, 10, 25, 50].map(n => `<option ${n === v.per ? "selected" : ""}>${n}</option>`).join("")}</select>
      <div class="seg">${Array.from({ length: pages }, (_, i) => `<button class="${i + 1 === v.page ? "on" : ""}" data-p="${i + 1}">${i + 1}</button>`).slice(0, 12).join("")}</div></div>`;
    $$("[data-p]").forEach(b => b.onclick = () => { v.page = +b.dataset.p; table(s); });
    $("#per").onchange = e => { v.per = +e.target.value; v.page = 1; table(s); };
    $$("th[data-s]").forEach(th => th.onclick = () => { const k = th.dataset.s; v.sort = v.sort && v.sort.k === k ? { k, d: -v.sort.d } : { k, d: 1 }; table(s); });
    const ca = $("#ck-all"); if (ca) ca.onchange = () => { view.forEach(r => ca.checked ? v.sel.add(r.id) : v.sel.delete(r.id)); table(s); };
    $$("[data-ck]").forEach(c => c.onchange = () => { c.checked ? v.sel.add(c.dataset.ck) : v.sel.delete(c.dataset.ck); table(s); });
    $$("[data-ed]").forEach(b => b.onclick = e => { e.stopPropagation(); form(s, db[s.coll].find(r => r.id === b.dataset.ed)); });
    $$("[data-mo]").forEach(b => b.onclick = e => { e.stopPropagation(); popMenu(b, rowMenu(s, db[s.coll].find(r => r.id === b.dataset.mo))); });
    $$("tbody tr[data-id]").forEach(tr => tr.onclick = e => { if (e.target.closest("input,button")) return; const r = db[s.coll].find(x => x.id === tr.dataset.id); if (s.open === "rh-dossier") return go("dossier-" + r.matricule); detail(s, r); });
    bulk(s);
  }
  function bulk(s) {
    const v = V(s.id), el = $("#bulk"); if (!el) return;
    const sel = db[s.coll].filter(r => v.sel.has(r.id));
    if (!sel.length) { el.innerHTML = ""; return; }
    const acts = (s.workflow || []).filter(w => sel.some(r => w.from.includes(r[s.status.k])) && !w.ask && !w.choose);
    el.innerHTML = `<div class="bulk"><span class="num">${sel.length} sélectionné${sel.length > 1 ? "s" : ""}</span>${acts.map(a => `<button data-ba="${a.id}">${esc(a.label)}</button>`).join("")}${s.noDelete ? "" : `<button data-ba="__del">Supprimer</button>`}<button data-ba="__clr" aria-label="Effacer la sélection">${ic("x").replace('class=""', 'style="width:12px;height:12px"')}</button></div>`;
    $$("[data-ba]", el).forEach(b => b.onclick = async () => {
      const id = b.dataset.ba;
      if (id === "__clr") { v.sel.clear(); return table(s); }
      if (id === "__del") { if (!await E.alert({ title: `Supprimer ${sel.length} élément(s) ?`, text: "Cette action est définitive.", ok: "Supprimer" })) return; db[s.coll] = db[s.coll].filter(r => !v.sel.has(r.id)); v.sel.clear(); E.toast(`${sel.length} supprimé(s)`, "trash"); return table(s); }
      const a = s.workflow.find(w => w.id === id); const ok = sel.filter(r => a.from.includes(r[s.status.k]));
      if (!await E.alert({ title: `${a.label} — ${ok.length} élément(s)`, text: (a.confirm || "") + (ok.length < sel.length ? ` ${sel.length - ok.length} élément(s) ignoré(s) : statut incompatible.` : ""), ok: a.label })) return;
      ok.forEach(r => applyWf(s, r, a)); v.sel.clear(); E.toast(`${a.label} : ${ok.length} élément(s)`, a.icon); table(s);
    });
  }
  function rowMenu(s, r) {
    const items = [{ h: rowLabel(s, r) }, { label: "Détail", icon: "eye", run: () => detail(s, r) }, { label: "Modifier", icon: "edit", run: () => form(s, r) }];
    (s.rowActions || []).forEach(a => items.push({ label: a.label, icon: a.icon, run: () => RUN[a.run](s, r) }));
    const wf = (s.workflow || []).filter(w => w.from.includes(r[s.status.k]));
    if (wf.length) { items.push("-", { h: "Statut : " + r[s.status.k] }); wf.forEach(w => items.push({ label: w.label, icon: w.icon, run: () => doWf(s, r, w) })); }
    items.push("-", { label: "Dupliquer", icon: "copy", run: () => { const c = JSON.parse(JSON.stringify(r)); c.id = uid("r"); if (s.status) c[s.status.k] = Object.keys(s.status.map)[0]; c._log = []; log(c, "Dupliqué depuis " + rowLabel(s, r)); db[s.coll].unshift(c); E.toast("Copie créée"); table(s, c.id); } });
    const nd = s.noDelete && s.noDelete(r, db);
    items.push({ label: nd ? "Suppression non autorisée" : "Supprimer", icon: "trash", disabled: nd, run: () => del(s, r) });
    return items;
  }
  async function del(s, r) {
    if (!await E.alert({ title: "Supprimer « " + rowLabel(s, r) + " » ?", text: "Cette action est définitive.", ok: "Supprimer" })) return;
    db[s.coll] = db[s.coll].filter(x => x !== r); E.toast("Supprimé", "trash"); $(".scrim") && $$(".scrim").forEach(x => x.remove()); E.cur === s ? table(s) : render();
  }
  async function doWf(s, r, w) {
    let extra = true;
    if (w.ask) extra = await E.alert({ title: w.label, text: w.confirm || "", input: w.ask, ok: w.label });
    else if (w.choose) extra = await E.alert({ title: w.label, text: w.confirm || "", select: w.choose, ok: w.label });
    else if (w.confirm) extra = await E.alert({ title: w.label + " ?", text: w.confirm, ok: w.label });
    if (!extra) return;
    if (w.choose) r[w.choose.k] = extra;
    applyWf(s, r, w, typeof extra === "string" ? extra : "");
    E.toast(w.label + " · " + rowLabel(s, r), w.icon);
    $$(".scrim").forEach(x => x.remove());
    if (E.cur === s) table(s, r.id); else render();
  }
  function applyWf(s, r, w, note) {
    const from = r[s.status.k]; r[s.status.k] = w.to; log(r, `${from} → ${w.to}${note ? " · " + note : ""}`);
    if (w.effect && EFFECT[w.effect]) EFFECT[w.effect](r);
  }
  E.doWf = doWf;
  /* ---------------- detail sheet ---------------- */
  function fieldVal(f, r) {
    const v = r[f.k];
    if (f.type === "money") return v === "" || v == null ? "—" : money(v) + " XAF";
    if (f.type === "date") return fdate(v);
    if (f.type === "chips") return (v || []).map(x => `<span class="chip">${esc(x)}</span>`).join(" ") || "—";
    if (f.type === "lines") return (v || []).map(x => `<span class="chip">${esc(optLabel(f, x.code))} · ${money(x.montant)}</span>`).join(" ") || "—";
    if (f.type === "code") return `<pre class="code">${esc(v)}</pre>`;
    if (f.type === "password") return v ? "••••••••" : "—";
    if (f.type === "mapping") return (v || []).map(x => `<span class="chip">${esc(x.colonne)} → ${esc(x.champ)}</span>`).join(" ") || "—";
    if (f.type === "select" || f.type === "seg") return esc(optLabel(f, v) || "—");
    return esc(v === "" || v == null ? "—" : v) + (f.unit && v !== "" && v != null ? " " + f.unit : "");
  }
  function detail(s, r) {
    const st = s.status ? r[s.status.k] : null;
    const wf = (s.workflow || []).filter(w => w.from.includes(st));
    const groups = s.steps ? s.steps.map(g => ({ t: g.t, f: g.f.map(k => s.fields.find(f => f.k === k)).filter(Boolean) })) : [{ t: "", f: s.fields }];
    const cb = s.calcBox ? s.calcBox(r, db, E) : null;
    const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" aria-label="Détail">
      <div class="sh-h"><div class="h"><div class="eyebrow">${esc(s.title)} · Détail</div><h2 class="sh-t">${esc(rowLabel(s, r))}</h2><div class="sh-s">${st ? pill(st, STC(s)) : ""} ${r.matricule ? `<span class="tiny" style="font-family:var(--mono)">${esc(r.matricule)}</span>` : ""}</div></div>
      <button class="btn btn-o btn-sm" id="d-act">${ic("more")}Actions</button><button class="icon-btn" id="d-x" aria-label="Fermer">${ic("x")}</button></div>
      <div class="sh-b"><div class="grid2" style="grid-template-columns:1.6fr 1fr">
        <div>${groups.map(g => `${g.t ? `<h4 class="eyebrow" style="margin:14px 0 8px">${esc(g.t)}</h4>` : ""}<dl class="kv">${g.f.filter(f => !f.show || f.show(r)).map(f => `<dt>${esc(f.label)}</dt><dd>${fieldVal(f, r)}</dd>`).join("")}</dl>`).join("")}</div>
        <div>${cb ? `<h4 class="eyebrow" style="margin:14px 0 8px">Calculs</h4><div class="fcalc" style="flex-direction:column">${cb.map(([k, v]) => `<div style="display:flex;justify-content:space-between;gap:10px"><span class="muted">${esc(k)}</span><b>${typeof v === "number" ? money(v) : esc(v)}</b></div>`).join("")}</div>` : ""}
        <h4 class="eyebrow" style="margin:14px 0 8px">Historique</h4><div class="tl">${(r._log && r._log.length ? r._log : [{ t: "—", u: "Système", txt: "Importé" }]).map(l => `<div class="tl-i">${esc(l.txt)}<span>${esc(l.t)} · ${esc(l.u)}</span></div>`).join("")}</div></div>
      </div></div>
      <div class="sh-f"><button class="btn btn-l" id="d-del" ${s.noDelete && s.noDelete(r, db) ? "disabled" : ""}>${ic("trash")}Supprimer</button><div class="sp"></div>${wf.map(w => `<button class="btn ${w.primary ? "btn-p" : "btn-o"}" data-w="${w.id}">${ic(w.icon)}${esc(w.label)}</button>`).join("")}<button class="btn ${wf.some(w => w.primary) ? "btn-s" : "btn-p"}" id="d-ed">${ic("edit")}Modifier</button></div></div>`);
    $("#d-x", m).onclick = m._close; $("#d-ed", m).onclick = () => { m._close(); form(s, r); };
    $("#d-del", m).onclick = () => del(s, r);
    $("#d-act", m).onclick = e => popMenu(e.currentTarget, rowMenu(s, r).filter(x => x === "-" || x.h || !/^Détail$/.test(x.label)));
    $$("[data-w]", m).forEach(b => b.onclick = () => doWf(s, r, s.workflow.find(w => w.id === b.dataset.w)));
  }

  /* ---------------- form sheet ---------------- */
  const SAMPLE = { nom: "MBALLA", prenom: "Christian", dateNaissance: "1994-06-12", lieu: "Yaoundé", tel1: "+237 677 45 12 90", cni: "112345678", motif: "Rendez-vous médical", lieuMission: "Ngaoundéré", intitule: "Excel avancé pour la paie", libelle: "Exemple", code: "EXMPL", ecole: "IUT Douala" };
  function blank(s) {
    const r = {}; s.fields.forEach(f => { if (f.type === "toggle") r[f.k] = "Non"; else if (f.type === "chips" || f.type === "lines") r[f.k] = []; else if (["select", "seg"].includes(f.type)) { const o = opts(f); r[f.k] = o.length ? o[0][0] : ""; } else r[f.k] = ""; });
    if (s.status) r[s.status.k] = Object.keys(s.status.map)[0];
    if (s.id === "rh-conges" || s.id === "rh-missions") { r.mois = MOIS[E.period.m - 1]; r.annee = E.period.y; }
    if (s.id === "paie-prets") { r.reverser = "Oui"; r.interet = 0; r.nbMois = 1; r.moisDebut = MOIS[E.period.m % 12]; r.anneeDebut = 2026; r.date = TODAY; }
    if (s.id === "paie-paiements") { r.date = TODAY; r.beneficiaire = "Personnel"; }
    if (s.id === "rh-personnel-employe") { const free = db.personnel.find(p => p.statut === "Actif" && !db.contrats.some(c => c.matricule === p.matricule && c.statut !== "Arrêté")); if (free) r.matricule = free.matricule; r.salaireBase = ""; r.tauxMensuel = 173.33; r.droitConge = 1.5; r.allocation = 100; r.remuneration = "Salaire mensuel"; r.dateEmbauche = TODAY; r.debut = TODAY; }
    if (s.id === "rh-personnel") r.pays = "Cameroun";
    if (E.hooks && E.hooks.blank) E.hooks.blank(s, r);
    if (s.id === "conf-emploi-du-temps") r.heures = 40;
    return r;
  }
  function form(s, rec, preset) {
    const isNew = !rec; let r = JSON.parse(JSON.stringify(rec || Object.assign(blank(s), preset || {})));
    const steps = s.steps || [{ t: "", f: s.fields.map(f => f.k) }];
    let step = 0, errs = {};
    const m = openModal(`<form class="sheet ${s.fields.length > 10 ? "wide" : ""}" role="dialog" aria-modal="true" aria-label="Formulaire" novalidate id="frm"></form>`);
    const F = $("#frm", m);
    const fieldHtml = f => {
      if (f.show && !f.show(r)) return "";
      const id = "f-" + f.k, v = r[f.k], er = errs[f.k];
      const lab = `<label for="${id}">${esc(f.label)}${f.req ? ' <span class="req">*</span>' : ""}</label>`;
      let inp;
      switch (f.type) {
        case "select": inp = `<select class="in ${er ? "err" : ""}" id="${id}" data-k="${f.k}">${opts(f, r).map(o => `<option value="${esc(o[0])}" ${String(o[0]) === String(v) ? "selected" : ""}>${esc(o[1])}</option>`).join("")}</select>`; break;
        case "seg": inp = `<div class="seg" style="height:42px;align-items:center;padding:3px" id="${id}">${opts(f).map(o => `<button type="button" style="flex:1;height:100%" class="${String(o[0]) === String(v) ? "on" : ""}" data-seg="${f.k}" data-v="${esc(o[0])}">${esc(o[1])}</button>`).join("")}</div>`; break;
        case "toggle": inp = `<label class="tg" for="${id}"><span>${v === "Oui" ? "Oui" : "Non"}</span><input type="checkbox" class="sw" id="${id}" data-tg="${f.k}" ${v === "Oui" ? "checked" : ""}></label>`; break;
        case "textarea": inp = `<textarea class="in" id="${id}" data-k="${f.k}">${esc(v)}</textarea>`; break;
        case "password": inp = `<input class="in ${er ? "err" : ""}" id="${id}" data-k="${f.k}" type="password" autocomplete="new-password" value="${esc(v)}">`; break;
        case "mapping": inp = `<div id="${id}" style="display:flex;flex-direction:column;gap:6px">${(v || []).map((l, i) => `<div style="display:flex;gap:8px;align-items:center"><input class="in" data-map="${i}" data-mk="colonne" value="${esc(l.colonne)}" aria-label="Colonne du fichier"><span class="tiny">→</span><input class="in mono" data-map="${i}" data-mk="champ" value="${esc(l.champ)}" aria-label="Champ cible"><button type="button" class="icon-btn" data-rmmap="${i}" aria-label="Retirer">${ic("x")}</button></div>`).join("")}<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="btn btn-s btn-sm" data-addmap="${f.k}">${ic("plus")}Ajouter</button><button type="button" class="btn btn-o btn-sm" data-genmap="${f.k}">${ic("wand")}Générer depuis les en-têtes</button></div></div>`; break;
        case "code": inp = `<textarea class="in mono" id="${id}" data-k="${f.k}" rows="7" spellcheck="false">${esc(v)}</textarea>`; break;
        case "chips": inp = `<div class="chips" id="${id}">${opts(f).map(o => `<button type="button" class="${(v || []).includes(o[0]) ? "on" : ""}" data-chip="${f.k}" data-v="${esc(o[0])}">${esc(o[1])}</button>`).join("")}</div>`; break;
        case "lines": inp = `<div id="${id}" style="display:flex;flex-direction:column;gap:8px">${(v || []).map((l, i) => `<div style="display:flex;gap:8px"><select class="in" data-line="${i}" data-lk="code">${opts(f).map(o => `<option value="${esc(o[0])}" ${o[0] === l.code ? "selected" : ""}>${esc(o[1])}</option>`).join("")}</select><div class="unit" style="flex:0 0 170px"><input class="in num" data-line="${i}" data-lk="montant" inputmode="numeric" value="${esc(l.montant)}" aria-label="Montant"><em>XAF</em></div><button type="button" class="icon-btn" data-rmline="${i}" aria-label="Retirer">${ic("x")}</button></div>`).join("")}<button type="button" class="btn btn-s btn-sm" style="align-self:flex-start" data-addline="${f.k}">${ic("plus")}Ajouter un avantage</button></div>`; break;
        default: {
          const t = f.type === "date" ? "date" : f.type === "number" || f.type === "money" ? "text" : f.type === "email" ? "email" : "text";
          const unit = f.type === "money" ? "XAF" : f.unit;
          const i = `<input class="in ${er ? "err" : ""} ${f.type === "money" || f.type === "number" ? "num" : ""}" id="${id}" data-k="${f.k}" type="${t}" ${f.type === "money" || f.type === "number" ? 'inputmode="decimal"' : ""} value="${esc(f.type === "money" && v !== "" && v != null ? money(v) : v)}" ${f.upper ? 'style="text-transform:uppercase"' : ""}>`;
          inp = unit ? `<div class="unit">${i}<em>${esc(unit)}</em></div>` : i;
        }
      }
      return `<div class="f s${f.span || 3}">${lab}${inp}${er ? `<div class="ferr">${esc(er)}</div>` : f.help ? `<div class="fh">${esc(f.help)}</div>` : ""}</div>`;
    };
    const paint = () => {
      const fs = steps[step].f.map(k => s.fields.find(f => f.k === k)).filter(Boolean);
      const cb = s.calcBox && (step === steps.length - 1 || !s.steps || s.id === "rh-personnel-employe") ? s.calcBox(r, db, E) : null;
      const last = step === steps.length - 1;
      F.innerHTML = `<div class="sh-h"><div class="h"><div class="eyebrow">${esc(s.title)}</div><h2 class="sh-t">${isNew ? "Nouveau" : "Modifier"}${isNew ? "" : " · " + esc(rowLabel(s, r))}</h2>${s.steps ? `<div class="sh-s">Étape ${step + 1} sur ${steps.length} · ${esc(steps[step].t)}</div>` : ""}</div>
        <button type="button" class="btn btn-o btn-sm" id="f-act" data-tour="formactions">${ic("more")}Actions</button><button type="button" class="icon-btn" id="f-x" aria-label="Fermer">${ic("x")}</button></div>
        ${s.steps ? `<div class="steps">${steps.map((t, i) => `<div class="${i < step ? "done" : i === step ? "on" : ""}" data-step="${i}"><i></i><span>${esc(t.t)}</span></div>`).join("")}</div>` : ""}
        <div class="sh-b"><div class="fg">${fs.map(fieldHtml).join("")}${cb ? `<div class="fcalc">${cb.map(([k, v]) => `<span>${esc(k)} <b>${typeof v === "number" ? money(v) : esc(v)}</b></span>`).join("")}</div>` : ""}</div></div>
        <div class="sh-f"><button type="button" class="btn btn-s" id="f-cancel">Annuler</button><div class="sp"></div>
        ${step > 0 ? `<button type="button" class="btn btn-o" id="f-prev">${ic("left")}Précédent</button>` : ""}
        ${last ? `<button type="submit" class="btn btn-p" id="f-save">${ic("check")}${isNew ? "Créer" : "Enregistrer"}</button>` : `<button type="button" class="btn btn-p" id="f-next">Suivant${ic("right")}</button>`}</div>`;
      bind();
    };
    const num = x => +String(x).replace(/[^\d.,-]/g, "").replace(",", ".") || 0;
    const derive = k => {
      if (s.onChange === "leave" && ["debut", "fin", "matricule"].includes(k)) { r.jours = E.workDays(r.debut, r.fin); r.allocation = E.leaveAlloc(r); }
      if (s.onChange === "absence") { if (k === "permission" && r.permission) { const p = db.permissions.find(x => x.libelle === r.permission); r.paye = "Oui"; r.justifie = "Oui"; if (p && r.debut) { const d = new Date(r.debut + "T00:00:00"); d.setDate(d.getDate() + p.nbJours - 1); r.fin = d.toISOString().slice(0, 10); } r.motif = r.motif || r.permission; } if (["debut", "fin", "permission"].includes(k)) r.jours = r.debut && r.fin ? Math.round((Date.parse(r.fin) - Date.parse(r.debut)) / 864e5) + 1 : r.jours; }
      if (s.onChange === "loan" && ["montant", "interet", "nbMois"].includes(k)) r.mensualite = Math.ceil(num(r.montant) * (1 + num(r.interet) / 100) / (num(r.nbMois) || 1));
      if (s.onChange === "promo" && k === "matricule") { const c = contractOf(r.matricule); if (c) Object.assign(r, { poste: c.poste, grade: c.grade, categorie: c.categorie, salaireBase: c.salaireBase, planning: c.planning }); }
      if (s.id === "rh-personnel-employe" && (k === "poste" || k === "categorie")) { if (k === "poste") { const p = db.postes.find(x => x.code === r.poste); if (p) { r.categorie = p.categorie; r.departement = p.departement; } } const cat = db.categories.find(c => c[0] === r.categorie); if (cat && db.params.salaireAuto === "Oui" && (!r.salaireBase || num(r.salaireBase) < cat[1])) r.salaireBase = cat[1]; }
      if (s.id === "rh-personnel-employe" && k === "type") { const t = db.typecont.find(x => x.code === r.type); if (t && t.nbMois && r.debut) { const d = new Date(r.debut + "T00:00:00"); d.setMonth(d.getMonth() + +t.nbMois); d.setDate(d.getDate() - 1); r.fin = d.toISOString().slice(0, 10); } if (t && t.type === "Permanent") r.fin = ""; }
    };
    const bind = () => {
      $$("[data-k]", F).forEach(i => { const f = s.fields.find(x => x.k === i.dataset.k); const h = () => { r[i.dataset.k] = f && (f.type === "money" || f.type === "number") ? (i.value === "" ? "" : num(i.value)) : f && f.upper ? i.value.toUpperCase() : i.value; delete errs[i.dataset.k]; }; i.addEventListener("input", h); i.addEventListener("change", () => { h(); const before = JSON.stringify(r); derive(i.dataset.k); if (i.dataset.k === "module" && s.fields.some(x => x.k === "type" && typeof x.options === "function")) { const tf = s.fields.find(x => x.k === "type"); const o = opts(tf, r); if (!o.some(x => String(x[0]) === String(r.type))) r.type = o.length ? o[0][0] : ""; }
        if (i.tagName === "SELECT" || before !== JSON.stringify(r) || s.calcBox || s.fields.some(x => x.show)) { const ae = document.activeElement && document.activeElement.id; paint(); const n = ae && $("#" + ae, F); n && n.focus(); } }); });
      $$("[data-seg]", F).forEach(b => b.onclick = () => { r[b.dataset.seg] = b.dataset.v; derive(b.dataset.seg); paint(); });
      $$("[data-tg]", F).forEach(t => t.onchange = () => { r[t.dataset.tg] = t.checked ? "Oui" : "Non"; paint(); });
      $$("[data-chip]", F).forEach(b => b.onclick = () => { const a = r[b.dataset.chip] = r[b.dataset.chip] || []; const i = a.indexOf(b.dataset.v); i < 0 ? a.push(b.dataset.v) : a.splice(i, 1); b.classList.toggle("on"); });
      $$("[data-addline]", F).forEach(b => b.onclick = () => { const f = s.fields.find(x => x.k === b.dataset.addline); (r[f.k] = r[f.k] || []).push({ code: opts(f)[0][0], montant: 0 }); paint(); });
      $$("[data-rmline]", F).forEach(b => b.onclick = () => { r.avantages.splice(+b.dataset.rmline, 1); paint(); });
      $$("[data-line]", F).forEach(i => i.onchange = () => { r.avantages[+i.dataset.line][i.dataset.lk] = i.dataset.lk === "montant" ? num(i.value) : i.value; paint(); });
      const mapK = (s.fields.find(x => x.type === "mapping") || {}).k;
      $$("[data-map]", F).forEach(i => i.onchange = () => { r[mapK][+i.dataset.map][i.dataset.mk] = i.value; });
      $$("[data-rmmap]", F).forEach(b => b.onclick = () => { r[mapK].splice(+b.dataset.rmmap, 1); paint(); });
      $$("[data-addmap]", F).forEach(b => b.onclick = () => { (r[mapK] = r[mapK] || []).push({ colonne: "", champ: (r.table || "table") + "." }); paint(); });
      $$("[data-genmap]", F).forEach(b => b.onclick = () => { r[mapK] = String(r.entetes || "").split(",").map(h => h.trim()).filter(Boolean).map(h => ({ colonne: h, champ: (r.table || "table") + "." + h.toLowerCase() })); paint(); });
      $$("[data-step]", F).forEach(d => d.onclick = () => { if (+d.dataset.step < step || validate()) { step = +d.dataset.step; paint(); } });
      $("#f-x", F).onclick = $("#f-cancel", F).onclick = m._close;
      const nx = $("#f-next", F); if (nx) nx.onclick = () => { if (validate()) { step++; paint(); } };
      const pv = $("#f-prev", F); if (pv) pv.onclick = () => { step--; paint(); };
      $("#f-act", F).onclick = e => popMenu(e.currentTarget, [
        { h: "Actions du formulaire" },
        { label: "Remplir avec un exemple", icon: "wand", run: () => { if (s.id === "perso-contacts") Object.assign(r, { emailPro: r.emailPro || "contact@example.cm" }); if (s.id === "sec-utilisateurs") Object.assign(r, { nom: r.nom || "EYENGA", prenom: r.prenom || "Prisca", fonction: r.fonction || "Chargée RH", emailPro: r.emailPro || "peyenga@transport-express.cm", login: r.login || "peyenga", profils: r.profils.length ? r.profils : ["DRH"], agences: r.agences.length ? r.agences : ["SIEGE"] }); s.fields.forEach(f => { if ((r[f.k] === "" || r[f.k] == null) && SAMPLE[f.k]) r[f.k] = SAMPLE[f.k]; if ((r[f.k] === "" || r[f.k] == null) && f.type === "date") r[f.k] = TODAY; if ((r[f.k] === "" || r[f.k] == null) && f.type === "money") r[f.k] = 50000; if ((r[f.k] === "" || r[f.k] == null) && f.type === "number") r[f.k] = 1; if ((r[f.k] === "" || r[f.k] == null) && f.req) r[f.k] = SAMPLE[f.k] || "Exemple"; }); ["debut", "fin", "matricule", "montant", "poste"].forEach(derive); errs = {}; paint(); } },
        { label: "Réinitialiser", icon: "refresh", run: () => { r = JSON.parse(JSON.stringify(rec || blank(s))); errs = {}; step = 0; paint(); } },
        { label: "Joindre un document", icon: "clip", run: () => RUN.attach(s, r) },
        { label: "Voir le détail", icon: "eye", disabled: isNew, run: () => { m._close(); detail(s, rec); } },
        "-", { label: "Spécification de l'écran", icon: "book", run: () => spec(s) }
      ]);
      F.onsubmit = e => { e.preventDefault(); save(); };
    };
    const validate = (all) => {
      errs = {};
      const keys = all ? s.fields.map(f => f.k) : steps[step].f;
      s.fields.filter(f => keys.includes(f.k) && f.req && (!f.show || f.show(r))).forEach(f => { if (r[f.k] === "" || r[f.k] == null) errs[f.k] = "Ce champ est requis"; });
      const ds = ["debut", "fin"]; if (keys.includes("fin") && r.debut && r.fin && r.fin < r.debut) errs.fin = "La date de fin précède la date de début";
      if (s.coll && keys.includes("code") && r.code && db[s.coll].some(x => x.code === r.code && x.id !== r.id)) errs.code = "Ce code existe déjà";
      if (s.id === "rh-personnel-employe" && keys.includes("matricule") && r.matricule && db.contrats.some(c => c.matricule === r.matricule && c.statut !== "Arrêté" && c.id !== r.id)) errs.matricule = "Cette personne a déjà un contrat en cours";
      if (s.id === "rh-personnel-employe" && keys.includes("fin") && r.type !== "CDI" && !r.fin) errs.fin = "Obligatoire pour un contrat temporaire";
      if (E.hooks && E.hooks.validate) E.hooks.validate(s, r, errs, keys);
      if (Object.keys(errs).length) { paint(); const k = Object.keys(errs)[0]; const el = $("#f-" + k, F); el && el.focus(); E.toast("Vérifiez les champs signalés", "x"); return false; }
      return true;
    };
    const save = () => {
      if (!validate(true)) { const k = Object.keys(errs)[0]; const si = steps.findIndex(t => t.f.includes(k)); if (si >= 0 && si !== step) { step = si; paint(); } return; }
      if (s.autoMat && !r.matricule) r.matricule = s.autoMat + String(db[s.coll].length + 1).padStart(4, "0");
      if (s.id === "rh-personnel" && !r.matricule) { db.params.dernierMat++; r.matricule = "MAT" + String(db.params.dernierMat).padStart(4, "0"); }
      if (s.autoNo && !r[s.autoNo]) r[s.autoNo] = "OM-2026-" + String(43 + db[s.coll].length).padStart(3, "0");
      if (isNew) { r.id = uid("r"); r._log = []; log(r, "Créé"); if (s.id === "rh-personnel") Object.assign(r, { experiences: [], etudes: [], enfantsList: [], documents: [], statut: "Actif" }); db[s.coll].unshift(r); }
      else { log(r, "Modifié"); Object.assign(rec, r); }
      if (E.hooks && E.hooks.afterSave) E.hooks.afterSave(s, isNew ? r : rec, isNew);
      m._close(); E.toast(isNew ? "Créé · " + rowLabel(s, r) : "Enregistré", "check");
      if (E.cur === s) { V(s.id).page = 1; if (isNew) { V(s.id).filter = ""; V(s.id).q = ""; crud(s, $("#body")); } table(s, isNew ? r.id : rec.id); } else render();
    };
    paint(); setTimeout(() => { const f = $("input.in,select.in", F); f && f.focus(); }, 60);
  }
  E.form = (id, rec, preset) => form(byId[id], rec, preset);


  const RUN = {
    tplEditor: (s, r) => {
      const VARS = ["{{entreprise.nom}}", "{{entreprise.sigle}}", "{{entreprise.adresse}}", "{{entreprise.telephone}}", "{{entreprise.niu}}", "{{entreprise.rccm}}", "{{entreprise.siteweb}}", "{{entreprise.logo}}", "{{agence.nom}}", "{{utilisateur.nom}}", "{{date}}", "{{contenu}}"];
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="width:min(1180px,100%)"><div class="sh-h"><div class="h"><div class="eyebrow">Modèle · ${esc(r.type)} · ${esc(modL(r.module))}</div><h2 class="sh-t">${esc(r.libelle)}</h2><div class="sh-s">${r.largeur} × ${r.longueur} px · ${esc(r.parametres || "")}</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="sh-b"><div class="tpl-grid"><div><div class="tpl-vars">${VARS.map(v => `<button type="button" class="chip" data-var="${esc(v)}">${esc(v)}</button>`).join("")}</div><textarea class="in mono" id="tpl-src" spellcheck="false" aria-label="Code source du modèle" style="min-height:380px">${esc(r.source || "")}</textarea></div><div><div class="tiny" style="margin-bottom:6px">Aperçu avec les données de l'entreprise</div><div class="paper tpl-prev" id="tpl-prev"></div></div></div></div>
        <div class="sh-f"><button class="btn btn-s" id="rs">Restaurer la version enregistrée</button><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("check")}Enregistrer</button></div></div>`);
      const src = $("#tpl-src", m), pv = $("#tpl-prev", m);
      const paint = () => { pv.innerHTML = renderTpl(src.value); };
      src.oninput = paint; paint();
      $$("[data-var]", m).forEach(b => b.onclick = () => { const p = src.selectionStart; src.setRangeText(b.dataset.var, p, src.selectionEnd, "end"); src.focus(); paint(); });
      $("#rs", m).onclick = () => { src.value = r.source; paint(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { r.source = src.value; log(r, "Fichier du modèle modifié"); m._close(); E.toast("Modèle enregistré", "code"); };
    },
    tplPreview: (s, r) => paper(renderTpl(r.source), "Aperçu · " + r.libelle),
    privileges: (s, r) => {
      const P = JSON.parse(JSON.stringify(r.privileges || { modules: [], functions: {}, privileges: {} }));
      let mod = P.modules[0] || db.modules[0].code, fct = null;
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="width:min(1120px,100%)"><div class="sh-h"><div class="h"><div class="eyebrow">Profil · Privilèges</div><h2 class="sh-t">${esc(r.nom)}</h2><div class="sh-s" id="pv-count"></div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="priv-grid" id="pv"></div></div>
        <div class="sh-f"><button class="btn btn-s" id="cp">Copier depuis un profil…</button><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("check")}Enregistrer</button></div></div>`);
      const count = () => { const n = Object.values(P.privileges).reduce((a, x) => a + x.length, 0); $("#pv-count", m).textContent = `${P.modules.length} module(s) · ${Object.values(P.functions).reduce((a, x) => a + x.length, 0)} fonction(s) · ${n} privilège(s)`; };
      const paint = () => {
        const fns = Object.keys(db.functions[mod] || {}); if (!fct || !fns.includes(fct)) fct = (P.functions[mod] || [])[0] || fns[0];
        const on = P.modules.includes(mod), selF = P.functions[mod] || [], key = mod + "/" + fct, selP = P.privileges[key] || [];
        $("#pv", m).innerHTML = `<div class="pcol"><div class="pcol-h">Modules</div>${db.modules.map(x => `<button class="prow ${x.code === mod ? "cur" : ""}" data-mod="${x.code}"><span>${esc(x.nom)}</span><input type="checkbox" class="sw" data-modon="${x.code}" ${P.modules.includes(x.code) ? "checked" : ""} aria-label="Activer ${esc(x.nom)}"></button>`).join("")}</div>
          <div class="pcol ${on ? "" : "off"}"><div class="pcol-h">Fonctions · ${esc(modL(mod))}<button class="btn btn-l btn-sm" data-allf>Tout</button></div>${fns.map(f => `<button class="prow ${f === fct ? "cur" : ""}" data-fct="${esc(f)}"><span>${esc(f)}</span><span class="tiny num">${(P.privileges[mod + "/" + f] || []).length}/${db.functions[mod][f].length}</span><input type="checkbox" class="ckb" data-fon="${esc(f)}" ${selF.includes(f) ? "checked" : ""} aria-label="${esc(f)}"></button>`).join("")}</div>
          <div class="pcol ${on && selF.includes(fct) ? "" : "off"}"><div class="pcol-h">Privilèges · ${esc(fct || "")}<button class="btn btn-l btn-sm" data-allp>Tout</button></div><div class="chips" style="background:none;padding:4px 0">${(db.functions[mod][fct] || []).map(p => `<button type="button" class="${selP.includes(p) ? "on" : ""}" data-pv="${esc(p)}">${esc(p)}</button>`).join("")}</div><p class="tiny" style="margin-top:12px">Les privilèges ne s'appliquent que si le module et la fonction sont cochés.</p></div>`;
        count();
        $$("[data-mod]", m).forEach(b => b.onclick = e => { if (e.target.matches("input")) return; mod = b.dataset.mod; fct = null; paint(); });
        $$("[data-modon]", m).forEach(c => c.onchange = () => { const k = c.dataset.modon; if (c.checked) { P.modules.push(k); P.functions[k] = P.functions[k] || []; } else { P.modules = P.modules.filter(x => x !== k); (P.functions[k] || []).forEach(f => delete P.privileges[k + "/" + f]); delete P.functions[k]; } mod = k; paint(); });
        $$("[data-fct]", m).forEach(b => b.onclick = e => { if (e.target.matches("input")) return; fct = b.dataset.fct; paint(); });
        $$("[data-fon]", m).forEach(c => c.onchange = () => { const f = c.dataset.fon; P.functions[mod] = P.functions[mod] || []; if (c.checked) { P.functions[mod].push(f); P.privileges[mod + "/" + f] = P.privileges[mod + "/" + f] || db.functions[mod][f].filter(x => /Consulter|^Voir/.test(x)); } else { P.functions[mod] = P.functions[mod].filter(x => x !== f); delete P.privileges[mod + "/" + f]; } fct = f; paint(); });
        $$("[data-pv]", m).forEach(b => b.onclick = () => { const a = P.privileges[key] = P.privileges[key] || []; const i = a.indexOf(b.dataset.pv); i < 0 ? a.push(b.dataset.pv) : a.splice(i, 1); paint(); });
        const af = $("[data-allf]", m); af.onclick = () => { if (!on) return; P.functions[mod] = fns.slice(); fns.forEach(f => P.privileges[mod + "/" + f] = db.functions[mod][f].slice()); paint(); };
        const ap = $("[data-allp]", m); ap.onclick = () => { if (!on || !selF.includes(fct)) return; P.privileges[key] = db.functions[mod][fct].slice(); paint(); };
      };
      paint();
      $("#cp", m).onclick = async () => { const src = await E.alert({ title: "Copier les privilèges", text: "Les droits actuels de ce profil seront remplacés.", select: { label: "Profil source", options: db.profils.filter(p => p !== r).map(p => p.nom) }, ok: "Copier" }); if (!src) return; Object.assign(P, JSON.parse(JSON.stringify(db.profils.find(p => p.nom === src).privileges))); mod = P.modules[0] || mod; fct = null; paint(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { r.privileges = P; log(r, "Privilèges modifiés"); m._close(); E.toast("Privilèges enregistrés · " + r.nom, "key"); if (E.cur === s) table(s, r.id); };
    },
    effective: (s, u) => {
      const profs = db.profils.filter(p => u.profils.includes(p.nom) && p.statut === "Actif");
      const rows = []; db.modules.forEach(mo => Object.keys(db.functions[mo.code]).forEach(f => { const set = new Set(); profs.forEach(p => (p.privileges.privileges[mo.code + "/" + f] || []).forEach(x => (p.privileges.functions[mo.code] || []).includes(f) && set.add(x))); if (u.superAdmin === "Oui") db.functions[mo.code][f].forEach(x => set.add(x)); if (set.size) rows.push([mo.nom, f, [...set].join(", ")]); }));
      paper(`<div class="ph2"><div><h2>Droits effectifs</h2><div style="color:#666">${esc((u.nom + " " + u.prenom).trim())} · ${esc(u.login)}${u.superAdmin === "Oui" ? " · Super administrateur" : ""}</div></div><div style="text-align:right">Profils<br><b>${esc(u.profils.join(", ") || "—")}</b></div></div><table><thead><tr><th>Module</th><th>Fonction</th><th>Privilèges</th></tr></thead><tbody>${rows.map(r => `<tr><td>${esc(r[0])}</td><td>${esc(r[1])}</td><td style="white-space:normal">${esc(r[2])}</td></tr>`).join("") || '<tr><td colspan="3">Aucun droit</td></tr>'}</tbody></table>`, "Droits effectifs");
    },
    resetPwd: async (s, u) => { const ok = await E.alert({ title: "Réinitialiser le mot de passe ?", text: `Un lien de réinitialisation valable 24 h sera envoyé à ${u.emailPro}. Les sessions ouvertes de ${u.login} seront fermées.`, ok: "Envoyer le lien" }); if (!ok) return; log(u, "Mot de passe réinitialisé"); E.toast("Lien envoyé à " + u.emailPro, "mail"); },
    userActivity: (s, u) => { V("history").user = u.login; go("surv-historique"); },
    importBackup: () => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Sauvegardes</div><h2 class="sh-t">Importer une sauvegarde</h2></div></div><div class="sh-b"><label class="rep-empty" style="min-height:170px;cursor:pointer" for="bk-f"><div>${ic("up")}<div style="margin-top:8px"><b>Déposez une archive .bsk</b><br><span class="tiny">Archive chiffrée et signée produite par une instance BrainStore</span></div></div></label><input type="file" id="bk-f" hidden accept=".bsk,.zip"></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Importer</button></div></div>`); $("#bk-f", m).onchange = e => { const f = e.target.files[0]; if (f) $("label b", m).textContent = f.name; }; $("#c", m).onclick = m._close; $("#o", m).onclick = () => { const f = $("#bk-f", m).files[0]; if (!f) return E.toast("Choisissez un fichier", "x"); db.sauvegardes.unshift({ id: uid("bk"), date: TODAY + " 10:00", module: "ADMIN", type: "Données", version: "2.0.5", taille: +(f.size / 1048576).toFixed(1), origine: "Importée", statut: "Terminée", _log: [] }); m._close(); E.toast("Sauvegarde importée", "up"); if (E.cur.id === "sec-sauvegardes") table(E.cur); }; },
    downloadBackup: (s, r) => r.statut !== "Terminée" ? E.toast("Seules les sauvegardes terminées sont téléchargeables", "x") : E.toast(`Lien de téléchargement généré (valable 5 min) · ${modL(r.module)}`, "down"),
    restoreBackup: async (s, r) => {
      if (r.statut !== "Terminée") return E.alert({ title: "Restauration impossible", text: "Seule une sauvegarde terminée peut être restaurée.", ok: "Compris", cancel: "" });
      const mo = db.modules.find(x => x.code === r.module);
      if (mo && mo.version !== r.version) return E.alert({ title: "Version différente", text: `La sauvegarde est en version ${r.version}, le module est en ${mo.version}. Mettez d'abord le module à la même version.`, ok: "Compris", cancel: "" });
      const v = await E.alert({ title: "Restaurer " + modL(r.module) + " ?", text: `Les données actuelles seront remplacées par celles du ${fdt(r.date)}. Une sauvegarde de sécurité est créée avant. Le module sera indisponible pendant l'opération. Saisissez le nom du module pour confirmer.`, input: modL(r.module), ok: "Restaurer" });
      if (!v) return; if (v !== modL(r.module)) return E.toast("Nom du module incorrect", "x");
      db.sauvegardes.unshift({ id: uid("bk"), date: TODAY + " " + new Date().toTimeString().slice(0, 5), module: r.module, type: r.type, version: r.version, taille: r.taille, origine: "Avant restauration", statut: "Terminée", _log: [] });
      log(r, "Restaurée"); E.toast("Restauration terminée · " + modL(r.module), "undo"); table(s);
    },
    runImport: (s, r) => {
      const heads = r.entetes.split(",").filter(Boolean);
      const sample = Array.from({ length: 6 }, (_, i) => heads.map((h, j) => /mat/i.test(h) ? "MAT0" + (670 + i) : /nom$/i.test(h) ? ["MBALLA", "EYENGA", "TAGNE", "NJOYA", "", "FOTSO"][i] : /date/i.test(h) ? (i === 3 ? "31/02/1990" : "1990-0" + (i + 1) + "-12") : /sex/i.test(h) ? (i % 2 ? "F" : "M") : j < 3 ? "Val" + (i + 1) : ""));
      const errs = sample.map((row, i) => row.some((c, j) => /nom$/i.test(heads[j]) && !c) ? "Ligne " + (i + 2) + " : « " + heads.find(h => /nom$/i.test(h)) + " » est obligatoire" : row.some(c => c === "31/02/1990") ? "Ligne " + (i + 2) + " : date invalide (31/02/1990)" : "").filter(Boolean);
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Import · ${esc(modL(r.module))}</div><h2 class="sh-t">${esc(r.libelle)}</h2><div class="sh-s">Table <code>${esc(r.table)}</code> · ${heads.length} colonnes</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="steps"><div class="on" id="st1"><i></i><span>Fichier</span></div><div id="st2"><i></i><span>Contrôle</span></div><div id="st3"><i></i><span>Résultat</span></div></div>
        <div class="sh-b" id="ib"><label class="rep-empty" style="min-height:170px;cursor:pointer" for="imp-f"><div>${ic("up")}<div style="margin-top:8px"><b>Déposez un fichier CSV ou XLSX</b><br><span class="tiny">En-têtes attendus : ${esc(heads.slice(0, 8).join(", "))}${heads.length > 8 ? "…" : ""}</span></div></div></label><input type="file" id="imp-f" hidden accept=".csv,.xlsx"><p class="tiny" style="margin-top:10px">Pas de fichier sous la main ? « Continuer » utilise un fichier d'exemple.</p></div>
        <div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Continuer</button></div></div>`);
      let step = 1; $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#imp-f", m).onchange = e => { const f = e.target.files[0]; if (f) $("label b", m).textContent = f.name; };
      $("#o", m).onclick = () => {
        if (step === 1) { step = 2; $("#st1", m).className = "done"; $("#st2", m).className = "on"; $("#ib", m).innerHTML = `<div class="tw" style="max-height:260px;overflow:auto"><table class="t"><thead><tr><th>#</th>${heads.slice(0, 7).map(h => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${sample.map((row, i) => `<tr><td class="tiny">${i + 2}</td>${row.slice(0, 7).map(c => `<td>${esc(c || "—")}</td>`).join("")}</tr>`).join("")}</tbody></table></div><div class="fcalc" style="margin-top:14px;flex-direction:column"><b>${sample.length - errs.length} ligne(s) valide(s) · ${errs.length} erreur(s)</b>${errs.map(e => `<span>${esc(e)}</span>`).join("")}</div><div class="f" style="margin-top:12px"><label for="imp-mode">Mode d'import</label><select class="in" id="imp-mode"><option>Importer les lignes valides seulement</option><option>Tout ou rien (annuler si une erreur)</option></select></div>`; $("#o", m).textContent = "Importer"; return; }
        if (step === 2) { const all = $("#imp-mode", m).value.startsWith("Tout"); step = 3; $("#st2", m).className = "done"; $("#st3", m).className = "on"; const ok = all && errs.length ? 0 : sample.length - errs.length; r.derniere = TODAY; log(r, `Import : ${ok} ligne(s) importée(s), ${errs.length} rejetée(s)`); $("#ib", m).innerHTML = `<div class="empty"><b>${ok ? ok + " ligne(s) importée(s)" : "Import annulé"}</b>${errs.length} ligne(s) rejetée(s). Le rapport détaillé est conservé 90 jours.</div>`; $("#o", m).textContent = "Terminer"; E.toast(ok ? "Import terminé" : "Import annulé : erreurs détectées", ok ? "check" : "x"); return; }
        m._close(); if (E.cur === s) table(s, r.id);
      };
    },
    runExport: (s, r) => { r.derniere = TODAY; log(r, "Export CSV"); E.toast("Export prêt · " + r.libelle + ".csv", "down"); },
    csvTemplate: (s, r) => { const txt = r.entetes.split(",").join(";"); (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => E.toast("En-têtes copiés dans le presse-papiers", "copy")).catch(() => E.alert({ title: "Modèle CSV", text: txt, ok: "OK", cancel: "" })); },
    testServer: async (s, r) => { E.toast("Test de " + r.designation + "…", "bolt"); await new Promise(x => setTimeout(x, 900)); r.statut = r.serveurIn ? "Connecté" : "Erreur"; log(r, "Test de connexion : " + r.statut); E.toast(r.statut === "Connecté" ? `IMAP ${r.portIn} et SMTP ${r.portOut} joignables` : "Connexion impossible", r.statut === "Connecté" ? "check" : "x"); if (E.cur === s) table(s, r.id); },
    testAccount: async (s, r) => { E.toast("Connexion à " + r.email + "…", "bolt"); await new Promise(x => setTimeout(x, 800)); log(r, "Compte testé"); E.toast("Authentification réussie · " + r.email, "check"); },
    writeTo: (s, c) => { V("mailbox").compose = { a: c.emailPro || c.emailPerso, objet: "" }; go("perso-messagerie"); }
  };
  E.RUN = RUN;
  const EFFECT = { resetFails(r) { r.echecs = 0; } };
  function renderTpl(src) {
    const P = db.params, map = { "entreprise.nom": P.raisonSociale, "entreprise.sigle": P.sigle, "entreprise.adresse": P.adresse, "entreprise.telephone": P.telephone, "entreprise.niu": P.niu, "entreprise.rccm": P.rccm, "entreprise.siteweb": P.siteWeb, "entreprise.logo": window.HR_MARK || "", "agence.nom": "Siège social", "utilisateur.nom": "ADMIN", "date": "18/11/2026", "contenu": '<table><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">Montant</th></tr></thead><tbody><tr><td>Ligne d\'exemple</td><td class="r">1</td><td class="r">25 000</td></tr><tr><td>Deuxième ligne</td><td class="r">3</td><td class="r">7 500</td></tr></tbody></table>' };
    const clean = String(src || "").replace(/<script[\s\S]*?<\/script>/gi, "").replace(/\son\w+=/gi, " data-x=");
    return `<div class="tpl-doc">${clean.replace(/\{\{\s*([\w.]+)\s*\}\}/g, (_, k) => k in map ? (k === "contenu" || k === "entreprise.logo" ? map[k] : esc(map[k])) : `<mark>{{${esc(k)}}}</mark>`)}</div>`;
  }
  function paper(inner, title) {
    const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="background:var(--fill)"><div class="sh-h"><div class="h"><div class="eyebrow">Aperçu</div><h2 class="sh-t">${esc(title)}</h2></div>${IN_FRAME ? "" : `<button class="btn btn-o btn-sm" id="pp">${ic("doc")}Imprimer</button>`}<button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="paper">${inner}</div></div></div>`);
    $("#x", m).onclick = m._close; const pp = $("#pp", m); if (pp) pp.onclick = () => window.print(); return m;
  }

  /* ============================================================
     SETTINGS
     ============================================================ */
  function settings(s, body) {
    let draft = JSON.parse(JSON.stringify(db.params));
    $("#ph-act").innerHTML = `<button class="btn btn-s" id="st-r">Réinitialiser</button><button class="btn btn-p" id="st-s" disabled>${ic("check")}Enregistrer</button>`;
    body.innerHTML = `<div class="set-grid"><nav class="set-nav" aria-label="Sections">${s.sections.map((g, i) => `<button class="${i ? "" : "on"}" data-sec="${i}">${esc(g.t)}</button>`).join("")}</nav><div>${s.sections.map((g, i) => `<section class="group" id="sec-${i}"><h3>${esc(g.t)}</h3><div class="list">${g.rows.map(([k, l, t, o]) => `<div class="row"><div class="row-l"><b>${esc(l)}</b></div>${t === "toggle" ? `<input type="checkbox" class="sw" data-p="${k}" ${draft[k] === "Oui" ? "checked" : ""} aria-label="${esc(l)}">` : t === "seg" ? `<div class="seg">${o.map(x => `<button class="${draft[k] === x ? "on" : ""}" data-ps="${k}" data-v="${x}">${x}</button>`).join("")}</div>` : t === "select" ? `<select class="in" data-p="${k}" aria-label="${esc(l)}">${o.map(x => `<option ${draft[k] === x ? "selected" : ""}>${x}</option>`).join("")}</select>` : `<input class="in num" type="${t === "date" ? "date" : "text"}" data-p="${k}" value="${esc(draft[k])}" aria-label="${esc(l)}">`}</div>`).join("")}</div>${g.foot ? `<p class="foot">${esc(g.foot)}</p>` : ""}</section>`).join("")}</div></div>`;
    const dirty = () => { $("#st-s").disabled = JSON.stringify(draft) === JSON.stringify(db.params); };
    $$("[data-p]", body).forEach(i => i.onchange = i.oninput = () => { draft[i.dataset.p] = i.type === "checkbox" ? (i.checked ? "Oui" : "Non") : (i.classList.contains("num") && i.value !== "" && !isNaN(+i.value) ? +i.value : i.value); dirty(); });
    $$("[data-ps]", body).forEach(b => b.onclick = () => { draft[b.dataset.ps] = b.dataset.v; $$(`[data-ps="${b.dataset.ps}"]`).forEach(x => x.classList.toggle("on", x === b)); dirty(); });
    $$("[data-sec]", body).forEach(b => b.onclick = () => { $$("[data-sec]").forEach(x => x.classList.toggle("on", x === b)); $("#sec-" + b.dataset.sec).scrollIntoView({ behavior: "smooth" }); });
    $("#st-r").onclick = () => settings(s, body);
    $("#st-s").onclick = () => { if (draft.tailleMat < 3 || draft.tailleMat > 8) return E.toast("Taille du numéro : entre 3 et 8", "x"); db.params = draft; E.toast("Paramètres enregistrés"); settings(s, body); };
  }

  /* ============================================================
     ADMIN — DASHBOARD
     ============================================================ */
  function dashboard(s, body) {
    const act = db.users.filter(u => u.statut === "Actif").length, locked = db.users.filter(u => u.statut === "Verrouillé").length;
    const err24 = db.historique.filter(h => h.statut === "Erreur" && h.date >= "2026-11-17 04:00").length;
    const last = db.sauvegardes.filter(b => b.statut === "Terminée").sort((a, b) => b.date.localeCompare(a.date))[0];
    const used = db.espaceUtilise, tot = db.params.espaceTotal;
    const days = Array.from({ length: 14 }, (_, i) => { const d = new Date(Date.parse(TODAY) - (13 - i) * 864e5).toISOString().slice(0, 10); const xs = db.historique.filter(h => h.date.startsWith(d)); return { d, l: d.slice(8), n: xs.length, e: xs.filter(h => h.statut === "Erreur").length }; });
    const max = Math.max(1, ...days.map(x => x.n));
    const mods = db.modules.map(m => ({ m, j: m.licence ? daysTo(m.licence) : null }));
    const mt = db.maintenance;
    body.innerHTML = `<header class="ph"><div class="ph-txt"><div class="eyebrow">Mercredi 18 novembre 2026</div><h1 class="h1">Administration.</h1><p class="sub">${act} utilisateurs actifs · ${db.modules.length} modules · ${locked} compte(s) verrouillé(s) · ${err24} erreur(s) en 24 h.</p></div>
      <div class="ph-act"><button class="btn btn-s" data-q="sec-utilisateurs">${ic("plus")}Nouvel utilisateur</button><button class="btn btn-s" data-q="sec-sauvegardes">${ic("hdd")}Sauvegarder</button><button class="btn btn-p" data-go2="sec-profils">${ic("key")}Gérer les droits</button></div></header>
      <div class="kpis" data-tour="kpis">
        <button class="kpi" data-go2="sec-utilisateurs"><span class="kpi-l">Utilisateurs actifs</span><span class="kpi-v">${act}</span><span class="kpi-d">sur ${db.users.length} comptes</span></button>
        <button class="kpi" data-go2="sec-utilisateurs" data-f="Verrouillé"><span class="kpi-l">Comptes verrouillés</span><span class="kpi-v">${locked}</span><span class="kpi-d">échecs de connexion</span></button>
        <button class="kpi" data-go2="sec-profils"><span class="kpi-l">Profils</span><span class="kpi-v">${db.profils.filter(p => p.statut === "Actif").length}</span><span class="kpi-d">${db.profils.length} au total</span></button>
        <button class="kpi" data-go2="sec-modules"><span class="kpi-l">Modules</span><span class="kpi-v">${db.modules.length}</span><span class="kpi-d">licences actives</span></button>
        <button class="kpi" data-go2="sec-sauvegardes"><span class="kpi-l">Dernière sauvegarde</span><span class="kpi-v">${last ? new Date(last.date.slice(0, 10)).toLocaleDateString("fr-FR", { day: "numeric", month: "short" }) : "—"}</span><span class="kpi-d">${last ? modL(last.module) + " · " + last.type : ""}</span></button>
        <div class="kpi dark"><span class="kpi-l">Espace disque</span><span class="kpi-v">${String(used).replace(".", ",")}<small>Mo</small></span><span class="kpi-d">${Math.round(used / tot * 100)} % de ${tot} Mo</span></div>
      </div>
      <div class="grid2" style="margin-bottom:16px">
        <section class="card"><div class="card-h"><h2 class="card-t">Activité des 14 derniers jours</h2><div class="legend"><span><i style="background:var(--fg)"></i>Actions tracées</span><span><i style="background:var(--fill3)"></i>Erreurs</span></div></div><div class="card-b">
          <svg class="chart" viewBox="0 0 640 220" width="100%" role="img" aria-label="Actions tracées par jour">${[0, .5, 1].map(f => `<line class="grid" x1="30" x2="630" y1="${190 - f * 170}" y2="${190 - f * 170}"/><text x="24" y="${194 - f * 170}" text-anchor="end">${Math.round(max * f)}</text>`).join("")}${days.map((x, i) => { const bw = 600 / 14, X = 34 + i * bw, h = x.n / max * 170, he = x.e / max * 170; return `<rect class="bar" x="${X}" y="${190 - h}" width="${bw - 10}" height="${h}" rx="4"/>${x.e ? `<rect x="${X}" y="${190 - he}" width="${bw - 10}" height="${he}" rx="4" fill="var(--fill3)"/>` : ""}<text x="${X + (bw - 10) / 2}" y="210" text-anchor="middle">${x.l}</text>`; }).join("")}</svg></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Maintenance</h2></div><div class="card-b alist" style="padding-top:6px">${[["cache", "Vider le cache", "Données mises en cache (listes, droits)", mt.cache + " Mo"], ["logs", "Vider les logs", "Journaux techniques du serveur (pas l'Historique)", mt.logs + " Mo"], ["brouillons", "Vider les brouillons", "Formulaires non enregistrés de plus de 30 jours", mt.brouillons + " brouillon(s)"]].map(([k, t, d, v]) => `<div class="al"><span class="ic">${ic(k === "logs" ? "doc" : k === "cache" ? "bolt" : "edit")}</span><div class="tx"><b>${t}</b><span>${d} · ${v.replace(".", ",")}</span></div><button class="btn btn-o btn-sm" data-mt="${k}" data-tour="maint">Vider</button></div>`).join("")}</div></section>
      </div>
      <div class="grid2">
        <section class="card"><div class="card-h"><h2 class="card-t">Activité récente</h2><button class="btn btn-l btn-sm" data-go2="surv-historique">Tout voir ${ic("chev")}</button></div><div class="card-b" style="padding-top:8px"><div class="tw"><table class="t"><tbody>${db.historique.slice(0, 7).map(h => `<tr><td class="num" style="white-space:nowrap">${fdt(h.date)}</td><td class="wrap">${esc(h.libelle)}<div class="tiny">${esc(modL(h.module))} · ${esc(h.action)} · ${esc(h.fonction)}</div></td><td>${esc(h.utilisateur)}</td><td>${pill(h.statut, { Succès: "solid", Erreur: "out" })}</td></tr>`).join("")}</tbody></table></div></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Modules &amp; licences</h2></div><div class="card-b alist" style="padding-top:6px">${mods.map(({ m, j }) => `<div class="al"><span class="ic">${ic("box")}</span><div class="tx"><b>${esc(m.nom)} <span class="tiny">v${esc(m.version)}</span></b><span>${j == null ? "Licence permanente" : "Licence : " + j + " jours restants"}</span></div><div class="prog" style="width:70px"><i style="width:${j == null ? 100 : Math.max(4, Math.min(100, j / 3650 * 100))}%"></i></div></div>`).join("")}</div></section>
      </div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2, b.dataset.f ? { filter: b.dataset.f } : null));
    $$("[data-q]", body).forEach(b => b.onclick = () => { go(b.dataset.q); setTimeout(() => E.form(b.dataset.q), 50); });
    $$("[data-mt]", body).forEach(b => b.onclick = async () => { const k = b.dataset.mt; const lab = { cache: "le cache", logs: "les logs", brouillons: "les brouillons" }[k]; if (!await E.alert({ title: "Vider " + lab + " ?", text: k === "logs" ? "Les journaux techniques seront supprimés. L'Historique des actions est conservé." : k === "brouillons" ? "Les brouillons de plus de 30 jours seront supprimés définitivement." : "Les utilisateurs peuvent constater un léger ralentissement le temps de reconstruire le cache.", ok: "Vider" })) return; const freed = k === "brouillons" ? 0 : mt[k]; mt[k] = 0; db.espaceUtilise = +Math.max(0, db.espaceUtilise - freed / 10).toFixed(2); E.toast(k === "brouillons" ? "Brouillons supprimés" : `${String(freed).replace(".", ",")} Mo libérés`, "trash"); dashboard(s, body); });
  }

  /* ============================================================
     ADMIN — MODULES
     ============================================================ */
  function modules(s, body) {
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="m-add">${ic("up")}Ajouter un module / mise à jour</button>`;
    body.innerHTML = `<div class="mod-grid">${db.modules.map(m => { const j = m.licence ? daysTo(m.licence) : null; return `<section class="card mod-card"><div class="card-b"><div style="display:flex;gap:14px;align-items:center"><span class="mod-ic">${esc(m.nom.replace("G-", "").slice(0, 2))}</span><div style="flex:1;min-width:0"><h2 class="card-t">${esc(m.nom)}</h2><span class="tiny">Version ${esc(m.version)}</span></div><button class="icon-btn" data-mm="${m.code}" aria-label="Actions">${ic("more")}</button></div>
      <dl class="kv" style="margin-top:16px"><dt>Installé le</dt><dd>${fdate(m.install)}</dd><dt>Mis à jour le</dt><dd>${fdate(m.maj)}</dd><dt>Licence</dt><dd>${j == null ? "Permanente" : (j > 30 ? "Active · " : "Expire bientôt · ") + j + " jours"}</dd><dt>Sauvegarde données</dt><dd>${esc(m.saveData)}</dd><dt>Sauvegarde fichiers</dt><dd>${esc(m.saveFiles)}</dd><dt>Quota</dt><dd>${m.quotaMax} Mo (alerte ${m.quotaAlert} Mo)</dd></dl>
      <div class="prog" style="margin-top:14px"><i style="width:${j == null ? 100 : Math.max(4, Math.min(100, j / 3650 * 100))}%"></i></div></div></section>`; }).join("")}</div>`;
    $("#m-add").onclick = () => {
      const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Modules</div><h2 class="sh-t">Installer ou mettre à jour</h2></div></div><div class="sh-b"><label class="rep-empty" style="min-height:170px;cursor:pointer" for="pk"><div>${ic("box")}<div style="margin-top:8px"><b>Déposez le paquet du module</b><br><span class="tiny">Fichier .zip signé par l'éditeur</span></div></div></label><input type="file" id="pk" hidden accept=".zip"><div id="pk-run" hidden><div class="runbar"><i id="pk-bar"></i></div><div class="tiny" id="pk-txt"></div></div></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Installer</button></div></div>`);
      $("#pk", m).onchange = e => { const f = e.target.files[0]; if (f) $("label b", m).textContent = f.name; };
      $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { $("#pk-run", m).hidden = false; $("#o", m).disabled = true; const st = ["Vérification de la signature", "Sauvegarde automatique avant mise à jour", "Copie des fichiers", "Migrations de la base de données", "Mise à jour du catalogue des fonctions et privilèges", "Nettoyage du cache"]; let i = 0; const t = setInterval(() => { $("#pk-bar", m).style.width = ((i + 1) / st.length * 100) + "%"; $("#pk-txt", m).textContent = st[i]; i++; if (i >= st.length) { clearInterval(t); const g = db.modules.find(x => x.code === "BOOKING"); g.version = "2.0.5"; g.maj = TODAY; setTimeout(() => { m._close(); E.toast("G-Booking mis à jour en 2.0.5", "check"); modules(s, body); }, 300); } }, 380); };
    };
    $$("[data-mm]", body).forEach(b => b.onclick = () => { const mo = db.modules.find(x => x.code === b.dataset.mm); popMenu(b, [{ h: mo.nom }, { label: "Configuration", icon: "sliders", run: () => modConfig(mo, () => modules(s, body)) }, { label: "Renouveler la licence", icon: "key", run: async () => { const k = await E.alert({ title: "Renouveler la licence", text: mo.nom + " — saisissez le nouveau code (XXXX-XXXX-XXXX-XXXX).", input: "Code de licence", ok: "Valider" }); if (!k) return; if (!/^[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$/i.test(k)) return E.toast("Code invalide : format XXXX-XXXX-XXXX-XXXX", "x"); mo.licence = (+mo.licence.slice(0, 4) + 1) + mo.licence.slice(4); E.toast("Licence renouvelée jusqu'au " + fdate(mo.licence), "key"); modules(s, body); } }, { label: "Détail", icon: "eye", run: () => paper(`<div class="ph2"><div><h2>${esc(mo.nom)}</h2><div style="color:#666">Code ${esc(mo.code)} · version ${esc(mo.version)}</div></div></div><table><thead><tr><th>Fonction</th><th>Privilèges</th></tr></thead><tbody>${Object.entries(db.functions[mo.code]).map(([f, p]) => `<tr><td>${esc(f)}</td><td style="white-space:normal">${esc(p.join(", "))}</td></tr>`).join("")}</tbody></table>`, "Catalogue des fonctions") }, "-", { label: mo.system ? "Désinstallation impossible" : "Désinstaller", icon: "trash", disabled: mo.system, run: async () => { const v = await E.alert({ title: "Désinstaller " + mo.nom + " ?", text: "Une sauvegarde de moins de 24 h est requise. Les données du module seront archivées puis retirées. Saisissez le nom du module pour confirmer.", input: mo.nom, ok: "Désinstaller" }); if (!v) return; if (v !== mo.nom) return E.toast("Nom du module incorrect", "x"); const recent = db.sauvegardes.some(x => x.module === mo.code && x.statut === "Terminée" && x.date >= "2026-11-17 10"); if (!recent) return E.alert({ title: "Sauvegarde requise", text: "Aucune sauvegarde de moins de 24 h pour ce module. Lancez une sauvegarde d'abord.", ok: "Compris", cancel: "" }); db.modules = db.modules.filter(x => x !== mo); E.toast(mo.nom + " désinstallé", "trash"); modules(s, body); } }]); });
  }
  function modConfig(mo, done) {
    const F = ["Jamais", "Chaque jour", "Après 1 semaine", "Après 2 semaines", "Après 3 semaines", "Après 1 mois", "Après 2 mois"];
    const m = openModal(`<form class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">${esc(mo.nom)}</div><h2 class="sh-t">Configuration de sauvegarde</h2></div></div><div class="sh-b"><div class="fg">
      <div class="f s6"><label for="c-d">Sauvegarder les données</label><select class="in" id="c-d">${F.map(x => `<option ${x === mo.saveData ? "selected" : ""}>${x}</option>`).join("")}</select></div>
      <div class="f s6"><label for="c-f">Sauvegarder les fichiers</label><select class="in" id="c-f">${F.map(x => `<option ${x === mo.saveFiles ? "selected" : ""}>${x}</option>`).join("")}</select></div>
      <div class="f s3"><label for="c-q">Quota max</label><div class="unit"><input class="in num" id="c-q" value="${mo.quotaMax}"><em>Mo</em></div></div><div class="f s3"><label for="c-a">Quota d'alerte</label><div class="unit"><input class="in num" id="c-a" value="${mo.quotaAlert}"><em>Mo</em></div></div></div></div>
      <div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">Enregistrer</button></div></form>`);
    $("#c", m).onclick = m._close;
    $("form", m).onsubmit = e => { e.preventDefault(); const q = +$("#c-q", m).value, a = +$("#c-a", m).value; if (!(q > 0) || !(a > 0) || a >= q) { $("#c-a", m).classList.add("err"); return E.toast("Le quota d'alerte doit être inférieur au quota max", "x"); } Object.assign(mo, { saveData: $("#c-d", m).value, saveFiles: $("#c-f", m).value, quotaMax: q, quotaAlert: a }); m._close(); E.toast("Configuration enregistrée", "sliders"); done(); };
  }

  /* ============================================================
     ADMIN — HISTORY (audit log)
     ============================================================ */
  function history(s, body) {
    const v = V("history"); v.st = v.st || ""; v.mod = v.mod || ""; v.user = v.user || ""; v.open = v.open || null; v.per = 15;
    let rows = db.historique.filter(h => (!v.st || h.statut === v.st) && (!v.mod || h.module === v.mod) && (!v.user || h.utilisateur === v.user) && (!v.q || JSON.stringify(h).toLowerCase().includes(v.q.toLowerCase())));
    const pages = Math.max(1, Math.ceil(rows.length / v.per)); v.page = Math.min(v.page, pages);
    const view = rows.slice((v.page - 1) * v.per, v.page * v.per);
    $("#ph-act").innerHTML = `<button class="btn btn-s" id="h-exp">${ic("down")}Exporter</button>`;
    body.innerHTML = `<section class="card"><div class="tb"><label class="search">${ic("search")}<input id="hq" placeholder="Rechercher" value="${esc(v.q)}" aria-label="Rechercher"></label>
      <div class="seg">${["", "Succès", "Erreur"].map(x => `<button class="${v.st === x ? "on" : ""}" data-st="${x}">${x || "Tout"}</button>`).join("")}</div>
      <select class="in" id="hm" style="height:34px;width:auto" aria-label="Module"><option value="">Tous les modules</option>${db.modules.map(m => `<option value="${m.code}" ${v.mod === m.code ? "selected" : ""}>${esc(m.nom)}</option>`).join("")}</select>
      <select class="in" id="hu" style="height:34px;width:auto" aria-label="Utilisateur"><option value="">Tous les utilisateurs</option>${db.users.map(u => `<option value="${u.login}" ${v.user === u.login ? "selected" : ""}>${esc(u.login)}</option>`).join("")}</select><div class="tb-sp"></div><span class="tiny num">${rows.length} événement(s)</span></div>
      <div class="tw"><table class="t"><thead><tr><th>Date</th><th>Libellé</th><th>Serveur</th><th>Utilisateur</th><th>Module</th><th>Action</th><th>Fonction</th><th>Statut</th><th>Envoi</th><th>Réception</th><th></th></tr></thead><tbody>${view.map(h => `<tr data-h="${h.id}" style="cursor:pointer"><td class="num">${fdt(h.date)}</td><td>${esc(h.libelle)}</td><td>${esc(h.serveur)}</td><td style="font-family:var(--mono);font-size:12.5px">${esc(h.utilisateur)}</td><td>${esc(modL(h.module))}</td><td><span class="chip">${esc(h.action)}</span></td><td>${esc(h.fonction)}</td><td>${pill(h.statut, { Succès: "solid", Erreur: "out" })}</td><td>${esc(h.envoi)}</td><td>${esc(h.reception)}</td><td>${h.fichier ? ic("clip") : ""}</td></tr>${v.open === h.id ? `<tr class="hx"><td colspan="11"><div class="hx-in"><dl class="kv"><dt>ID système</dt><dd style="font-family:var(--mono)">${esc(h.id.replace("tk", "1794970823020759"))}</dd><dt>URL requête</dt><dd>${esc(h.url)}</dd><dt>Navigateur</dt><dd>${esc(h.navigateur)}</dd>${h.fichier ? `<dt>Fichier</dt><dd>${esc(h.fichier)}</dd>` : ""}</dl><div><div class="tiny">Paramètres</div><pre class="code">${esc(h.parametres)}</pre><div class="tiny">Réponse</div><pre class="code">${esc(h.reponse)}</pre><div class="tiny">Requêtes</div><pre class="code">${esc(h.requetes)}</pre></div></div></td></tr>` : ""}`).join("") || '<tr><td colspan="11" class="empty"><b>Aucun événement</b>Modifiez les filtres.</td></tr>'}</tbody></table></div>
      <div class="pager"><span class="num">${rows.length ? (v.page - 1) * v.per + 1 + "–" + Math.min(rows.length, v.page * v.per) + " sur " + rows.length : ""}</span><div class="seg">${Array.from({ length: Math.min(pages, 10) }, (_, i) => `<button class="${i + 1 === v.page ? "on" : ""}" data-p="${i + 1}">${i + 1}</button>`).join("")}</div></div></section>`;
    const re = () => history(s, body);
    $("#hq").oninput = e => { v.q = e.target.value; v.page = 1; re(); const n = $("#hq"); n.focus(); n.setSelectionRange(v.q.length, v.q.length); };
    $$("[data-st]", body).forEach(b => b.onclick = () => { v.st = b.dataset.st; v.page = 1; re(); });
    $("#hm").onchange = e => { v.mod = e.target.value; v.page = 1; re(); }; $("#hu").onchange = e => { v.user = e.target.value; v.page = 1; re(); };
    $$("[data-p]", body).forEach(b => b.onclick = () => { v.page = +b.dataset.p; re(); });
    $$("tr[data-h]", body).forEach(tr => tr.onclick = () => { v.open = v.open === tr.dataset.h ? null : tr.dataset.h; re(); });
    $("#h-exp").onclick = () => E.toast(rows.length + " événement(s) exportés en CSV", "down");
  }

  /* ============================================================
     ADMIN — REPLICATION
     ============================================================ */
  function replication(s, body) {
    const R = db.repl, P = db.params;
    body.innerHTML = `<div class="grid2"><div style="display:flex;flex-direction:column;gap:16px;min-width:0">
      <section class="card"><div class="card-h"><h2 class="card-t">Paramètres du serveur</h2><button class="btn btn-l btn-sm" data-go2="conf-parametrage">Modifier ${ic("chev")}</button></div><div class="card-b"><dl class="kv"><dt>Nom du serveur</dt><dd>${esc(P.replServeur)}</dd><dt>Adresse</dt><dd style="font-family:var(--mono)">${esc(P.replAdresse)}</dd><dt>Identifiant du site</dt><dd style="font-family:var(--mono)">${esc(P.replIdentifiant)}</dd><dt>Dernière synchronisation</dt><dd>${fdt(R.derniere)}</dd></dl></div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">Derniers lots</h2></div><div class="card-b" style="padding-top:8px"><div class="tw"><table class="t"><thead><tr><th>Date</th><th>Sens</th><th class="r">Opérations</th><th>Résultat</th></tr></thead><tbody>${R.lots.map(l => `<tr><td class="num">${fdt(l.date)}</td><td><span class="chip">${esc(l.sens)}</span></td><td class="r num">${l.requetes}</td><td>${pill(l.statut, { Succès: "solid" })}</td></tr>`).join("")}</tbody></table></div></div></section></div>
      <section class="card"><div class="card-h"><h2 class="card-t">Progression</h2>${pill(R.statut, { Connecté: "solid", Déconnecté: "out" })}</div><div class="card-b">
        <div class="kpi-v" style="font-size:44px">${R.attente}</div><div class="tiny">opération(s) en attente d'envoi</div>
        <div class="runbar" style="height:6px;margin:18px 0 8px"><i id="rp-bar" style="width:${R.attente ? 8 : 100}%"></i></div><div class="tiny" id="rp-txt">${R.attente ? "Prêt à envoyer" : "À jour"}</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:20px"><button class="btn btn-o" id="rp-c">${ic("bolt")}Tester la connexion</button><button class="btn btn-p" id="rp-e" data-tour="sync">${ic("up")}Exporter</button><button class="btn btn-o" id="rp-i">${ic("down")}Importer</button></div></div></section></div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2));
    const run = (sens, n) => { const bar = $("#rp-bar"), txt = $("#rp-txt"); let k = 0; $$("#rp-c,#rp-e,#rp-i").forEach(b => b.disabled = true); const t = setInterval(() => { k = Math.min(n, k + Math.ceil(n / 12)); bar.style.width = (k / Math.max(1, n) * 100) + "%"; txt.textContent = `${sens} · ${k} / ${n} opérations`; if (k >= n) { clearInterval(t); R.lots.unshift({ date: TODAY + " " + new Date().toTimeString().slice(0, 5), sens, requetes: n, statut: "Succès" }); R.derniere = R.lots[0].date; if (sens === "Envoi") R.attente = 0; E.toast(`${sens} terminé · ${n} opérations`, "check"); setTimeout(() => replication(s, body), 400); } }, 140); };
    $("#rp-c").onclick = async () => { $("#rp-txt").textContent = "Connexion à " + P.replAdresse + "…"; await new Promise(x => setTimeout(x, 700)); R.statut = "Connecté"; E.toast("Serveur joignable · latence 84 ms", "bolt"); replication(s, body); };
    $("#rp-e").onclick = () => R.attente ? run("Envoi", R.attente) : E.toast("Aucune opération en attente", "check");
    $("#rp-i").onclick = () => run("Réception", 37);
  }

  /* ============================================================
     ADMIN — PERSONAL SPACE
     ============================================================ */
  const ME = () => db.users.find(u => u.login === "admin") || db.users[0];
  function profile(s, body) {
    const u = ME(), unread = db.messages.filter(m => m.lu === "Non").length, todo = db.taches.filter(t => t.statut === "À faire").length;
    body.innerHTML = `<div class="prof"><span class="avatar">${initials(u.nom + " " + (u.prenom || u.nom))}</span><div style="flex:1;min-width:0"><div class="eyebrow">${esc(u.matricule)} · ${esc(u.fonction)}</div><h1 class="h1">${esc(u.civilite)} ${esc(u.nom)}</h1><p class="sub" style="margin-top:6px">${esc(u.login)} · ${esc(agL(u.agence))} · ${esc(u.profils.join(", "))}</p></div>
      <div class="ph-act"><button class="btn btn-s" id="pw">${ic("lock")}Changer le mot de passe</button></div></div>
      <div class="kpis"><button class="kpi" data-go2="perso-messagerie"><span class="kpi-l">E-mails non lus</span><span class="kpi-v">${unread}</span><span class="kpi-d">${db.messages.length} messages</span></button><button class="kpi" data-go2="perso-calendrier"><span class="kpi-l">Tâches en attente</span><span class="kpi-v">${todo}</span><span class="kpi-d">${db.taches.length} tâches</span></button><button class="kpi" data-go2="perso-contacts"><span class="kpi-l">Contacts</span><span class="kpi-v">${db.contacts.length}</span><span class="kpi-d">carnet d'adresses</span></button><div class="kpi"><span class="kpi-l">Dernière connexion</span><span class="kpi-v" style="font-size:20px">${fdt(u.derniereConnexion)}</span><span class="kpi-d">Chrome · macOS</span></div></div>
      <div class="grid3"><section class="card"><div class="card-h"><h2 class="card-t">Préférences</h2></div><div class="card-b"><div class="fg"><div class="f s6"><label for="p-l">Langue favorite</label><select class="in" id="p-l">${["Français", "English", "Deutsch"].map(x => `<option ${u.langue === x ? "selected" : ""}>${x}</option>`).join("")}</select></div><div class="f s6"><label for="p-m">Module ouvert à la connexion</label><select class="in" id="p-m">${db.modules.map(m => `<option value="${m.code}" ${u.modulePrefere === m.code ? "selected" : ""}>${esc(m.nom)}</option>`).join("")}</select></div><div class="f s6"><button class="btn btn-p" id="p-s" style="align-self:flex-start">Enregistrer</button></div></div></div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">Signature e-mail</h2></div><div class="card-b"><textarea class="in" id="sig" rows="6" aria-label="Signature e-mail">${esc(u.signature || "Cordialement,\n" + u.nom + "\n" + u.fonction + " — " + db.params.raisonSociale + "\n" + db.params.telephone)}</textarea><button class="btn btn-s btn-sm" id="sig-s" style="margin-top:10px">Enregistrer la signature</button></div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">Sessions ouvertes</h2></div><div class="card-b alist" style="padding-top:6px"><div class="al"><span class="ic">${ic("grid")}</span><div class="tx"><b>Chrome · macOS</b><span>Douala · session actuelle</span></div></div><div class="al" id="sess2"><span class="ic">${ic("grid")}</span><div class="tx"><b>Firefox · Windows 11</b><span>Bafoussam · il y a 3 h</span></div></div><button class="btn btn-o btn-sm" id="kill" style="margin-top:10px">Fermer les autres sessions</button></div></section></div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2));
    $("#p-s").onclick = () => { u.langue = $("#p-l").value; u.modulePrefere = $("#p-m").value; E.toast("Préférences enregistrées"); };
    $("#sig-s").onclick = () => { u.signature = $("#sig").value; E.toast("Signature enregistrée"); };
    $("#kill").onclick = () => { const x = $("#sess2"); if (x) x.remove(); E.toast("Autres sessions fermées", "lock"); };
    $("#pw").onclick = () => {
      const m = openModal(`<form class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Sécurité</div><h2 class="sh-t">Changer le mot de passe</h2></div></div><div class="sh-b"><div class="fg"><div class="f s6"><label for="o">Mot de passe actuel</label><input class="in" type="password" id="o" autocomplete="current-password"></div><div class="f s6"><label for="n">Nouveau mot de passe</label><input class="in" type="password" id="n" autocomplete="new-password"><div class="prog" style="margin-top:6px"><i id="st" style="width:0"></i></div><div class="fh" id="sth">Au moins ${db.params.pwdMin} caractères, avec chiffres et majuscules.</div></div><div class="f s6"><label for="c2">Confirmation</label><input class="in" type="password" id="c2" autocomplete="new-password"></div></div></div><div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">Changer</button></div></form>`);
      $("#n", m).oninput = e => { const v = e.target.value; const sc = (v.length >= db.params.pwdMin) + /\d/.test(v) + /[A-Z]/.test(v) + /[^\w]/.test(v); $("#st", m).style.width = sc * 25 + "%"; $("#sth", m).textContent = ["Très faible", "Faible", "Moyen", "Bon", "Excellent"][sc]; };
      $("#c", m).onclick = m._close;
      $("form", m).onsubmit = e => { e.preventDefault(); const o = $("#o", m).value, n = $("#n", m).value, c = $("#c2", m).value; if (!o) return E.toast("Saisissez le mot de passe actuel", "x"); if (n.length < db.params.pwdMin) return E.toast("Au moins " + db.params.pwdMin + " caractères", "x"); if (n !== c) return E.toast("La confirmation ne correspond pas", "x"); m._close(); E.toast("Mot de passe changé · autres sessions fermées", "lock"); };
    };
  }
  function mailbox(s, body) {
    const v = V("mailbox"); v.f = v.f || "Réception"; v.sel = v.sel instanceof Set ? null : v.sel;
    const list = db.messages.filter(m => m.dossier === v.f).sort((a, b) => b.date.localeCompare(a.date));
    if (!v.sel && list[0] && !v.compose) v.sel = list[0].id;
    const msg = db.messages.find(m => m.id === v.sel);
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="mb-new">${ic("edit")}Nouveau message</button>`;
    const counts = f => db.messages.filter(m => m.dossier === f && m.lu === "Non").length;
    body.innerHTML = `<div class="mail-grid"><nav class="card mail-f">${[["Réception", "inbox"], ["Envoyés", "send"], ["Message interne", "users"], ["Brouillons", "edit"]].map(([f, i]) => `<button class="prow ${v.f === f ? "cur" : ""}" data-mf="${f}">${ic(i)}<span>${f === "Message interne" ? "Messages internes" : f}</span>${counts(f) ? `<em class="badge num">${counts(f)}</em>` : ""}</button>`).join("")}</nav>
      <section class="card mail-l">${list.map(m => `<button class="ml ${m.id === v.sel ? "cur" : ""} ${m.lu === "Non" ? "unread" : ""}" data-m="${m.id}"><span class="ml-t"><b>${esc(v.f === "Envoyés" ? m.a : m.de)}</b><span class="tiny">${fdt(m.date).split(" · ")[0]}</span></span><span class="ml-s">${esc(m.objet)}${m.pj.length ? " " + ic("clip").replace("<svg", '<svg style="width:12px;height:12px;vertical-align:-1px"') : ""}</span><span class="tiny ml-p">${esc(m.corps.slice(0, 80))}</span></button>`).join("") || '<div class="empty"><b>Dossier vide</b></div>'}</section>
      <section class="card mail-r" id="mr"></section></div>`;
    const R = $("#mr");
    const compose = (pre = {}) => {
      v.compose = null;
      R.innerHTML = `<form class="card-b" id="cf"><div class="fg"><div class="f s3"><label for="m-acc">Compte</label><select class="in" id="m-acc">${db.comptes.filter(c => c.actif === "Oui").map(c => `<option>${esc(c.email)}</option>`).join("")}</select></div><div class="f s3"><label class="tg" for="m-int" style="margin-top:20px"><span>Message interne</span><input type="checkbox" class="sw" id="m-int" ${pre.interne ? "checked" : ""}></label></div><div class="f s6"><label for="m-a">À</label><input class="in" id="m-a" value="${esc(pre.a || "")}" list="m-dl"><datalist id="m-dl">${db.contacts.map(c => `<option value="${esc(c.emailPro || c.emailPerso)}">${esc(c.nom + " " + c.prenom)}</option>`).join("")}${db.users.map(u => `<option value="${esc(u.login)}">${esc(u.nom)}</option>`).join("")}</datalist></div><div class="f s3"><label for="m-cc">Cc</label><input class="in" id="m-cc" value="${esc(pre.cc || "")}"></div><div class="f s3"><label for="m-bcc">Cci</label><input class="in" id="m-bcc"></div><div class="f s6"><label for="m-o">Objet</label><input class="in" id="m-o" value="${esc(pre.objet || "")}"></div><div class="f s6"><label for="m-pj">Pièces jointes</label><input class="in" type="file" id="m-pj" multiple style="padding-top:9px"></div><div class="f s6"><label for="m-b">Message</label><textarea class="in" id="m-b" rows="9">${esc(pre.corps || "\n\n" + (ME().signature || "Cordialement,\n" + ME().nom))}</textarea></div></div><div style="display:flex;gap:8px;margin-top:14px"><button type="button" class="btn btn-s" id="m-dr">Enregistrer le brouillon</button><div style="flex:1"></div><button class="btn btn-p">${ic("send")}Envoyer</button></div></form>`;
      $("#m-dr").onclick = () => { db.messages.unshift({ id: uid("ms"), dossier: "Brouillons", de: ME().emailPro, a: $("#m-a").value, cc: $("#m-cc").value, objet: $("#m-o").value || "(sans objet)", date: TODAY + " 10:00", lu: "Oui", pj: [], corps: $("#m-b").value }); E.toast("Brouillon enregistré", "edit"); };
      $("#cf").onsubmit = e => { e.preventDefault(); const a = $("#m-a").value.trim(); if (!a) { $("#m-a").classList.add("err"); return E.toast("Indiquez au moins un destinataire", "x"); } const int = $("#m-int").checked; db.messages.unshift({ id: uid("ms"), dossier: int ? "Message interne" : "Envoyés", de: int ? "admin" : $("#m-acc").value, a, cc: $("#m-cc").value, objet: $("#m-o").value || "(sans objet)", date: TODAY + " " + new Date().toTimeString().slice(0, 5), lu: "Oui", pj: [...$("#m-pj").files].map(f => f.name), corps: $("#m-b").value }); E.toast(int ? "Message interne envoyé" : "E-mail envoyé à " + a, "send"); v.f = int ? "Message interne" : "Envoyés"; v.sel = null; mailbox(s, body); };
    };
    if (v.compose) compose(v.compose);
    else if (msg) { msg.lu = "Oui"; R.innerHTML = `<div class="card-b"><div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px"><button class="btn btn-s btn-sm" data-ra="r">${ic("undo")}Répondre</button><button class="btn btn-s btn-sm" data-ra="ra">Répondre à tous</button><button class="btn btn-s btn-sm" data-ra="t">${ic("send")}Transférer</button><div style="flex:1"></div><button class="icon-btn" data-ra="d" aria-label="Supprimer">${ic("trash")}</button></div><h2 class="sh-t" style="font-size:22px">${esc(msg.objet)}</h2><dl class="kv" style="margin:12px 0 18px"><dt>De</dt><dd>${esc(msg.de)}</dd><dt>À</dt><dd>${esc(msg.a)}</dd>${msg.cc ? `<dt>Cc</dt><dd>${esc(msg.cc)}</dd>` : ""}<dt>Date</dt><dd>${fdt(msg.date)}</dd></dl><div style="white-space:pre-wrap;line-height:1.6">${esc(msg.corps)}</div>${msg.pj.length ? `<div style="margin-top:16px;display:flex;gap:6px">${msg.pj.map(p => `<span class="chip">${ic("clip").replace("<svg", '<svg style="width:12px;height:12px"')}${esc(p)}</span>`).join("")}</div>` : ""}</div>`;
      $$("[data-ra]", R).forEach(b => b.onclick = () => { const k = b.dataset.ra; if (k === "d") { db.messages = db.messages.filter(x => x !== msg); v.sel = null; E.toast("Message supprimé", "trash"); return mailbox(s, body); } compose({ a: k === "t" ? "" : msg.de, cc: k === "ra" ? msg.cc : "", objet: (k === "t" ? "TR : " : "RE : ") + msg.objet, corps: "\n\n— Le " + fdt(msg.date) + ", " + msg.de + " a écrit :\n" + msg.corps.split("\n").map(l => "> " + l).join("\n"), interne: msg.dossier === "Message interne" }); }); }
    else R.innerHTML = '<div class="empty"><b>Aucun message sélectionné</b></div>';
    $("#mb-new").onclick = () => compose({});
    $$("[data-mf]", body).forEach(b => b.onclick = () => { v.f = b.dataset.mf; v.sel = null; mailbox(s, body); });
    $$("[data-m]", body).forEach(b => b.onclick = () => { v.sel = b.dataset.m; v.compose = null; mailbox(s, body); });
  }
  function calendar(s, body) {
    const v = V("cal"); v.y = v.y || 2026; v.m = v.m || 11; v.day = v.day || TODAY;
    const first = new Date(v.y, v.m - 1, 1), start = (first.getDay() + 6) % 7, nd = new Date(v.y, v.m, 0).getDate();
    const cells = []; for (let i = 0; i < 42; i++) { const d = new Date(v.y, v.m - 1, 1 - start + i); cells.push(d); }
    const iso = d => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
    const PR = ["Très basse", "Basse", "Normale", "Haute", "Très haute"];
    const dayT = db.taches.filter(t => t.date === v.day).sort((a, b) => a.heure.localeCompare(b.heure));
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="t-new">${ic("plus")}Nouvelle tâche</button>`;
    body.innerHTML = `<div class="grid2"><section class="card"><div class="card-h"><h2 class="card-t">${MOIS[v.m - 1]} ${v.y}</h2><div style="display:flex;gap:4px"><button class="icon-btn" id="c-p" aria-label="Mois précédent">${ic("left")}</button><button class="btn btn-s btn-sm" id="c-t">Aujourd'hui</button><button class="icon-btn" id="c-n" aria-label="Mois suivant">${ic("right")}</button></div></div><div class="card-b"><div class="cal">${["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"].map(d => `<div class="cal-h">${d}</div>`).join("")}${cells.map(d => { const k = iso(d), ts = db.taches.filter(t => t.date === k); return `<button class="cal-d ${d.getMonth() + 1 !== v.m ? "out" : ""} ${k === TODAY ? "today" : ""} ${k === v.day ? "sel" : ""}" data-d="${k}"><span>${d.getDate()}</span>${ts.slice(0, 2).map(t => `<i class="${t.statut === "Validée" ? "done" : ""}">${esc(t.titre)}</i>`).join("")}${ts.length > 2 ? `<em>+${ts.length - 2}</em>` : ""}</button>`; }).join("")}</div></div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">${fdate(v.day)}</h2><span class="tiny">${dayT.length} tâche(s)</span></div><div class="card-b alist" style="padding-top:6px">${dayT.map(t => `<div class="al"><span class="ic"><b style="font-size:11px">${t.heure}</b></span><div class="tx"><b style="${t.statut === "Validée" ? "text-decoration:line-through;color:var(--fg3)" : ""}">${esc(t.titre)}</b><span>${esc(t.priorite)}${t.predefinie === "Oui" ? " · prédéfinie" : ""}${t.description ? " · " + esc(t.description) : ""}</span></div>${t.statut === "Validée" ? '<span class="tiny">Faite</span>' : `<button class="btn btn-o btn-sm" data-ok="${t.id}">${ic("check")}Valider</button>`}</div>`).join("") || '<div class="empty"><b>Journée libre</b>Ajoutez une tâche.</div>'}
        <h4 class="eyebrow" style="margin:20px 0 6px">Tâches en attente</h4>${db.taches.filter(t => t.statut === "À faire").sort((a, b) => a.date.localeCompare(b.date)).map(t => `<div class="al"><span class="ic">${ic("cal")}</span><div class="tx"><b>${esc(t.titre)}</b><span>${fdate(t.date)} · ${esc(t.priorite)}</span></div></div>`).join("")}</div></section></div>`;
    const re = () => calendar(s, body);
    $("#c-p").onclick = () => { v.m--; if (v.m < 1) { v.m = 12; v.y--; } re(); }; $("#c-n").onclick = () => { v.m++; if (v.m > 12) { v.m = 1; v.y++; } re(); }; $("#c-t").onclick = () => { v.y = 2026; v.m = 11; v.day = TODAY; re(); };
    $$("[data-d]", body).forEach(b => b.onclick = () => { v.day = b.dataset.d; re(); });
    $$("[data-ok]", body).forEach(b => b.onclick = () => { const t = db.taches.find(x => x.id === b.dataset.ok); t.statut = "Validée"; E.toast("Tâche validée", "check"); re(); });
    $("#t-new").onclick = () => {
      const m = openModal(`<form class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Calendrier</div><h2 class="sh-t">Nouvelle tâche</h2></div></div><div class="sh-b"><div class="fg"><div class="f s6"><label for="t-pre">Partir d'une tâche prédéfinie</label><select class="in" id="t-pre"><option value="">Aucune</option>${db.taches.filter(t => t.predefinie === "Oui").map(t => `<option value="${t.id}">${esc(t.titre)}</option>`).join("")}</select></div><div class="f s6"><label for="t-ti">Titre <span class="req">*</span></label><input class="in" id="t-ti"></div><div class="f s6"><label>Priorité</label><div class="seg" id="t-pr" style="height:42px;align-items:center;padding:3px">${PR.map((p, i) => `<button type="button" style="flex:1;height:100%;font-size:11.5px" class="${i === 2 ? "on" : ""}" data-v="${p}">${p}</button>`).join("")}</div></div><div class="f s3"><label for="t-da">Date</label><input class="in" type="date" id="t-da" value="${v.day}"></div><div class="f s3"><label for="t-he">Heure</label><input class="in" type="time" id="t-he" value="09:00"></div><div class="f s6"><label for="t-de">Description</label><textarea class="in" id="t-de"></textarea></div><div class="f s6"><label class="tg" for="t-mo"><span>Enregistrer comme tâche prédéfinie</span><input type="checkbox" class="sw" id="t-mo"></label></div></div></div><div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">Créer</button></div></form>`);
      let pr = "Normale"; $$("#t-pr button", m).forEach(b => b.onclick = () => { pr = b.dataset.v; $$("#t-pr button", m).forEach(x => x.classList.toggle("on", x === b)); });
      $("#t-pre", m).onchange = e => { const t = db.taches.find(x => x.id === e.target.value); if (t) { $("#t-ti", m).value = t.titre; $("#t-de", m).value = t.description; } };
      $("#c", m).onclick = m._close;
      $("form", m).onsubmit = e => { e.preventDefault(); const ti = $("#t-ti", m).value.trim(); if (!ti) { $("#t-ti", m).classList.add("err"); return E.toast("Le titre est requis", "x"); } db.taches.push({ id: uid("ta"), titre: ti, priorite: pr, date: $("#t-da", m).value, heure: $("#t-he", m).value, description: $("#t-de", m).value, statut: "À faire", predefinie: $("#t-mo", m).checked ? "Oui" : "Non" }); v.day = $("#t-da", m).value; m._close(); E.toast("Tâche créée"); re(); };
    };
  }

  /* ---------------- screen lock ---------------- */
  let lockLeft = (db.params.lockMinutes || 30) * 60, lockTimer;
  function lockTick() { clearInterval(lockTimer); lockTimer = setInterval(() => { lockLeft--; const b = $("#b-lock span"); if (b) b.textContent = String(Math.floor(lockLeft / 60)).padStart(2, "0") + ":" + String(lockLeft % 60).padStart(2, "0"); if (lockLeft <= 0) lockScreen(); }, 1000); }
  ["mousemove", "keydown", "click"].forEach(ev => document.addEventListener(ev, () => { if (!$(".lock-screen")) lockLeft = (db.params.lockMinutes || 30) * 60; }, { passive: true }));
  function lockScreen() {
    clearInterval(lockTimer); if ($(".lock-screen")) return;
    const u = ME(); const d = document.createElement("div"); d.className = "lock-screen"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Écran verrouillé");
    d.innerHTML = `<div class="lock-in"><div class="lock-time" id="lk-t"></div><div class="lock-date">Mercredi 18 novembre</div><span class="avatar">${initials(u.nom)}</span><b>${esc(u.civilite + " " + u.nom)}</b><form id="lk-f"><input class="in" type="password" id="lk-p" placeholder="Mot de passe" aria-label="Mot de passe" autocomplete="current-password"><button class="icon-btn" aria-label="Déverrouiller">${ic("arrow")}</button></form><span class="tiny">Session verrouillée. Saisissez votre mot de passe pour reprendre.</span></div>`;
    document.body.appendChild(d); const t = () => { const x = $("#lk-t"); if (x) x.textContent = new Date().toTimeString().slice(0, 5); }; t(); const ti = setInterval(t, 1000);
    $("#lk-p").focus();
    $("#lk-f").onsubmit = e => { e.preventDefault(); if (!$("#lk-p").value) { $("#lk-p").classList.add("err"); return; } clearInterval(ti); d.classList.add("out"); setTimeout(() => d.remove(), 500); lockLeft = (db.params.lockMinutes || 30) * 60; lockTick(); E.toast("Session déverrouillée", "unlock"); };
  }
  E.lockScreen = lockScreen;
  E.lockLabel = () => String(Math.floor(lockLeft / 60)).padStart(2, "0") + ":" + String(lockLeft % 60).padStart(2, "0");
  /* ============================================================
     SPEC DRAWER (build reference inside the app)
     ============================================================ */
  const incoming = id => SCREENS.filter(s => (s.links || []).includes(id));
  E.autoUI = s => {
    const out = [];
    if (s.columns) out.push("Tableau : " + s.columns.map(c => c.label).join(" · ") + " · Actions.");
    if (s.coll) out.push("Barre d'outils : Rechercher, filtre segmenté" + (s.filter || s.status ? " (" + ((s.filter && s.filter.values) || Object.keys(s.status.map)).join(" / ") + ")" : "") + ", Recharger, Nouveau" + (s.toolbar ? ", " + s.toolbar.map(t => t.label).join(", ") : "") + ".");
    if (s.coll) out.push("Actions de ligne : Modifier (crayon) et menu ••• : Détail, Modifier" + (s.rowActions ? ", " + s.rowActions.map(a => a.label).join(", ") : "") + (s.workflow ? ", " + s.workflow.map(w => w.label).join(", ") : "") + ", Dupliquer, Supprimer.");
    if (s.coll) out.push("Sélection multiple : barre noire flottante avec " + ((s.workflow || []).filter(w => !w.ask && !w.choose).map(w => w.label).concat(s.noDelete ? [] : ["Supprimer"]).join(", ") || "Supprimer") + ".");
    if (s.fields) out.push((s.steps ? "Formulaire en " + s.steps.length + " étapes (" + s.steps.map(x => x.t).join(" → ") + ")" : "Formulaire (feuille modale)") + " avec menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail.");
    if (s.calcBox) out.push("Encart de calcul en direct dans le formulaire et le détail.");
    return out;
  };
  function spec(s) {
    $$(".drawer").forEach(d => d.remove());
    const d = document.createElement("aside"); d.className = "drawer"; d.setAttribute("aria-label", "Spécification");
    let tab = "Écran";
    const paint = () => {
      const doc = s.doc || {};
      const ui = (doc.ui || []).concat(E.autoUI(s));
      d.innerHTML = `<div class="dr-h"><div class="h"><div class="eyebrow">Build reference · ${esc(MENUS.find(m => m.id === s.menu).label)}</div><h2 class="sh-t">${esc(s.title)}</h2><div class="tiny" style="font-family:var(--mono);margin-top:4px">${esc(MENUS.find(m => m.id === s.menu).folder)}/screens/${esc(s.file)}.html</div></div><button class="icon-btn" id="dx" aria-label="Fermer">${ic("x")}</button></div>
      <div style="padding:0 22px 6px"><div class="seg">${["Écran", "Flux", "Logique"].map(t => `<button class="${t === tab ? "on" : ""}" data-dt="${t}">${t}</button>`).join("")}</div></div>
      <div class="dr-b">${tab === "Écran" ? `<p>${esc(doc.purpose || s.subtitle)}</p><h4>Composition</h4><ul>${ui.map(x => `<li>${esc(x)}</li>`).join("")}</ul>${s.fields ? `<h4>Champs du formulaire</h4><div class="tw"><table class="t"><thead><tr><th>Champ</th><th>Type</th><th>Requis</th></tr></thead><tbody>${s.fields.map(f => `<tr><td>${esc(f.label)}${f.show ? ' <span class="tiny">(conditionnel)</span>' : ""}</td><td><code>${esc(f.type || "text")}</code></td><td>${f.req ? "Oui" : ""}</td></tr>`).join("")}</tbody></table></div>` : ""}`
          : tab === "Flux" ? `<h4>Arrive depuis</h4><div class="flowline">${incoming(s.id).map(x => `<button data-fl="${x.id}">${esc(x.title)}</button>`).join("") || '<span class="tiny">Menu principal</span>'}</div><h4>Mène vers</h4><div class="flowline">${(s.links || []).filter(id => byId[id]).map(id => `<button data-fl="${id}">${esc(byId[id].title)} ${ic("arrow").replace("<svg", '<svg style="width:12px;height:12px;vertical-align:-2px"')}</button>`).join("")}</div>${s.workflow ? `<h4>Cycle de vie (statut)</h4><div class="tw"><table class="t"><thead><tr><th>Action</th><th>De</th><th>Vers</th></tr></thead><tbody>${s.workflow.map(w => `<tr><td>${esc(w.label)}</td><td>${esc(w.from.join(", "))}</td><td><b>${esc(w.to)}</b></td></tr>`).join("")}</tbody></table></div>` : ""}${s.id === "paie-salaires" ? `<h4>Cycle de vie du bulletin</h4><pre class="code">Simulé ──Valider──▶ Validé ──Clôturer (période)──▶ Clôturé
  ▲                  │                                  │
  └────Invalider─────┘◀────────Annuler la clôture──────┘</pre>` : ""}`
            : `<h4>Règles de gestion</h4><ul>${(doc.rules || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul><h4>Implémentation (Django + Angular/Next.js)</h4><ul>${(doc.logic || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul>${s.coll ? `<h4>API REST</h4><pre class="code">GET    /api/admin/${s.coll}/?search=&amp;status=&amp;page=
POST   /api/admin/${s.coll}/
GET    /api/admin/${s.coll}/{id}/
PATCH  /api/admin/${s.coll}/{id}/
DELETE /api/admin/${s.coll}/{id}/${(s.workflow || []).map(w => `\nPOST   /api/admin/${s.coll}/{id}/${w.id}/`).join("")}</pre>` : ""}`}</div>`;
      $("#dx", d).onclick = () => d.remove();
      $$("[data-dt]", d).forEach(b => b.onclick = () => { tab = b.dataset.dt; paint(); });
      $$("[data-fl]", d).forEach(b => b.onclick = () => { go(b.dataset.fl); s = byId[b.dataset.fl]; paint(); });
    };
    paint(); document.body.appendChild(d);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { d.remove(); document.removeEventListener("keydown", k); } });
  }
  E.spec = spec;

  function palette() {
    const acts = [{ g: "Actions", t: "Nouvel utilisateur", run: () => { go("sec-utilisateurs"); setTimeout(() => E.form("sec-utilisateurs"), 50); } }, { g: "Actions", t: "Nouvelle sauvegarde", run: () => { go("sec-sauvegardes"); setTimeout(() => E.form("sec-sauvegardes"), 50); } }, { g: "Actions", t: "Verrouiller l'écran", run: () => lockScreen() }, { g: "Actions", t: "Démarrer la visite guidée", run: () => tour(0) }, { g: "Actions", t: "Changer de thème", run: () => theme.toggle() }];
    const all = SCREENS.filter(s => !s.hidden).map(s => ({ g: "Écrans", t: s.title, sub: MENUS.find(m => m.id === s.menu).label, run: () => go(s.id) })).concat(acts).concat(db.users.map(u => ({ g: "Utilisateurs", t: (u.nom + " " + u.prenom).trim(), sub: u.login, run: () => { go("sec-utilisateurs"); setTimeout(() => detail(byId["sec-utilisateurs"], u), 60); } }))).concat(db.profils.map(p => ({ g: "Profils", t: p.nom, sub: "Privilèges", run: () => { go("sec-profils"); setTimeout(() => RUN.privileges(byId["sec-profils"], p), 60); } })));
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, un utilisateur, un profil…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
    let i = 0, list = [];
    const paint = q => { q = (q || "").toLowerCase(); list = all.filter(x => !q || (x.t + " " + (x.sub || "")).toLowerCase().includes(q)).slice(0, 40); i = Math.min(i, list.length - 1); let g = ""; $("#pl", m).innerHTML = list.map((x, k) => (x.g !== g ? `<div class="pal-g">${(g = x.g)}</div>` : "") + `<button class="${k === i ? "on" : ""}" data-k="${k}">${esc(x.t)}<small>${esc(x.sub || "")}</small></button>`).join("") || '<div class="empty">Aucun résultat</div>'; $$("[data-k]", m).forEach(b => b.onclick = () => { m._close(); list[+b.dataset.k].run(); }); };
    const inp = $("#pi", m); inp.oninput = () => { i = 0; paint(inp.value); };
    inp.onkeydown = e => { if (e.key === "ArrowDown") { i = Math.min(list.length - 1, i + 1); paint(inp.value); e.preventDefault(); } if (e.key === "ArrowUp") { i = Math.max(0, i - 1); paint(inp.value); e.preventDefault(); } if (e.key === "Enter" && list[i]) { m._close(); list[i].run(); } };
    paint(""); setTimeout(() => inp.focus(), 30);
  }
  document.addEventListener("keydown", e => { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); palette(); } });


  /* ============================================================
     GUIDED TOUR
     ============================================================ */
  const TOUR = [
    { go: "tableau-de-bord", sel: ".side-nav", t: "Six espaces", p: "Tableau de bord, Configuration, Sécurité, Client de messagerie, Surveillance et votre Espace personnel." },
    { go: "tableau-de-bord", sel: "[data-tour=kpis]", t: "La santé de la plateforme", p: "Comptes actifs et verrouillés, profils, modules, dernière sauvegarde et espace disque. Chaque tuile ouvre l'écran concerné." },
    { go: "tableau-de-bord", sel: "[data-tour=maint]", t: "La maintenance au même endroit", p: "Vider le cache, les logs ou les brouillons, avec confirmation et espace libéré." },
    { go: "sec-profils", sel: "[data-tour=rowmenu]", t: "Les droits en trois niveaux", p: "Menu ••• › Privilèges : modules, puis fonctions, puis privilèges, dans un seul éditeur." },
    { go: "sec-utilisateurs", sel: "[data-tour=new]", t: "Un compte en trois étapes", p: "Identité, contacts, accès : profils et agences autorisées en un clic. Verrouiller, déverrouiller, réinitialiser le mot de passe depuis la ligne." },
    { go: "sec-modules", sel: ".mod-grid", t: "Modules et licences", p: "Version, licence restante, politique de sauvegarde et quotas. Installation d'une mise à jour avec sauvegarde automatique." },
    { go: "surv-historique", sel: ".t", t: "Chaque action est tracée", p: "Cliquez une ligne : URL, navigateur, paramètres, réponse et requêtes. Les Déclencheurs décident de ce qui est tracé et répliqué." },
    { go: "surv-replication", sel: "[data-tour=sync]", t: "Multi-sites", p: "Les opérations en attente partent vers le serveur central, avec un journal des lots." },
    { go: "surv-replication", sel: "#b-lock", t: "Verrouillage de session", p: "Le compte à rebours se remet à zéro à chaque action. À zéro, l'écran se verrouille. Cliquez dessus pour verrouiller tout de suite." }
  ];
  function tour(n) {
    $$(".tour-hole,.tour-card").forEach(x => x.remove());
    if (n >= TOUR.length || n < 0) return;
    const st = TOUR[n]; if (E.cur.id !== st.go) go(st.go);
    setTimeout(() => {
      const el = $(st.sel); if (!el) return tour(n + 1);
      el.scrollIntoView({ block: "center", behavior: "instant" in el ? "instant" : "auto" });
      const r = el.getBoundingClientRect(), pad = 8;
      const hole = document.createElement("div"); hole.className = "tour-hole"; Object.assign(hole.style, { left: r.left - pad + "px", top: r.top - pad + "px", width: Math.min(r.width + pad * 2, innerWidth - r.left + pad) + "px", height: Math.min(r.height + pad * 2, innerHeight * .6) + "px" });
      const c = document.createElement("div"); c.className = "tour-card"; c.setAttribute("role", "dialog"); c.setAttribute("aria-label", "Visite guidée");
      c.innerHTML = `<div class="tc-n">Visite guidée · ${n + 1}/${TOUR.length}</div><h4>${esc(st.t)}</h4><p>${esc(st.p)}</p><div class="tc-f"><div class="tour-dots">${TOUR.map((_, k) => `<i class="${k === n ? "on" : ""}"></i>`).join("")}</div><button class="btn btn-l btn-sm" id="tq">Quitter</button>${n ? `<button class="btn btn-s btn-sm" id="tp">Précédent</button>` : ""}<button class="btn btn-p btn-sm" id="tn">${n === TOUR.length - 1 ? "Terminer" : "Suivant"}</button></div>`;
      document.body.append(hole, c);
      const cw = c.offsetWidth, ch = c.offsetHeight; let top = r.bottom + 16; if (top + ch > innerHeight - 10) top = Math.max(10, r.top - ch - 16); let left = Math.min(innerWidth - cw - 16, Math.max(16, r.left));
      if (r.right < 360 && innerWidth > 700) { left = r.right + 20; top = Math.min(innerHeight - ch - 16, Math.max(16, r.top)); }
      c.style.top = top + "px"; c.style.left = left + "px";
      $("#tn", c).onclick = () => tour(n + 1); $("#tq", c).onclick = () => tour(99); const tp = $("#tp", c); if (tp) tp.onclick = () => tour(n - 1); $("#tn", c).focus();
    }, 260);
  }
  E.tour = tour;
  document.addEventListener("keydown", e => { if (e.key === "Escape") $$(".tour-hole,.tour-card,.pop").forEach(x => x.remove()); });


  function intro() {
    const d = document.createElement("div"); d.className = "intro"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Bienvenue");
    d.innerHTML = `<div class="rise intro-brand"><img src="${window.HR_MARK || ""}" alt="" width="44" height="44"><span><b>Brainstore</b> Administration</span></div>
      <h1><span class="word" style="animation-delay:.08s">Les accès.</span> <span class="word" style="animation-delay:.22s;color:var(--fg)">La sécurité.</span><br><span class="word" style="animation-delay:.36s">Sous contrôle.</span></h1>
      <p class="rise" style="animation-delay:.5s">${SCREENS.length} écrans pour administrer toute la plateforme : utilisateurs, droits, modules, sauvegardes, messagerie, audit et réplication.</p>
      <div class="btns rise" style="animation-delay:.62s"><button class="btn btn-p" id="i-tour">${ic("spark")}Commencer la visite</button><button class="btn btn-o" id="i-open">Ouvrir l'application ${ic("chev")}</button></div>
      <div class="intro-stats rise" style="animation-delay:.76s"><div><b>${db.users.length}</b><span>comptes</span></div><div><b>${db.profils.length}</b><span>profils</span></div><div><b>${Object.values(db.functions).reduce((a, m) => a + Object.values(m).reduce((b, p) => b + p.length, 0), 0)}</b><span>privilèges au catalogue</span></div><div><b>⌘K</b><span>pour tout trouver</span></div></div>`;
    document.body.appendChild(d);
    const close = t => { d.classList.add("out"); setTimeout(() => d.remove(), 600); if (t) setTimeout(() => tour(0), 450); };
    $("#i-tour", d).onclick = () => close(true); $("#i-open", d).onclick = () => close(false); $("#i-open", d).focus();
  }

  function boot() {
    root.innerHTML = `${window.HR_FOCUS ? `<div class="focus-banner">${ic("book").replace("<svg", '<svg style="width:14px;height:14px"')}Écran isolé de la build reference · <a href="../../index.html#${window.HR_FOCUS}">Ouvrir dans l'application complète</a></div>` : ""}<div class="app"><aside class="side" id="side" aria-label="Navigation"></aside><div class="col"><header class="top" id="top"></header><main class="main" id="main"></main></div><div class="side-scrim" id="sscrim"></div></div>`;
    window.addEventListener("resize", () => { const a = $(".app"); if (a) a.classList.toggle("mini", SB.mini && !isMobile()); });
    const h = window.HR_FOCUS || location.hash.slice(1);
    go(h || "tableau-de-bord"); lockTick();
    if (window.HR_FOCUS) { setTimeout(() => { const s = E.cur; if (window.HR_FOCUS_OPEN === "form" && s.fields) form(s, null); if (window.HR_FOCUS_OPEN === "spec") spec(s); }, 200); }
    else if (!h) intro();
    window.addEventListener("hashchange", () => { const k = location.hash.slice(1); const cur = E.cur.id === "rh-dossier" ? "dossier-" + E.dossierId : E.cur.id; if (k && k !== cur) go(k); });
  }
  boot();
})();
