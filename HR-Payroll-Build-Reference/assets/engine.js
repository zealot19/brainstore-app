/* ============================================================
   G-HR & Payroll — prototype engine (no backend, in-memory)
   ============================================================ */
(function () {
  "use strict";
  const SCREENS = window.HR_SCREENS, MENUS = window.HR_MENUS, MOIS = window.HR_MOIS;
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

  /* ---------------- state ---------------- */
  const db = window.HR_SEED();
  db.attributions = [
    { id: "at1", matricule: db.personnel[0].matricule, code: "INDLOG", montant: 150000, kind: "Permanent", period: "" },
    { id: "at2", matricule: db.personnel[1].matricule, code: "INDLOG", montant: 90000, kind: "Permanent", period: "" },
    { id: "at3", matricule: db.personnel[3].matricule, code: "PREND", montant: 25000, kind: "Variable", period: "2026-11" },
    { id: "at4", matricule: db.personnel[5].matricule, code: "HS", montant: 18500, kind: "Variable", period: "2026-11" },
    { id: "at5", matricule: db.personnel[6].matricule, code: "PASSID", montant: 10000, kind: "Permanent", period: "" }
  ];
  const E = window.HRE = { db, view: {}, cur: null, period: { m: 11, y: 2026 } };
  const V = id => E.view[id] || (E.view[id] = { q: "", filter: "", sort: null, page: 1, sel: new Set(), per: 10 });
  const person = m => db.personnel.find(p => p.matricule === m);
  const pname = m => { const p = person(m); return p ? p.nom + " " + p.prenom : m || "—"; };
  const contractOf = m => db.contrats.find(c => c.matricule === m && c.statut !== "Arrêté") || db.contrats.find(c => c.matricule === m);
  const posteL = c => (db.postes.find(p => p.code === c) || {}).libelle || c || "—";
  const agL = c => (db.agences.find(a => a.code === c) || {}).nom || c || "—";
  const log = (r, txt) => { (r._log = r._log || []).unshift({ t: new Date().toLocaleString("fr-FR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }), u: "Admin", txt }); };
  db.personnel.concat(db.contrats).forEach(r => r._log = [{ t: "02 janv. 09:12", u: "Admin", txt: "Créé" }]);

  /* ============================================================
     PAYROLL ENGINE
     ============================================================ */
  const scale = (code, x, mode) => {
    const b = db.baremes.find(b => b.code === code); if (!b) return 0;
    if (mode === "fixed" || b.tranches.every(t => !+t.coef)) { const t = b.tranches.find(t => x >= t.de && x <= t.a); return t ? +t.indice : 0; }
    let s = 0; for (const t of b.tranches) { const lo = Math.max(0, t.de - (t.de > 0 ? 1 : 0)); if (x > lo) s += (Math.min(x, t.a) - lo) * t.coef / 100; } return s;
  };
  E.scale = scale;
  const seniority = (c, y, m) => { const d = new Date(c.dateEmbauche || c.debut); return Math.max(0, (y - d.getFullYear()) + (m - 1 - d.getMonth()) / 12); };
  const overlapDays = (a, b, y, m) => { const s = new Date(Math.max(Date.parse(a), Date.UTC(y, m - 1, 1))), e = new Date(Math.min(Date.parse(b), Date.UTC(y, m, 0))); return e < s ? 0 : Math.round((e - s) / 864e5) + 1; };
  const AV = code => db.avantages.find(a => a.code === code) || { code, libelle: code, prorata: "Non", imposable: "Oui" };
  const inBase = (base, code) => ((db.assiettes.find(a => a.code === base) || {}).avantages || []).includes(code);

  E.calc = function (c, y, m) {
    const per = pkey(y, m), p = person(c.matricule) || {};
    let unpaid = 0;
    db.absences.filter(a => a.matricule === c.matricule && a.statut === "Validée" && a.paye === "Non").forEach(a => unpaid += overlapDays(a.debut, a.fin, y, m));
    db.suspensions.filter(s => s.matricule === c.matricule && s.statut === "En cours" && MOIS.indexOf(s.mois) + 1 === m && +s.annee === y).forEach(s => unpaid += +s.jours);
    unpaid = Math.min(30, unpaid);
    const ratio = (30 - unpaid) / 30;
    const gains = [];
    gains.push({ code: "SALBASE", label: "Salaire de base", base: c.salaireBase, rate: (30 - unpaid) + " j", amt: Math.round(c.salaireBase * ratio) });
    const anc = seniority(c, y, m);
    if (anc >= 2) { const t = 4 + Math.floor((anc - 2) / 2) * 2; gains.push({ code: "PRMANC", label: "Prime d'ancienneté", base: c.salaireBase, rate: t + " %", amt: Math.round(c.salaireBase * t / 100 * ratio) }); }
    const pushAv = (code, amt, note) => { const a = AV(code); const v = a.prorata === "Oui" ? Math.round(amt * ratio) : Math.round(amt); if (v) gains.push({ code, label: a.libelle + (note ? " " + note : ""), base: "", rate: "", amt: v }); };
    (c.avantages || []).forEach(a => pushAv(a.code, +a.montant));
    db.attributions.filter(a => a.matricule === c.matricule && (a.kind === "Permanent" || a.period === per)).forEach(a => pushAv(a.code, +a.montant));
    db.conges.filter(l => l.matricule === c.matricule && ["Validé", "Payé"].includes(l.statut) && l.mode === "Élément de salaire" && MOIS.indexOf(l.mois) + 1 === m && +l.annee === y).forEach(l => pushAv("CONGE", E.leaveAlloc(l)));
    db.missions.filter(l => l.matricule === c.matricule && ["Validée", "Payée"].includes(l.statut) && l.mode === "Élément de salaire" && MOIS.indexOf(l.mois) + 1 === m && +l.annee === y).forEach(l => pushAv("MISSION", +l.frais));
    if (m === 12 && db.params.mois13 === "Oui") pushAv("MOIS13", c.salaireBase);
    const brut = gains.reduce((s, g) => s + g.amt, 0);
    const sumB = b => gains.filter(g => inBase(b, g.code)).reduce((s, g) => s + g.amt, 0);
    const salCnps = Math.min(sumB("SALCNPS"), +db.params.plafond || 750000);
    const salImp = sumB("SALIMP");
    const ded = [], chg = [];
    const cnpsSal = Math.round(salCnps * 0.042);
    ded.push({ code: "CNPS", label: "CNPS — Pension vieillesse", base: salCnps, rate: "4,2 %", amt: cnpsSal });
    let irpp = 0;
    if (brut >= 62000) { const net = salImp * 12 * 0.7 - cnpsSal * 12 - 500000; irpp = Math.round(scale("IRPP", Math.max(0, net)) / 12); }
    ded.push({ code: "IRPP", label: "IRPP", base: salImp, rate: "barème", amt: irpp });
    ded.push({ code: "CAC", label: "Centimes additionnels communaux", base: irpp, rate: "10 %", amt: Math.round(irpp * 0.1) });
    ded.push({ code: "CFC", label: "Crédit foncier (salarial)", base: brut, rate: "1 %", amt: Math.round(brut * 0.01) });
    ded.push({ code: "RAV", label: "Redevance audiovisuelle", base: brut, rate: "barème", amt: scale("RAV", brut, "fixed") });
    ded.push({ code: "TDL", label: "Taxe de développement local", base: c.salaireBase, rate: "barème", amt: scale("TDL", c.salaireBase, "fixed") });
    const loans = [];
    db.prets.filter(l => l.matricule === c.matricule && l.statut === "Validé").forEach(l => {
      const start = pkey(+l.anneeDebut, MOIS.indexOf(l.moisDebut) + 1); if (start > per) return;
      const reste = Math.round(l.montant * (1 + (+l.interet || 0) / 100)) - (l.rembourse || 0); if (reste <= 0) return;
      const v = Math.min(reste, +l.mensualite); loans.push({ id: l.id, amt: v }); ded.push({ code: "PRET", label: "Remboursement " + ({ ACPTE: "acompte", CREDIT: "crédit", RATION: "ration", LOYER: "loyer" }[l.motif] || "prêt"), base: "", rate: "", amt: v });
    });
    const D = ded.filter(d => d.amt).reduce((s, d) => s + d.amt, 0);
    chg.push({ code: "CNPS", label: "CNPS — Pension vieillesse", base: salCnps, rate: "4,2 %", amt: Math.round(salCnps * 0.042) });
    chg.push({ code: "CNPSPF", label: "CNPS — Prestations familiales", base: salCnps, rate: "7 %", amt: Math.round(salCnps * 0.07) });
    chg.push({ code: "CNPSAT", label: "CNPS — Accidents du travail", base: salCnps, rate: "1,75 %", amt: Math.round(salCnps * 0.0175) });
    chg.push({ code: "CFC", label: "Crédit foncier (patronal)", base: brut, rate: "1,5 %", amt: Math.round(brut * 0.015) });
    chg.push({ code: "FNE", label: "Fonds national de l'emploi", base: brut, rate: "1 %", amt: Math.round(brut * 0.01) });
    const C = chg.reduce((s, d) => s + d.amt, 0);
    const avs = brut - gains[0].amt;
    return { matricule: c.matricule, contrat: c.id, poste: c.poste, agence: c.agence, mode: c.mode, typeContrat: c.type, grade: c.grade, base: gains[0].amt, avantages: avs, brut, retenues: D, charges: C, net: brut - D, gains, ded: ded.filter(d => d.amt), chg, loans, salCnps, salImp, irpp, jours: 30 - unpaid, anc };
  };
  E.leaveAlloc = l => { const c = contractOf(l.matricule); if (!c) return 0; const base = c.salaireBase + (c.avantages || []).filter(a => inBase("SALCONGE", a.code)).reduce((s, a) => s + +a.montant, 0); return Math.round(base / 26 * (+l.jours || 0) * (+c.allocation || 100) / 100); };
  E.workDays = (a, b) => { if (!a || !b) return 0; let n = 0; const s = new Date(a + "T00:00:00"), e = new Date(b + "T00:00:00"); for (let d = new Date(s); d <= e; d.setDate(d.getDate() + 1)) { const iso = d.toISOString().slice(0, 10); if (d.getDay() === 0) continue; if (db.journo.some(j => iso >= j.debut && iso <= j.fin)) continue; n++; } return n; };
  E.simulate = (y, m, filter) => {
    const per = pkey(y, m); let n = 0;
    db.salaires = db.salaires.filter(s => !(s.period === per && s.statut === "Simulé" && (!filter || filter(s))));
    db.contrats.filter(c => c.statut === "En cours" && (!c.fin || c.fin >= per + "-01") && c.debut <= per + "-31").forEach(c => {
      if (db.salaires.some(s => s.period === per && s.contrat === c.id)) return;
      const r = E.calc(c, y, m); if (filter && !filter(r)) return;
      db.salaires.push(Object.assign(r, { id: uid("sl"), period: per, statut: "Simulé", regle: "Non" })); n++;
    });
    return n;
  };
  // history: Jan → Oct closed, Nov simulated (partly validated)
  (function boot() {
    // realistic history: staggered 2026 hires + seasonal variable pay (overtime, bonuses)
    db.contrats.slice(38, 46).forEach((c, i) => { c.dateEmbauche = c.debut = pkey(2026, i + 2) + "-01"; });
    let sd = 11; const r = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    const season = [0.6, 0.5, 0.9, 1.8, 1.7, 0.8, 1.0, 1.2, 0.9, 1.1, 1.0, 2.0];
    for (let m = 1; m <= 10; m++) db.contrats.forEach((c, i) => { if (r() < 0.45) db.attributions.push({ id: uid("at"), matricule: c.matricule, code: r() < 0.6 ? "HS" : "PREND", montant: Math.round(c.salaireBase * (0.05 + r() * 0.15) * season[m - 1] / 500) * 500, kind: "Variable", period: pkey(2026, m) }); });
    for (let m = 1; m <= 10; m++) {
      E.simulate(2026, m); db.salaires.filter(s => s.period === pkey(2026, m)).forEach(s => { s.statut = "Clôturé"; s.regle = "Oui"; });
      db.cloture[pkey(2026, m)] = true;
      const tot = db.salaires.filter(s => s.period === pkey(2026, m)).reduce((a, s) => a + s.net, 0);
      db.paiements.push({ id: uid("py"), typeDepense: "Rémunération des salaires", mode: "Virement bancaire", tresor: "BANQUE001", beneficiaire: "Groupe", personnel: "", partenaire: "", piece: "VIR-2026-" + String(m).padStart(3, "0"), date: pkey(2026, m) + "-28", montant: tot, commentaires: "Salaires " + MOIS[m - 1] + " 2026", statut: "Validé", period: pkey(2026, m) });
    }
    db.paiements.push({ id: uid("py"), typeDepense: "Frais de mission", mode: "Paiement espèce", tresor: "CAISSE001", beneficiaire: "Personnel", personnel: db.missions[2].matricule, partenaire: "", piece: "PC-0412", date: "2026-10-08", montant: 90000, commentaires: "OM-2026-038", statut: "Validé" });
    db.paiements.push({ id: uid("py"), typeDepense: "Cotisations CNPS", mode: "Virement bancaire", tresor: "BANQUE001", beneficiaire: "Partenaire", personnel: "", partenaire: "CNPS", piece: "VIR-CNPS-10", date: "2026-11-14", montant: 4865200, commentaires: "Cotisations octobre 2026", statut: "Brouillon" });
    db.paiements.push({ id: uid("py"), typeDepense: "Prêts / avances sur salaire", mode: "Paiement espèce", tresor: "CAISSE001", beneficiaire: "Personnel", personnel: db.prets[0].matricule, partenaire: "", piece: "PC-0431", date: "2026-10-01", montant: 40000, commentaires: "Acompte", statut: "Validé" });
    E.simulate(2026, 11);
    db.salaires.filter(s => s.period === "2026-11").slice(0, 14).forEach(s => s.statut = "Validé");
  })();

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
  const opts = f => { let o = typeof f.options === "function" ? f.options(db) : f.options || []; return o.map(x => Array.isArray(x) ? x : [x, x]); };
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

  const MENU_IC = { dash: "grid", conf: "sliders", rh: "users", paie: "cash", rap: "doc" };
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
      <div class="side-mod"><span>Module</span><b>G-HR &amp; Payroll</b></div>
      <button class="side-search" id="b-pal" title="Rechercher (⌘K)">${ic("search")}<span>Rechercher</span><kbd class="kbd">⌘K</kbd></button>
      <nav class="side-nav" aria-label="Menus">${MENUS.map(m => {
        const subs = SCREENS.filter(x => x.menu === m.id && !x.hidden), single = subs.length === 1, on = m.id === s.menu, exp = !!SB.exp[m.id];
        return `<div class="sg ${on ? "on" : ""} ${exp ? "exp" : ""}"><button class="sg-h ${single && on ? "cur" : ""}" ${single ? `data-go="${subs[0].id}"` : `data-exp="${m.id}" aria-expanded="${exp}"`} title="${esc(m.label)}">${ic(MENU_IC[m.id])}<span>${esc(m.label)}</span>${m.id === "rh" ? `<em class="badge num">${db.contrats.filter(c => c.statut === "En cours").length}</em>` : ""}${single ? "" : `<i class="sg-c">${ic("chev")}</i>`}</button>
        ${single ? "" : `<div class="sg-l"><div>${subs.map(x => `<button class="si ${x.id === curId ? "on" : ""}" data-go="${x.id}" ${x.id === curId ? 'aria-current="page"' : ""}>${esc(x.title)}</button>`).join("")}</div></div>`}</div>`;
      }).join("")}</nav>
      <div class="side-foot"><span class="avatar">AD</span><div class="sf-t"><b>Admin</b><span>Administrateur · Douala</span></div><button class="icon-btn" id="b-mini" title="${SB.mini ? "Déployer" : "Réduire"} la barre latérale" aria-label="Réduire la barre latérale">${ic(SB.mini ? "dright" : "dleft")}</button></div>`;
    $("#top").innerHTML = `<div class="top-in">
      <button class="icon-btn" id="b-menu" aria-label="Menu">${ic("list")}</button>
      <nav class="crumb" aria-label="Fil d'Ariane"><button data-go="${SCREENS.find(x => x.menu === s.menu && !x.hidden).id}">${esc(menu.label)}</button>${s.menu !== "dash" ? `${ic("chev")}<b>${esc(s.id === "rh-dossier" ? "Dossier salarié" : s.title)}</b>` : ""}</nav>
      <div class="top-sp"></div>
      <button class="icon-btn show-m" id="b-pal2" aria-label="Rechercher">${ic("search")}</button>
      <button class="icon-btn" id="b-tour" title="Visite guidée" aria-label="Visite guidée">${ic("spark")}</button>
      <button class="icon-btn" id="b-theme" title="Thème" aria-label="Changer de thème">${ic(theme.get() === "dark" ? "sun" : "moon")}</button>
      <button class="spec-btn" id="b-spec" title="Référence de construction de cet écran">${ic("book")}<span>Spec</span></button></div>`;
    $$("[data-go]", app).forEach(b => b.onclick = () => go(b.dataset.go));
    $$("[data-exp]", app).forEach(b => b.onclick = () => { const id = b.dataset.exp; if (SB.mini && !isMobile()) return go(SCREENS.find(x => x.menu === id && !x.hidden).id); SB.exp[id] = !SB.exp[id]; b.parentNode.classList.toggle("exp", SB.exp[id]); b.setAttribute("aria-expanded", SB.exp[id]); });
    $("#b-pal").onclick = $("#b-pal2").onclick = palette; $("#b-tour").onclick = () => tour(0); $("#b-theme").onclick = () => theme.toggle(); $("#b-spec").onclick = () => spec(E.cur);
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
    const R = { dashboard, settings, dossier, attrib, payroll, report }[s.kind] || crud;
    main.innerHTML = `<div class="page">${R === crud || s.kind === "report" || s.kind === "attrib" || s.kind === "payroll" || s.kind === "settings" ? header(s) : ""}<div id="body"></div></div>`;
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
    $("#ph-act").innerHTML = (s.toolbar || []).map(t => `<button class="btn btn-s" data-tb="${t.id}">${ic(t.icon)}${esc(t.label)}</button>`).join("") + `<button class="btn btn-p" id="b-new" data-tour="new">${ic("plus")}Nouveau</button>`;
    $("#b-new").onclick = () => form(s, null);
    $$("[data-tb]").forEach(b => b.onclick = () => RUN[(s.toolbar.find(t => t.id === b.dataset.tb)).run](s));
    const fk = s.filter || s.status;
    const fvals = s.filter ? s.filter.values : s.status ? Object.keys(s.status.map) : null;
    body.innerHTML = `<section class="card" aria-label="${esc(s.title)}">
      <div class="tb"><label class="search">${ic("search")}<input id="q" placeholder="Rechercher" value="${esc(v.q)}" aria-label="Rechercher"></label>
      ${fvals ? `<div class="seg" role="tablist" aria-label="Filtre">${["", ...fvals].map(x => `<button class="${v.filter === x ? "on" : ""}" data-f="${esc(x)}">${x ? esc(x) + ` <span class="tiny num">${db[s.coll].filter(r => String(r[fk.k]) === x).length}</span>` : "Tout"}</button>`).join("")}</div>` : ""}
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
    const nd = s.noDelete && s.noDelete(r);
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
  const EFFECT = {
    applyPromo(r) { const c = contractOf(r.matricule); if (!c) return; r._prev = { poste: c.poste, grade: c.grade, categorie: c.categorie, salaireBase: c.salaireBase, planning: c.planning }; Object.assign(c, { poste: r.poste, grade: r.grade, categorie: r.categorie, salaireBase: +r.salaireBase, planning: r.planning }); log(c, `${r.type} appliquée : ${posteL(r.poste)}, ${money(r.salaireBase)} XAF`); },
    revertPromo(r) { const c = contractOf(r.matricule); if (c && r._prev) { Object.assign(c, r._prev); log(c, r.type + " invalidée"); } },
    applyTransfer(r) { const c = contractOf(r.matricule); if (!c) return; r._prev = { agence: c.agence, departement: c.departement }; Object.assign(c, { agence: r.agence, departement: r.departement }); log(c, `${r.type} vers ${agL(r.agence)}`); },
    revertTransfer(r) { const c = contractOf(r.matricule); if (c && r._prev) Object.assign(c, r._prev); },
    payMission(r) { if (r.mode !== "Élément de salaire") db.paiements.unshift({ id: uid("py"), typeDepense: "Frais de mission", mode: r.mode, tresor: r.caisse || r.banque || "CAISSE001", beneficiaire: "Personnel", personnel: r.matricule, partenaire: "", piece: r.ordre, date: TODAY, montant: +r.frais, commentaires: r.motif, statut: "Brouillon" }); },
    settleLoan(r) { r.rembourse = Math.round(r.montant * (1 + (+r.interet || 0) / 100)); }
  };

  /* ---------------- detail sheet ---------------- */
  function fieldVal(f, r) {
    const v = r[f.k];
    if (f.type === "money") return v === "" || v == null ? "—" : money(v) + " XAF";
    if (f.type === "date") return fdate(v);
    if (f.type === "chips") return (v || []).map(x => `<span class="chip">${esc(x)}</span>`).join(" ") || "—";
    if (f.type === "lines") return (v || []).map(x => `<span class="chip">${esc(optLabel(f, x.code))} · ${money(x.montant)}</span>`).join(" ") || "—";
    if (f.type === "code") return `<pre class="code">${esc(v)}</pre>`;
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
      <div class="sh-f"><button class="btn btn-l" id="d-del" ${s.noDelete && s.noDelete(r) ? "disabled" : ""}>${ic("trash")}Supprimer</button><div class="sp"></div>${wf.map(w => `<button class="btn ${w.primary ? "btn-p" : "btn-o"}" data-w="${w.id}">${ic(w.icon)}${esc(w.label)}</button>`).join("")}<button class="btn ${wf.some(w => w.primary) ? "btn-s" : "btn-p"}" id="d-ed">${ic("edit")}Modifier</button></div></div>`);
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
        case "select": inp = `<select class="in ${er ? "err" : ""}" id="${id}" data-k="${f.k}">${opts(f).map(o => `<option value="${esc(o[0])}" ${String(o[0]) === String(v) ? "selected" : ""}>${esc(o[1])}</option>`).join("")}</select>`; break;
        case "seg": inp = `<div class="seg" style="height:42px;align-items:center;padding:3px" id="${id}">${opts(f).map(o => `<button type="button" style="flex:1;height:100%" class="${String(o[0]) === String(v) ? "on" : ""}" data-seg="${f.k}" data-v="${esc(o[0])}">${esc(o[1])}</button>`).join("")}</div>`; break;
        case "toggle": inp = `<label class="tg" for="${id}"><span>${v === "Oui" ? "Oui" : "Non"}</span><input type="checkbox" class="sw" id="${id}" data-tg="${f.k}" ${v === "Oui" ? "checked" : ""}></label>`; break;
        case "textarea": inp = `<textarea class="in" id="${id}" data-k="${f.k}">${esc(v)}</textarea>`; break;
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
      $$("[data-k]", F).forEach(i => { const f = s.fields.find(x => x.k === i.dataset.k); const h = () => { r[i.dataset.k] = f && (f.type === "money" || f.type === "number") ? (i.value === "" ? "" : num(i.value)) : f && f.upper ? i.value.toUpperCase() : i.value; delete errs[i.dataset.k]; }; i.addEventListener("input", h); i.addEventListener("change", () => { h(); const before = JSON.stringify(r); derive(i.dataset.k); if (i.tagName === "SELECT" || before !== JSON.stringify(r) || s.calcBox || s.fields.some(x => x.show)) { const ae = document.activeElement && document.activeElement.id; paint(); const n = ae && $("#" + ae, F); n && n.focus(); } }); });
      $$("[data-seg]", F).forEach(b => b.onclick = () => { r[b.dataset.seg] = b.dataset.v; derive(b.dataset.seg); paint(); });
      $$("[data-tg]", F).forEach(t => t.onchange = () => { r[t.dataset.tg] = t.checked ? "Oui" : "Non"; paint(); });
      $$("[data-chip]", F).forEach(b => b.onclick = () => { const a = r[b.dataset.chip] = r[b.dataset.chip] || []; const i = a.indexOf(b.dataset.v); i < 0 ? a.push(b.dataset.v) : a.splice(i, 1); b.classList.toggle("on"); });
      $$("[data-addline]", F).forEach(b => b.onclick = () => { const f = s.fields.find(x => x.k === b.dataset.addline); (r[f.k] = r[f.k] || []).push({ code: opts(f)[0][0], montant: 0 }); paint(); });
      $$("[data-rmline]", F).forEach(b => b.onclick = () => { r.avantages.splice(+b.dataset.rmline, 1); paint(); });
      $$("[data-line]", F).forEach(i => i.onchange = () => { r.avantages[+i.dataset.line][i.dataset.lk] = i.dataset.lk === "montant" ? num(i.value) : i.value; paint(); });
      $$("[data-step]", F).forEach(d => d.onclick = () => { if (+d.dataset.step < step || validate()) { step = +d.dataset.step; paint(); } });
      $("#f-x", F).onclick = $("#f-cancel", F).onclick = m._close;
      const nx = $("#f-next", F); if (nx) nx.onclick = () => { if (validate()) { step++; paint(); } };
      const pv = $("#f-prev", F); if (pv) pv.onclick = () => { step--; paint(); };
      $("#f-act", F).onclick = e => popMenu(e.currentTarget, [
        { h: "Actions du formulaire" },
        { label: "Remplir avec un exemple", icon: "wand", run: () => { s.fields.forEach(f => { if ((r[f.k] === "" || r[f.k] == null) && SAMPLE[f.k]) r[f.k] = SAMPLE[f.k]; if ((r[f.k] === "" || r[f.k] == null) && f.type === "date") r[f.k] = TODAY; if ((r[f.k] === "" || r[f.k] == null) && f.type === "money") r[f.k] = 50000; if ((r[f.k] === "" || r[f.k] == null) && f.type === "number") r[f.k] = 1; if ((r[f.k] === "" || r[f.k] == null) && f.req) r[f.k] = SAMPLE[f.k] || "Exemple"; }); ["debut", "fin", "matricule", "montant", "poste"].forEach(derive); errs = {}; paint(); } },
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
      m._close(); E.toast(isNew ? "Créé · " + rowLabel(s, r) : "Enregistré", "check");
      if (E.cur === s) { V(s.id).page = 1; if (isNew) { V(s.id).filter = ""; V(s.id).q = ""; crud(s, $("#body")); } table(s, isNew ? r.id : rec.id); } else render();
    };
    paint(); setTimeout(() => { const f = $("input.in,select.in", F); f && f.focus(); }, 60);
  }
  E.form = (id, rec, preset) => form(byId[id], rec, preset);

  /* calc boxes */
  E.leaveInfo = r => { const c = contractOf(r.matricule); if (!c) return [["Sélectionnez une personne", ""]]; const anc = seniority(c, 2026, 11); const droit = Math.round((+c.droitConge || 1.5) * 12 + scale("CONGE", anc, "fixed")); const pris = db.conges.filter(l => l.matricule === r.matricule && l.id !== r.id && ["Validé", "Payé"].includes(l.statut) && l.type === "Congé annuel").reduce((s, l) => s + +l.jours, 0); return [["Droit annuel", droit + " j"], ["Déjà pris", pris + " j"], ["Solde", (droit - pris) + " j"], ["Jours ouvrables demandés", (r.jours || 0) + " j"], ["Allocation estimée", E.leaveAlloc(r)]]; };
  E.absenceInfo = r => { const c = contractOf(r.matricule); if (!c) return [["Sélectionnez une personne", ""]]; const ret = r.paye === "Non" ? Math.round(c.salaireBase / 30 * (+r.jours || 0)) : 0; return [["Salaire de base", c.salaireBase], ["Retenue au bulletin", ret], ["Impact congé", r.conge === "Oui" ? (r.jours || 0) + " j déduits" : "Aucun"]]; };
  E.loanInfo = r => { const tot = Math.round((+r.montant || 0) * (1 + (+r.interet || 0) / 100)); const c = contractOf(r.matricule); const q = c ? Math.round(c.salaireBase / 3) : 0; return [["Total à rembourser", tot], ["Mensualité", +r.mensualite || 0], ["Quotité cessible (1/3 base)", q], ["Contrôle", c && +r.mensualite > q ? "Mensualité trop élevée" : "Conforme"]]; };
  E.promoInfo = r => { const c = contractOf(r.matricule); if (!c) return [["Sélectionnez une personne", ""]]; const d = (+r.salaireBase || 0) - c.salaireBase; return [["Poste actuel", posteL(c.poste)], ["Salaire actuel", c.salaireBase], ["Nouveau salaire", +r.salaireBase || 0], ["Écart", (d >= 0 ? "+" : "−") + money(Math.abs(d)) + " XAF (" + (c.salaireBase ? (d / c.salaireBase * 100).toFixed(1).replace(".", ",") : 0) + " %)"]]; };

  /* ============================================================
     ROW-ACTION RUNNERS
     ============================================================ */
  const RUN = {
    dossier: (s, r) => go("dossier-" + r.matricule),
    newContrat: (s, r) => { go("rh-personnel-employe"); setTimeout(() => E.form("rh-personnel-employe", null, { matricule: r.matricule }), 50); },
    attach: (s, r) => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Pièce jointe</div><h2 class="sh-t">Joindre un document</h2><div class="sh-s">${esc(rowLabel(s, r))}</div></div></div><div class="sh-b"><label class="rep-empty" style="min-height:160px;cursor:pointer" for="up"><div>${ic("clip")}<div style="margin-top:8px"><b>Déposez un fichier</b><br><span class="tiny">PDF, JPG, PNG · 10 Mo max · stocké sur S3</span></div></div></label><input type="file" id="up" hidden><div class="f" style="margin-top:12px"><label for="up-t">Type de document</label><select class="in" id="up-t"><option>Contrat signé</option><option>CNI</option><option>Diplôme</option><option>Certificat médical</option><option>Autre</option></select></div></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Joindre</button></div></div>`); $("#c", m).onclick = m._close; $("#up", m).onchange = e => { const f = e.target.files[0]; if (f) $("label.rep-empty b", m).textContent = f.name; }; $("#o", m).onclick = () => { const p = person(r.matricule); const n = ($("#up", m).files[0] || {}).name || $("#up-t", m).value + ".pdf"; if (p) p.documents.unshift({ nom: n, type: $("#up-t", m).value, date: TODAY }); log(r, "Document joint : " + n); m._close(); E.toast("Document joint", "clip"); }; },
    history: (s, r) => go("dossier-" + r.matricule),
    attestation: (s, r) => r.statut !== "Terminé" ? E.alert({ title: "Attestation indisponible", text: "L'attestation n'est disponible qu'au statut « Terminé ».", ok: "Compris", cancel: "" }) : paper(`<div class="ph2"><div><h2>Attestation de stage</h2><div style="color:#666">${esc(db.company.nom)} · ${esc(db.company.ville)}</div></div><div style="text-align:right">N° ATT-${esc(r.matricule)}</div></div><p style="font-size:14px;line-height:1.8;margin-top:24px">Nous soussignés, ${esc(db.company.nom)}, attestons que <b>${esc(r.nom)}</b>, étudiant(e) à ${esc(r.ecole)} (${esc(r.diplome)}, ${esc(r.filiere)}), a effectué un stage au sein de notre entreprise du <b>${fdate(r.debut)}</b> au <b>${fdate(r.fin)}</b>, sur le thème « ${esc(r.theme)} ».</p><p style="font-size:14px">En foi de quoi la présente attestation lui est délivrée pour servir et valoir ce que de droit.</p><p style="text-align:right;margin-top:40px">Fait à Douala, le ${fdate(TODAY)}<br><br><b>Le Directeur des Ressources Humaines</b></p>`, "Attestation"),
    ordre: (s, r) => paper(`<div class="ph2"><div><h2>Ordre de mission</h2><div style="color:#666">${esc(db.company.nom)}</div></div><div style="text-align:right;font-family:var(--mono)">${esc(r.ordre)}</div></div><div class="meta"><div><span>Bénéficiaire</span>${esc(pname(r.matricule))}</div><div><span>Matricule</span>${esc(r.matricule)}</div><div><span>Destination</span>${esc(r.lieu)}</div><div><span>Transport</span>${esc(r.transport || "—")}</div><div><span>Départ</span>${fdate(r.debut)}</div><div><span>Retour</span>${fdate(r.fin)}</div><div><span>Motif</span>${esc(r.motif)}</div><div><span>Frais alloués</span>${money(r.frais)} XAF</div></div><p style="margin-top:36px;display:flex;justify-content:space-between"><span>Le bénéficiaire</span><span>Le Directeur Général</span></p>`, "Ordre de mission"),
    voucher: (s, r) => paper(`<div class="ph2"><div><h2>${r.mode === "Paiement espèce" ? "Pièce de caisse" : "Ordre de virement"}</h2><div style="color:#666">${esc(db.company.nom)}</div></div><div style="text-align:right;font-family:var(--mono)">${esc(r.piece || "—")}</div></div><div class="meta"><div><span>Date</span>${fdate(r.date)}</div><div><span>Trésorerie</span>${esc((db.tresors.find(t => t.code === r.tresor) || {}).libelle || r.tresor)}</div><div><span>Type de dépense</span>${esc(r.typeDepense)}</div><div><span>Statut</span>${esc(r.statut)}</div></div><div class="net"><span>Montant</span><b>${money(r.montant)} XAF</b></div><p style="margin-top:36px;display:flex;justify-content:space-between"><span>Visa trésorerie</span><span>Visa DAF</span><span>Bénéficiaire</span></p>`, "Pièce"),
    schedule: (s, r) => { const tot = Math.round(r.montant * (1 + (+r.interet || 0) / 100)); let rest = tot, paid = r.rembourse || 0; const rows = []; let mi = MOIS.indexOf(r.moisDebut), y = +r.anneeDebut; for (let i = 0; i < +r.nbMois && rest > 0; i++) { const v = Math.min(rest, +r.mensualite); const st = paid >= v ? (paid -= v, "Retenue") : "Prévue"; rest -= v; rows.push(`<tr><td>${i + 1}</td><td>${MOIS[mi]} ${y}</td><td class="r">${money(v)}</td><td class="r">${money(rest)}</td><td>${st}</td></tr>`); mi++; if (mi > 11) { mi = 0; y++; } } paper(`<div class="ph2"><div><h2>Échéancier</h2><div style="color:#666">${esc(pname(r.matricule))} · ${esc(r.matricule)}</div></div><div style="text-align:right">Total dû<br><b>${money(tot)} XAF</b></div></div><table><thead><tr><th>#</th><th>Période</th><th class="r">Mensualité</th><th class="r">Reste après</th><th>État</th></tr></thead><tbody>${rows.join("")}</tbody></table>`, "Échéancier"); },
    horaires: (s, r) => {
      const days = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]; const h = JSON.parse(JSON.stringify(r.horaires || {}));
      const tot = () => days.reduce((a, d) => a + (h[d] || []).reduce((b, p) => { const m = /(\d\d)h(\d\d)-(\d\d)h(\d\d)/.exec(p || ""); if (!m) return b; let x = (+m[3] * 60 + +m[4]) - (+m[1] * 60 + +m[2]); if (x < 0) x += 1440; return b + x / 60; }, 0), 0);
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Emploi du temps · ${esc(r.code)}</div><h2 class="sh-t">Horaires de travail</h2><div class="sh-s" id="tot"></div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="week"><span></span>${[1, 2, 3, 4].map(i => `<span class="hd">Plage ${i}</span>`).join("")}${days.map(d => `<b style="font-weight:500">${d}</b>${[0, 1, 2, 3].map(i => `<input class="in num" data-d="${d}" data-i="${i}" placeholder="HHhMM-HHhMM" value="${esc((h[d] || [])[i] || "")}" aria-label="${d} plage ${i + 1}">`).join("")}`).join("")}</div></div><div class="sh-f"><button class="btn btn-s" id="cp">Copier lundi sur la semaine</button><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Enregistrer</button></div></div>`);
      const upd = () => { const t = tot(); $("#tot", m).innerHTML = `Total hebdomadaire : <b>${t.toFixed(1).replace(".", ",")} h</b>${Math.abs(t - r.heures) > .1 ? ` · différent des ${r.heures} h normales` : " · conforme"}`; };
      $$("[data-d]", m).forEach(i => i.oninput = () => { (h[i.dataset.d] = h[i.dataset.d] || ["", "", "", ""])[+i.dataset.i] = i.value; i.classList.toggle("err", !!i.value && !/^\d\dh\d\d-\d\dh\d\d$/.test(i.value)); upd(); });
      $("#cp", m).onclick = () => { ["Mardi", "Mercredi", "Jeudi", "Vendredi"].forEach(d => h[d] = h.Lundi.slice()); $$("[data-d]", m).forEach(i => i.value = (h[i.dataset.d] || [])[+i.dataset.i] || ""); upd(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close; $("#o", m).onclick = () => { if ($(".err", m)) return E.toast("Format attendu : 08h00-12h00", "x"); r.horaires = h; log(r, "Horaires modifiés"); m._close(); E.toast("Horaires enregistrés", "clock"); }; upd();
    },
    tranches: (s, r) => {
      let t = JSON.parse(JSON.stringify(r.tranches || []));
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Barème · ${esc(r.code)}</div><h2 class="sh-t">Plages de calcul</h2><div class="sh-s">${esc(r.libelle)}</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="tw"><table class="t" id="tt"></table></div><button class="btn btn-s btn-sm" id="add" style="margin-top:10px">${ic("plus")}Ajouter une plage</button>
        <div class="fcalc" style="margin-top:18px;align-items:center"><span>Tester avec un montant</span><input class="in num" id="tv" style="width:180px;height:36px" value="3500000" inputmode="numeric" aria-label="Montant test"><span>Résultat <b id="tr">—</b></span></div></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Enregistrer</button></div></div>`);
      const paint = () => { $("#tt", m).innerHTML = `<thead><tr><th>Plage 1 (de)</th><th>Plage 2 (à)</th><th>Coefficient %</th><th>Indice (fixe)</th><th></th></tr></thead><tbody>${t.map((x, i) => `<tr>${["de", "a", "coef", "indice"].map(k => `<td><input class="amt" data-i="${i}" data-k="${k}" value="${x[k] >= 999999999 ? "∞" : money(x[k])}" aria-label="${k}"></td>`).join("")}<td><button class="icon-btn" data-rm="${i}" aria-label="Supprimer">${ic("trash")}</button></td></tr>`).join("")}</tbody>`; $$("[data-k]", m).forEach(i => i.onchange = () => { t[+i.dataset.i][i.dataset.k] = i.value === "∞" ? 999999999 : +i.value.replace(/\D/g, ""); test(); }); $$("[data-rm]", m).forEach(b => b.onclick = () => { t.splice(+b.dataset.rm, 1); paint(); }); test(); };
      const test = () => { const save = r.tranches; r.tranches = t; const v = +$("#tv", m).value.replace(/\D/g, ""); const res = scale(r.code, v); r.tranches = save; $("#tr", m).textContent = money(res) + " XAF"; };
      $("#tv", m).oninput = test; $("#add", m).onclick = () => { const l = t[t.length - 1]; t.push({ de: l ? l.a + 1 : 0, a: 999999999, coef: 0, indice: 0 }); paint(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close; $("#o", m).onclick = () => { r.tranches = t; log(r, "Plages modifiées"); m._close(); E.toast("Barème enregistré", "sliders"); if (E.cur === s) table(s, r.id); }; paint();
    },
    testRule: (s, r) => {
      const c = db.contrats[0]; const sl = E.calc(c, 2026, 11);
      const p = Object.fromEntries((r.parametres || "").split(";").filter(Boolean).map(x => x.split("=")).map(([k, v]) => [k.trim(), +v]));
      let out; try { const fn = new Function("SALBASE", "SALBRUT", "SALIMP", "SALCNPS", "CNPS_SAL", "ANCIENNETE", "ENFANTS", "p", "bareme", r.source); out = money(fn(c.salaireBase, sl.brut, sl.salImp, sl.salCnps, Math.round(sl.salCnps * .042), sl.anc, 0, p, (code, x) => scale(code, x))) + " XAF"; } catch (e) { out = "Erreur : " + e.message; }
      E.alert({ title: "Test · " + r.code, text: `Contexte : ${pname(c.matricule)} — base ${money(c.salaireBase)}, brut ${money(sl.brut)}, ancienneté ${sl.anc.toFixed(1)} ans.\nRésultat : ${out}`, ok: "OK", cancel: "" });
    },
    genPayments: async () => {
      const per = pkey(E.period.y, E.period.m);
      const sl = db.salaires.filter(x => x.period === per && ["Validé", "Clôturé"].includes(x.statut) && x.regle !== "Oui");
      if (!sl.length) return E.alert({ title: "Rien à payer", text: `Aucun bulletin validé et non réglé pour ${MOIS[E.period.m - 1]} ${E.period.y}. Validez la paie dans Salaires.`, ok: "Compris", cancel: "" });
      const groups = {}; sl.forEach(x => { const k = x.mode === "Paiement espèce" ? "CAISSE001" : (contractOf(x.matricule) || {}).banque || "BANQUE001"; (groups[k] = groups[k] || []).push(x); });
      if (!await E.alert({ title: "Générer les paiements ?", text: `${sl.length} bulletins · ${Object.keys(groups).length} paiement(s) seront créés en brouillon (un par trésorerie).`, ok: "Générer" })) return;
      Object.entries(groups).forEach(([t, xs]) => { db.paiements.unshift({ id: uid("py"), typeDepense: "Rémunération des salaires", mode: t.startsWith("CAISSE") ? "Paiement espèce" : "Virement bancaire", tresor: t, beneficiaire: "Groupe", personnel: "", partenaire: "", piece: "", date: TODAY, montant: xs.reduce((a, x) => a + x.net, 0), commentaires: `Salaires ${MOIS[E.period.m - 1]} ${E.period.y} · ${xs.length} bulletins`, statut: "Brouillon", slips: xs.map(x => x.id) }); xs.forEach(x => x.regle = "En cours"); });
      E.toast(Object.keys(groups).length + " paiement(s) générés", "bolt"); if (E.cur.id === "paie-paiements") table(E.cur);
    }
  };
  E.RUN = RUN;
  function paper(inner, title) {
    const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="background:var(--fill)"><div class="sh-h"><div class="h"><div class="eyebrow">Aperçu</div><h2 class="sh-t">${esc(title)}</h2></div>${IN_FRAME ? "" : `<button class="btn btn-o btn-sm" id="pp">${ic("doc")}Imprimer</button>`}<button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="paper">${inner}</div></div></div>`);
    $("#x", m).onclick = m._close; const pp = $("#pp", m); if (pp) pp.onclick = () => window.print(); return m;
  }

  /* ============================================================
     DASHBOARD
     ============================================================ */
  function dashboard(s, body) {
    const per = pkey(E.period.y, E.period.m);
    const act = db.contrats.filter(c => c.statut === "En cours");
    const perm = act.filter(c => (db.typecont.find(t => t.code === c.type) || {}).type === "Permanent").length;
    const tmp = act.length - perm;
    const year = db.salaires.filter(x => x.period.startsWith("2026") && x.statut !== "Simulé");
    const masse = year.reduce((a, x) => a + x.brut, 0);
    const mois = db.salaires.filter(x => x.period === per).reduce((a, x) => a + x.net, 0);
    const series = Array.from({ length: 11 }, (_, i) => { const p = pkey(2026, i + 1); const xs = db.salaires.filter(x => x.period === p); return { m: MOIS[i].slice(0, 3), brut: xs.reduce((a, x) => a + x.brut, 0), net: xs.reduce((a, x) => a + x.net, 0), sim: xs.some(x => x.statut === "Simulé") }; });
    const parAg = db.agences.map(a => ({ n: a.nom, v: act.filter(c => c.agence === a.code).length })).sort((a, b) => b.v - a.v);
    const alerts = alertsOf();
    const hour = 9;
    body.innerHTML = `<header class="ph"><div class="ph-txt"><div class="eyebrow">Mercredi 18 novembre 2026</div><h1 class="h1">Bonjour, Admin.</h1><p class="sub">${act.length} contrats actifs · paie de ${MOIS[E.period.m - 1]} ${db.cloture[per] ? "clôturée" : "en préparation"} · ${alerts.length} alertes RH.</p></div>
      <div class="ph-act"><button class="btn btn-s" data-q="rh-personnel-employe">${ic("plus")}Nouveau contrat</button><button class="btn btn-s" data-q="rh-conges">${ic("cal")}Saisir un congé</button><button class="btn btn-p" data-go2="paie-salaires">${ic("bolt")}Préparer la paie</button></div></header>
      <div class="kpis" data-tour="kpis">
        ${[["Permanents", perm, "contrats CDI", "rh-personnel-employe"], ["Temporaires", tmp, "CDD, temporaires", "rh-personnel-employe"], ["Stagiaires", db.stagiaires.filter(x => x.statut === "En cours").length, "en cours", "rh-stagiaires"], ["Sous-traitants", db.exterieurs.filter(x => x.statut === "En cours").length, "personnel extérieur", "rh-personnel-exterieur"]].map(([l, v, d, g]) => `<button class="kpi" data-go2="${g}"><span class="kpi-l">${l}</span><span class="kpi-v">${v}</span><span class="kpi-d">${d}</span></button>`).join("")}
        <button class="kpi" data-go2="rap-fiche-paie"><span class="kpi-l">Masse salariale 2026</span><span class="kpi-v">${(masse / 1e6).toFixed(1).replace(".", ",")}<small>M XAF</small></span><span class="kpi-d">brut, bulletins validés</span></button>
        <button class="kpi dark" data-go2="paie-salaires"><span class="kpi-l">Net à payer · ${MOIS[E.period.m - 1]}</span><span class="kpi-v">${(mois / 1e6).toFixed(2).replace(".", ",")}<small>M XAF</small></span><span class="kpi-d">${db.salaires.filter(x => x.period === per).length} bulletins</span></button>
      </div>
      <div class="grid2" style="margin-bottom:16px">
        <section class="card"><div class="card-h"><h2 class="card-t">Évolution de la masse salariale</h2><div class="legend"><span><i style="background:var(--fg)"></i>Brut</span><span><i style="background:var(--fill3)"></i>Net</span></div></div><div class="card-b">${lineChart(series)}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Effectif par agence</h2><span class="tiny">${act.length} actifs</span></div><div class="card-b">${parAg.map(a => `<div class="hbar"><span>${esc(a.n)}</span><div class="tr"><i style="width:${Math.round(a.v / Math.max(1, parAg[0].v) * 100)}%"></i></div><span class="num r" style="text-align:right">${a.v}</span></div>`).join("")}</div></section>
      </div>
      <div class="grid2">
        <section class="card"><div class="card-h"><h2 class="card-t">Paiements</h2><button class="btn btn-l btn-sm" data-go2="paie-paiements">Tout voir ${ic("chev")}</button></div><div class="card-b" style="padding-top:8px"><div class="tw"><table class="t"><tbody>${db.paiements.slice().sort((a, b) => b.date.localeCompare(a.date)).slice(0, 7).map(p => `<tr><td class="num">${fdate(p.date)}</td><td class="wrap">${esc(p.typeDepense)}<div class="tiny">${esc(p.commentaires || "")}</div></td><td class="r num">${money(p.montant)}</td><td>${pill(p.statut, byId["paie-paiements"].status.map)}</td></tr>`).join("")}</tbody></table></div></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Alertes RH</h2><span class="tiny">${alerts.length}</span></div><div class="card-b alist" style="padding-top:6px">${alerts.slice(0, 7).map(a => `<div class="al"><span class="ic">${ic(a.icon)}</span><div class="tx"><b>${esc(a.t)}</b><span>${esc(a.d)}</span></div><button class="icon-btn" data-dos="${a.m}" aria-label="Ouvrir le dossier">${ic("chev")}</button></div>`).join("") || '<div class="empty">Aucune alerte</div>'}</div></section>
      </div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2));
    $$("[data-q]", body).forEach(b => b.onclick = () => { go(b.dataset.q); setTimeout(() => E.form(b.dataset.q), 50); });
    $$("[data-dos]", body).forEach(b => b.onclick = () => go("dossier-" + b.dataset.dos));
  }
  function alertsOf() {
    const out = [], t = Date.parse(TODAY), P = db.params, day = 864e5;
    db.contrats.filter(c => c.statut === "En cours" && c.fin).forEach(c => { const d = (Date.parse(c.fin) - t) / day; if (d >= 0 && d <= Math.max(P.nFinContrat, 240)) out.push({ icon: "flag", t: "Fin de contrat · " + pname(c.matricule), d: `${c.type} se termine le ${fdate(c.fin)}`, m: c.matricule, k: d }); });
    db.personnel.filter(p => p.statut === "Actif").forEach(p => { const b = new Date(p.dateNaissance + "T00:00:00"); const n = new Date(2026, b.getMonth(), b.getDate()); const d = (n - t) / day; if (d >= 0 && d <= 20) out.push({ icon: "cake", t: "Anniversaire · " + p.nom + " " + p.prenom, d: fdate(n.toISOString().slice(0, 10)), m: p.matricule, k: d }); const age = 2026 - b.getFullYear(); if (age >= P.ageRetraite - 1) out.push({ icon: "clock", t: "Départ à la retraite · " + p.nom + " " + p.prenom, d: `${age} ans · âge légal ${P.ageRetraite} ans`, m: p.matricule, k: 50 }); if (p.cniExpire && (Date.parse(p.cniExpire) - t) / day < 120) out.push({ icon: "doc", t: "CNI à renouveler · " + p.nom, d: "Expire le " + fdate(p.cniExpire), m: p.matricule, k: 40 }); });
    db.conges.filter(l => l.statut === "En attente").forEach(l => out.push({ icon: "cal", t: "Congé à valider · " + pname(l.matricule), d: `${l.type} · ${l.jours} j à partir du ${fdate(l.debut)}`, m: l.matricule, k: 1 }));
    return out.sort((a, b) => a.k - b.k);
  }
  function lineChart(se) {
    const W = 640, H = 230, l = 54, r = 12, t = 12, b = 26, max = Math.ceil(Math.max(...se.map(x => x.brut)) * 1.06 / 5e5) * 5e5 || 1, min = Math.floor(Math.min(...se.map(x => x.net)) * 0.9 / 5e5) * 5e5;
    const X = i => l + i * (W - l - r) / (se.length - 1), Y = v => t + (H - t - b) * (1 - (v - min) / (max - min));
    const ticks = [0, .25, .5, .75, 1].map(f => min + (max - min) * f);
    const path = k => se.map((x, i) => (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(x[k]).toFixed(1)).join(" ");
    return `<svg class="chart" viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Masse salariale mensuelle 2026">
      ${ticks.map(v => `<line class="grid" x1="${l}" x2="${W - r}" y1="${Y(v)}" y2="${Y(v)}"/><text x="${l - 8}" y="${Y(v) + 4}" text-anchor="end">${(v / 1e6).toFixed(1).replace(".", ",")} M</text>`).join("")}
      <path class="ar2" d="${path("brut")} L${X(se.length - 1)} ${Y(min)} L${X(0)} ${Y(min)} Z"/>
      <path d="${path("net")}" fill="none" stroke="var(--fill3)" stroke-width="2.2"/>
      <path class="ln" d="${path("brut")}"/>
      ${se.map((x, i) => `<text x="${X(i)}" y="${H - 6}" text-anchor="middle">${x.m}</text>`).join("")}
      <circle class="dot" style="stroke:var(--blue)" cx="${X(se.length - 1)}" cy="${Y(se[se.length - 1].brut)}" r="4.5"/>
      <text x="${X(se.length - 1) - 10}" y="${Math.min(Y(se[se.length - 1].brut), Y(se[se.length - 2].brut)) - 12}" text-anchor="end" style="fill:var(--fg);font-weight:600">${(se[se.length - 1].brut / 1e6).toFixed(1).replace(".", ",")} M${se[se.length - 1].sim ? " (simulé)" : ""}</text></svg>`;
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
     DOSSIER
     ============================================================ */
  function dossier(s, body) {
    const p = person(E.dossierId) || db.personnel[0]; const c = contractOf(p.matricule);
    const v = V("dossier"); v.tab = v.tab || "Aperçu";
    const tabs = ["Aperçu", "Expériences", "Études", "Enfants", "Documents", "Historique"];
    const slips = db.salaires.filter(x => x.matricule === p.matricule).sort((a, b) => b.period.localeCompare(a.period));
    body.innerHTML = `<button class="btn btn-l" id="back" style="margin:-10px 0 10px -8px">${ic("left")}Personnel</button>
      <div class="prof"><span class="avatar">${initials(p.nom + " " + p.prenom)}</span><div style="flex:1;min-width:0"><div class="eyebrow">${esc(p.matricule)} · ${esc(c ? posteL(c.poste) : "Sans contrat")}</div><h1 class="h1">${esc(p.prenom)} ${esc(p.nom)}</h1><p class="sub" style="margin-top:6px">${c ? `${pill(c.statut, byId["rh-personnel-employe"].status.map)} &nbsp;${esc(c.type)} · ${esc(agL(c.agence))} · depuis ${fdate(c.dateEmbauche)}` : pill(p.statut, byId["rh-personnel"].status.map)}</p></div>
      <div class="ph-act"><button class="btn btn-s" id="ed-p">${ic("edit")}Modifier</button>${c ? `<button class="btn btn-o" id="ed-c">${ic("doc")}Contrat</button>` : `<button class="btn btn-p" id="nw-c">${ic("plus")}Créer un contrat</button>`}<button class="btn btn-o" id="more" aria-label="Actions">${ic("more")}</button></div></div>
      <div class="seg" style="margin-bottom:18px">${tabs.map(t => `<button class="${v.tab === t ? "on" : ""}" data-t="${t}">${t}</button>`).join("")}</div><div id="tab"></div>`;
    const T = $("#tab");
    const sub = (key, cols, title, add) => { const L = p[key] || []; T.innerHTML = `<section class="card"><div class="card-h"><h2 class="card-t">${title}</h2><button class="btn btn-s btn-sm" id="add">${ic("plus")}Ajouter</button></div><div class="card-b">${L.length ? `<div class="tw"><table class="t"><thead><tr>${cols.map(c => `<th>${c[1]}</th>`).join("")}<th></th></tr></thead><tbody>${L.map((x, i) => `<tr>${cols.map(c => `<td>${esc(x[c[0]])}</td>`).join("")}<td class="r"><button class="icon-btn" data-rm="${i}" aria-label="Retirer">${ic("trash")}</button></td></tr>`).join("")}</tbody></table></div>` : `<div class="empty"><b>Rien pour l'instant</b>Ajoutez un premier élément.</div>`}</div></section>`;
      $("#add").onclick = () => { const m = openModal(`<form class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">${esc(title)}</div><h2 class="sh-t">Ajouter</h2></div></div><div class="sh-b"><div class="fg">${cols.map(c => `<div class="f s6"><label for="a-${c[0]}">${c[1]}</label><input class="in" id="a-${c[0]}" ${c[2] ? `type="${c[2]}"` : ""} required></div>`).join("")}</div></div><div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">Ajouter</button></div></form>`); $("#c", m).onclick = m._close; $("form", m).onsubmit = e => { e.preventDefault(); const o = {}; cols.forEach(c => o[c[0]] = $("#a-" + c[0], m).value); (p[key] = p[key] || []).push(o); if (key === "enfantsList") p.enfants = p.enfantsList.length; m._close(); E.toast("Ajouté"); sub(key, cols, title); }; };
      $$("[data-rm]", T).forEach(b => b.onclick = () => { L.splice(+b.dataset.rm, 1); sub(key, cols, title); });
    };
    const paintTab = () => {
      if (v.tab === "Aperçu") {
        T.innerHTML = `<div class="grid3"><section class="card"><div class="card-h"><h2 class="card-t">Identité</h2></div><div class="card-b"><dl class="kv"><dt>Né(e) le</dt><dd>${fdate(p.dateNaissance)} à ${esc(p.lieu)}</dd><dt>Sexe</dt><dd>${esc(p.sexe)}</dd><dt>Statut civil</dt><dd>${esc(p.statutCivil)}</dd><dt>Enfants</dt><dd>${esc(p.enfants)}</dd><dt>CNI</dt><dd>${esc(p.cni)} · exp. ${fdate(p.cniExpire)}</dd><dt>CNPS</dt><dd>${esc(p.cnps)}</dd><dt>Téléphone</dt><dd>${esc(p.tel1)}</dd><dt>Adresse</dt><dd>${esc(p.adresse)}</dd></dl></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Contrat</h2></div><div class="card-b">${c ? `<dl class="kv"><dt>Type</dt><dd>${esc(c.type)}</dd><dt>Poste</dt><dd>${esc(posteL(c.poste))}</dd><dt>Grade</dt><dd>${esc(c.grade)}</dd><dt>Catégorie</dt><dd>${esc(c.categorie)}</dd><dt>Agence</dt><dd>${esc(agL(c.agence))}</dd><dt>Salaire de base</dt><dd class="num">${money(c.salaireBase)} XAF</dd><dt>Avantages</dt><dd>${(c.avantages || []).map(a => `<span class="chip">${esc(a.code)} · ${money(a.montant)}</span>`).join(" ") || "—"}</dd><dt>Paiement</dt><dd>${esc(c.mode)}</dd></dl>` : '<div class="empty">Aucun contrat</div>'}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Derniers bulletins</h2></div><div class="card-b alist" style="padding-top:6px">${slips.slice(0, 5).map(x => `<div class="al"><span class="ic">${ic("doc")}</span><div class="tx"><b>${MOIS[+x.period.slice(5) - 1]} ${x.period.slice(0, 4)}</b><span>${esc(x.statut)} · net ${money(x.net)} XAF</span></div><button class="icon-btn" data-slip="${x.id}" aria-label="Voir le bulletin">${ic("eye")}</button></div>`).join("") || '<div class="empty">Aucun bulletin</div>'}</div></section></div>`;
        $$("[data-slip]", T).forEach(b => b.onclick = () => payslip(db.salaires.find(x => x.id === b.dataset.slip)));
      }
      if (v.tab === "Expériences") sub("experiences", [["entreprise", "Entreprise"], ["poste", "Poste"], ["debut", "Début", "month"], ["fin", "Fin", "month"]], "Expériences professionnelles");
      if (v.tab === "Études") sub("etudes", [["diplome", "Diplôme"], ["ecole", "Établissement"], ["annee", "Année", "number"]], "Études et diplômes");
      if (v.tab === "Enfants") sub("enfantsList", [["nom", "Nom et prénom"], ["naissance", "Date de naissance", "date"], ["sexe", "Sexe"]], "Enfants à charge");
      if (v.tab === "Documents") { sub("documents", [["nom", "Fichier"], ["type", "Type"], ["date", "Date", "date"]], "Documents"); }
      if (v.tab === "Historique") {
        const ev = [];
        (c && c._log || []).forEach(l => ev.push({ d: l.t, t: "Contrat · " + l.txt }));
        [["promotions", "date", r => r.type + " → " + posteL(r.poste) + " (" + r.statut + ")"], ["transferts", "date", r => r.type + " → " + agL(r.agence) + " (" + r.statut + ")"], ["conges", "debut", r => r.type + " · " + r.jours + " j (" + r.statut + ")"], ["absences", "debut", r => "Absence · " + r.motif + " (" + r.statut + ")"], ["missions", "debut", r => "Mission · " + r.lieu + " (" + r.statut + ")"], ["formations", "debut", r => "Formation · " + r.intitule + " (" + r.statut + ")"], ["suspensions", "date", r => "Suspension · " + r.jours + " j · " + r.motif]].forEach(([k, dk, f]) => db[k].filter(r => r.matricule === p.matricule).forEach(r => ev.push({ d: fdate(r[dk]), s: r[dk], t: f(r) })));
        if (c) ev.push({ d: fdate(c.dateEmbauche), s: c.dateEmbauche, t: "Embauche · " + c.type + " · " + posteL(c.poste) });
        ev.sort((a, b) => String(b.s || "9").localeCompare(String(a.s || "9")));
        T.innerHTML = `<section class="card"><div class="card-b"><div class="tl">${ev.map(e => `<div class="tl-i">${esc(e.t)}<span>${esc(e.d)}</span></div>`).join("")}</div></div></section>`;
      }
    };
    $$("[data-t]", body).forEach(b => b.onclick = () => { v.tab = b.dataset.t; $$("[data-t]").forEach(x => x.classList.toggle("on", x === b)); paintTab(); });
    $("#back").onclick = () => go("rh-personnel");
    $("#ed-p").onclick = () => form(byId["rh-personnel"], p);
    if (c) $("#ed-c").onclick = () => detail(byId["rh-personnel-employe"], c); else $("#nw-c").onclick = () => RUN.newContrat(null, p);
    $("#more").onclick = e => popMenu(e.currentTarget, [{ h: "Dossier" }, { label: "Joindre un document", icon: "clip", run: () => RUN.attach(byId["rh-personnel"], p) }, { label: "Saisir un congé", icon: "cal", run: () => { go("rh-conges"); setTimeout(() => E.form("rh-conges", null, { matricule: p.matricule }), 60); } }, { label: "Saisir une absence", icon: "clock", run: () => { go("rh-absences"); setTimeout(() => E.form("rh-absences", null, { matricule: p.matricule }), 60); } }, { label: "Accorder un prêt", icon: "cash", run: () => { go("paie-prets"); setTimeout(() => E.form("paie-prets", null, { matricule: p.matricule }), 60); } }, { label: "Éléments de paie", icon: "list", run: () => { V("attrib").mat = p.matricule; go("paie-elements"); } }].concat(c ? ["-", ...byId["rh-personnel-employe"].workflow.filter(w => w.from.includes(c.statut)).map(w => ({ label: w.label, icon: w.icon, run: () => doWf(byId["rh-personnel-employe"], c, w) }))] : []));
    paintTab();
  }

  /* ============================================================
     ATTRIBUTION (Éléments de paie)
     ============================================================ */
  function attrib(s, body) {
    const v = V("attrib"); v.mode = v.mode || "Par personnel"; v.kind = v.kind || "Permanent"; v.mat = v.mat || db.personnel[0].matricule; v.code = v.code || "PREND"; v.lq = v.lq || ""; v.pick = v.pick || new Set(); v.m = v.m || E.period.m; v.y = v.y || E.period.y;
    const per = v.kind === "Variable" ? pkey(v.y, v.m) : "";
    const locked = v.kind === "Variable" && db.cloture[per];
    const elems = db.avantages.filter(a => a.attribution === "Manuel");
    const people = db.personnel.filter(p => p.statut === "Actif");
    const assigned = v.mode === "Par personnel" ? db.attributions.filter(a => a.matricule === v.mat && a.kind === v.kind && (v.kind === "Permanent" || a.period === per)) : db.attributions.filter(a => a.code === v.code && a.kind === v.kind && (v.kind === "Permanent" || a.period === per));
    const taken = new Set(assigned.map(a => v.mode === "Par personnel" ? a.code : a.matricule));
    const avail = (v.mode === "Par personnel" ? elems.map(a => ({ id: a.code, a: a.code, b: a.libelle })) : people.map(p => ({ id: p.matricule, a: p.matricule, b: p.nom + " " + p.prenom }))).filter(x => !taken.has(x.id) && (!v.lq || (x.a + x.b).toLowerCase().includes(v.lq.toLowerCase())));
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="at-save" ${locked ? "disabled" : ""}>${ic("check")}Enregistrer</button>`;
    body.innerHTML = `<section class="card" style="margin-bottom:16px"><div class="card-b"><div class="fg">
      <div class="f s2"><label>Mode d'attribution</label><div class="seg" style="height:42px;align-items:center;padding:3px">${["Par personnel", "Par élément"].map(x => `<button style="flex:1;height:100%" class="${v.mode === x ? "on" : ""}" data-md="${x}">${x}</button>`).join("")}</div></div>
      <div class="f s2"><label>Type d'élément</label><div class="seg" style="height:42px;align-items:center;padding:3px">${["Permanent", "Variable"].map(x => `<button style="flex:1;height:100%" class="${v.kind === x ? "on" : ""}" data-kd="${x}">${x}</button>`).join("")}</div></div>
      <div class="f s2"><label for="at-who">${v.mode === "Par personnel" ? "Personnel" : "Élément de paie"}</label><select class="in" id="at-who">${v.mode === "Par personnel" ? people.map(p => `<option value="${p.matricule}" ${p.matricule === v.mat ? "selected" : ""}>${esc(p.nom + " " + p.prenom)} · ${p.matricule}</option>`).join("") : elems.map(a => `<option value="${a.code}" ${a.code === v.code ? "selected" : ""}>${esc(a.libelle)}</option>`).join("")}</select></div>
      ${v.kind === "Variable" ? `<div class="f s2"><label for="at-m">Mois</label><select class="in" id="at-m">${MOIS.map((x, i) => `<option value="${i + 1}" ${i + 1 === v.m ? "selected" : ""}>${x}</option>`).join("")}</select></div><div class="f s2"><label for="at-y">Année</label><select class="in" id="at-y">${[2025, 2026, 2027].map(y => `<option ${y === v.y ? "selected" : ""}>${y}</option>`).join("")}</select></div><div class="f s2"><label>Période</label><div class="tg" style="cursor:default">${locked ? `<span class="lock">${ic("lock")}Clôturée · lecture seule</span>` : `<span class="lock">${ic("unlock")}Ouverte</span>`}</div></div>` : ""}
    </div></div></section>
    <div class="dual">
      <section class="card"><div class="card-h"><h2 class="card-t">Disponibles</h2><span class="tiny">${avail.length}</span></div><div class="tb" style="border:0;padding-bottom:6px"><label class="search" style="flex:1">${ic("search")}<input id="lq" value="${esc(v.lq)}" placeholder="Filtrer" aria-label="Filtrer"></label></div><div class="tw" style="max-height:420px;overflow:auto"><table class="t"><tbody>${avail.map(x => `<tr><td class="ck"><input type="checkbox" class="ckb" data-pk="${x.id}" ${v.pick.has(x.id) ? "checked" : ""} aria-label="Choisir"></td><td style="font-family:var(--mono);font-size:12.5px">${esc(x.a)}</td><td>${esc(x.b)}</td></tr>`).join("") || '<tr><td class="empty">Tout est attribué</td></tr>'}</tbody></table></div></section>
      <div class="dual-mid"><button class="btn btn-s" id="mv-r" title="Attribuer la sélection" aria-label="Attribuer la sélection" ${locked ? "disabled" : ""}>${ic("right")}</button><button class="btn btn-s" id="mv-ra" title="Tout attribuer" aria-label="Tout attribuer" ${locked ? "disabled" : ""}>${ic("dright")}</button><button class="btn btn-s" id="mv-l" title="Retirer la sélection" aria-label="Retirer la sélection" ${locked ? "disabled" : ""}>${ic("left")}</button><button class="btn btn-s" id="mv-la" title="Tout retirer" aria-label="Tout retirer" ${locked ? "disabled" : ""}>${ic("dleft")}</button></div>
      <section class="card"><div class="card-h"><h2 class="card-t">Attribués</h2><div style="display:flex;gap:6px;align-items:center"><input class="amt" id="all-amt" placeholder="Montant" aria-label="Montant pour tous" inputmode="numeric"><button class="btn btn-s btn-sm" id="mod-all" ${locked ? "disabled" : ""}>${ic("check")}Modifier tout</button></div></div><div class="card-b" style="padding-top:8px"><div class="tw"><table class="t"><thead><tr><th class="ck"></th><th>Code</th><th>Libellé</th><th class="r">Montant</th></tr></thead><tbody>${assigned.map(a => { const lab = v.mode === "Par personnel" ? (elems.find(e => e.code === a.code) || {}).libelle : pname(a.matricule); return `<tr><td class="ck"><input type="checkbox" class="ckb" data-rk="${a.id}" aria-label="Choisir"></td><td style="font-family:var(--mono);font-size:12.5px">${esc(v.mode === "Par personnel" ? a.code : a.matricule)}</td><td>${esc(lab)}</td><td class="r"><input class="amt" data-amt="${a.id}" value="${money(a.montant)}" ${locked ? "disabled" : ""} aria-label="Montant"></td></tr>`; }).join("") || '<tr><td colspan="4" class="empty"><b>Aucun élément</b>Cochez à gauche puis ›</td></tr>'}</tbody>${assigned.length ? `<tfoot><tr><td></td><td></td><td>Total</td><td class="r num">${money(assigned.reduce((x, a) => x + +a.montant, 0))}</td></tr></tfoot>` : ""}</table></div></div></section>
    </div>`;
    const re = () => attrib(s, body);
    $$("[data-md]", body).forEach(b => b.onclick = () => { v.mode = b.dataset.md; v.pick.clear(); re(); });
    $$("[data-kd]", body).forEach(b => b.onclick = () => { v.kind = b.dataset.kd; re(); });
    $("#at-who").onchange = e => { v.mode === "Par personnel" ? v.mat = e.target.value : v.code = e.target.value; v.pick.clear(); re(); };
    if ($("#at-m")) { $("#at-m").onchange = e => { v.m = +e.target.value; re(); }; $("#at-y").onchange = e => { v.y = +e.target.value; re(); }; }
    $("#lq").oninput = e => { v.lq = e.target.value; const p = e.target.selectionStart; re(); const n = $("#lq"); n.focus(); n.setSelectionRange(p, p); };
    $$("[data-pk]", body).forEach(c => c.onchange = () => c.checked ? v.pick.add(c.dataset.pk) : v.pick.delete(c.dataset.pk));
    const addIds = ids => { ids.forEach(id => { const isP = v.mode === "Par personnel"; const code = isP ? id : v.code; const mat = isP ? v.mat : id; const c = contractOf(mat); db.attributions.push({ id: uid("at"), matricule: mat, code, montant: code === "HS" ? Math.round((c ? c.salaireBase : 0) / 173.33 * 1.2 * 8) : 10000, kind: v.kind, period: per }); }); v.pick.clear(); E.toast(ids.length + " élément(s) attribué(s)"); re(); };
    $("#mv-r").onclick = () => v.pick.size ? addIds([...v.pick]) : E.toast("Cochez au moins un élément à gauche", "x");
    $("#mv-ra").onclick = () => addIds(avail.map(x => x.id));
    const rmIds = ids => { db.attributions = db.attributions.filter(a => !ids.includes(a.id)); E.toast(ids.length + " élément(s) retiré(s)", "undo"); re(); };
    $("#mv-l").onclick = () => { const ids = $$("[data-rk]:checked", body).map(c => c.dataset.rk); ids.length ? rmIds(ids) : E.toast("Cochez au moins un élément à droite", "x"); };
    $("#mv-la").onclick = () => assigned.length && rmIds(assigned.map(a => a.id));
    $$("[data-amt]", body).forEach(i => i.onchange = () => { const a = db.attributions.find(x => x.id === i.dataset.amt); a.montant = +i.value.replace(/\D/g, "") || 0; i.value = money(a.montant); });
    $("#mod-all").onclick = () => { const val = +$("#all-amt").value.replace(/\D/g, ""); if (!val) return E.toast("Saisissez un montant", "x"); assigned.forEach(a => a.montant = val); re(); E.toast("Montants mis à jour"); };
    $("#at-save").onclick = () => { if (assigned.some(a => !(+a.montant > 0))) return E.toast("Chaque montant doit être supérieur à 0", "x"); E.toast("Éléments de paie enregistrés"); };
  }

  /* ============================================================
     PAYROLL
     ============================================================ */
  function payroll(s, body) {
    const v = V("payroll"); v.type = v.type || "Paie globale"; v.adv = v.adv || false; v.af = v.af || {};
    const per = pkey(E.period.y, E.period.m); const closed = !!db.cloture[per];
    let rows = db.salaires.filter(x => x.period === per);
    if (v.type === "Paie définitive") rows = rows.filter(x => x.statut !== "Simulé"); if (v.type === "Paie simulée") rows = rows.filter(x => x.statut === "Simulé");
    if (v.q) { const q = v.q.toLowerCase(); rows = rows.filter(x => (x.matricule + pname(x.matricule) + posteL(x.poste) + agL(x.agence)).toLowerCase().includes(q)); }
    ["agence", "poste", "typeContrat"].forEach(k => { if (v.af[k]) rows = rows.filter(x => x[k] === v.af[k]); }); if (v.af.regle) rows = rows.filter(x => (x.regle === "Oui") === (v.af.regle === "Réglé"));
    const counts = st => db.salaires.filter(x => x.period === per && x.statut === st).length;
    const tot = k => rows.reduce((a, x) => a + x[k], 0);
    const sel = rows.filter(x => v.sel.has(x.id));
    $("#ph-act").innerHTML = `<div class="seg" data-tour="period">${[2025, 2026, 2027].map(y => `<button class="${E.period.y === y ? "on" : ""}" data-y="${y}">${y}</button>`).join("")}</div><select class="in" id="pm" style="width:auto;height:34px" aria-label="Mois">${MOIS.map((m, i) => `<option value="${i + 1}" ${i + 1 === E.period.m ? "selected" : ""}>${m}</option>`).join("")}</select>`;
    body.innerHTML = `
      <div class="kpis"><div class="kpi ${closed ? "dark" : ""}"><span class="kpi-l">Période</span><span class="kpi-v" style="font-size:24px">${MOIS[E.period.m - 1]} ${E.period.y}</span><span class="kpi-d">${closed ? "Clôturée · lecture seule" : "Ouverte"}</span></div>
      <div class="kpi"><span class="kpi-l">Bulletins</span><span class="kpi-v">${rows.length}</span><span class="kpi-d">${counts("Simulé")} simulés · ${counts("Validé")} validés · ${counts("Clôturé")} clôturés</span></div>
      <div class="kpi"><span class="kpi-l">Brut</span><span class="kpi-v">${money(tot("brut"))}</span><span class="kpi-d">XAF</span></div>
      <div class="kpi"><span class="kpi-l">Net à payer</span><span class="kpi-v">${money(tot("net"))}</span><span class="kpi-d">XAF</span></div>
      <div class="kpi"><span class="kpi-l">Coût employeur</span><span class="kpi-v">${money(tot("brut") + tot("charges"))}</span><span class="kpi-d">brut + ${money(tot("charges"))} de charges</span></div></div>
      <section class="card"><div class="tb">
        <button class="btn btn-p btn-sm" id="pa-sim" data-tour="simulate" ${closed ? "disabled" : ""}>${ic("bolt")}Lancer la simulation</button>
        <button class="btn btn-o btn-sm" id="pa-val" data-tour="validate" ${closed ? "disabled" : ""}>${ic("check")}Valider</button>
        <button class="btn btn-o btn-sm" id="pa-inv" ${closed ? "disabled" : ""}>${ic("undo")}Invalider</button>
        <button class="btn btn-o btn-sm" id="pa-clo">${ic(closed ? "unlock" : "lock")}${closed ? "Annuler la clôture" : "Clôturer"}</button>
        <button class="btn btn-o btn-sm" id="pa-del" ${closed ? "disabled" : ""}>${ic("trash")}Supprimer</button>
        <button class="btn btn-o btn-sm" id="pa-bul">${ic("doc")}Bulletin de paie</button>
        <div class="tb-sp"></div>
        <div class="seg">${["Paie globale", "Paie définitive", "Paie simulée"].map(t => `<button class="${v.type === t ? "on" : ""}" data-pt="${t}">${t.replace("Paie ", "")}</button>`).join("")}</div>
        <label class="search" style="flex:0 1 200px">${ic("search")}<input id="pq" value="${esc(v.q)}" placeholder="Rechercher" aria-label="Rechercher"></label>
        <button class="icon-btn" id="pa-adv" title="Recherche avancée" aria-label="Recherche avancée">${ic("filter")}</button>
      </div>
      ${v.adv ? `<div class="tb" style="background:var(--fill)">${[["typeContrat", "Type de contrat", db.typecont.map(t => [t.code, t.code])], ["poste", "Poste", db.postes.map(p => [p.code, p.libelle])], ["agence", "Agence", db.agences.map(a => [a.code, a.nom])], ["regle", "Règlement", [["Réglé", "Réglé"], ["Non réglé", "Non réglé"]]]].map(([k, l, o]) => `<select class="in" data-af="${k}" style="height:34px;width:auto;background-color:var(--surface)" aria-label="${l}"><option value="">${l} : tous</option>${o.map(x => `<option value="${esc(x[0])}" ${v.af[k] === x[0] ? "selected" : ""}>${esc(x[1])}</option>`).join("")}</select>`).join("")}<button class="btn btn-l btn-sm" id="af-clr">Effacer</button></div>` : ""}
      <div class="tw" id="ptw">${rows.length ? `<table class="t"><thead><tr><th class="ck"><input type="checkbox" class="ckb" id="pck" aria-label="Tout sélectionner" ${sel.length && sel.length === rows.length ? "checked" : ""}></th><th>Matricule</th><th>Nom</th><th>Poste</th><th>Agence</th><th class="r">Base</th><th class="r">Avantages</th><th class="r">Brut</th><th class="r">Retenues</th><th class="r">Charges</th><th class="r">Net</th><th>Statut</th><th>Réglé</th><th></th></tr></thead>
        <tbody>${rows.slice(0, v.per * v.page).map(x => `<tr data-sl="${x.id}" class="${v.sel.has(x.id) ? "sel" : ""}"><td class="ck"><input type="checkbox" class="ckb" data-sk="${x.id}" ${v.sel.has(x.id) ? "checked" : ""} aria-label="Sélectionner"></td><td style="font-family:var(--mono);font-size:12.5px">${x.matricule}</td><td>${esc(pname(x.matricule))}</td><td>${esc(posteL(x.poste))}</td><td>${esc(agL(x.agence))}</td><td class="r num">${money(x.base)}</td><td class="r num">${money(x.avantages)}</td><td class="r num">${money(x.brut)}</td><td class="r num">${money(x.retenues)}</td><td class="r num">${money(x.charges)}</td><td class="r num"><b>${money(x.net)}</b></td><td>${pill(x.statut, { Simulé: "out", Validé: "solid", Clôturé: "mute" })}</td><td>${x.regle === "Oui" ? ic("check") : x.regle === "En cours" ? '<span class="tiny">en cours</span>' : '<span class="tiny">—</span>'}</td><td><button class="icon-btn" data-pm="${x.id}" aria-label="Actions">${ic("more")}</button></td></tr>`).join("")}</tbody>
        <tfoot><tr><td></td><td colspan="4">Total · ${rows.length} bulletins</td>${["base", "avantages", "brut", "retenues", "charges", "net"].map(k => `<td class="r num">${money(tot(k))}</td>`).join("")}<td colspan="3" class="tiny">XAF</td></tr></tfoot></table>` : `<div class="empty"><b>Aucun bulletin pour ${MOIS[E.period.m - 1]} ${E.period.y}</b>Lancez la simulation pour calculer la paie de tous les contrats actifs.</div>`}</div>
      <div class="pager"><span>${sel.length ? sel.length + " sélectionné(s) · net " + money(sel.reduce((a, x) => a + x.net, 0)) + " XAF" : "Sans sélection, Valider / Invalider s'appliquent à toute la liste filtrée."}</span>${rows.length > v.per * v.page ? `<button class="btn btn-s btn-sm" id="pmore">Afficher plus (${rows.length - v.per * v.page})</button>` : ""}</div></section>`;
    const re = () => payroll(s, body);
    $$("[data-y]").forEach(b => b.onclick = () => { E.period.y = +b.dataset.y; v.sel.clear(); re(); });
    $("#pm").onchange = e => { E.period.m = +e.target.value; v.sel.clear(); re(); };
    $$("[data-pt]", body).forEach(b => b.onclick = () => { v.type = b.dataset.pt; re(); });
    $("#pq").oninput = e => { v.q = e.target.value; re(); const n = $("#pq"); n.focus(); n.setSelectionRange(v.q.length, v.q.length); };
    $("#pa-adv").onclick = () => { v.adv = !v.adv; re(); };
    $$("[data-af]", body).forEach(sl => sl.onchange = () => { v.af[sl.dataset.af] = sl.value; re(); }); const ac = $("#af-clr"); if (ac) ac.onclick = () => { v.af = {}; re(); };
    const pm = $("#pmore"); if (pm) pm.onclick = () => { v.page++; re(); };
    const pk = $("#pck"); if (pk) pk.onchange = () => { rows.forEach(x => pk.checked ? v.sel.add(x.id) : v.sel.delete(x.id)); re(); };
    $$("[data-sk]", body).forEach(c => c.onchange = () => { c.checked ? v.sel.add(c.dataset.sk) : v.sel.delete(c.dataset.sk); re(); });
    $$("tr[data-sl]", body).forEach(tr => tr.onclick = e => { if (e.target.closest("input,button")) return; payslip(db.salaires.find(x => x.id === tr.dataset.sl)); });
    $$("[data-pm]", body).forEach(b => b.onclick = e => { e.stopPropagation(); const x = db.salaires.find(y => y.id === b.dataset.pm); popMenu(b, [{ h: pname(x.matricule) }, { label: "Bulletin de paie", icon: "doc", run: () => payslip(x) }, { label: "Dossier du salarié", icon: "user", run: () => go("dossier-" + x.matricule) }, "-", { label: "Valider", icon: "check", disabled: x.statut !== "Simulé", run: () => { x.statut = "Validé"; E.toast("Bulletin validé"); re(); } }, { label: "Invalider", icon: "undo", disabled: x.statut !== "Validé", run: () => { x.statut = "Simulé"; E.toast("Bulletin invalidé", "undo"); re(); } }, { label: "Recalculer", icon: "refresh", disabled: x.statut !== "Simulé", run: () => { const c = db.contrats.find(c => c.id === x.contrat); Object.assign(x, E.calc(c, E.period.y, E.period.m)); E.toast("Bulletin recalculé", "refresh"); re(); } }, { label: "Supprimer", icon: "trash", disabled: x.statut !== "Simulé", run: () => { db.salaires = db.salaires.filter(y => y !== x); E.toast("Bulletin supprimé", "trash"); re(); } }]); });
    const target = st => (sel.length ? sel : rows).filter(x => x.statut === st);
    $("#pa-sim").onclick = () => simulateSheet(re);
    $("#pa-val").onclick = async () => { const t = target("Simulé"); if (!t.length) return E.toast("Aucun bulletin simulé à valider", "x"); if (!await E.alert({ title: `Valider ${t.length} bulletin(s) ?`, text: `Net total : ${money(t.reduce((a, x) => a + x.net, 0))} XAF. Les bulletins validés ne sont plus recalculés par la simulation.`, ok: "Valider" })) return; t.forEach(x => x.statut = "Validé"); v.sel.clear(); E.toast(t.length + " bulletin(s) validé(s)"); re(); };
    $("#pa-inv").onclick = async () => { const t = target("Validé").filter(x => x.regle !== "Oui"); if (!t.length) return E.toast("Aucun bulletin validé non réglé", "x"); if (!await E.alert({ title: `Invalider ${t.length} bulletin(s) ?`, text: "Ils repassent au statut Simulé et pourront être recalculés.", ok: "Invalider" })) return; t.forEach(x => x.statut = "Simulé"); v.sel.clear(); E.toast(t.length + " bulletin(s) invalidé(s)", "undo"); re(); };
    $("#pa-clo").onclick = async () => {
      const all = db.salaires.filter(x => x.period === per);
      if (closed) { if (!await E.alert({ title: "Annuler la clôture ?", text: "Réservé à l'administrateur. Les bulletins repassent au statut Validé et la période redevient modifiable.", ok: "Annuler la clôture" })) return; all.forEach(x => x.statut = "Validé"); delete db.cloture[per]; E.toast("Clôture annulée", "unlock"); return re(); }
      if (!all.length) return E.toast("Aucun bulletin à clôturer", "x");
      const sim = all.filter(x => x.statut === "Simulé").length;
      if (sim) return E.alert({ title: "Clôture impossible", text: `${sim} bulletin(s) sont encore simulés. Validez toute la paie avant de clôturer.`, ok: "Compris", cancel: "" });
      if (!await E.alert({ title: `Clôturer ${MOIS[E.period.m - 1]} ${E.period.y} ?`, text: "La période passe en lecture seule. Les remboursements de prêts sont imputés et l'écriture de salaires est envoyée en comptabilité.", ok: "Clôturer" })) return;
      all.forEach(x => { x.statut = "Clôturé"; (x.loans || []).forEach(l => { const p = db.prets.find(y => y.id === l.id); if (p) { p.rembourse = (p.rembourse || 0) + l.amt; if (p.rembourse >= Math.round(p.montant * (1 + (+p.interet || 0) / 100))) p.statut = "Remboursé"; } }); });
      db.cloture[per] = true; E.toast("Période clôturée", "lock"); re();
    };
    $("#pa-del").onclick = async () => { const t = target("Simulé"); if (!t.length) return E.toast("Seuls les bulletins simulés sont supprimables", "x"); if (!await E.alert({ title: `Supprimer ${t.length} bulletin(s) simulé(s) ?`, ok: "Supprimer" })) return; const ids = new Set(t.map(x => x.id)); db.salaires = db.salaires.filter(x => !ids.has(x.id)); v.sel.clear(); E.toast(t.length + " bulletin(s) supprimé(s)", "trash"); re(); };
    $("#pa-bul").onclick = () => { const x = sel[0] || rows[0]; x ? payslip(x) : E.toast("Aucun bulletin", "x"); };
  }
  function simulateSheet(done) {
    const per = pkey(E.period.y, E.period.m);
    const nb = db.contrats.filter(c => c.statut === "En cours").length;
    const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Moteur de paie</div><h2 class="sh-t">Lancer la simulation</h2><div class="sh-s">${MOIS[E.period.m - 1]} ${E.period.y} · ${nb} contrats actifs</div></div></div>
      <div class="sh-b"><div class="fg"><div class="f s6"><label for="sm-ag">Agence</label><select class="in" id="sm-ag"><option value="">Toutes les agences</option>${db.agences.map(a => `<option value="${a.code}">${esc(a.nom)}</option>`).join("")}</select></div><div class="f s6"><label for="sm-tc">Type de contrat</label><select class="in" id="sm-tc"><option value="">Tous</option>${db.typecont.map(t => `<option>${t.code}</option>`).join("")}</select></div>
      <div class="f s6"><label class="tg" for="sm-rc"><span>Recalculer les bulletins simulés existants</span><input type="checkbox" class="sw" id="sm-rc" checked></label></div></div>
      <div id="sm-run" hidden><div class="runbar"><i id="sm-bar"></i></div><div class="tiny" id="sm-txt">Préparation…</div></div></div>
      <div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("bolt")}Lancer</button></div></div>`);
    $("#c", m).onclick = m._close;
    $("#o", m).onclick = () => {
      $("#o", m).disabled = true; $("#sm-run", m).hidden = false;
      const ag = $("#sm-ag", m).value, tc = $("#sm-tc", m).value, rc = $("#sm-rc", m).checked;
      const steps = ["Lecture des paramètres et barèmes", "Chargement des contrats et éléments", "Absences, congés, suspensions", "Calcul des gains et assiettes", "CNPS, IRPP, CAC, CFC, RAV, TDL", "Prêts et retenues", "Charges patronales", "Écriture des bulletins"];
      let i = 0; const t = setInterval(() => {
        $("#sm-bar", m).style.width = ((i + 1) / steps.length * 100) + "%"; $("#sm-txt", m).textContent = steps[i]; i++;
        if (i >= steps.length) { clearInterval(t); const f = r => (!ag || r.agence === ag) && (!tc || r.typeContrat === tc); if (!rc) db.salaires.filter(x => x.period === per && x.statut === "Simulé").forEach(x => x._keep = true); const n = E.simulate(E.period.y, E.period.m, f); setTimeout(() => { m._close(); E.toast(`Simulation réussie · ${n} bulletin(s) calculé(s)`, "bolt"); done(); }, 300); }
      }, 160);
    };
  }
  function payslip(x) {
    const p = person(x.matricule) || {}, c = db.contrats.find(c => c.id === x.contrat) || {};
    const [y, mo] = x.period.split("-").map(Number);
    const cum = db.salaires.filter(s => s.matricule === x.matricule && s.period.startsWith(String(y)) && s.period <= x.period);
    const row = l => `<tr><td>${esc(l.code)}</td><td>${esc(l.label)}</td><td class="r">${l.base === "" || l.base == null ? "" : money(l.base)}</td><td class="r">${esc(l.rate || "")}</td>`;
    paper(`<div class="ph2"><div><h2>Bulletin de paie</h2><div style="color:#666">${esc(db.company.nom)} · NIU ${esc(db.company.niu)} · CNPS ${esc(db.company.cnps)}</div></div><div style="text-align:right"><b style="font-size:16px">${MOIS[mo - 1]} ${y}</b><br><span style="color:#666">${esc(x.statut)} · ${x.jours} j payés</span></div></div>
      <div class="meta"><div><span>Salarié</span>${esc(p.nom + " " + p.prenom)}</div><div><span>Matricule</span>${esc(x.matricule)}</div><div><span>N° CNPS</span>${esc(p.cnps)}</div><div><span>Poste</span>${esc(posteL(x.poste))}</div><div><span>Catégorie</span>${esc(c.categorie || "—")}</div><div><span>Agence</span>${esc(agL(x.agence))}</div><div><span>Ancienneté</span>${x.anc.toFixed(1).replace(".", ",")} ans</div><div><span>Paiement</span>${esc(x.mode)}</div></div>
      <table><thead><tr><th>Code</th><th>Rubrique</th><th class="r">Base</th><th class="r">Taux</th><th class="r">Gain</th><th class="r">Retenue</th><th class="r">Part patronale</th></tr></thead>
      <tbody><tr class="gh"><td colspan="7">Gains</td></tr>${x.gains.map(g => row(g) + `<td class="r">${money(g.amt)}</td><td></td><td></td></tr>`).join("")}
      <tr class="gh"><td colspan="7">Retenues salariales et charges patronales</td></tr>${x.ded.map(d => { const ch = x.chg.find(c => c.code === d.code); return row(d) + `<td></td><td class="r">${money(d.amt)}</td><td class="r">${ch ? money(ch.amt) : ""}</td></tr>`; }).join("")}${x.chg.filter(c => !x.ded.some(d => d.code === c.code)).map(c => row(c) + `<td></td><td></td><td class="r">${money(c.amt)}</td></tr>`).join("")}</tbody>
      <tfoot><tr><td colspan="4">Totaux</td><td class="r">${money(x.brut)}</td><td class="r">${money(x.retenues)}</td><td class="r">${money(x.charges)}</td></tr></tfoot></table>
      <div class="net"><span>Net à payer</span><b>${money(x.net)} XAF</b></div>
      <div class="meta" style="margin-top:16px"><div><span>Cumul brut ${y}</span>${money(cum.reduce((a, s) => a + s.brut, 0))}</div><div><span>Cumul IRPP</span>${money(cum.reduce((a, s) => a + s.irpp, 0))}</div><div><span>Base CNPS</span>${money(x.salCnps)}</div><div><span>Base imposable</span>${money(x.salImp)}</div></div>`, "Bulletin · " + (p.nom || ""));
  }
  E.payslip = payslip;

  /* ============================================================
     REPORTS
     ============================================================ */
  function report(s, body) {
    const v = V(s.id); v.f = v.f || {};
    s.filters.forEach(f => { if (v.f[f.k] === undefined) v.f[f.k] = f.def !== undefined ? f.def : f.k === "mois" ? MOIS[E.period.m - 1] : f.k === "annee" ? E.period.y : f.k === "du" ? "2026-01-01" : f.k === "au" ? "2026-12-31" : opts(f)[0] ? opts(f)[0][0] : ""; });
    if (s.report === "paie" && v.f.mois === MOIS[E.period.m - 1] && !v._init) { v.f.mois = "Octobre"; v._init = 1; }
    body.innerHTML = `<div class="rep-grid"><section class="card" style="position:sticky;top:120px"><div class="card-h"><h2 class="card-t">Paramètres</h2></div><div class="card-b"><div class="fg">${s.filters.map(f => `<div class="f s6"><label for="rf-${f.k}">${esc(f.label)}</label>${f.type === "select" ? `<select class="in" id="rf-${f.k}" data-rf="${f.k}">${opts(f).map(o => `<option value="${esc(o[0])}" ${String(o[0]) === String(v.f[f.k]) ? "selected" : ""}>${esc(o[1])}</option>`).join("")}</select>` : f.type === "seg" ? `<div class="seg">${opts(f).map(o => `<button class="${v.f[f.k] === o[0] ? "on" : ""}" data-rs="${f.k}" data-v="${esc(o[0])}">${esc(o[1])}</button>`).join("")}</div>` : `<input class="in" id="rf-${f.k}" data-rf="${f.k}" type="${f.type === "date" ? "date" : "text"}" value="${esc(v.f[f.k])}">`}</div>`).join("")}</div></div>
      <div class="sh-f" style="border-radius:0 0 var(--r-lg) var(--r-lg)"><button class="btn btn-s" id="rp-r">Annuler</button><div class="sp"></div><button class="btn btn-p" id="rp-g" data-tour="generate">${ic("bolt")}Générer</button></div></section>
      <div id="rp-out">${v.out || `<div class="rep-empty"><div>${ic("doc")}<div style="margin-top:10px"><b style="color:var(--fg);font-size:17px">Aucun état généré</b><br>Choisissez les paramètres puis « Générer ».</div></div></div>`}</div></div>`;
    $$("[data-rf]", body).forEach(i => i.onchange = () => v.f[i.dataset.rf] = i.value);
    $$("[data-rs]", body).forEach(b => b.onclick = () => { v.f[b.dataset.rs] = b.dataset.v; $$(`[data-rs="${b.dataset.rs}"]`).forEach(x => x.classList.toggle("on", x === b)); });
    $("#rp-r").onclick = () => { v.f = {}; v.out = ""; report(s, body); };
    $("#rp-g").onclick = () => { const r = REPORTS[s.report](v.f); v.out = `<div style="display:flex;gap:8px;justify-content:flex-end;margin-bottom:10px"><button class="btn btn-s btn-sm" id="rp-copy">${ic("copy")}Copier</button>${IN_FRAME ? "" : `<button class="btn btn-s btn-sm" id="rp-csv">${ic("down")}Exporter CSV</button>`}</div><div class="paper">${r.html}</div>`; v.csv = r.csv; report(s, body); E.toast("État généré", "doc"); };
    const cp = $("#rp-copy"); if (cp) cp.onclick = () => { const txt = v.csv || ""; (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(() => E.toast("Copié dans le presse-papiers", "copy")).catch(() => E.toast("Copie indisponible ici", "x")); };
    const cv = $("#rp-csv"); if (cv) cv.onclick = () => { try { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["﻿" + (v.csv || "")], { type: "text/csv" })); a.download = s.id + ".csv"; a.click(); E.toast("Export CSV lancé", "down"); } catch (e) { E.toast("Export indisponible ici", "x"); } };
  }
  const head = (t, sub) => `<div class="ph2"><div><h2>${esc(t)}</h2><div style="color:#666">${esc(db.company.nom)} · ${esc(sub)}</div></div><div style="text-align:right;color:#666">Édité le ${fdate(TODAY)}<br>par Admin</div></div>`;
  const csvOf = (h, rows) => [h].concat(rows).map(r => r.map(x => `"${String(x).replace(/"/g, '""')}"`).join(";")).join("\n");
  const REPORTS = {
    presence(f) {
      const mi = MOIS.indexOf(f.mois) + 1, y = +f.annee, nd = new Date(y, mi, 0).getDate();
      let cs = db.contrats.filter(c => c.statut !== "Arrêté" && (!f.agence || c.agence === f.agence) && (!f.poste || c.poste === f.poste) && (!f.typeContrat || c.type === f.typeContrat) && (!f.dep || c.departement === f.dep)).slice(0, 30);
      const code = (m, d) => { const iso = pkey(y, mi) + "-" + String(d).padStart(2, "0"); const dt = new Date(iso + "T00:00:00"); if (iso > TODAY) return ""; if (dt.getDay() === 0 || db.journo.some(j => iso >= j.debut && iso <= j.fin)) return "•"; if (db.conges.some(l => l.matricule === m && ["Validé", "Payé"].includes(l.statut) && iso >= l.debut && iso <= l.fin)) return "C"; const a = db.absences.find(l => l.matricule === m && iso >= l.debut && iso <= l.fin); if (a) return a.justifie === "Oui" ? "J" : "A"; if (db.missions.some(l => l.matricule === m && ["Validée", "Payée"].includes(l.statut) && iso >= l.debut && iso <= l.fin)) return "M"; if (db.formations.some(l => l.matricule === m && iso >= l.debut && iso <= l.fin)) return "F"; if (db.suspensions.some(l => l.matricule === m && iso >= l.date)) return "S"; return "P"; };
      const week = f.affichage === "Par semaine";
      const cols = week ? Array.from({ length: Math.ceil(nd / 7) }, (_, i) => "S" + (i + 1)) : Array.from({ length: nd }, (_, i) => i + 1);
      const rows = cs.map(c => { const days = Array.from({ length: nd }, (_, i) => code(c.matricule, i + 1)); const vals = week ? cols.map((_, w) => days.slice(w * 7, w * 7 + 7).filter(x => x === "P").length + " P") : days; return { c, vals, p: days.filter(x => x === "P").length, a: days.filter(x => "AJ".includes(x) && x).length }; });
      return { html: head("Fiche de présence", `${f.mois} ${f.annee} · ${f.affichage}`) + `<div style="overflow-x:auto"><table style="font-size:11px"><thead><tr><th>Matricule</th><th>Nom</th>${cols.map(c => `<th style="text-align:center;padding:6px 3px">${c}</th>`).join("")}<th class="r">Prés.</th><th class="r">Abs.</th></tr></thead><tbody>${rows.map(r => `<tr><td>${r.c.matricule}</td><td>${esc(pname(r.c.matricule))}</td>${r.vals.map(x => `<td style="text-align:center;padding:6px 3px;${x === "A" ? "background:#111;color:#fff;font-weight:700" : x === "•" ? "color:#bbb" : ""}">${x}</td>`).join("")}<td class="r">${r.p}</td><td class="r">${r.a}</td></tr>`).join("")}</tbody></table></div><p style="color:#666;margin-top:12px">P présent · A absence non justifiée · J justifiée · C congé · M mission · F formation · S suspension · • non ouvrable</p>`, csv: csvOf(["Matricule", "Nom", ...cols, "Présences", "Absences"], rows.map(r => [r.c.matricule, pname(r.c.matricule), ...r.vals, r.p, r.a])) };
    },
    paie(f) {
      const per = pkey(+f.annee, MOIS.indexOf(f.mois) + 1);
      let xs = db.salaires.filter(x => x.period === per && (!f.agence || x.agence === f.agence) && (!f.poste || x.poste === f.poste) && (!f.mode || x.mode === f.mode) && (!f.statut || x.statut === f.statut) && (!f.grade || x.grade === f.grade));
      const g = f.grouper; const groups = {}; xs.forEach(x => { const k = g ? (g === "agence" ? agL(x.agence) : g === "poste" ? posteL(x.poste) : x.mode) : "Tous"; (groups[k] = groups[k] || []).push(x); });
      const ded = (x, c) => (x.ded.find(d => d.code === c) || {}).amt || 0;
      const line = x => [x.matricule, pname(x.matricule), x.brut, ded(x, "CNPS"), ded(x, "IRPP") + ded(x, "CAC"), x.retenues - ded(x, "CNPS") - ded(x, "IRPP") - ded(x, "CAC"), x.net, x.charges];
      const H = ["Matricule", "Nom", "Brut", "CNPS", "IRPP+CAC", "Autres ret.", "Net", "Charges pat."];
      const trow = (lab, arr) => `<tr style="font-weight:700;background:#f6f6f6"><td colspan="2">${esc(lab)}</td>${[2, 3, 4, 5, 6, 7].map(i => `<td class="r">${money(arr.reduce((a, x) => a + line(x)[i], 0))}</td>`).join("")}</tr>`;
      return { html: head("Livre de paie", `${f.mois} ${f.annee} · ${xs.length} bulletins`) + (xs.length ? `<table><thead><tr>${H.map((h, i) => `<th class="${i > 1 ? "r" : ""}">${h}</th>`).join("")}</tr></thead><tbody>${Object.entries(groups).map(([k, a]) => (g ? `<tr class="gh"><td colspan="8">${esc(k)}</td></tr>` : "") + a.map(x => `<tr>${line(x).map((v, i) => `<td class="${i > 1 ? "r" : ""}">${i > 1 ? money(v) : esc(v)}</td>`).join("")}</tr>`).join("") + (g ? trow("Sous-total " + k, a) : "")).join("")}</tbody><tfoot>${trow("Total général", xs).replace("<tr", "<tr").replace(/background:#f6f6f6/, "")}</tfoot></table>` : `<p style="margin-top:20px">Aucun bulletin pour cette période. Lancez la paie dans Gestion de la Paie › Salaires.</p>`), csv: csvOf(H, xs.map(line)) };
    },
    depenses(f) {
      const xs = db.paiements.filter(p => (!f.type || p.typeDepense === f.type) && (!f.mode || p.mode === f.mode) && (!f.tresor || p.tresor === f.tresor) && (!f.statut || p.statut === f.statut) && (!f.du || p.date >= f.du) && (!f.au || p.date <= f.au)).sort((a, b) => a.date.localeCompare(b.date));
      const byT = {}; xs.forEach(p => byT[p.typeDepense] = (byT[p.typeDepense] || 0) + p.montant);
      return { html: head("Dépenses salariales", `du ${fdate(f.du)} au ${fdate(f.au)}`) + `<div class="meta">${Object.entries(byT).map(([k, v]) => `<div><span>${esc(k)}</span>${money(v)}</div>`).join("")}</div><table><thead><tr><th>Date</th><th>Pièce</th><th>Type</th><th>Trésorerie</th><th>Statut</th><th class="r">Montant</th></tr></thead><tbody>${xs.map(p => `<tr><td>${fdate(p.date)}</td><td>${esc(p.piece || "—")}</td><td>${esc(p.typeDepense)}</td><td>${esc((db.tresors.find(t => t.code === p.tresor) || {}).libelle || p.tresor)}</td><td>${esc(p.statut)}</td><td class="r">${money(p.montant)}</td></tr>`).join("")}</tbody><tfoot><tr><td colspan="5">Total</td><td class="r">${money(xs.reduce((a, p) => a + p.montant, 0))}</td></tr></tfoot></table>`, csv: csvOf(["Date", "Pièce", "Type", "Trésorerie", "Statut", "Montant"], xs.map(p => [p.date, p.piece, p.typeDepense, p.tresor, p.statut, p.montant])) };
    },
    liste(f) {
      let H, rows;
      if (f.liste === "Personnel extérieur") { H = ["Matricule", "Nom", "Type", "Qualification", "Début", "Fin", "Statut"]; rows = db.exterieurs.map(x => [x.matricule, x.nom, x.type, x.qualification, fdate(x.debut), fdate(x.fin), x.statut]); }
      else if (f.liste === "Stagiaires") { H = ["Matricule", "Nom", "École", "Diplôme", "Début", "Fin", "Statut"]; rows = db.stagiaires.map(x => [x.matricule, x.nom, x.ecole, x.diplome, fdate(x.debut), fdate(x.fin), x.statut]); }
      else { const ps = db.personnel.filter(p => (!f.sexe || p.sexe === f.sexe) && (!f.civil || p.statutCivil === f.civil) && (!f.pays || p.pays === f.pays) && (f.liste !== "Personnel employé" || db.contrats.some(c => c.matricule === p.matricule && c.statut !== "Arrêté"))); H = ["Matricule", "Nom et prénom", "Sexe", "Naissance", "Statut civil", "N° CNPS", "Poste", "Embauche"]; rows = ps.map(p => { const c = contractOf(p.matricule) || {}; return [p.matricule, p.nom + " " + p.prenom, p.sexe, fdate(p.dateNaissance), p.statutCivil, p.cnps, posteL(c.poste), fdate(c.dateEmbauche)]; }); }
      return { html: head(f.liste, rows.length + " personnes") + `<table><thead><tr>${H.map(h => `<th>${h}</th>`).join("")}</tr></thead><tbody>${rows.map(r => `<tr>${r.map(x => `<td>${esc(x)}</td>`).join("")}</tr>`).join("")}</tbody></table>`, csv: csvOf(H, rows) };
    },
    dipe(f) {
      const per = pkey(+f.annee, MOIS.indexOf(f.mois) + 1); const xs = db.salaires.filter(x => x.period === per && x.statut !== "Simulé");
      const n = (v, l) => String(Math.round(v || 0)).padStart(l, "0"), a = (v, l) => String(v || "").toUpperCase().slice(0, l).padEnd(l, " ");
      const d = (x, c) => (x.ded.find(z => z.code === c) || {}).amt || 0;
      const lines = xs.map((x, i) => { const p = person(x.matricule) || {}; return [a(f.codeEnr, 3), a(f.numEmp.replace(/\D/g, ""), 10), a(f.cle2, 1), a(f.regime[0], 1), n(f.annee, 4), n(MOIS.indexOf(f.mois) + 1, 2), a((p.cnps || "").replace(/\D/g, ""), 10), a(p.nom + " " + p.prenom, 30), n(x.jours, 2), n(x.brut, 10), n(x.salCnps, 10), n(x.salImp, 10), n(d(x, "IRPP"), 8), n(d(x, "CAC"), 7), n(d(x, "RAV"), 6), n(d(x, "TDL"), 6), n(d(x, "CFC"), 7), n(i + 1, 4)].join(""); });
      const T = k => xs.reduce((s, x) => s + (typeof k === "string" ? x[k] : k(x)), 0);
      return { html: head("Télé-déclaration DIPE", `${f.mois} ${f.annee} · ${f.regime}`) + (xs.length ? `<div class="meta"><div><span>Salariés</span>${xs.length}</div><div><span>Brut</span>${money(T("brut"))}</div><div><span>IRPP</span>${money(T(x => d(x, "IRPP")))}</div><div><span>CAC</span>${money(T(x => d(x, "CAC")))}</div><div><span>Base CNPS</span>${money(T("salCnps"))}</div><div><span>RAV</span>${money(T(x => d(x, "RAV")))}</div><div><span>TDL</span>${money(T(x => d(x, "TDL")))}</div><div><span>CFC</span>${money(T(x => d(x, "CFC")))}</div></div><p style="color:#666;margin:16px 0 6px">Fichier à largeur fixe · ${lines.length} lignes · ${f.codeEnr}${f.numDipe}.txt</p><div class="dipe" style="background:#f4f4f4;color:#111">${esc(lines.join("\n"))}</div>` : `<p style="margin-top:20px">Aucun bulletin validé ou clôturé pour ${f.mois} ${f.annee}.</p>`), csv: lines.join("\r\n") };
    }
  };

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
            : `<h4>Règles de gestion</h4><ul>${(doc.rules || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul><h4>Implémentation (Django + Angular/Next.js)</h4><ul>${(doc.logic || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul>${s.coll ? `<h4>API REST</h4><pre class="code">GET    /api/hr/${s.coll}/?search=&amp;status=&amp;page=
POST   /api/hr/${s.coll}/
GET    /api/hr/${s.coll}/{id}/
PATCH  /api/hr/${s.coll}/{id}/
DELETE /api/hr/${s.coll}/{id}/${(s.workflow || []).map(w => `\nPOST   /api/hr/${s.coll}/{id}/${w.id}/`).join("")}</pre>` : ""}`}</div>`;
      $("#dx", d).onclick = () => d.remove();
      $$("[data-dt]", d).forEach(b => b.onclick = () => { tab = b.dataset.dt; paint(); });
      $$("[data-fl]", d).forEach(b => b.onclick = () => { go(b.dataset.fl); s = byId[b.dataset.fl]; paint(); });
    };
    paint(); document.body.appendChild(d);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { d.remove(); document.removeEventListener("keydown", k); } });
  }
  E.spec = spec;

  /* ============================================================
     COMMAND PALETTE
     ============================================================ */
  function palette() {
    const acts = [{ g: "Actions", t: "Lancer la simulation de paie", run: () => go("paie-salaires") }, { g: "Actions", t: "Nouveau contrat", run: () => { go("rh-personnel-employe"); setTimeout(() => E.form("rh-personnel-employe"), 50); } }, { g: "Actions", t: "Nouvelle personne", run: () => { go("rh-personnel"); setTimeout(() => E.form("rh-personnel"), 50); } }, { g: "Actions", t: "Saisir un congé", run: () => { go("rh-conges"); setTimeout(() => E.form("rh-conges"), 50); } }, { g: "Actions", t: "Démarrer la visite guidée", run: () => tour(0) }, { g: "Actions", t: "Changer de thème", run: () => theme.toggle() }];
    const all = SCREENS.filter(s => !s.hidden).map(s => ({ g: "Écrans", t: s.title, sub: MENUS.find(m => m.id === s.menu).label, run: () => go(s.id) })).concat(acts).concat(db.personnel.map(p => ({ g: "Personnel", t: p.nom + " " + p.prenom, sub: p.matricule, run: () => go("dossier-" + p.matricule) })));
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, une action, un salarié…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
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
    { go: "tableau-de-bord", sel: ".side-nav", t: "Cinq espaces, une barre latérale", p: "Tableau de bord, Configuration, Gestion des RH, Gestion de la Paie et Rapports. Chaque espace se déplie sur ses écrans ; la barre se réduit en icônes avec le bouton en bas." },
    { go: "tableau-de-bord", sel: "[data-tour=kpis]", t: "Le pouls de l'entreprise", p: "Effectifs par nature de contrat, masse salariale de l'année et net à payer du mois. Chaque tuile ouvre la liste correspondante." },
    { go: "tableau-de-bord", sel: "#b-spec", t: "La spec de chaque écran", p: "Ce bouton ouvre la référence de construction : composition, flux entre écrans, règles de gestion, modèle de données et API." },
    { go: "conf-retenues", sel: ".t", t: "Le moteur est paramétrable", p: "Assiettes, avantages, retenues, barèmes et réglementations décrivent tout le calcul : CNPS, IRPP, CAC, CFC, RAV, TDL." },
    { go: "rh-personnel-employe", sel: "[data-tour=new]", t: "Un contrat en 4 étapes", p: "Présentation, Classement, Rémunération, Avantages. Le salaire minimum de la catégorie est contrôlé en direct." },
    { go: "rh-conges", sel: "[data-tour=rowmenu]", t: "Valider, invalider, payer", p: "Le menu ••• de chaque ligne propose uniquement les transitions autorisées par le statut. La sélection multiple permet de valider en masse." },
    { go: "paie-salaires", sel: "[data-tour=simulate]", t: "Simuler, puis valider", p: "Le moteur calcule un bulletin par contrat actif. Validez, invalidez, puis clôturez la période : elle passe en lecture seule." },
    { go: "paie-salaires", sel: "#ptw", t: "Chaque ligne est un bulletin", p: "Cliquez une ligne pour ouvrir le bulletin : gains, retenues, charges patronales et net à payer." },
    { go: "rap-tele-declaration", sel: "[data-tour=generate]", t: "Les états officiels", p: "Fiche de présence, livre de paie, dépenses, registre du personnel et fichier DIPE pour la télé-déclaration." },
    { go: "rap-tele-declaration", sel: "#b-pal", t: "Tout est à ⌘K", p: "Écrans, actions et salariés sont accessibles depuis la recherche. Bonne visite !" }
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

  /* ============================================================
     INTRO + BOOT
     ============================================================ */
  function intro() {
    const act = db.contrats.filter(c => c.statut === "En cours").length;
    const d = document.createElement("div"); d.className = "intro"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Bienvenue");
    d.innerHTML = `<div class="rise intro-brand"><img src="${window.HR_MARK || ""}" alt="" width="44" height="44"><span><b>Brainstore</b> G-HR &amp; Payroll</span></div>
      <h1><span class="word" style="animation-delay:.08s">Les RH.</span> <span class="word" style="animation-delay:.22s;color:var(--fg)">La paie.</span><br><span class="word" style="animation-delay:.36s">Repensées.</span></h1>
      <p class="rise" style="animation-delay:.5s">${SCREENS.length} écrans, 5 espaces, un moteur de paie camerounais complet. Une proposition fonctionnelle de bout en bout, sans backend.</p>
      <div class="btns rise" style="animation-delay:.62s"><button class="btn btn-p" id="i-tour">${ic("spark")}Commencer la visite</button><button class="btn btn-o" id="i-open">Ouvrir l'application ${ic("chev")}</button></div>
      <div class="intro-stats rise" style="animation-delay:.76s"><div><b>${act}</b><span>contrats actifs</span></div><div><b>${SCREENS.length}</b><span>écrans documentés</span></div><div><b>${db.retenues.length + db.avantages.length}</b><span>rubriques de paie</span></div><div><b>⌘K</b><span>pour tout trouver</span></div></div>`;
    document.body.appendChild(d);
    const close = t => { d.classList.add("out"); setTimeout(() => d.remove(), 600); if (t) setTimeout(() => tour(0), 450); };
    $("#i-tour", d).onclick = () => close(true); $("#i-open", d).onclick = () => close(false); $("#i-open", d).focus();
  }
  function boot() {
    root.innerHTML = `${window.HR_FOCUS ? `<div class="focus-banner">${ic("book").replace("<svg", '<svg style="width:14px;height:14px"')}Écran isolé de la build reference · <a href="../../index.html#${window.HR_FOCUS}">Ouvrir dans l'application complète</a></div>` : ""}<div class="app"><aside class="side" id="side" aria-label="Navigation"></aside><div class="col"><header class="top" id="top"></header><main class="main" id="main"></main></div><div class="side-scrim" id="sscrim"></div></div>`;
    window.addEventListener("resize", () => { const a = $(".app"); if (a) a.classList.toggle("mini", SB.mini && !isMobile()); });
    const h = window.HR_FOCUS || location.hash.slice(1);
    go(h || "tableau-de-bord");
    if (window.HR_FOCUS) { setTimeout(() => { const s = E.cur; if (window.HR_FOCUS_OPEN === "form" && s.fields) form(s, null); if (window.HR_FOCUS_OPEN === "spec") spec(s); }, 200); }
    else if (!h) intro();
    window.addEventListener("hashchange", () => { const k = location.hash.slice(1); const cur = E.cur.id === "rh-dossier" ? "dossier-" + E.dossierId : E.cur.id; if (k && k !== cur) go(k); });
  }
  boot();
})();
