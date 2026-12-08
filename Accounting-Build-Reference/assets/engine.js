/* ============================================================
   G-Accounting — prototype engine (no backend, in-memory)
   ============================================================ */
(function () {
  "use strict";
  const SCREENS = window.ACC_SCREENS, MENUS = window.ACC_MENUS, MOIS = window.ACC_MOIS;
  const byId = Object.fromEntries(SCREENS.map(s => [s.id, s]));
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = v => String(v == null ? "" : v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const money = n => (Math.round(+n || 0)).toLocaleString("fr-FR").replace(/ | /g, " ");
  const fdate = d => { if (!d) return "—"; const t = new Date(d + (d.length === 10 ? "T00:00:00" : "")); return isNaN(t) ? d : t.toLocaleDateString("fr-FR", { day: "2-digit", month: "short", year: "numeric" }); };
  const TODAY = "2026-11-27";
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

  /* ---------------- state (G-Accounting) ---------------- */
  const db = window.ACC_SEED();
  const E = window.HRE = { db, view: {}, cur: null, period: { m: 11, y: 2026 } };
  const V = id => E.view[id] || (E.view[id] = { q: "", filter: "", sort: null, page: 1, sel: new Set(), per: ((SCREENS.find(s => s.id === id) || {}).per) || 10 });
  const person = () => null, pname = m => m || "—", contractOf = () => null, posteL = c => c || "—", scale = () => 0;
  const agL = c => (db.agences.find(a => a.code === c) || {}).nom || c || "Toutes";
  const log = (r, txt) => { (r._log = r._log || []).unshift({ t: new Date().toLocaleString("fr-FR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }), u: "Admin", txt }); };
  const fdt = d => d ? fdate(String(d).slice(0, 10)) : "—";
  const CLASSES = window.ACC_CLASSES;
  const p2 = n => String(n).padStart(2, "0");
  const EXO = () => +db.params.exercice;
  const exoOf = y => db.exercices.find(e => +e.annee === +y);
  const acc = n => db.comptes.find(c => c.numero === n);
  const isFinal = n => !db.comptes.some(c => c.numero !== n && c.numero.startsWith(n));
  const finals = () => db.comptes.filter(c => isFinal(c.numero));
  const accL = n => { const a = acc(n); return a ? a.numero + " · " + a.nom : n; };
  const sumD = o => o.lignes.reduce((a, l) => a + (+l.debit || 0), 0), sumC = o => o.lignes.reduce((a, l) => a + (+l.credit || 0), 0);
  const fmtNo = (fmt, n, size, d) => { const t = d || new Date(); return String(fmt).replace("%n", String(n).padStart(size || 1, "0")).replace("%Y", t.getFullYear()).replace("%y", String(t.getFullYear()).slice(2)).replace("%m", p2(t.getMonth() + 1)).replace("%d", p2(t.getDate())).replace("%H", p2(t.getHours())).replace("%M", p2(t.getMinutes())).replace("%S", p2(t.getSeconds())); };
  let sd = 41; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647; const btw = (a, b) => Math.round(a + rnd() * (b - a)); const r1k = x => Math.round(x / 1000) * 1000;

  /* ---- generation of the 2026 books ---- */
  const ops = [], trans = [];
  const mkOp = (date, journal, agence, libelle, lignes, o) => { const op = Object.assign({ id: uid("op"), numero: "", pieceJournal: "", date, journal, agence: agence || "SIEGE", modele: "", transaction: "", libelle, detail: "", pieces: [], lignes: lignes.filter(l => l[2] || l[3]).map(([compte, lib, debit, credit]) => ({ compte, libelle: lib || libelle, debit: Math.round(debit || 0), credit: Math.round(credit || 0) })), statut: "Validée", _log: [] }, o || {}); ops.push(op); return op; };
  const mkTrans = (date, module, type, agence, journal, libelle, statut) => { const t = { id: uid("tr"), numero: fmtNo(db.params.fmtTrans, 0, 0, new Date(date + "T18:" + p2(btw(0, 59)) + ":" + p2(btw(0, 59)))), module, type, agence, journal, libelle, description: "", periode: date.slice(0, 7), statut: statut || "Validée", _log: [] }; trans.push(t); return t; };
  { // opening entry (à-nouveaux)
    const D = [["2132", 8.5e6], ["2313", 210e6], ["2441", 9e6], ["2444", 3e6], ["2451", 980e6], ["2751", 2.5e6], ["3351", 18.4e6], ["4111", 14.25e6], ["4452", 1.88e6], ["5211", 48.6e6], ["5212", 12.3e6], ["5531", 1.265e6], ["5532", 842500], ["5711", 2.35e6]];
    const C = [["2813", 3.4e6], ["2831", 42e6], ["2844", 6e6], ["2845", 392e6], ["4011", 23.8e6], ["4012", 9.6e6], ["4311", 6.45e6], ["4471", 3.21e6], ["4441", 4.12e6], ["1621", 180e6], ["1013", 500e6], ["111", 40e6], ["118", 60e6]];
    const diff = D.reduce((a, x) => a + x[1], 0) - C.reduce((a, x) => a + x[1], 0);
    mkOp("2026-01-01", "AN", "SIEGE", "À-nouveaux de l'exercice 2026", D.map(([c, m]) => [c, "À-nouveau", m, 0]).concat(C.map(([c, m]) => [c, "À-nouveau", 0, m])).concat([["121", "À-nouveau", 0, diff]]), { auto: "AN" });
  }
  const AG = [["BTA", .45], ["YDE", .35], ["DLA", .2]];
  let loanCap = 180e6, prevVat = null, prevSoc = { cnps: 6.45e6, irpp: 3.21e6 }, prevNet = 0;
  for (let m = 1; m <= 11; m++) {
    const last = new Date(Date.UTC(2026, m, 0)).getUTCDate(), ym = "2026-" + p2(m), nov = m === 11;
    const end = nov ? 26 : last, frac = nov ? 26 / 30 : 1, season = 1 + .18 * Math.cos((m - 12) / 12 * 2 * Math.PI) + (m === 8 ? .12 : 0);
    const D = d => ym + "-" + p2(Math.min(d, end));
    let cashIn = 0, vatOut = 0, vatIn = 0, momo = 0, om = 0;
    // G-Booking imports per agency
    const tR = mkTrans(D(end), "G-Booking", "Réservations", "", "BKG", "Recettes billetterie et bagages · " + window.ACC_MOIS[m - 1] + " 2026", nov ? "Non validée" : "Validée");
    const tC = mkTrans(D(end), "G-Booking", "Colisage", "", "BKG", "Recettes messagerie · " + window.ACC_MOIS[m - 1] + " 2026", nov ? "Non validée" : "Validée");
    const tD = mkTrans(D(end), "G-Booking", "Dépenses", "", "BKG", "Frais de route · " + window.ACC_MOIS[m - 1] + " 2026", nov ? "Non validée" : "Validée");
    AG.forEach(([ag, w]) => {
      const bil = r1k(108e6 * w * season * frac * (0.94 + rnd() * .12)), bag = r1k(2.6e6 * w * frac * (0.9 + rnd() * .2));
      const tot = bil + bag, mm = r1k(tot * .08), o = r1k(tot * .04), cash = tot - mm - o; cashIn += cash; momo += mm; om += o;
      mkOp(D(end), "BKG", ag, `Recettes billetterie ${ag} · ${window.ACC_MOIS[m - 1]}`, [["5711", "Espèces encaissées", cash, 0], ["5531", "Ventes MTN MoMo", mm, 0], ["5532", "Ventes Orange Money", o, 0], ["7061", "Billets vendus", 0, bil], ["7062", "Bagages", 0, bag]], { transaction: tR.numero, statut: nov ? "Brouillon" : "Validée", auto: "IMP" });
      const ttc = r1k(9.2e6 * w * frac * (0.9 + rnd() * .2)), ht = Math.round(ttc / 1.1925), tva = ttc - ht; cashIn += ttc; vatOut += tva;
      mkOp(D(end), "BKG", ag, `Recettes messagerie ${ag} · ${window.ACC_MOIS[m - 1]}`, [["5711", "Colis et courrier", ttc, 0], ["7063", "Messagerie HT", 0, ht], ["4431", "TVA 19,25 %", 0, tva]], { transaction: tC.numero, statut: nov ? "Brouillon" : "Validée", auto: "IMP" });
      const fr = r1k(4.1e6 * w * frac * (0.9 + rnd() * .2)); cashIn -= fr;
      mkOp(D(end), "BKG", ag, `Frais de route ${ag} · ${window.ACC_MOIS[m - 1]}`, [["6188", "Péages, rations, rabatteurs", fr, 0], ["5711", "Caisse", 0, fr]], { transaction: tD.numero, statut: nov ? "Brouillon" : "Validée", auto: "IMP" });
    });
    if (nov) { cashIn = 0; }
    // cash → bank
    const prevCash = m === 1 ? 0 : 0;
    [7, 14, 21, 28].forEach((d, i) => { if (nov && d > 21) return; const amt = r1k((nov ? 95e6 * .62 : cashIn * .92) / (nov ? 3 : 4)); mkOp(D(d), "BQ1", "SIEGE", "Versement caisse centrale → Afriland", [["5211", "Versement", amt, 0], ["5711", "Versement", 0, amt]], { modele: "VERS", pieces: ["bordereau-" + ym + "-" + i + ".pdf"] }); });
    if (!nov || true) mkOp(D(nov ? 20 : 27), "BQ1", "SIEGE", "Reversement marchands Mobile Money → banque", [["5211", "Reversement", r1k((momo || 8e6) * .9 + (om || 4e6) * .9), 0], ["5531", "MTN MoMo", 0, r1k((momo || 8e6) * .9)], ["5532", "Orange Money", 0, r1k((om || 4e6) * .9)]]);
    // purchases
    let toPay = 0;
    [[4, "Tradex", .55], [18, "Total Energies", .45]].forEach(([d, f, w]) => { if (nov && d > 26) return; const ht = r1k(26.5e6 * season * w * (0.95 + rnd() * .1)), tva = Math.round(ht * .1925); vatIn += tva; toPay += ht + tva; mkOp(D(d), "ACH", "SIEGE", `Carburant ${f} · ${window.ACC_MOIS[m - 1]}`, [["6053", "Gasoil", ht, 0], ["4452", "TVA récupérable", tva, 0], ["4011", f, 0, ht + tva]], { modele: "CARBU", pieces: ["facture-" + f.toLowerCase().replace(/\s/g, "") + "-" + ym + ".pdf"] }); });
    { const ht = r1k(4.2e6 * (0.8 + rnd() * .5)), tva = Math.round(ht * .1925); vatIn += tva; toPay += ht + tva; mkOp(D(12), "ACH", "BTA", "Entretien et réparations bus · Garage Mbarga", [["6241", "Main d'œuvre et ingrédients", ht, 0], ["4452", "TVA récupérable", tva, 0], ["4011", "Garage Mbarga", 0, ht + tva]], { modele: "FACT", pieces: ["fact-garage-" + ym + ".pdf"] }); }
    { const ht = r1k(2.1e6 * (0.7 + rnd() * .6)), tva = Math.round(ht * .1925); vatIn += tva; toPay += ht + tva; mkOp(D(16), "ACH", "SIEGE", "Pièces de rechange · CFAO Motors", [["6021", "Pièces de rechange", ht, 0], ["4452", "TVA récupérable", tva, 0], ["4011", "CFAO Motors", 0, ht + tva]], { modele: "FACT" }); }
    if (!nov) mkOp(D(25), "BQ1", "SIEGE", "Règlement fournisseurs · " + window.ACC_MOIS[m - 1], [["4011", "Fournisseurs du mois", toPay + (m === 1 ? 23.8e6 : 0), 0], ["5211", "Virements", 0, toPay + (m === 1 ? 23.8e6 : 0)]], { modele: "REGF" });
    if (m === 2) mkOp(D(10), "BQ1", "SIEGE", "Reversement partenaires transporteurs (solde 2025)", [["4012", "Bluebird Express, Nganga", 9.6e6, 0], ["5211", "Virement", 0, 9.6e6]]);
    // overheads
    mkOp(D(5), "BQ1", "SIEGE", "Loyer gare de Douala", [["6222", "Loyer", 1.8e6, 0], ["5211", "Virement", 0, 1.8e6]]);
    { const el = r1k(.62e6 + rnd() * .2e6), te = r1k(.38e6 + rnd() * .15e6); mkOp(D(9), "BQ1", "SIEGE", "Électricité ENEO", [["6052", "ENEO", el, 0], ["5211", "Prélèvement", 0, el]]); mkOp(D(9), "BQ1", "SIEGE", "Téléphone, internet et crédit SMS", [["6281", "MTN Business", te, 0], ["5211", "Prélèvement", 0, te]]); }
    if ([1, 4, 7, 10].includes(m)) mkOp(D(3), "BQ1", "SIEGE", "Prime d'assurance flotte (trimestre)", [["6252", "Activa Assurances", 9.6e6, 0], ["5211", "Virement", 0, 9.6e6]], { pieces: ["avis-echeance-activa.pdf"] });
    if (m === 3) mkOp(D(15), "BQ1", "SIEGE", "Patentes et licences de transport 2026", [["6412", "Impôts et taxes", 4.8e6, 0], ["5211", "Paiement", 0, 4.8e6]]);
    if (m === 6) { mkOp(D(8), "OD", "SIEGE", "Honoraires commissaire aux comptes 2025", [["6324", "Cabinet Ngono & Associés", 3.5e6, 0], ["4011", "Cabinet Ngono & Associés", 0, 3.5e6]]); mkOp(D(28), "BQ1", "SIEGE", "Règlement honoraires CAC", [["4011", "Cabinet Ngono", 3.5e6, 0], ["5211", "Virement", 0, 3.5e6]]); }
    mkOp(D(nov ? 26 : last), "BQ1", "SIEGE", "Frais de tenue de compte Afriland", [["6313", "Frais bancaires", 120000, 0], ["5211", "Afriland", 0, 120000]]);
    if ([3, 6, 9].includes(m)) mkOp(D(last), "BQ1", "SIEGE", "Intérêts créditeurs du trimestre", [["5211", "Afriland", 180000, 0], ["7711", "Intérêts", 0, 180000]]);
    // loan
    { const int = r1k(loanCap * .09 / 12); mkOp(D(20), "BQ1", "SIEGE", "Échéance emprunt Afriland n°" + m, [["1621", "Capital", 3e6, 0], ["6712", "Intérêts", int, 0], ["5211", "Prélèvement", 0, 3e6 + int]]); loanCap -= 3e6; }
    // bus contract rental
    if (m % 2 === 0) { const ht = r1k(4.5e6 + rnd() * 3e6), tva = Math.round(ht * .1925); mkOp(D(11), "VTE", "DLA", "Location de 2 bus · séminaire " + ["MINEPAT", "Orange Cameroun", "Université de Douala", "Brasseries", "SODECOTON"][m / 2 - 1] || "Client", [["4111", "Client", ht + tva, 0], ["7073", "Location de bus", 0, ht], ["4431", "TVA 19,25 %", 0, tva]]); vatOut += tva; if (!nov) mkOp(D(26), "BQ1", "SIEGE", "Encaissement location de bus", [["5211", "Virement client", ht + tva, 0], ["4111", "Client", 0, ht + tva]], { modele: "ENCC" }); }
    if (m === 1) mkOp(D(22), "BQ1", "SIEGE", "Encaissement créances clients 2025", [["5211", "Virements", 14.25e6, 0], ["4111", "Clients", 0, 14.25e6]], { modele: "ENCC" });
    // social and tax settlements of previous month
    mkOp(D(15), "BQ1", "SIEGE", "Paiement CNPS et IRPP · " + window.ACC_MOIS[(m + 10) % 12], [["4311", "CNPS", prevSoc.cnps, 0], ["4471", "IRPP, CAC, CFC, RAV", prevSoc.irpp, 0], ["5211", "Prélèvement DGI / CNPS", 0, prevSoc.cnps + prevSoc.irpp]]);
    if (m === 1) mkOp(D(15), "BQ1", "SIEGE", "Paiement TVA due décembre 2025", [["4441", "TVA due", 4.12e6, 0], ["5211", "Télépaiement", 0, 4.12e6]]);
    if (prevVat) { mkOp(D(14), "OD", "SIEGE", "Liquidation TVA · " + window.ACC_MOIS[(m + 10) % 12], [["4431", "TVA facturée", prevVat.out, 0], ["4452", "TVA récupérable", 0, prevVat.in], prevVat.out >= prevVat.in ? ["4441", "TVA due", 0, prevVat.out - prevVat.in] : ["4441", "Crédit de TVA", prevVat.in - prevVat.out, 0]], { modele: "TVA" }); if (prevVat.out > prevVat.in) mkOp(D(15), "BQ1", "SIEGE", "Paiement TVA due", [["4441", "TVA due", prevVat.out - prevVat.in, 0], ["5211", "Télépaiement", 0, prevVat.out - prevVat.in]]); }
    if (prevNet) mkOp(D(3), "BQ1", "SIEGE", "Virement des salaires · " + window.ACC_MOIS[(m + 10) % 12], [["4221", "Salaires nets", prevNet, 0], ["5211", "Virement groupé", 0, prevNet]]);
    // payroll (not yet for November)
    if (!nov) { const brut = r1k(38.4e6 + m * 60000 + (m === 7 ? 2.2e6 : 0)), cnpsS = Math.round(brut * .042), irpp = r1k(brut * .081), pat = Math.round(brut * .1195), net = brut - cnpsS - irpp; const t = mkTrans(D(last), "G-HR & Payroll", "Salaires", "", "PAIE", "Paie de " + window.ACC_MOIS[m - 1] + " 2026"); mkOp(D(last), "PAIE", "SIEGE", "Salaires de " + window.ACC_MOIS[m - 1] + " 2026", [["6611", "Salaires bruts", brut, 0], ["6641", "Charges patronales CNPS", pat, 0], ["4221", "Nets à payer", 0, net], ["4311", "CNPS (salarié + patronal)", 0, cnpsS + pat], ["4471", "IRPP, CAC et taxes retenus", 0, irpp]], { transaction: t.numero, auto: "IMP" }); prevSoc = { cnps: cnpsS + pat, irpp }; prevNet = net; }
    // depreciation (month end)
    if (!nov) mkOp(D(last), "OD", "SIEGE", "Dotations aux amortissements · " + window.ACC_MOIS[m - 1], [["6813", "Corporelles", 9.15e6 + (m > 7 ? 1.42e6 : 0), 0], ["6812", "Incorporelles", 240000, 0], ["2845", "Matériel de transport", 0, 8.2e6 + (m > 7 ? 1.42e6 : 0)], ["2831", "Bâtiments", 0, 700000], ["2844", "Matériel et mobilier", 0, 250000], ["2813", "Logiciels", 0, 240000]], { modele: "DOTA" });
    if (m === 7) { mkOp(D(6), "ACH", "SIEGE", "Acquisition bus Yutong ZK6122 (LT 819 KZ)", [["2451", "Bus Yutong 70 places", 85e6, 0], ["4011", "CFAO Motors", 0, 85e6]], { pieces: ["facture-cfao-yutong.pdf", "carte-grise-lt819kz.pdf"] }); mkOp(D(10), "BQ1", "SIEGE", "Règlement bus Yutong (1/2)", [["4011", "CFAO Motors", 42.5e6, 0], ["5211", "Virement", 0, 42.5e6]]); mkOp("2026-09-10", "BQ1", "SIEGE", "Règlement bus Yutong (2/2)", [["4011", "CFAO Motors", 42.5e6, 0], ["5211", "Virement", 0, 42.5e6]]); }
    if (m === 5) mkOp(D(21), "CAI", "BTA", "Achat fournitures de bureau", [["6055", "Rames, cartouches, reçus", 385000, 0], ["5711", "Caisse centrale", 0, 385000]]);
    prevVat = { out: vatOut, in: vatIn };
  }
  // November drafts
  mkOp("2026-11-24", "ACH", "BTA", "Facture garage Bertoua (à compléter)", [["6241", "Réparation embrayage CE 478 ED", 1250000, 0], ["4452", "TVA récupérable", 240625, 0], ["4011", "Garage Mbarga", 0, 1450000]], { statut: "Brouillon", modele: "FACT" });
  mkOp("2026-11-26", "OD", "SIEGE", "Régularisation compte d'attente", [["4711", "Écart de caisse à analyser", 0, 35000], ["6188", "Frais de route non justifiés", 35000, 0]], { statut: "Brouillon" });
  ops.sort((a, b) => a.date.localeCompare(b.date) || (a.journal === "AN" ? -1 : 0));
  ops.forEach((o, i) => { o.numero = fmtNo(db.params.fmtOpe, i + 1, db.params.tailleOpe, new Date(o.date + "T12:00:00")); o._log = [{ t: fdate(o.date), u: o.auto === "IMP" ? "Import" : "comptable", txt: o.auto === "IMP" ? "Importée (" + o.transaction + ")" : "Saisie" }]; if (o.statut === "Validée") o._log.unshift({ t: fdate(o.date), u: "chef.comptable", txt: "Brouillon → Validée" }); });
  db.params.dernierOpe = ops.length;
  const jn = {}; ops.filter(o => o.statut === "Validée").forEach(o => { const j = db.journaux.find(x => x.code === o.journal); jn[o.journal] = (jn[o.journal] || 0) + 1; o.pieceJournal = fmtNo(j.format, jn[o.journal], j.taille, new Date(o.date + "T12:00:00")); j.dernierNo = jn[o.journal]; });
  db.operations = ops.reverse(); db.transactions = trans.reverse(); db.params.dernierTrans = trans.length;

  db.comptes.sort((a, b) => a.numero < b.numero ? -1 : 1);
  /* ---- balances (cached) ---- */
  let BC = null, BT = 0;
  E.dirty = () => { BC = null; };
  const inExo = o => o.date.slice(0, 4) === String(EXO());
  E.bal = n => {
    if (!BC || Date.now() - BT > 800) { BC = {}; BT = Date.now(); db.operations.forEach(o => { if (o.statut !== "Validée" || !inExo(o)) return; o.lignes.forEach(l => { const x = BC[l.compte] = BC[l.compte] || { d: 0, c: 0 }; x.d += +l.debit || 0; x.c += +l.credit || 0; }); }); db.comptes.forEach(c => { if (+c.soldeInit) { const x = BC[c.numero] = BC[c.numero] || { d: 0, c: 0 }; if (c.soldeInit > 0) x.d += +c.soldeInit; else x.c -= +c.soldeInit; } }); }
    let d = 0, c = 0; for (const k in BC) if (k.startsWith(n)) { d += BC[k].d; c += BC[k].c; } return { d, c, s: d - c };
  };
  E.nextNo = (s, r) => { const P = db.params; if (s.coll === "operations") return fmtNo(P.fmtOpe, ++P.dernierOpe, P.tailleOpe, new Date((r.date || TODAY) + "T12:00:00")); return "N-" + Date.now() % 100000; };
  const exoOpen = d => { const e = db.exercices.find(x => d >= x.debut && d <= x.fin); return e && e.statut === "En cours"; };
  E.checkEntry = (o, forValidate) => {
    const P = db.params, errs = [], lineErr = {};
    const j = db.journaux.find(x => x.code === o.journal);
    if (!o.libelle || !String(o.libelle).trim()) errs.push("Saisissez le libellé de l'écriture.");
    if (!o.date) errs.push("Saisissez la date.");
    else if (!exoOpen(o.date) && P.saisieHorsExercice !== "Oui") errs.push("La date doit appartenir à un exercice en cours.");
    if (!j) errs.push("Choisissez un journal."); else if (j.statut !== "Ouvert") errs.push("Le journal " + j.code + " est fermé.");
    const L = o.lignes.filter(l => l.compte || +l.debit || +l.credit);
    if (L.length < 2) errs.push("Une écriture compte au moins deux lignes.");
    L.forEach((l, i) => { const a = acc(l.compte); let e = ""; if (!a) e = "Compte inexistant"; else if (P.saisieFinaux === "Oui" && !isFinal(l.compte)) e = "Compte non final (utilisez un sous-compte)"; else if (db.comptes.some(c => l.compte.startsWith(c.numero) && c.statut === "Fermé")) e = "Compte fermé"; else if (+l.debit && +l.credit) e = "Débit ou crédit, pas les deux"; else if (!(+l.debit) && !(+l.credit)) e = "Montant manquant"; else if (+l.debit < 0 || +l.credit < 0) e = "Montant négatif"; if (e) lineErr[o.lignes.indexOf(l)] = e; });
    if (Object.keys(lineErr).length) errs.push(Object.keys(lineErr).length + " ligne(s) en erreur.");
    if (j && j.comptes && L.length && !L.some(l => j.comptes.split(",").map(x => x.trim()).filter(Boolean).some(p => l.compte.startsWith(p)))) errs.push(`Le journal ${j.code} doit mouvementer un compte ${j.comptes}.`);
    if (forValidate) {
      const ec = sumD(o) - sumC(o); if (ec && P.equilibreObligatoire === "Oui") errs.push(`Écriture déséquilibrée : écart de ${money(Math.abs(ec))} XAF au ${ec > 0 ? "débit" : "crédit"}.`);
      if (P.pieceObligatoire === "Oui" && !(o.pieces || []).length) errs.push("Joignez au moins une pièce justificative.");
    }
    return { errs, lineErr };
  };
  E.hooks = {
    blank(s, r) {
      const P = db.params;
      if (s.id === "conf-exercices") { const y = Math.max(...db.exercices.map(e => +e.annee)) + 1; Object.assign(r, { annee: y, debut: y + "-01-01", fin: y + "-12-31", regime: "Réel" }); }
      if (s.id === "conf-plan") Object.assign(r, { agence: "", soldeInit: 0, serie: "Non", nbre: 10, debutSerie: 1, statut: "Ouvert" });
      if (s.id === "conf-journaux") Object.assign(r, { imputation: "Manuel", taille: 4, dernierNo: 0, gestionnaires: ["admin"], statut: "Ouvert", comptes: "" });
      if (s.id === "conf-modeles") Object.assign(r, { typeEdit: "Édition libre", flux: [], gestionnaires: ["admin", "comptable"], statut: "Actif" });
    },
    validate(s, r, errs, keys) {
      const has = k => keys.includes(k);
      if (s.id === "conf-plan" && has("numero") && r.numero) {
        const n = String(r.numero).trim();
        if (!/^\d{1,12}$/.test(n)) errs.numero = "Chiffres uniquement (1 à 12)";
        else if (db.comptes.some(c => c.numero === n && c.id !== r.id)) errs.numero = "Ce compte existe déjà";
        else if (n.length > 1 && !db.comptes.some(c => c.id !== r.id && n.startsWith(c.numero) && c.numero.length < n.length)) errs.numero = "Aucun compte parent : créez d'abord " + n.slice(0, -1);
        else { const par = db.comptes.filter(c => c.id !== r.id && n.startsWith(c.numero) && c.numero.length < n.length).sort((a, b) => b.numero.length - a.numero.length)[0]; if (par && isFinal(par.numero) && db.operations.some(o => o.lignes.some(l => l.compte === par.numero))) errs.numero = "Le compte " + par.numero + " est déjà mouvementé : impossible d'y créer un sous-compte"; }
      }
      if (s.id === "conf-plan" && has("nbre") && r.serie === "Oui" && !(+r.nbre >= 1 && +r.nbre <= 500)) errs.nbre = "Entre 1 et 500";
      if (s.id === "conf-exercices" && has("annee")) { if (db.exercices.some(e => +e.annee === +r.annee && e.id !== r.id)) errs.annee = "Cet exercice existe déjà"; const months = (Date.parse(r.fin) - Date.parse(r.debut)) / 864e5 / 30.44; if (r.debut && r.fin && (months < 5.9 || months > 24.1)) errs.fin = "Durée entre 6 et 24 mois"; if (r.debut && r.fin && db.exercices.some(e => e.id !== r.id && e.statut !== "Annulé" && r.debut <= e.fin && r.fin >= e.debut)) errs.debut = "Chevauche un autre exercice"; }
      if (s.id === "conf-journaux" && has("comptes") && r.comptes) { const bad = r.comptes.split(",").map(x => x.trim()).filter(p => p && !db.comptes.some(c => c.numero.startsWith(p) || p.startsWith(c.numero) && c.numero.length === p.length)); if (bad.length) errs.comptes = "Préfixe sans compte : " + bad.join(", "); }
    },
    sample(s, r) {
      if (s.id === "conf-plan") Object.assign(r, { numero: r.numero || "4712", nom: r.nom || "Écarts de caisse à analyser" });
      if (s.id === "conf-journaux") Object.assign(r, { code: r.code || "BQ3", libelle: r.libelle || "Banque SGC", comptes: r.comptes || "5212", format: r.format || "BQ3-%n/%y" });
    },
    afterSave(s, r, isNew) {
      if (s.id === "conf-plan") { r.numero = String(r.numero).trim(); r.classe = r.numero[0]; if (r.serie === "Oui") { const n = +r.nbre || 0, st = +r.debutSerie || 1; let made = 0; for (let i = 0; i < n; i++) { const num = r.numero + String(st + i).padStart(3, "0"); if (!acc(num)) { db.comptes.push({ id: uid("ac"), numero: num, nom: r.nom + " " + (i + 1), classe: r.numero[0], agence: r.agence, soldeInit: 0, statut: "Ouvert", description: "", _log: [{ t: "", u: "Admin", txt: "Créé en série" }] }); made++; } } r.serie = "Non"; setTimeout(() => E.toast(made + " sous-compte(s) créés sous " + r.numero, "plus"), 400); } db.comptes.sort((a, b) => a.numero < b.numero ? -1 : 1); E.dirty(); }
      if (s.id === "conf-exercices" && isNew) r.statut = "En cours";
      if (s.id === "conf-journaux" && !r.format) r.format = r.code + "-%n/%y";
      if (s.id === "conf-modeles" && isNew) r.statut = "Actif";
    },
    guard(s, r, w) {
      if (s.id === "saisie-operations" && w.id === "validate") { const c = E.checkEntry(r, true); if (c.errs.length) return c.errs.join(" "); }
      if (s.id === "saisie-operations" && w.id === "invalidate" && !exoOpen(r.date)) return "L'exercice de cette écriture est clôturé.";
      if (s.id === "conf-exercices" && w.id === "close") { const xs = db.operations.filter(o => o.date >= r.debut && o.date <= r.fin); const dr = xs.filter(o => o.statut === "Brouillon").length; if (dr) return `${dr} écriture(s) en brouillon sur l'exercice ${r.annee} : validez-les ou supprimez-les avant la clôture.`; const att = E.bal("47"); if (att.s) return "Le compte d'attente 47 n'est pas soldé (" + money(Math.abs(att.s)) + " XAF)."; }
      if (s.id === "conf-exercices" && w.id === "cancel" && db.operations.some(o => o.date >= r.debut && o.date <= r.fin)) return "L'exercice contient des écritures.";
      if (s.id === "conf-exercices" && w.id === "reopen") { const nx = exoOf(+r.annee + 1); if (nx && db.operations.some(o => o.date.startsWith(String(nx.annee)) && o.statut === "Validée" && o.auto !== "AN")) return "L'exercice " + nx.annee + " contient déjà des écritures validées."; }
      if (s.id === "saisie-transactions" && w.id === "invalidate" && db.operations.some(o => o.transaction === r.numero && !exoOpen(o.date))) return "Une écriture de la transaction appartient à un exercice clôturé.";
      return "";
    }
  };
  const ADD_ICONS = { chart: "M4 20V10M10 20V4M16 20v-7M22 20H2", box: "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10", scale: "M12 3v18M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0zM8 21h8", up: "M12 20V8M6 14l6-6 6 6M4 4h16", bank: "M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18M12 3l9 5H3z" }; Object.assign(P, ADD_ICONS);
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
      case "datetime": return `<td class="num" style="white-space:nowrap">${fdt(v)}</td>`;
      case "acct": return `<td><span class="acct l${String(v).length}" style="padding-left:${(String(v).length - 1) * 12}px">${esc(v)}</span></td>`;
      case "solde": return `<td class="r num" style="white-space:nowrap">${!v ? "—" : money(Math.abs(v)) + (v > 0 ? " D" : " C")}</td>`;
      case "eq": return `<td>${!v ? ic("check", "ok") : `<span class="chip">Écart ${money(Math.abs(v))}</span>`}</td>`;
      case "progress": return `<td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:70px"><i style="width:${Math.round(v * 100)}%"></i></div><span class="tiny num">${Math.round(v * 100)} %</span></div></td>`;
      case "person": { const p = person(r.matricule) || {}; const c = contractOf(r.matricule); return `<td><div class="pname"><span class="avatar">${initials((p.nom || "") + " " + (p.prenom || ""))}</span><div><b>${esc(p.nom ? p.nom + " " + p.prenom : r.nom || r.matricule)}</b><span>${esc(c ? posteL(c.poste) : "")}</span></div></div></td>`; }
      default: return `<td class="${col.wrap ? "wrap" : ""}">${esc(v === "" || v == null ? "—" : v)}</td>`;
    }
  };
  const rowLabel = (s, r) => (r.numero && r.nom ? r.numero + " · " + r.nom : "") || (r.annee ? "Exercice " + r.annee : "") || r.ticket || r.numero || r.piece || r.immat || r.libelle || r.designation || r.nom || (r.trajet ? r.trajet + " · " + (r.debut || r.arrivee || "") : "") || r.libelle || r.nom || r.intitule || r.motif || r.code || r.typeDepense || "Enregistrement";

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
      <div class="side-mod"><span>Module</span><b>G-Accounting · Exercice ${db.params.exercice}</b></div>
      <button class="side-search" id="b-pal" title="Rechercher (⌘K)">${ic("search")}<span>Rechercher</span><kbd class="kbd">⌘K</kbd></button>
      <nav class="side-nav" aria-label="Menus">${MENUS.map(m => {
        const subs = SCREENS.filter(x => x.menu === m.id && !x.hidden), single = subs.length === 1, on = m.id === s.menu, exp = !!SB.exp[m.id];
        return `<div class="sg ${on ? "on" : ""} ${exp ? "exp" : ""}"><button class="sg-h ${single && on ? "cur" : ""}" ${single ? `data-go="${subs[0].id}"` : `data-exp="${m.id}" aria-expanded="${exp}"`} title="${esc(m.label)}">${ic(MENU_IC[m.id])}<span>${esc(m.label)}</span>${m.id === "saisie" && db.operations.some(o => o.statut === "Brouillon") ? `<em class="badge num" title="Écritures à valider">${db.operations.filter(o => o.statut === "Brouillon").length}</em>` : ""}${single ? "" : `<i class="sg-c">${ic("chev")}</i>`}</button>
        ${single ? "" : `<div class="sg-l"><div>${subs.map(x => `<button class="si ${x.id === curId ? "on" : ""}" data-go="${x.id}" ${x.id === curId ? 'aria-current="page"' : ""}>${esc(x.title)}</button>`).join("")}</div></div>`}</div>`;
      }).join("")}</nav>
      <div class="side-foot"><span class="avatar">AD</span><div class="sf-t"><b>Admin</b><span>Chef comptable · Siège</span></div><button class="icon-btn" id="b-mini" title="${SB.mini ? "Déployer" : "Réduire"} la barre latérale" aria-label="Réduire la barre latérale">${ic(SB.mini ? "dright" : "dleft")}</button></div>`;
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
    const R = { dashboard, settings, report }[s.kind] || crud;
    main.innerHTML = `<div class="page">${s.kind !== "dashboard" ? header(s) : ""}<div id="body"></div></div>`;
    R(s, $("#body"));
  }
  const header = (s, actions = "") => `<header class="ph"><div class="ph-txt"><div class="eyebrow">${esc(MENUS.find(m => m.id === s.menu).label)} · Exercice ${esc(db.params.exercice)}</div><h1 class="h1">${esc(s.title)}</h1><p class="sub">${esc(s.subtitle || "")}</p></div><div class="ph-act" id="ph-act">${actions}</div></header>`;

  /* ============================================================
     GENERIC CRUD
     ============================================================ */
  function rowsOf(s) {
    const v = V(s.id); let rows = (s.coll === "operations" ? db[s.coll].filter(r => r.date.slice(0, 4) === String(db.params.exercice)) : db[s.coll]).slice();
    if (v.filter && (s.filter || s.status)) { const k = (s.filter || s.status).k; rows = rows.filter(r => String(r[k]) === v.filter); }
    if (v.q) { const q = v.q.toLowerCase(); rows = rows.filter(r => (JSON.stringify(r) + " " + (r.matricule ? pname(r.matricule) : "")).toLowerCase().includes(q)); }
    const sk = v.sort || (s.sort ? { k: s.sort, d: 1 } : null);
    if (sk) { const col = (s.columns || []).find(c => c.k === sk.k) || { k: sk.k }; const val = r => col.calc ? col.calc(r, db) : col.k === "_nom" ? pname(r.matricule) : r[col.k]; rows.sort((a, b) => { const x = val(a), y = val(b); return (typeof x === "number" && typeof y === "number" ? x - y : String(x).localeCompare(String(y), "fr", { numeric: true })) * sk.d; }); }
    return rows;
  }
  function crud(s, body) {
    const v = V(s.id);
    $("#ph-act").innerHTML = (s.toolbar || []).map(t => `<button class="btn btn-s" data-tb="${t.id}">${ic(t.icon)}${esc(t.label)}</button>`).join("") + (s.noNew ? "" : `<button class="btn btn-p" id="b-new" data-tour="new">${ic("plus")}${esc(s.newLabel || "Nouveau")}</button>`);
    const bn = $("#b-new"); if (bn) bn.onclick = () => form(s, null);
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
      const a = s.workflow.find(w => w.id === id); const ok = sel.filter(r => a.from.includes(r[s.status.k]) && !(E.hooks.guard && E.hooks.guard(s, r, a)));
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
    const gd = E.hooks && E.hooks.guard && E.hooks.guard(s, r, w); if (gd) return E.alert({ title: w.label + " impossible", text: gd, ok: "Compris", cancel: "" });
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
    if (w.effect && EFFECT[w.effect]) EFFECT[w.effect](r, note || "", s);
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
    if (f.type === "select" || f.type === "seg") return esc(optLabel(f, v) || "—");
    return esc(v === "" || v == null ? "—" : v) + (f.unit && v !== "" && v != null ? " " + f.unit : "");
  }
  function detail(s, r) {
    if (s.editor && RUN.viewEntry) return RUN.viewEntry(s, r);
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
    if (s.editor && RUN[s.editor]) return RUN[s.editor](s, rec, preset);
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
        case "code": inp = `<textarea class="in mono" id="${id}" data-k="${f.k}" rows="7" spellcheck="false">${esc(v)}</textarea>`; break;
        case "chips": inp = `<div class="chips" id="${id}">${opts(f).map(o => `<button type="button" class="${(v || []).includes(o[0]) ? "on" : ""}" data-chip="${f.k}" data-v="${esc(o[0])}">${esc(o[1])}</button>`).join("")}</div>`; break;
        case "lines": inp = `<div id="${id}" style="display:flex;flex-direction:column;gap:8px">${(v || []).map((l, i) => `<div style="display:flex;gap:8px"><select class="in" data-line="${i}" data-lk="code">${opts(f).map(o => `<option value="${esc(o[0])}" ${o[0] === l.code ? "selected" : ""}>${esc(o[1])}</option>`).join("")}</select><div class="unit" style="flex:0 0 170px"><input class="in num" data-line="${i}" data-lk="montant" inputmode="numeric" value="${esc(l.montant)}" aria-label="Montant"><em>XAF</em></div><button type="button" class="icon-btn" data-rmline="${i}" aria-label="Retirer">${ic("x")}</button></div>`).join("")}<button type="button" class="btn btn-s btn-sm" style="align-self:flex-start" data-addline="${f.k}">${ic("plus")}Ajouter un avantage</button></div>`; break;
        default: {
          const t = f.type === "date" ? "date" : f.type === "time" ? "time" : f.type === "number" || f.type === "money" ? "text" : f.type === "email" ? "email" : "text";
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
      if (E.hooks && E.hooks.derive) E.hooks.derive(s, r, k);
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
        { label: "Remplir avec un exemple", icon: "wand", run: () => { if (E.hooks && E.hooks.sample) E.hooks.sample(s, r); s.fields.forEach(f => { if ((r[f.k] === "" || r[f.k] == null) && SAMPLE[f.k]) r[f.k] = SAMPLE[f.k]; if ((r[f.k] === "" || r[f.k] == null) && f.type === "date") r[f.k] = TODAY; if ((r[f.k] === "" || r[f.k] == null) && f.type === "money") r[f.k] = 50000; if ((r[f.k] === "" || r[f.k] == null) && f.type === "number") r[f.k] = 1; if ((r[f.k] === "" || r[f.k] == null) && f.req) r[f.k] = SAMPLE[f.k] || "Exemple"; }); ["debut", "fin", "matricule", "poste"].forEach(derive); errs = {}; paint(); } },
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
      const ds = ["debut", "fin"]; if (s.id !== "voy-planification" && keys.includes("fin") && r.debut && r.fin && r.fin < r.debut) errs.fin = "La date de fin précède la date de début";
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
      if (s.autoNo && !r[s.autoNo]) r[s.autoNo] = E.nextNo(s, r);
      if (isNew) { r.id = uid("r"); r._log = []; log(r, "Créé"); if (s.id === "rh-personnel") Object.assign(r, { experiences: [], etudes: [], enfantsList: [], documents: [], statut: "Actif" }); db[s.coll].unshift(r); }
      else { log(r, "Modifié"); Object.assign(rec, r); }
      if (E.hooks && E.hooks.afterSave) E.hooks.afterSave(s, isNew ? r : rec, isNew);
      m._close(); E.toast(isNew ? "Créé · " + rowLabel(s, r) : "Enregistré", "check");
      if (E.cur === s) { V(s.id).page = 1; if (isNew) { V(s.id).filter = ""; V(s.id).q = ""; crud(s, $("#body")); } table(s, isNew ? r.id : rec.id); } else render();
    };
    paint(); setTimeout(() => { const f = $("input.in,select.in", F); f && f.focus(); }, 60);
  }
  E.form = (id, rec, preset) => form(byId[id], rec, preset);


  const refresh = s => { E.dirty(); if (E.cur === s && s.coll) table(s); else render(); };
  const entryHtml = o => `<div class="ph2"><div><h2>${esc(o.libelle)}</h2><div style="color:#666">Opération ${esc(o.numero)} · journal ${esc(o.journal)}${o.pieceJournal ? " · pièce " + esc(o.pieceJournal) : ""} · ${esc(agL(o.agence))}</div></div><div style="text-align:right;color:#666">${fdate(o.date)}<br>${esc(o.statut)}</div></div>
    <table><thead><tr><th>Compte</th><th>Intitulé</th><th>Libellé</th><th class="r">Débit</th><th class="r">Crédit</th></tr></thead><tbody>${o.lignes.map(l => `<tr><td>${esc(l.compte)}</td><td>${esc((acc(l.compte) || {}).nom || "—")}</td><td>${esc(l.libelle)}</td><td class="r">${+l.debit ? money(l.debit) : ""}</td><td class="r">${+l.credit ? money(l.credit) : ""}</td></tr>`).join("")}</tbody><tfoot><tr><td colspan="3">Total${sumD(o) !== sumC(o) ? " · écart " + money(Math.abs(sumD(o) - sumC(o))) : ""}</td><td class="r">${money(sumD(o))}</td><td class="r">${money(sumC(o))}</td></tr></tfoot></table>
    ${o.detail ? `<p style="color:#666;margin-top:12px">${esc(o.detail)}</p>` : ""}${(o.pieces || []).length ? `<p style="color:#666">Pièces jointes : ${o.pieces.map(esc).join(", ")}</p>` : ""}${o.modele || o.transaction ? `<p style="color:#666">${o.modele ? "Modèle " + esc(o.modele) : ""}${o.modele && o.transaction ? " · " : ""}${o.transaction ? "Transaction " + esc(o.transaction) : ""}</p>` : ""}`;
  const RUN = {
    attach: (s, r) => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Pièces jointes</div><h2 class="sh-t">Joindre un document</h2><div class="sh-s">${esc(rowLabel(s, r))}</div></div></div><div class="sh-b"><label class="rep-empty" style="min-height:160px;cursor:pointer" for="up"><div>${ic("clip")}<div style="margin-top:8px"><b>Déposez un fichier</b><br><span class="tiny">PDF, JPG, PNG · 10 Mo max</span></div></div></label><input type="file" id="up" hidden>${(r.pieces || []).length ? `<div class="tiny" style="margin-top:12px">Déjà jointes : ${r.pieces.map(esc).join(", ")}</div>` : ""}</div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Joindre</button></div></div>`); $("#c", m).onclick = m._close; $("#up", m).onchange = e => { const f = e.target.files[0]; if (f) $("label.rep-empty b", m).textContent = f.name; }; $("#o", m).onclick = () => { const n = ($("#up", m).files[0] || {}).name || "piece-justificative.pdf"; (r.pieces = r.pieces || []).push(n); log(r, "Pièce jointe : " + n); m._close(); E.toast("Pièce jointe ajoutée", "clip"); if (E.cur === s && s.coll && r.id) table(s, r.id); }; },
    setCurrent: (s, r) => { if (r.statut !== "En cours") return E.alert({ title: "Exercice non disponible", text: "Seul un exercice en cours peut devenir l'exercice courant.", ok: "Compris", cancel: "" }); db.params.exercice = String(r.annee); E.dirty(); E.toast("Exercice courant : " + r.annee, "check"); shell(); render(); },
    accStatement: (s, a) => { const f = isFinal(a.numero) ? a.numero : (finals().find(c => c.numero.startsWith(a.numero)) || {}).numero; if (!f) return E.toast("Aucun compte final", "x"); const v = V("etat-releve"); v.f = Object.assign(v.f || {}, { compte: f }); v.out = ""; go("etat-releve"); setTimeout(() => { const g = $("#rp-g"); g && g.click(); }, 60); },
    subAccount: (s, a) => { if (isFinal(a.numero) && db.operations.some(o => o.lignes.some(l => l.compte === a.numero))) return E.alert({ title: "Compte mouvementé", text: `Le compte ${a.numero} a déjà des écritures : un sous-compte laisserait ces écritures sur un compte non final.`, ok: "Compris", cancel: "" }); E.form("conf-plan", null, { numero: a.numero, nom: a.nom + " — ", agence: a.agence }); },
    viewEntry: (s, o) => {
      s = byId["saisie-operations"];
      const wf = s.workflow.filter(w => w.from.includes(o.statut));
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="width:min(980px,100%)"><div class="sh-h"><div class="h"><div class="eyebrow">Opération · ${esc(o.numero)}</div><h2 class="sh-t">${esc(o.libelle)}</h2><div class="sh-s">${pill(o.statut, s.status.map)} &nbsp;${fdate(o.date)} · ${esc(o.journal)} · ${esc(agL(o.agence))}</div></div><button class="btn btn-o btn-sm" id="v-act">${ic("more")}Actions</button><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="sh-b"><div class="grid2" style="grid-template-columns:1.7fr 1fr"><div class="paper" style="padding:24px">${entryHtml(o)}</div><div><h4 class="eyebrow" style="margin:4px 0 8px">Historique</h4><div class="tl">${(o._log || []).map(l => `<div class="tl-i">${esc(l.txt)}<span>${esc(l.t)} · ${esc(l.u)}</span></div>`).join("")}</div></div></div></div>
        <div class="sh-f"><div class="sp"></div>${wf.map(w => `<button class="btn ${w.primary ? "btn-p" : "btn-o"}" data-w="${w.id}">${ic(w.icon)}${esc(w.label)}</button>`).join("")}${o.statut === "Brouillon" || db.params.modifierValidee === "Oui" ? `<button class="btn ${wf.some(w => w.primary) ? "btn-s" : "btn-p"}" id="v-ed">${ic("edit")}Modifier</button>` : ""}</div></div>`);
      $("#x", m).onclick = m._close; const ed = $("#v-ed", m); if (ed) ed.onclick = () => { m._close(); RUN.entryEditor(s, o); };
      $$("[data-w]", m).forEach(b => b.onclick = () => { m._close(); doWf(s, o, s.workflow.find(w => w.id === b.dataset.w)); });
      $("#v-act", m).onclick = e => popMenu(e.currentTarget, [{ h: o.numero }, { label: "Contre-passer", icon: "undo", disabled: o.statut !== "Validée", run: () => { m._close(); RUN.reverseEntry(s, o); } }, { label: "Envoyer des pièces jointes", icon: "clip", run: () => RUN.attach(s, o) }, { label: "Imprimer", icon: "doc", run: () => paper(entryHtml(o), "Écriture " + o.numero) }, { label: "Dupliquer en brouillon", icon: "copy", run: () => { m._close(); RUN.entryEditor(s, null, { journal: o.journal, agence: o.agence, libelle: o.libelle, modele: o.modele, lignes: o.lignes.map(l => Object.assign({}, l)) }); } }]);
    },
    reverseEntry: (s, o) => { if (o.statut !== "Validée") return E.toast("Seule une écriture validée se contre-passe", "x"); RUN.entryEditor(byId["saisie-operations"], null, { journal: o.journal, agence: o.agence, date: TODAY, libelle: "Contre-passation de " + o.numero + " · " + o.libelle, reversalOf: o.numero, lignes: o.lignes.map(l => ({ compte: l.compte, libelle: l.libelle, debit: +l.credit || 0, credit: +l.debit || 0 })) }); },
    transactionOps: (s, t) => { const v = V("saisie-operations"); v.q = t.numero; v.filter = ""; go("saisie-operations"); },
    useModel: (s, md) => { go("saisie-operations"); setTimeout(() => RUN.entryEditor(byId["saisie-operations"], null, { modele: md.code }), 60); },
    entryEditor: (s, rec, preset) => {
      const P = db.params;
      if (rec && rec.statut === "Validée" && P.modifierValidee !== "Oui") { E.toast("Écriture validée : invalidez-la pour la modifier", "lock"); return RUN.viewEntry(s, rec); }
      const isNew = !rec;
      const blankL = () => ({ compte: "", libelle: "", debit: 0, credit: 0 });
      let o = JSON.parse(JSON.stringify(rec || Object.assign({ agence: "SIEGE", journal: "OD", modele: "", date: TODAY, libelle: "", detail: "", pieces: [], lignes: [blankL(), blankL()] }, preset || {})));
      let chk = { errs: [], lineErr: {} };
      const md = () => db.modeles.find(x => x.code === o.modele);
      const controlled = () => md() && md().typeEdit === "Édition contrôlée";
      const fin = finals().filter(c => c.statut === "Ouvert");
      const balance = () => { const m = md(); const L = o.lignes; let idx = m ? m.flux.findIndex(f => /Équilibre/.test(f.type)) : -1; if (idx >= 0 && L[idx]) { L[idx].debit = 0; L[idx].credit = 0; const ec = sumD(o) - sumC(o); if (m.flux[idx].type === "Équilibre crédit" ? ec >= 0 : ec < 0) { if (ec > 0) L[idx].credit = ec; else L[idx].debit = -ec; } else { if (ec > 0) L[idx].credit = ec; else L[idx].debit = -ec; } return; } const ec = sumD(o) - sumC(o); if (!ec) return; let l = L.slice().reverse().find(x => x.compte && !(+x.debit) && !(+x.credit)); if (!l) { l = blankL(); L.push(l); } if (ec > 0) l.credit = (+l.credit || 0) + ec; else l.debit = (+l.debit || 0) - ec; };
      const applyModel = () => { const m = md(); if (!m) return; o.lignes = m.flux.map(f => { const pref = String(f.comptes).split(",")[0].trim(); const a = fin.find(c => c.numero.startsWith(pref)); const amt = +f.montant || 0; return { compte: a ? a.numero : "", libelle: f.libelle, debit: /Débit/.test(f.type) && !/Équilibre/.test(f.type) ? amt : 0, credit: f.type === "Crédit" ? amt : 0 }; }); if (!o.libelle) o.libelle = m.libelle; balance(); };
      if (isNew && o.modele && !(preset && preset.lignes)) applyModel();
      const m = openModal(`<form class="sheet wide entry" role="dialog" aria-modal="true" aria-label="Saisie d'écriture" novalidate style="width:min(1180px,100%)"></form>`);
      const F = $("form", m);
      const dl = `<datalist id="acc-dl">${fin.map(c => `<option value="${c.numero}">${esc(c.numero + " · " + c.nom)}</option>`).join("")}</datalist>`;
      const tot = () => { const d = sumD(o), c = sumC(o), e = d - c; $("#e-td", F).textContent = money(d); $("#e-tc", F).textContent = money(c); const g = $("#e-gap", F); g.textContent = e ? (e > 0 ? "Débit > crédit de " : "Crédit > débit de ") + money(Math.abs(e)) + " XAF" : "Écriture équilibrée"; g.parentNode.classList.toggle("ok", !e); $("#e-val", F).disabled = !!e && P.equilibreObligatoire === "Oui"; };
      const paint = () => {
        const ctl = controlled(), mm = md();
        F.innerHTML = `<div class="sh-h"><div class="h"><div class="eyebrow">Saisie comptable · ${isNew ? "Nouvelle écriture" : esc(o.numero)}</div><h2 class="sh-t">${esc(o.libelle || "Écriture sans libellé")}</h2><div class="sh-s">${o.reversalOf ? "Contre-passation de " + esc(o.reversalOf) + " · " : ""}${mm ? esc(mm.typeEdit) + " · modèle " + esc(mm.code) : "Saisie libre"}</div></div><button type="button" class="icon-btn" id="e-x" aria-label="Fermer">${ic("x")}</button></div>
          <div class="sh-b">${dl}<div class="fg ehead">
            <div class="f s1"><label for="e-ag">Agence</label><select class="in" id="e-ag" data-h="agence">${db.agences.map(a => `<option value="${a.code}" ${a.code === o.agence ? "selected" : ""}>${esc(a.code)}</option>`).join("")}</select></div>
            <div class="f s1"><label for="e-jr">Journal</label><select class="in" id="e-jr" data-h="journal">${db.journaux.filter(j => j.statut === "Ouvert" || j.code === o.journal).map(j => `<option value="${j.code}" ${j.code === o.journal ? "selected" : ""}>${esc(j.code + " · " + j.libelle)}</option>`).join("")}</select></div>
            <div class="f s1"><label for="e-md">Modèle</label><select class="in" id="e-md" ${isNew ? "" : "disabled"}><option value="">Aucun modèle</option>${db.modeles.filter(x => x.statut === "Actif").map(x => `<option value="${x.code}" ${x.code === o.modele ? "selected" : ""}>${esc(x.libelle)}</option>`).join("")}</select></div>
            <div class="f s1"><label for="e-dt">Date</label><input class="in" type="date" id="e-dt" data-h="date" value="${esc(o.date)}"></div>
            <div class="f s2"><label for="e-lb">Libellé <span class="req">*</span></label><input class="in" id="e-lb" data-h="libelle" value="${esc(o.libelle)}"></div>
            <div class="f s6"><label for="e-de">Détail</label><input class="in" id="e-de" data-h="detail" value="${esc(o.detail || "")}" placeholder="Référence de la pièce, observation…"></div></div>
            <div class="tw elines"><table class="t"><thead><tr><th style="width:34px">#</th><th style="width:230px">Compte</th><th>Libellé</th><th class="r" style="width:150px">Débit</th><th class="r" style="width:150px">Crédit</th><th style="width:104px"></th></tr></thead><tbody>${o.lignes.map((l, i) => { const a = acc(l.compte), f = mm && mm.flux[i]; return `<tr class="${chk.lineErr[i] ? "lerr" : ""}"><td class="tiny num">${i + 1}</td><td><input class="in mono" list="acc-dl" data-l="${i}" data-f="compte" value="${esc(l.compte)}" aria-label="Compte ligne ${i + 1}" autocomplete="off"><div class="acc-n">${chk.lineErr[i] ? esc(chk.lineErr[i]) : a ? esc(a.nom) : l.compte ? "Compte inconnu" : f ? "Autorisés : " + esc(f.comptes) : ""}</div></td><td><input class="in" data-l="${i}" data-f="libelle" value="${esc(l.libelle)}" aria-label="Libellé ligne ${i + 1}"></td><td><input class="in num r" data-l="${i}" data-f="debit" inputmode="numeric" value="${+l.debit ? money(l.debit) : ""}" aria-label="Débit ligne ${i + 1}"></td><td><input class="in num r" data-l="${i}" data-f="credit" inputmode="numeric" value="${+l.credit ? money(l.credit) : ""}" aria-label="Crédit ligne ${i + 1}"></td><td><div class="ra"><button type="button" class="icon-btn" data-up="${i}" aria-label="Monter" ${i ? "" : "disabled"}>▲</button><button type="button" class="icon-btn" data-dn="${i}" aria-label="Descendre" ${i < o.lignes.length - 1 ? "" : "disabled"}>▼</button><button type="button" class="icon-btn" data-rm="${i}" aria-label="Supprimer la ligne" ${ctl || o.lignes.length <= 2 ? "disabled" : ""}>${ic("x")}</button></div></td></tr>`; }).join("")}</tbody>
            <tfoot><tr><td></td><td colspan="2"><button type="button" class="btn btn-s btn-sm" id="e-add" ${ctl ? "disabled" : ""}>${ic("plus")}Ajouter une ligne <kbd class="kbd">Alt A</kbd></button> <button type="button" class="btn btn-l btn-sm" id="e-bal">${ic("scale")}Équilibrer <kbd class="kbd">Alt E</kbd></button></td><td class="r num"><b id="e-td"></b></td><td class="r num"><b id="e-tc"></b></td><td></td></tr></tfoot></table></div>
            <div class="egap"><span id="e-gap"></span>${chk.errs.length ? `<div class="eerr">${chk.errs.map(x => `<span>${esc(x)}</span>`).join("")}</div>` : ""}</div></div>
          <div class="sh-f"><button type="button" class="btn btn-s" id="e-c">Annuler</button><button type="button" class="btn btn-l" id="e-vis">${ic("eye")}Visualiser</button><div class="sp"></div><button type="button" class="btn btn-o" id="e-save">${ic("check")}Enregistrer le brouillon <kbd class="kbd">Alt S</kbd></button><button type="button" class="btn btn-p" id="e-val">${ic("check")}Enregistrer et valider <kbd class="kbd">Alt V</kbd></button></div>`;
        bind(); tot();
      };
      const num = x => +String(x).replace(/[^\d]/g, "") || 0;
      const bind = () => {
        $$("[data-h]", F).forEach(i => i.oninput = i.onchange = () => { o[i.dataset.h] = i.value; if (i.dataset.h === "libelle") $(".sh-t", F).textContent = i.value || "Écriture sans libellé"; });
        $("#e-md", F).onchange = e => { o.modele = e.target.value; if (o.modele) { applyModel(); const mm = md(); if (mm && mm.journal) o.journal = mm.journal; } paint(); };
        $$("[data-l]", F).forEach(i => { const k = i.dataset.f, idx = +i.dataset.l; i.oninput = () => { const l = o.lignes[idx]; if (k === "debit" || k === "credit") { l[k] = num(i.value); if (l[k]) { const ot = k === "debit" ? "credit" : "debit"; l[ot] = 0; const oi = $(`[data-l="${idx}"][data-f="${ot}"]`, F); if (oi) oi.value = ""; } tot(); } else { l[k] = i.value.trim(); if (k === "compte") { const a = acc(l.compte); i.nextElementSibling.textContent = a ? a.nom : l.compte ? "Compte inconnu" : ""; } } }; i.onblur = ev => { if (k === "debit" || k === "credit") { i.value = +o.lignes[idx][k] ? money(o.lignes[idx][k]) : ""; if (md() && md().flux.some(f => /Équilibre/.test(f.type))) { const rt = ev.relatedTarget, key = rt && rt.dataset && rt.dataset.l != null ? `[data-l="${rt.dataset.l}"][data-f="${rt.dataset.f}"]` : rt && rt.id ? "#" + rt.id : null; balance(); paint(); if (key) { const n = $(key, F); if (n) { n.focus(); if (n.select) n.select(); } } } } if (k === "compte") { const v = i.value.trim(); if (v && !acc(v)) { const hit = fin.find(c => c.nom.toLowerCase().includes(v.toLowerCase()) || c.numero.startsWith(v)); if (hit) { o.lignes[idx].compte = hit.numero; i.value = hit.numero; i.nextElementSibling.textContent = hit.nom; } } if (!o.lignes[idx].libelle && o.libelle) { o.lignes[idx].libelle = o.libelle; const li = $(`[data-l="${idx}"][data-f="libelle"]`, F); if (li) li.value = o.libelle; } } }; });
        $$("[data-up]", F).forEach(b => b.onclick = () => { const i = +b.dataset.up; [o.lignes[i - 1], o.lignes[i]] = [o.lignes[i], o.lignes[i - 1]]; paint(); });
        $$("[data-dn]", F).forEach(b => b.onclick = () => { const i = +b.dataset.dn; [o.lignes[i + 1], o.lignes[i]] = [o.lignes[i], o.lignes[i + 1]]; paint(); });
        $$("[data-rm]", F).forEach(b => b.onclick = () => { o.lignes.splice(+b.dataset.rm, 1); paint(); });
        $("#e-add", F).onclick = () => { o.lignes.push(Object.assign(blankL(), { libelle: o.libelle })); paint(); const ins = $$('[data-f="compte"]', F); ins[ins.length - 1].focus(); };
        $("#e-bal", F).onclick = () => { balance(); paint(); };
        $("#e-x", F).onclick = $("#e-c", F).onclick = m._close;
        $("#e-vis", F).onclick = () => paper(entryHtml(Object.assign({ numero: o.numero || "(nouvelle)", statut: "Aperçu" }, o)), "Aperçu de l'écriture");
        $("#e-save", F).onclick = () => save(false); $("#e-val", F).onclick = () => save(true);
      };
      F.onkeydown = e => { if (!e.altKey) return; const k = e.key.toLowerCase(); const act = { a: "#e-add", e: "#e-bal", s: "#e-save", v: "#e-val" }[k]; if (act) { e.preventDefault(); const b = $(act, F); if (b && !b.disabled) { document.activeElement && document.activeElement.blur && document.activeElement.blur(); setTimeout(() => b.click(), 0); } } };
      const save = validate => {
        o.lignes = o.lignes.filter(l => l.compte || +l.debit || +l.credit); while (o.lignes.length < 2) o.lignes.push(blankL());
        chk = E.checkEntry(o, validate);
        const mm = md(); if (mm && mm.typeEdit === "Édition contrôlée") o.lignes.forEach((l, i) => { const f = mm.flux[i]; if (f && l.compte && !String(f.comptes).split(",").map(x => x.trim()).some(p => l.compte.startsWith(p))) chk.lineErr[i] = "Compte hors modèle (" + f.comptes + ")"; if (f && f.obligatoire === "Oui" && !(+l.debit || +l.credit)) chk.lineErr[i] = "Ligne obligatoire du modèle"; });
        if (Object.keys(chk.lineErr).length && !chk.errs.some(x => /ligne/.test(x))) chk.errs.push(Object.keys(chk.lineErr).length + " ligne(s) en erreur.");
        if (chk.errs.length) { paint(); E.toast(chk.errs[0], "x"); return; }
        const target = isNew ? o : Object.assign(rec, o);
        if (isNew) { o.id = uid("op"); o.numero = E.nextNo(s, o); o.statut = "Brouillon"; o._log = []; log(o, o.reversalOf ? "Contre-passation de " + o.reversalOf : "Saisie"); db.operations.unshift(o); } else log(target, "Modifiée");
        if (validate) { target.statut = "Validée"; log(target, "Brouillon → Validée"); EFFECT.validateEntry(target); }
        E.dirty(); m._close(); E.toast((validate ? "Validée · " : "Brouillon enregistré · ") + target.numero, "check");
        if (E.cur === s) { const v = V(s.id); if (isNew) { v.q = ""; v.filter = ""; v.page = 1; } crud(s, $("#body")); table(s, target.id); } else render();
      };
      paint(); setTimeout(() => { const f = $(isNew && !o.modele ? "#e-lb" : '[data-f="debit"]', F); f && f.focus(); }, 60);
    },
    modelLines: (s, md) => {
      let L = JSON.parse(JSON.stringify(md.flux || []));
      const TY = ["Débit", "Crédit", "Équilibre débit", "Équilibre crédit"];
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="width:min(1100px,100%)"><div class="sh-h"><div class="h"><div class="eyebrow">Modèle · ${esc(md.code)}</div><h2 class="sh-t">Lignes du modèle</h2><div class="sh-s">${esc(md.libelle)} · ${esc(md.typeEdit)}</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b" id="ml"></div><div class="sh-f"><button class="btn btn-s btn-sm" id="add">${ic("plus")}Ajouter une ligne</button><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("check")}Enregistrer</button></div></div>`);
      const paint = err => { $("#ml", m).innerHTML = `<div class="tw"><table class="t"><thead><tr><th>#</th><th>Type de flux</th><th>Obligatoire</th><th>Comptes autorisés</th><th>Libellé</th><th class="r">Montant</th><th></th></tr></thead><tbody>${L.map((f, i) => `<tr><td class="tiny">${i + 1}</td><td><select class="in" data-i="${i}" data-k="type" aria-label="Type">${TY.map(t => `<option ${t === f.type ? "selected" : ""}>${t}</option>`).join("")}</select></td><td><select class="in" data-i="${i}" data-k="obligatoire" aria-label="Obligatoire"><option ${f.obligatoire === "Oui" ? "selected" : ""}>Oui</option><option ${f.obligatoire === "Non" ? "selected" : ""}>Non</option></select></td><td><input class="in mono" data-i="${i}" data-k="comptes" value="${esc(f.comptes)}" placeholder="6053,6054" aria-label="Comptes"></td><td><input class="in" data-i="${i}" data-k="libelle" value="${esc(f.libelle)}" aria-label="Libellé"></td><td><input class="in num r" data-i="${i}" data-k="montant" value="${esc(f.montant)}" placeholder="—" aria-label="Montant" style="width:120px"></td><td><div class="ra"><button class="icon-btn" data-up="${i}" ${i ? "" : "disabled"} aria-label="Monter">▲</button><button class="icon-btn" data-rm="${i}" aria-label="Supprimer">${ic("x")}</button></div></td></tr>`).join("") || '<tr><td colspan="7" class="empty"><b>Aucune ligne</b>Ajoutez les lignes de l\'écriture type.</td></tr>'}</tbody></table></div>${err ? `<div class="eerr" style="margin-top:12px"><span>${esc(err)}</span></div>` : `<p class="tiny" style="margin-top:12px">« Équilibre » reçoit automatiquement la différence débit/crédit. Les comptes autorisés sont des numéros ou des préfixes séparés par des virgules.</p>`}`; $$("[data-k]", m).forEach(i => i.onchange = () => { L[+i.dataset.i][i.dataset.k] = i.value.trim(); }); $$("[data-up]", m).forEach(b => b.onclick = () => { const i = +b.dataset.up; [L[i - 1], L[i]] = [L[i], L[i - 1]]; paint(); }); $$("[data-rm]", m).forEach(b => b.onclick = () => { L.splice(+b.dataset.rm, 1); paint(); }); };
      paint();
      $("#add", m).onclick = () => { L.push({ type: "Débit", obligatoire: "Oui", comptes: "", libelle: "", montant: "", commentaire: "" }); paint(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { const eq = L.filter(f => /Équilibre/.test(f.type)).length; let err = ""; if (!L.length) err = "Ajoutez au moins deux lignes."; else if (eq > 1) err = "Une seule ligne d'équilibre par modèle."; else if (!eq && (!L.some(f => f.type === "Débit") || !L.some(f => f.type === "Crédit"))) err = "Il faut au moins une ligne au débit et une au crédit (ou une ligne d'équilibre)."; else { const bad = L.flatMap(f => String(f.comptes).split(",").map(x => x.trim())).filter(p => !p || !db.comptes.some(c => c.numero.startsWith(p))); if (bad.length) err = "Comptes autorisés inconnus ou vides : " + (bad.filter(Boolean).join(", ") || "ligne sans compte"); } if (err) return paint(err); md.flux = L; log(md, "Lignes du modèle modifiées (" + L.length + ")"); m._close(); E.toast("Modèle enregistré · " + L.length + " ligne(s)", "list"); if (E.cur === s) table(s, md.id); };
    },
    importWizard: () => {
      const MODS = { "G-Booking": ["Réservations", "Colisage", "Dépenses"], "G-HR & Payroll": ["Salaires", "Paiements"], "G-Business": ["Les achats", "Les ventes", "Les variations de stock", "Les règlements clients", "Les règlements fournisseurs", "Les opérations diverses"] };
      const JRN = { "G-Booking": "BKG", "G-HR & Payroll": "PAIE", "G-Business": "VTE" };
      const st = { mod: "G-HR & Payroll", type: "Salaires", agence: "", mois: 11, annee: 2026, step: 1 };
      const m = openModal(`<div class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Transactions</div><h2 class="sh-t">Importation des opérations</h2><div class="sh-s">Depuis les autres modules BrainStore</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="steps"><div class="on" id="s1"><i></i><span>Source</span></div><div id="s2"><i></i><span>Aperçu</span></div><div id="s3"><i></i><span>Import</span></div></div><div class="sh-b" id="wb"></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Aperçu</button></div></div>`);
      const plan = () => {
        const y = st.annee, mo = st.mois, last = new Date(Date.UTC(y, mo, 0)).getUTCDate(), ym = y + "-" + p2(mo), date = ym + "-" + p2(last), ML = window.ACC_MOIS[mo - 1], k = Math.max(.5, 1 + Math.sin(mo) * .1);
        const ags = st.agence ? [[st.agence, 1]] : AG;
        const out = [];
        if (st.mod === "G-HR & Payroll" && st.type === "Salaires") { const brut = r1k(38.4e6 + mo * 60000), cs = Math.round(brut * .042), ir = r1k(brut * .081), pat = Math.round(brut * .1195); out.push({ date, journal: "PAIE", agence: "SIEGE", libelle: "Salaires de " + ML + " " + y, lignes: [["6611", "Salaires bruts", brut, 0], ["6641", "Charges patronales CNPS", pat, 0], ["4221", "Nets à payer", 0, brut - cs - ir], ["4311", "CNPS", 0, cs + pat], ["4471", "IRPP et taxes", 0, ir]] }); }
        if (st.mod === "G-HR & Payroll" && st.type === "Paiements") out.push({ date, journal: "PAIE", agence: "SIEGE", libelle: "Paiements de salaires · " + ML, lignes: [["4221", "Nets payés", r1k(31.5e6), 0], ["5211", "Virement groupé", 0, r1k(31.5e6)]] });
        if (st.mod === "G-Booking") ags.forEach(([ag, w]) => { if (st.type === "Réservations") { const t = r1k(108e6 * w * k); out.push({ date, journal: "BKG", agence: ag, libelle: "Recettes billetterie " + ag + " · " + ML, lignes: [["5711", "Espèces", t * .88, 0], ["5531", "MoMo", t * .12, 0], ["7061", "Billets", 0, t]] }); } if (st.type === "Colisage") { const t = r1k(9.2e6 * w * k), ht = Math.round(t / 1.1925); out.push({ date, journal: "BKG", agence: ag, libelle: "Recettes messagerie " + ag + " · " + ML, lignes: [["5711", "Colis", t, 0], ["7063", "Messagerie HT", 0, ht], ["4431", "TVA", 0, t - ht]] }); } if (st.type === "Dépenses") { const t = r1k(4.1e6 * w * k); out.push({ date, journal: "BKG", agence: ag, libelle: "Frais de route " + ag + " · " + ML, lignes: [["6188", "Frais de route", t, 0], ["5711", "Caisse", 0, t]] }); } });
        if (st.mod === "G-Business") { const t = r1k(3.6e6 * k), tv = Math.round(t * .1925); const map = { "Les achats": [["6021", "Achats", t, 0], ["4452", "TVA", tv, 0], ["4011", "Fournisseur", 0, t + tv]], "Les ventes": [["4111", "Client", t + tv, 0], ["7078", "Ventes", 0, t], ["4431", "TVA", 0, tv]], "Les variations de stock": [["3351", "Stock", t / 2, 0], ["6021", "Variation", 0, t / 2]], "Les règlements clients": [["5211", "Banque", t, 0], ["4111", "Client", 0, t]], "Les règlements fournisseurs": [["4011", "Fournisseur", t, 0], ["5211", "Banque", 0, t]], "Les opérations diverses": [["6188", "Divers", t / 4, 0], ["5711", "Caisse", 0, t / 4]] }; out.push({ date, journal: JRN[st.mod], agence: "SIEGE", libelle: st.type.replace("Les ", "").replace(/^./, c => c.toUpperCase()) + " G-Business · " + ML, lignes: map[st.type] }); }
        return out.map(x => Object.assign(x, { lignes: x.lignes.map(([compte, libelle, debit, credit]) => ({ compte, libelle, debit: Math.round(debit), credit: Math.round(credit) })) }));
      };
      const dup = () => db.transactions.find(t => t.module === st.mod && t.type === st.type && t.periode === st.annee + "-" + p2(st.mois) && (t.agence || "") === st.agence);
      const paint = () => {
        if (st.step === 1) { $("#wb", m).innerHTML = `<div class="fg"><div class="f s3"><label for="w-m">Module</label><select class="in" id="w-m">${Object.keys(MODS).map(x => `<option ${x === st.mod ? "selected" : ""}>${x}</option>`).join("")}</select></div><div class="f s3"><label for="w-t">Type d'importation</label><select class="in" id="w-t">${MODS[st.mod].map(x => `<option ${x === st.type ? "selected" : ""}>${x}</option>`).join("")}</select></div><div class="f s2"><label for="w-a">Agence</label><select class="in" id="w-a"><option value="">Toutes</option>${db.agences.map(a => `<option value="${a.code}" ${a.code === st.agence ? "selected" : ""}>${esc(a.code + " · " + a.nom)}</option>`).join("")}</select></div><div class="f s2"><label for="w-mo">Mois</label><select class="in" id="w-mo">${window.ACC_MOIS.map((x, i) => `<option value="${i + 1}" ${i + 1 === st.mois ? "selected" : ""}>${x}</option>`).join("")}</select></div><div class="f s2"><label for="w-y">Année</label><input class="in num" id="w-y" value="${st.annee}"></div><div class="f s6"><label>Journal</label><div class="tiny" style="padding-top:8px">${JRN[st.mod]} · ${esc((db.journaux.find(j => j.code === JRN[st.mod]) || {}).libelle || "")}</div></div></div>${dup() ? `<div class="eerr" style="margin-top:14px"><span>Cette source a déjà été importée (transaction ${esc(dup().numero)}). Supprimez-la ou invalidez-la avant de réimporter.</span></div>` : ""}`; $("#w-m", m).onchange = e => { st.mod = e.target.value; st.type = MODS[st.mod][0]; paint(); }; $("#w-t", m).onchange = e => { st.type = e.target.value; paint(); }; $("#w-a", m).onchange = e => { st.agence = e.target.value; paint(); }; $("#w-mo", m).onchange = e => { st.mois = +e.target.value; paint(); }; $("#w-y", m).onchange = e => { st.annee = +e.target.value || 2026; paint(); }; $("#o", m).textContent = "Aperçu"; $("#o", m).disabled = !!dup(); }
        if (st.step === 2) { const P = plan(); $("#wb", m).innerHTML = `<p class="tiny" style="margin:0 0 10px">${P.length} écriture(s) seront créées ${db.params.validationImport === "Oui" ? "et validées" : "en brouillon"} dans le journal ${esc(JRN[st.mod])}.</p>${P.map(o => `<div class="paper" style="padding:16px 18px;margin-bottom:10px"><b>${esc(o.libelle)}</b> <span style="color:#666">· ${fdate(o.date)} · ${esc(o.agence)}</span><table style="margin-top:8px"><tbody>${o.lignes.map(l => `<tr><td>${esc(l.compte)}</td><td>${esc((acc(l.compte) || {}).nom || "")}</td><td class="r">${l.debit ? money(l.debit) : ""}</td><td class="r">${l.credit ? money(l.credit) : ""}</td></tr>`).join("")}</tbody></table></div>`).join("")}`; $("#o", m).textContent = "Importer"; $("#o", m).disabled = false; }
      };
      paint();
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => {
        if (st.step === 1) { if (dup()) return; st.step = 2; $("#s1", m).className = "done"; $("#s2", m).className = "on"; return paint(); }
        const P = plan(), auto = db.params.validationImport === "Oui";
        const t = { id: uid("tr"), numero: fmtNo(db.params.fmtTrans, 0, 0, new Date()), module: st.mod, type: st.type, agence: st.agence, journal: JRN[st.mod], libelle: st.type + " · " + window.ACC_MOIS[st.mois - 1] + " " + st.annee, description: "Importé depuis " + st.mod, periode: st.annee + "-" + p2(st.mois), statut: auto ? "Validée" : "Non validée", _log: [] };
        log(t, "Importée : " + P.length + " écriture(s)"); db.transactions.unshift(t); db.params.dernierTrans++;
        P.forEach(x => { const o = Object.assign({ id: uid("op"), pieces: [], modele: "", detail: "", transaction: t.numero, statut: "Brouillon", auto: "IMP", _log: [] }, x); o.numero = E.nextNo({ coll: "operations" }, o); log(o, "Importée (" + t.numero + ")"); db.operations.unshift(o); if (auto) { o.statut = "Validée"; EFFECT.validateEntry(o); } });
        E.dirty(); m._close(); E.toast(P.length + " écriture(s) importées · " + t.numero, "down"); if (E.cur && E.cur.id === "saisie-transactions") { crud(E.cur, $("#body")); table(E.cur, t.id); }
      };
    }
  };
  E.RUN = RUN;
  const EFFECT = {
    validateEntry(o) { const j = db.journaux.find(x => x.code === o.journal); if (j && !o.pieceJournal) { j.dernierNo = (+j.dernierNo || 0) + 1; o.pieceJournal = fmtNo(j.format || j.code + "-%n/%y", j.dernierNo, j.taille, new Date(o.date + "T12:00:00")); } o.validee = TODAY; E.dirty(); },
    validateTransaction(t) { let n = 0, k = 0; db.operations.filter(o => o.transaction === t.numero && o.statut === "Brouillon").forEach(o => { if (!E.checkEntry(o, true).errs.length) { o.statut = "Validée"; log(o, "Validée avec la transaction " + t.numero); EFFECT.validateEntry(o); n++; } else k++; }); if (k) { t.statut = "Non validée"; setTimeout(() => E.toast(n + " validée(s), " + k + " en erreur", "x"), 300); } E.dirty(); },
    invalidateTransaction(t, note) { db.operations.filter(o => o.transaction === t.numero && o.statut === "Validée").forEach(o => { o.statut = "Brouillon"; log(o, "Invalidée avec la transaction · " + note); }); E.dirty(); },
    closeExercise(r) {
      const P = db.params, y = String(r.annee), xs = db.operations.filter(o => o.date.startsWith(y) && o.statut === "Validée");
      const bal = {}; xs.forEach(o => o.lignes.forEach(l => { bal[l.compte] = (bal[l.compte] || 0) + (+l.debit || 0) - (+l.credit || 0); }));
      const res = Object.entries(bal).filter(([k]) => "678".includes(k[0])).reduce((a, [, v]) => a - v, 0);
      const cl = Object.entries(bal).filter(([k, v]) => "678".includes(k[0]) && v).map(([k, v]) => [k, "Solde du compte", v < 0 ? -v : 0, v > 0 ? v : 0]);
      cl.push(res >= 0 ? [P.cptBenefice, "Résultat de l'exercice", 0, res] : [P.cptPerte, "Résultat de l'exercice", -res, 0]);
      const mk = (date, journal, lib, L, auto) => { const o = { id: uid("op"), numero: "", date, journal, agence: "SIEGE", modele: "", transaction: "", libelle: lib, detail: "", pieces: [], lignes: L.map(([compte, libelle, debit, credit]) => ({ compte, libelle, debit, credit })), statut: "Validée", auto, autoYear: y, _log: [] }; o.numero = E.nextNo({ coll: "operations" }, o); log(o, "Générée par la clôture " + y); EFFECT.validateEntry(o); db.operations.unshift(o); return o; };
      mk(r.fin, P.journalCloture, "Détermination du résultat " + y, cl, "CLO");
      bal[res >= 0 ? P.cptBenefice : P.cptPerte] = (bal[res >= 0 ? P.cptBenefice : P.cptPerte] || 0) - res;
      const ny = +r.annee + 1; let nx = exoOf(ny); if (!nx) { nx = { id: uid("ex"), annee: ny, debut: ny + "-01-01", fin: ny + "-12-31", regime: r.regime, statut: "En cours", cloture: "", _log: [] }; log(nx, "Ouvert par la clôture " + y); db.exercices.push(nx); }
      const an = Object.entries(bal).filter(([k, v]) => "12345".includes(k[0]) && v).map(([k, v]) => [k, "À-nouveau", v > 0 ? v : 0, v < 0 ? -v : 0]);
      mk(ny + "-01-01", P.journalAN, "À-nouveaux de l'exercice " + ny, an, "AN");
      r.cloture = TODAY; if (String(P.exercice) === y) P.exercice = String(ny); E.dirty();
      setTimeout(() => E.alert({ title: "Exercice " + y + " clôturé", text: `Résultat ${res >= 0 ? "bénéficiaire" : "déficitaire"} de ${money(Math.abs(res))} XAF porté au compte ${res >= 0 ? P.cptBenefice : P.cptPerte}. Exercice ${ny} ouvert avec ${an.length} à-nouveaux ; il devient l'exercice courant.`, ok: "Compris", cancel: "" }).then(() => { shell(); render(); }), 350);
    },
    reopenExercise(r) { const y = String(r.annee); db.operations = db.operations.filter(o => !(o.autoYear === y && (o.auto === "CLO" || o.auto === "AN"))); r.cloture = ""; E.dirty(); }
  };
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
  /* ============================================================
     G-ACCOUNTING — DASHBOARD
     ============================================================ */
  const MX = v => Math.abs(v) >= 1e9 ? (v / 1e9).toFixed(2).replace(".", ",") + "<small>Md XAF</small>" : (v / 1e6).toFixed(1).replace(".", ",") + "<small>M XAF</small>";
  function dashboard(s, body) {
    const y = EXO(), ex = exoOf(y) || {}, B = E.bal, P = db.params;
    const ca = -B("70").s, prod = -B("7").s - B("82").s, chg = B("6").s + B("81").s + B("89").s, res = prod - chg;
    const tres = finals().filter(c => c.numero[0] === "5" && c.numero.slice(0, 2) !== "58").map(c => ({ c, s: B(c.numero).s })).filter(x => x.s);
    const tresT = tres.reduce((a, x) => a + x.s, 0);
    const inY = db.operations.filter(o => o.date.startsWith(String(y)));
    const draft = inY.filter(o => o.statut === "Brouillon"), unb = inY.filter(o => sumD(o) !== sumC(o));
    const months = Array.from({ length: 12 }, (_, i) => { const ym = y + "-" + p2(i + 1); let p = 0, c = 0; inY.forEach(o => { if (o.statut !== "Validée" || !o.date.startsWith(ym) || o.auto === "CLO") return; o.lignes.forEach(l => { if (l.compte[0] === "7") p += (+l.credit || 0) - (+l.debit || 0); if (l.compte[0] === "6") c += (+l.debit || 0) - (+l.credit || 0); }); }); return { l: window.ACC_MOIS[i].slice(0, 3), p, c }; });
    const max = Math.max(1, ...months.map(x => Math.max(x.p, x.c)));
    const NAT = [["60", "Achats"], ["61", "Transports"], ["62", "Services extérieurs A"], ["63", "Services extérieurs B"], ["64", "Impôts et taxes"], ["66", "Personnel"], ["67", "Frais financiers"], ["68", "Dotations"]].map(([k, l]) => [k, l, B(k).s]).filter(x => x[2] > 0).sort((a, b) => b[2] - a[2]), nmax = Math.max(1, ...NAT.map(x => x[2]));
    const pct = ex.debut ? Math.round(Math.max(0, Math.min(1, (Date.parse(TODAY) - Date.parse(ex.debut)) / (Date.parse(ex.fin) - Date.parse(ex.debut)))) * 100) : 0;
    const alerts = [];
    if (draft.length) alerts.push({ i: "edit", t: draft.length + " écriture(s) à valider", d: "Brouillons de l'exercice " + y, g: "saisie-operations", f: "Brouillon" });
    unb.forEach(o => alerts.push({ i: "scale", t: "Écriture déséquilibrée · " + o.numero, d: o.libelle + " · écart " + money(Math.abs(sumD(o) - sumC(o))) + " XAF", op: o.id }));
    const tnv = db.transactions.filter(t => t.statut === "Non validée"); if (tnv.length) alerts.push({ i: "down", t: tnv.length + " transaction(s) importée(s) non validée(s)", d: tnv.map(t => t.module + " · " + t.type).join(", "), g: "saisie-transactions" });
    finals().filter(c => /^40/.test(c.numero) && B(c.numero).s > 0).forEach(c => alerts.push({ i: "scale", t: "Solde anormal · " + c.numero, d: c.nom + " : solde débiteur de " + money(B(c.numero).s) + " XAF", g: "conf-plan" }));
    if (B("47").s) alerts.push({ i: "scale", t: "Compte d'attente non soldé", d: "47 : " + money(Math.abs(B("47").s)) + " XAF à régulariser avant la clôture", g: "conf-plan" });
    if (tresT < P.seuilAlerteTresorerie) alerts.push({ i: "bank", t: "Trésorerie sous le seuil", d: money(tresT) + " XAF disponibles", g: "etat-balance" });
    body.innerHTML = `<header class="ph"><div class="ph-txt"><div class="eyebrow">Exercice ${y} · ${pct} % écoulé · arrêté au ${fdate(TODAY)}</div><h1 class="h1">Comptabilité.</h1><p class="sub">${inY.filter(o => o.statut === "Validée").length} écritures validées · résultat provisoire ${res >= 0 ? "bénéficiaire" : "déficitaire"} de ${(Math.abs(res) / 1e6).toFixed(1).replace(".", ",")} M XAF.</p></div>
      <div class="ph-act"><button class="btn btn-s" data-go2="etat-bilan">${ic("doc")}Bilan</button><button class="btn btn-s" data-imp>${ic("down")}Importer</button><button class="btn btn-p" data-new>${ic("plus")}Nouvelle écriture</button></div></header>
      <div class="kpis" data-tour="kpis">
        <button class="kpi" data-go2="etat-resultat"><span class="kpi-l">Chiffre d'affaires</span><span class="kpi-v">${MX(ca)}</span><span class="kpi-d">comptes 70</span></button>
        <button class="kpi" data-go2="etat-resultat"><span class="kpi-l">Résultat provisoire</span><span class="kpi-v">${MX(res)}</span><span class="kpi-d">marge nette ${ca ? Math.round(res / ca * 100) : 0} %</span></button>
        <button class="kpi" data-go2="etat-balance"><span class="kpi-l">Trésorerie</span><span class="kpi-v">${MX(tresT)}</span><span class="kpi-d">banques, Mobile Money, caisses</span></button>
        <button class="kpi" data-go2="saisie-operations" data-f="Validée"><span class="kpi-l">Écritures validées</span><span class="kpi-v">${inY.filter(o => o.statut === "Validée").length}</span><span class="kpi-d">${db.journaux.filter(j => db.operations.some(o => o.journal === j.code)).length} journaux actifs</span></button>
        <button class="kpi" data-go2="saisie-operations" data-f="Brouillon"><span class="kpi-l">À valider</span><span class="kpi-v">${draft.length}</span><span class="kpi-d">${unb.length} déséquilibrée(s)</span></button>
        <button class="kpi dark" data-go2="conf-plan"><span class="kpi-l">Comptes utilisables</span><span class="kpi-v">${finals().filter(c => c.statut === "Ouvert").length}</span><span class="kpi-d">sur ${db.comptes.length} au plan</span></button>
      </div>
      <div class="grid2" style="margin-bottom:16px;grid-template-columns:1.5fr 1fr">
        <section class="card"><div class="card-h"><h2 class="card-t">Produits et charges par mois</h2><div class="legend"><span><i style="background:var(--fg)"></i>Produits</span><span><i style="background:var(--fill3)"></i>Charges</span></div></div><div class="card-b">
          <svg class="chart" viewBox="0 0 640 230" width="100%" role="img" aria-label="Produits et charges mensuels">${[0, .5, 1].map(f => `<line class="grid" x1="40" x2="630" y1="${190 - f * 165}" y2="${190 - f * 165}"/><text x="34" y="${194 - f * 165}" text-anchor="end">${Math.round(max * f / 1e6)}M</text>`).join("")}${months.map((x, i) => { const bw = 590 / 12, X = 44 + i * bw, hp = x.p / max * 165, hc = x.c / max * 165, w2 = (bw - 10) / 2; return `<rect class="bar" x="${X}" y="${190 - hp}" width="${w2}" height="${hp}" rx="3"><title>${window.ACC_MOIS[i]} · produits ${money(x.p)}</title></rect><rect x="${X + w2}" y="${190 - hc}" width="${w2}" height="${hc}" rx="3" fill="var(--fill3)"><title>${window.ACC_MOIS[i]} · charges ${money(x.c)}</title></rect><text x="${X + w2}" y="210" text-anchor="middle">${x.l}</text>`; }).join("")}</svg></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Trésorerie</h2><span class="tiny num">${money(tresT)} XAF</span></div><div class="card-b alist" style="padding-top:6px">${tres.map(x => `<div class="al"><span class="ic">${ic(x.c.numero.startsWith("57") ? "cash" : "bank")}</span><div class="tx"><b>${esc(x.c.nom)}</b><span>${x.c.numero}</span></div><b class="num">${money(x.s)}</b></div>`).join("")}</div></section></div>
      <div class="grid2">
        <section class="card"><div class="card-h"><h2 class="card-t">Charges par nature</h2><span class="tiny">classes 60 à 68</span></div><div class="card-b">${NAT.map(([k, l, v]) => `<div class="hbar"><span>${k} · ${esc(l)}</span><div class="tr"><i style="width:${v / nmax * 100}%"></i></div><span class="tiny num" style="text-align:right">${(v / 1e6).toFixed(1).replace(".", ",")}M</span></div>`).join("")}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">À traiter</h2><span class="tiny">${alerts.length} élément(s)</span></div><div class="card-b alist" style="padding-top:6px">${alerts.slice(0, 7).map((a, i) => `<div class="al"><span class="ic">${ic(a.i)}</span><div class="tx"><b>${esc(a.t)}</b><span>${esc(a.d)}</span></div><button class="btn btn-l btn-sm" data-al="${i}">Ouvrir ${ic("chev")}</button></div>`).join("") || '<div class="empty">Rien à signaler</div>'}</div></section></div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2, b.dataset.f ? { filter: b.dataset.f } : null));
    $$("[data-al]", body).forEach(b => b.onclick = () => { const a = alerts[+b.dataset.al]; if (a.op) { go("saisie-operations"); setTimeout(() => RUN.viewEntry(null, db.operations.find(o => o.id === a.op)), 60); } else go(a.g, a.f ? { filter: a.f } : null); });
    $("[data-new]", body).onclick = () => { go("saisie-operations"); setTimeout(() => RUN.entryEditor(byId["saisie-operations"], null), 60); };
    $("[data-imp]", body).onclick = () => { go("saisie-transactions"); setTimeout(() => RUN.importWizard(), 60); };
  }

  /* ============================================================
     REPORTS
     ============================================================ */
  const linesOf = (f, filt) => { const out = []; db.operations.forEach(o => { if (o.statut !== "Validée" || (f.agence && o.agence !== f.agence)) return; if (filt && !filt(o)) return; o.lignes.forEach(l => out.push({ o, l })); }); return out; };
  const yStart = () => (exoOf(EXO()) || {}).debut || EXO() + "-01-01";
  const per = f => `du ${fdate(f.du)} au ${fdate(f.au)}${f.agence ? " · agence " + f.agence : ""}`;
  const tbl = (H, rows, foot, R) => `<table><thead><tr>${H.map((h, i) => `<th class="${(R || []).includes(i) ? "r" : ""}">${esc(h)}</th>`).join("")}</tr></thead><tbody>${rows.map(r => r.gh ? `<tr class="gh"><td colspan="${H.length}">${esc(r.gh)}</td></tr>` : r.st ? `<tr style="font-weight:700;background:#f6f6f6">${r.st.map((x, i) => `<td class="${(R || []).includes(i) ? "r" : ""}">${typeof x === "number" ? (x ? money(x) : "") : esc(x)}</td>`).join("")}</tr>` : `<tr>${r.map((x, i) => `<td class="${(R || []).includes(i) ? "r" : ""}">${typeof x === "number" ? (x ? money(x) : "") : esc(x)}</td>`).join("")}</tr>`).join("") || `<tr><td colspan="${H.length}">Aucune écriture pour ces paramètres</td></tr>`}</tbody>${foot ? `<tfoot><tr>${foot.map((x, i) => `<td class="${(R || []).includes(i) ? "r" : ""}">${typeof x === "number" ? money(x) : esc(x)}</td>`).join("")}</tr></tfoot>` : ""}</table>`;
  const sd2 = s => s >= 0 ? [s, 0] : [0, -s];
  const balAt = (f, from, to, excl) => { const m = {}; linesOf(f, o => o.date >= from && o.date <= to && !(excl && excl(o))).forEach(({ l }) => { m[l.compte] = (m[l.compte] || 0) + (+l.debit || 0) - (+l.credit || 0); }); return m; };
  const sumP = (m, pre, sign) => Object.entries(m).filter(([k]) => [].concat(pre).some(p => k.startsWith(p))).reduce((a, [, v]) => a + (sign === "d" ? Math.max(0, v) : sign === "c" ? Math.max(0, -v) : v), 0);
  const REPORTS = {
    releve(f) { const a = acc(f.compte) || {}; const prev = linesOf(f, o => o.date < f.du && o.date >= yStart()).filter(x => x.l.compte === f.compte).reduce((s, x) => s + (+x.l.debit || 0) - (+x.l.credit || 0), 0) + (+a.soldeInit || 0); const xs = linesOf(f, o => o.date >= f.du && o.date <= f.au).filter(x => x.l.compte === f.compte).sort((p, q) => p.o.date.localeCompare(q.o.date) || p.o.numero.localeCompare(q.o.numero)); let run = prev; const H = ["Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"]; const rows = [["", "", "", "Solde antérieur", prev > 0 ? prev : 0, prev < 0 ? -prev : 0, (prev >= 0 ? money(prev) + " D" : money(-prev) + " C")]].concat(xs.map(({ o, l }) => { run += (+l.debit || 0) - (+l.credit || 0); return [fdate(o.date), o.numero, o.journal, l.libelle || o.libelle, +l.debit || 0, +l.credit || 0, run >= 0 ? money(run) + " D" : money(-run) + " C"]; })); const TD = xs.reduce((s, x) => s + (+x.l.debit || 0), 0), TC = xs.reduce((s, x) => s + (+x.l.credit || 0), 0); return { html: head("Relevé de compte", (a.numero || f.compte) + " · " + (a.nom || "") + " · " + per(f)) + `<div class="meta"><div><span>Solde antérieur</span>${money(prev)}</div><div><span>Mouvements débit</span>${money(TD)}</div><div><span>Mouvements crédit</span>${money(TC)}</div><div><span>Solde final</span>${money(run)} ${run >= 0 ? "D" : "C"}</div></div>` + tbl(H, rows, ["Total des mouvements", "", "", xs.length + " ligne(s)", TD, TC, ""], [4, 5, 6]), csv: csvOf(H, rows) }; },
    journal(f) { const xs = db.operations.filter(o => o.statut === "Validée" && (!f.journal || o.journal === f.journal) && (!f.agence || o.agence === f.agence) && o.date >= f.du && o.date <= f.au).sort((a, b) => a.date.localeCompare(b.date) || a.numero.localeCompare(b.numero)); const H = ["Date", "Pièce", "Compte", "Intitulé", "Libellé", "Débit", "Crédit"]; const rows = []; xs.slice(0, 160).forEach(o => { rows.push({ gh: fdate(o.date) + " · " + (o.pieceJournal || o.numero) + " · " + o.libelle }); o.lignes.forEach(l => rows.push([fdate(o.date), o.pieceJournal || o.numero, l.compte, (acc(l.compte) || {}).nom || "", l.libelle, +l.debit || 0, +l.credit || 0])); }); const TD = xs.reduce((a, o) => a + sumD(o), 0), TC = xs.reduce((a, o) => a + sumC(o), 0); const j = db.journaux.find(x => x.code === f.journal); return { html: head(j ? "Journal " + j.code + " · " + j.libelle : "Journal général", per(f) + " · " + xs.length + " écritures") + tbl(H, rows, ["Total", "", "", "", "", TD, TC], [5, 6]) + (xs.length > 160 ? `<p style="color:#666">160 premières écritures affichées (totaux sur ${xs.length}) · export CSV complet.</p>` : ""), csv: csvOf(H, xs.flatMap(o => o.lignes.map(l => [o.date, o.pieceJournal || o.numero, l.compte, (acc(l.compte) || {}).nom || "", l.libelle, l.debit, l.credit]))) }; },
    grandlivre(f) { const before = balAt(f, yStart(), (() => { const d = new Date(f.du + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); })()); const xs = linesOf(f, o => o.date >= f.du && o.date <= f.au); const keys = [...new Set(xs.map(x => x.l.compte).concat(Object.keys(before)))].filter(k => (!f.classe || k[0] === f.classe) && (!f.prefixe || k.startsWith(f.prefixe))).sort(); const H = ["Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"]; const rows = [], csv = []; let n = 0; keys.forEach(k => { const L = xs.filter(x => x.l.compte === k).sort((p, q) => p.o.date.localeCompare(q.o.date)); let run = before[k] || 0; if (!L.length && !run) return; n++; rows.push({ gh: k + " · " + ((acc(k) || {}).nom || "") }); rows.push(["", "", "", "Solde d'ouverture", run > 0 ? run : 0, run < 0 ? -run : 0, run >= 0 ? money(run) + " D" : money(-run) + " C"]); L.forEach(({ o, l }) => { run += (+l.debit || 0) - (+l.credit || 0); rows.push([fdate(o.date), o.numero, o.journal, l.libelle || o.libelle, +l.debit || 0, +l.credit || 0, run >= 0 ? money(run) + " D" : money(-run) + " C"]); csv.push([k, o.date, o.numero, o.journal, l.libelle, l.debit, l.credit, run]); }); rows.push({ st: ["Total " + k, "", "", L.length + " mouvement(s)", L.reduce((a, x) => a + (+x.l.debit || 0), 0), L.reduce((a, x) => a + (+x.l.credit || 0), 0), run >= 0 ? money(run) + " D" : money(-run) + " C"] }); }); const show = rows.slice(0, 900); return { html: head("Grand livre des comptes", per(f) + " · " + n + " compte(s)") + tbl(H, show, null, [4, 5, 6]) + (rows.length > 900 ? `<p style="color:#666">Affichage limité ; export CSV complet (${csv.length} lignes).</p>` : ""), csv: csvOf(["Compte", "Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"], csv) }; },
    balance(f) {
      const dayBefore = (() => { const d = new Date(f.du + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); })();
      const open = balAt(f, yStart(), dayBefore), anM = {}; linesOf(f, o => o.journal === "AN" && o.date >= f.du && o.date <= f.au).forEach(({ l }) => { anM[l.compte] = (anM[l.compte] || 0) + (+l.debit || 0) - (+l.credit || 0); });
      const mv = {}; linesOf(f, o => o.journal !== "AN" && o.date >= f.du && o.date <= f.au).forEach(({ l }) => { const x = mv[l.compte] = mv[l.compte] || [0, 0]; x[0] += +l.debit || 0; x[1] += +l.credit || 0; });
      const leafs = [...new Set(Object.keys(open).concat(Object.keys(anM), Object.keys(mv)))];
      const agg = pre => { let o = 0, d = 0, c = 0; leafs.forEach(k => { if (!k.startsWith(pre)) return; o += (open[k] || 0) + (anM[k] || 0); if (mv[k]) { d += mv[k][0]; c += mv[k][1]; } }); return [o, d, c]; };
      let list = f.mode === "final" ? leafs.map(k => acc(k) || { numero: k, nom: "?" }) : db.comptes.filter(c => f.mode === "all" ? c.numero.length > 1 : c.numero.length === +f.mode);
      list = list.filter(c => (!f.classe || c.numero[0] === f.classe) && agg(c.numero).some(Boolean)).sort((a, b) => a.numero.localeCompare(b.numero));
      const H = ["Compte", "Intitulé", "Ouverture débit", "Ouverture crédit", "Mouvements débit", "Mouvements crédit", "Solde débit", "Solde crédit"];
      const rows = [], T = [0, 0, 0, 0, 0, 0]; let cls = "", CT = [0, 0, 0, 0, 0, 0];
      const flush = () => { if (cls) rows.push({ st: ["Total classe " + cls, CLASSES[cls] || ""].concat(CT) }); };
      list.forEach(c => { if (c.numero[0] !== cls) { flush(); cls = c.numero[0]; CT = [0, 0, 0, 0, 0, 0]; rows.push({ gh: "Classe " + cls + " · " + (CLASSES[cls] || "") }); } const [o, d, cr] = agg(c.numero), e = o + d - cr; const v = sd2(o).concat([d, cr], sd2(e)); rows.push([f.mode === "all" ? " ".repeat(c.numero.length - 2) + c.numero : c.numero, c.nom].concat(v)); if (f.mode !== "all" || c.numero.length === 2) v.forEach((x, i) => { CT[i] += x; T[i] += x; }); });
      flush();
      const ok = T[4] === T[5] && Math.abs(T[0] + T[2] - T[1] - T[3] - T[4] + T[5]) < 1;
      return { html: head("Balance des comptes", per(f) + " · " + list.length + " comptes") + tbl(H, rows, ["Total général", ok ? "Balance équilibrée ✓" : "Écart"].concat(T), [2, 3, 4, 5, 6, 7]), csv: csvOf(H, rows.filter(r => Array.isArray(r))) };
    },
    bilan(f) {
      const m = balAt(f, yStart(), f.au, o => o.auto === "CLO");
      const res = -sumP(m, ["6", "7", "8"]);
      const brut = p => sumP(m, p), am = p => -sumP(m, p);
      const A = [["AD", "Immobilisations incorporelles", brut("21"), am("281")], ["AJ", "Bâtiments, installations et agencements", brut("23"), am("283")], ["AK", "Matériel, mobilier", brut("244"), am("2844")], ["AL", "Matériel de transport", brut("245"), am("2845")], ["AR", "Immobilisations financières", brut("27"), 0]];
      const AZ = ["AZ", "TOTAL ACTIF IMMOBILISÉ", A.reduce((a, x) => a + x[2], 0), A.reduce((a, x) => a + x[3], 0)];
      const C = [["BB", "Stocks et encours", brut("3"), 0], ["BH", "Fournisseurs, avances versées", sumP(m, "40", "d"), 0], ["BI", "Clients", sumP(m, "41", "d"), 0], ["BJ", "Autres créances (État, personnel, divers)", sumP(m, ["42", "43", "44", "47"], "d"), 0]];
      const BK = ["BK", "TOTAL ACTIF CIRCULANT", C.reduce((a, x) => a + x[2], 0), 0];
      const T = [["BS", "Banques, chèques postaux, caisse et assimilés", sumP(m, ["5"], "d"), 0]];
      const BT = ["BT", "TOTAL TRÉSORERIE-ACTIF", T[0][2], 0];
      const BZ = ["BZ", "TOTAL GÉNÉRAL", AZ[2] + BK[2] + BT[2], AZ[3]];
      const Pc = [["CA", "Capital", -sumP(m, "10")], ["CD", "Réserves", -sumP(m, "11")], ["CH", "Report à nouveau (+ ou −)", -sumP(m, "12")], ["CJ", "Résultat net de l'exercice (bénéfice + ou perte −)", -sumP(m, "13") + res]];
      const CP = ["CP", "TOTAL CAPITAUX PROPRES ET RESSOURCES ASSIMILÉES", Pc.reduce((a, x) => a + x[2], 0)];
      const Df = [["DA", "Emprunts et dettes financières diverses", -sumP(m, "16")]];
      const DF = ["DF", "TOTAL RESSOURCES STABLES", CP[2] + Df[0][2]];
      const Dc = [["DH", "Fournisseurs d'exploitation", sumP(m, "40", "c")], ["DI", "Clients, avances reçues", sumP(m, "41", "c")], ["DJ", "Dettes fiscales et sociales", sumP(m, ["42", "43", "44"], "c")], ["DK", "Autres dettes", sumP(m, "47", "c")]];
      const DP = ["DP", "TOTAL PASSIF CIRCULANT", Dc.reduce((a, x) => a + x[2], 0)];
      const DT = ["DT", "TOTAL TRÉSORERIE-PASSIF (banques, découverts)", sumP(m, "5", "c")];
      const DZ = ["DZ", "TOTAL GÉNÉRAL", DF[2] + DP[2] + DT[2]];
      const aRow = (x, b) => `<tr${b ? ' style="font-weight:700;background:#f6f6f6"' : ""}><td>${x[0]}</td><td>${esc(x[1])}</td><td class="r">${money(x[2])}</td><td class="r">${x[3] ? money(x[3]) : ""}</td><td class="r">${money(x[2] - x[3])}</td></tr>`;
      const pRow = (x, b) => `<tr${b ? ' style="font-weight:700;background:#f6f6f6"' : ""}><td>${x[0]}</td><td>${esc(x[1])}</td><td class="r">${money(x[2])}</td></tr>`;
      const net = BZ[2] - BZ[3], ok = Math.abs(net - DZ[2]) < 1;
      return { html: head("Bilan au " + fdate(f.au), "SYSCOHADA révisé · exercice " + EXO() + (f.agence ? " · agence " + f.agence : "")) + `<div class="meta"><div><span>Total actif net</span>${money(net)}</div><div><span>Total passif</span>${money(DZ[2])}</div><div><span>Résultat</span>${money(res)}</div><div><span>Contrôle</span>${ok ? "Équilibré ✓" : "Écart " + money(net - DZ[2])}</div></div>
        <div class="bil"><div><h3>Actif</h3><table><thead><tr><th>Réf.</th><th>Actif</th><th class="r">Brut</th><th class="r">Amort. / dépréc.</th><th class="r">Net</th></tr></thead><tbody>${A.map(x => aRow(x)).join("")}${aRow(AZ, 1)}${C.map(x => aRow(x)).join("")}${aRow(BK, 1)}${T.map(x => aRow(x)).join("")}${aRow(BT, 1)}${aRow(BZ, 1)}</tbody></table></div>
        <div><h3>Passif</h3><table><thead><tr><th>Réf.</th><th>Passif</th><th class="r">Net</th></tr></thead><tbody>${Pc.map(x => pRow(x)).join("")}${pRow(CP, 1)}${Df.map(x => pRow(x)).join("")}${pRow(DF, 1)}${Dc.map(x => pRow(x)).join("")}${pRow(DP, 1)}${pRow(DT, 1)}${pRow(DZ, 1)}</tbody></table></div></div>`, csv: csvOf(["Réf", "Poste", "Brut", "Amort", "Net"], A.concat([AZ], C, [BK], T, [BT, BZ]).map(x => [x[0], x[1], x[2], x[3], x[2] - x[3]]).concat(Pc.concat([CP], Df, [DF], Dc, [DP, DT, DZ]).map(x => [x[0], x[1], "", "", x[2]]))) };
    },
    resultat(f) {
      const m = balAt(f, yStart(), f.au, o => o.auto === "CLO");
      const pr = p => -sumP(m, p), ch = p => sumP(m, p);
      const L = []; const add = (ref, lib, v, sign, tot) => { L.push({ ref, lib, v, sign, tot }); return v; };
      const TC = add("TC", "Travaux, services vendus (transport de voyageurs, bagages, messagerie)", pr("706"), "+");
      const TD = add("TD", "Produits accessoires (locations de bus, divers)", pr("707"), "+");
      const XB = add("XB", "CHIFFRE D'AFFAIRES", TC + TD, "", 1);
      const RC = add("RC", "Achats de matières premières et fournitures liées", ch("602"), "−");
      const RE = add("RE", "Autres achats (carburant, énergie, fournitures)", ch("605"), "−");
      const RG = add("RG", "Transports (frais de route, déplacements)", ch("61"), "−");
      const RH = add("RH", "Services extérieurs", ch(["62", "63"]), "−");
      const RI = add("RI", "Impôts et taxes", ch("64"), "−");
      const RJ = add("RJ", "Autres charges", ch("65"), "−");
      const XC = add("XC", "VALEUR AJOUTÉE", XB - RC - RE - RG - RH - RI - RJ, "", 1);
      const RK = add("RK", "Charges de personnel", ch("66"), "−");
      const XD = add("XD", "EXCÉDENT BRUT D'EXPLOITATION", XC - RK, "", 1);
      const RL = add("RL", "Dotations aux amortissements, provisions et dépréciations", ch("68"), "−");
      const XE = add("XE", "RÉSULTAT D'EXPLOITATION", XD - RL, "", 1);
      const TK = add("TK", "Revenus financiers et assimilés", pr("77"), "+");
      const RM = add("RM", "Frais financiers et charges assimilées", ch("67"), "−");
      const XF = add("XF", "RÉSULTAT FINANCIER", TK - RM, "", 1);
      const XG = add("XG", "RÉSULTAT DES ACTIVITÉS ORDINAIRES", XE + XF, "", 1);
      const TN = add("TN", "Produits des cessions d'immobilisations (HAO)", pr(["82", "84", "86", "88"]), "+");
      const RO = add("RO", "Valeurs comptables des cessions et autres charges HAO", ch(["81", "83", "85"]), "−");
      const XH = add("XH", "RÉSULTAT HORS ACTIVITÉS ORDINAIRES", TN - RO, "", 1);
      const RS = add("RS", "Impôts sur le résultat", ch("89"), "−");
      const XI = add("XI", "RÉSULTAT NET", XG + XH - RS, "", 1);
      return { html: head("Compte de résultat", "SYSCOHADA révisé · du " + fdate(yStart()) + " au " + fdate(f.au) + (f.agence ? " · agence " + f.agence : "")) + `<div class="meta"><div><span>Chiffre d'affaires</span>${money(XB)}</div><div><span>Valeur ajoutée</span>${money(XC)}</div><div><span>EBE</span>${money(XD)}</div><div><span>Résultat net</span>${money(XI)}</div><div><span>Marge nette</span>${XB ? (XI / XB * 100).toFixed(1).replace(".", ",") + " %" : "—"}</div></div><table><thead><tr><th>Réf.</th><th>Libellé</th><th></th><th class="r">Exercice ${EXO()}</th></tr></thead><tbody>${L.map(x => `<tr${x.tot ? ' style="font-weight:700;background:#f6f6f6"' : ""}><td>${x.ref}</td><td>${esc(x.lib)}</td><td>${x.sign}</td><td class="r">${money(x.v)}</td></tr>`).join("")}</tbody></table>`, csv: csvOf(["Réf", "Libellé", "Signe", "Montant"], L.map(x => [x.ref, x.lib, x.sign, x.v])) };
    }
  };
  E.REPORTS = REPORTS;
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
            : `<h4>Règles de gestion</h4><ul>${(doc.rules || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul><h4>Implémentation (Django + Next.js)</h4><ul>${(doc.logic || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul>${s.coll ? `<h4>API REST</h4><pre class="code">GET    /api/acc/${s.coll}/?search=&amp;status=&amp;page=
POST   /api/acc/${s.coll}/
GET    /api/acc/${s.coll}/{id}/
PATCH  /api/acc/${s.coll}/{id}/
DELETE /api/acc/${s.coll}/{id}/${(s.workflow || []).map(w => `\nPOST   /api/acc/${s.coll}/{id}/${w.id}/`).join("")}</pre>` : ""}`}</div>`;
      $("#dx", d).onclick = () => d.remove();
      $$("[data-dt]", d).forEach(b => b.onclick = () => { tab = b.dataset.dt; paint(); });
      $$("[data-fl]", d).forEach(b => b.onclick = () => { go(b.dataset.fl); s = byId[b.dataset.fl]; paint(); });
    };
    paint(); document.body.appendChild(d);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { d.remove(); document.removeEventListener("keydown", k); } });
  }
  E.spec = spec;

  function palette() {
    const acts = [{ g: "Actions", t: "Nouvelle écriture", run: () => { go("saisie-operations"); setTimeout(() => RUN.entryEditor(byId["saisie-operations"], null), 60); } }, { g: "Actions", t: "Importer des opérations", run: () => { go("saisie-transactions"); setTimeout(() => RUN.importWizard(), 60); } }, { g: "Actions", t: "Générer la balance", run: () => go("etat-balance") }, { g: "Actions", t: "Démarrer la visite guidée", run: () => tour(0) }, { g: "Actions", t: "Changer de thème", run: () => theme.toggle() }];
    const all = SCREENS.filter(s => !s.hidden).map(s => ({ g: "Écrans", t: s.title, sub: MENUS.find(m => m.id === s.menu).label, run: () => go(s.id) })).concat(acts)
      .concat(db.comptes.map(c => ({ g: "Comptes", t: c.numero + " · " + c.nom, sub: isFinal(c.numero) ? "Relevé" : "Compte parent", run: () => RUN.accStatement(null, c) })))
      .concat(db.operations.slice(0, 250).map(o => ({ g: "Écritures", t: o.numero + " · " + o.libelle, sub: fdate(o.date) + " · " + o.statut, run: () => { go("saisie-operations"); setTimeout(() => RUN.viewEntry(null, o), 60); } })))
      .concat(db.modeles.map(md => ({ g: "Modèles", t: md.libelle, sub: "Saisir avec ce modèle", run: () => RUN.useModel(null, md) })));
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, un compte, une écriture, un modèle…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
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
    { go: "tableau-de-bord", sel: ".side-nav", t: "Quatre espaces", p: "Configurations, Saisies comptables et États comptables, autour du tableau de bord. Le badge compte les écritures à valider." },
    { go: "tableau-de-bord", sel: "[data-tour=kpis]", t: "L'exercice en un coup d'œil", p: "Chiffre d'affaires, résultat provisoire, trésorerie et écritures à valider, calculés en direct sur les écritures validées." },
    { go: "conf-plan", sel: ".tb .seg", t: "Le plan SYSCOHADA révisé", p: "Classes, comptes principaux, divisionnaires et sous-comptes, avec leurs soldes cumulés. Seuls les comptes finaux reçoivent des écritures." },
    { go: "saisie-operations", sel: "[data-tour=new]", t: "Une saisie qui s'équilibre", p: "Choisissez un modèle ou saisissez librement : autocomplétion des comptes, totaux et écart en direct, « Équilibrer » en un clic, raccourcis clavier." },
    { go: "saisie-operations", sel: "[data-tour=rowmenu]", t: "Valider, invalider, contre-passer", p: "Une écriture validée n'est plus modifiable : on l'invalide (exercice ouvert) ou on la contre-passe. La sélection multiple valide en masse." },
    { go: "saisie-transactions", sel: "#ph-act", t: "Les autres modules alimentent la compta", p: "G-Booking, G-HR & Payroll et G-Business : choisissez la source et la période, vérifiez l'aperçu, importez. Une source ne s'importe jamais deux fois." },
    { go: "etat-bilan", sel: "[data-tour=generate]", t: "Les états SYSCOHADA", p: "Relevé, journal, grand livre, balance à six colonnes, bilan et compte de résultat avec ses soldes intermédiaires, tous équilibrés et contrôlés." },
    { go: "etat-bilan", sel: "#b-pal", t: "Tout est à ⌘K", p: "Écrans, comptes, écritures et modèles se retrouvent depuis la recherche. Bonne visite !" }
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
    d.innerHTML = `<div class="rise intro-brand"><img src="${window.HR_MARK || ""}" alt="" width="44" height="44"><span><b>Brainstore</b> G-Accounting</span></div>
      <h1><span class="word" style="animation-delay:.08s">Des comptes</span> <span class="word" style="animation-delay:.22s;color:var(--fg)">justes.</span><br><span class="word" style="animation-delay:.36s">Toujours équilibrés.</span></h1>
      <p class="rise" style="animation-delay:.5s">${SCREENS.length} écrans pour tenir la comptabilité SYSCOHADA : plan comptable, journaux, modèles, saisie assistée, imports des autres modules et états financiers. Une proposition fonctionnelle, sans backend.</p>
      <div class="btns rise" style="animation-delay:.62s"><button class="btn btn-p" id="i-tour">${ic("spark")}Commencer la visite</button><button class="btn btn-o" id="i-open">Ouvrir l'application ${ic("chev")}</button></div>
      <div class="intro-stats rise" style="animation-delay:.76s"><div><b>${db.comptes.length}</b><span>comptes au plan</span></div><div><b>${db.operations.length}</b><span>écritures ${EXO()}</span></div><div><b>${db.journaux.length}</b><span>journaux</span></div><div><b>⌘K</b><span>pour tout trouver</span></div></div>`;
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
