/* ============================================================
   G-Business — prototype engine (no backend, in-memory)
   ============================================================ */
(function () {
  "use strict";
  const SCREENS = window.BIZ_SCREENS, MENUS = window.BIZ_MENUS, MOIS = window.BIZ_MOIS;
  const byId = Object.fromEntries(SCREENS.map(s => [s.id, s]));
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = v => String(v == null ? "" : v).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const money = n => (Math.round(+n || 0)).toLocaleString("fr-FR").replace(/ | /g, " ");
  const fdate = d => { if (!d) return "—"; const t = new Date(d + (d.length === 10 ? "T00:00:00" : "")); return isNaN(t) ? d : t.toLocaleDateString("fr-FR", { day: "2-digit", month: "short", year: "numeric" }); };
  const TODAY = "2026-11-28";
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

  /* ---------------- state (G-Business) ---------------- */
  const db = window.BIZ_SEED();
  const E = window.HRE = { db, view: {}, cur: null, period: { m: 11, y: 2026 }, today: TODAY };
  const V = id => E.view[id] || (E.view[id] = { q: "", filter: "", sort: null, page: 1, sel: new Set(), per: 10 });
  const person = () => null, pname = m => m || "—", contractOf = () => null, posteL = c => c || "—", scale = () => 0;
  const agL = c => (db.agences.find(a => a.code === c) || {}).nom || c || "—";
  const log = (r, txt, u, t) => { (r._log = r._log || []).unshift({ t: t || new Date().toLocaleString("fr-FR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }), u: u || "Admin", txt }); };
  const p2 = n => String(n).padStart(2, "0");
  const addDays = (d, n) => { const t = new Date(d + "T00:00:00Z"); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); };
  const daysBetween = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5);
  let sd = 59; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647; const pick = a => a[Math.floor(rnd() * a.length)]; const btw = (a, b) => Math.round(a + rnd() * (b - a)); const r5 = x => Math.round(x / 500) * 500;
  E.nextNum = (key, date, agence) => { const P = db.params; P["last_" + key] = (+P["last_" + key] || 0) + 1; const d = date || TODAY; return String(P["fmt_" + key] || key.toUpperCase() + "-%n").replace("%n", String(P["last_" + key]).padStart(+P["taille_" + key] || 3, "0")).replace("%Y", d.slice(0, 4)).replace("%y", d.slice(2, 4)).replace("%m", d.slice(5, 7)).replace("%d", d.slice(8, 10)).replace("%a", agence || "BTA"); };

  /* ---- reference data ---- */
  const CLI = [["CPT", "CLIENT COMPTOIR", "Physique", 0, ""], ["SFE", "SOCIÉTÉ FORESTIÈRE DE L'EST", "Morale", 25e6, "COM-001"], ["BLOM", "BRASSERIES DU LOM", "Morale", 18e6, "COM-001"], ["HMB", "HÔTEL MANSA BERTOUA", "Morale", 6e6, "COM-002"], ["UNIB", "UNIVERSITÉ DE BERTOUA", "Morale", 30e6, "COM-002"], ["LYCEE", "LYCÉE TECHNIQUE DE BERTOUA", "Morale", 5e6, "COM-002"], ["MINES", "COMPAGNIE MINIÈRE DE BÉTARÉ-OYA", "Morale", 40e6, "COM-001"], ["BLUEBIRD", "BLUEBIRD EXPRESS", "Morale", 8e6, "COM-003"], ["NGANGA", "NGANGA PAUL (transporteur)", "Physique", 3e6, "COM-003"], ["ONG-EST", "ONG SANTÉ POUR L'EST", "Morale", 10e6, "COM-002"], ["AGRI", "COOPÉRATIVE AGRICOLE DU LOM", "Morale", 4e6, "COM-001"], ["MBALLA", "MBALLA CHRISTIAN", "Physique", 500000, ""], ["HALL", "QWENTIN HALL", "Physique", 500000, ""], ["CHJIE", "CHJIE EMAHA LORAINE FABIOLA", "Physique", 500000, ""], ["KINDA", "KINDA BONG", "Physique", 500000, ""]];
  db.clients = CLI.map(([c, nom, type, encours, commercial], i) => ({ id: "cl" + i, code: i === 0 ? "CPT" : "CLT-" + String(178100 + i), alias: c, nom, agence: i % 3 ? "BTA" : "SIEGE", type, encours, compte: "4111" + p2(i), telephone: "+237 6" + btw(50, 99) + " " + btw(10, 99) + " " + btw(10, 99) + " " + btw(10, 99), email: type === "Morale" ? "compta@" + c.toLowerCase() + ".cm" : "", bp: type === "Morale" ? "BP " + btw(100, 999) + " Bertoua" : "", niu: type === "Morale" ? "M0" + btw(1e11, 9e11) + "X" : "", rccm: "", inscrit: type === "Morale" ? "Oui" : "Non", adresse: "Bertoua", modePaiement: type === "Morale" ? "Virement" : "Espèces", delaiPaiement: type === "Morale" ? 30 : 0, devise: "XAF", banque: "", rib: "", modeLivraison: "", delaiLivraison: "", nomLivraison: "", adresseLivraison: "", telLivraison: "", gestionnaires: ["commercial1"], commercial, _log: [] }));
  const FSS = [["CENTRAL", "GARAGE CENTRAL DE L'EST", 60], ["PNEUS", "PNEUS EXPRESS DOUALA", 45], ["LUBCAM", "LUBRIFIANTS DU CAMEROUN", 30], ["PIECES", "AFRIQUE PIÈCES POIDS LOURDS", 60], ["BUREAU", "BUREAUTIQUE PLUS", 15], ["MOMO", "MTN MOBILE MONEY", 0], ["OM", "ORANGE MONEY", 0], ["BLUEBIRD", "BLUEBIRD EXPRESS", 30]];
  db.fournisseurs = FSS.map(([c, nom, delai], i) => ({ id: "fs" + i, code: i > 4 ? c : "SUP-" + p2(i + 1).padStart(3, "0"), alias: c, nom, agence: "SIEGE", type: "Morale", encours: 0, compte: "4011" + p2(i), telephone: "+237 2" + btw(22, 33) + " " + btw(10, 99) + " " + btw(10, 99) + " " + btw(10, 99), email: "", bp: "", niu: "M0" + btw(1e11, 9e11) + "Y", rccm: "", inscrit: "Oui", adresse: i === 1 ? "Douala" : "Bertoua", modePaiement: "Virement", delaiPaiement: delai, devise: "XAF", banque: "", rib: "", gestionnaires: ["admin"], _log: [] }));
  db.commerciaux = [["COM-001", "ESSOMBA", "Brigitte"], ["COM-002", "NJOYA", "Ibrahim"], ["COM-003", "FOTSO", "Serge"]].map(([code, nom, prenom], i) => ({ id: "cm" + i, code, nom, prenom, agence: "BTA", telephone: "+237 69" + btw(1, 9) + " " + btw(10, 99) + " " + btw(10, 99) + " " + btw(10, 99), email: prenom.toLowerCase() + "@tec.cm", adresse: "Bertoua" }));
  ["client", "fsseur", "commercial"].forEach(k => db.params["last_" + k] = { client: 178115, fsseur: 5, commercial: 3 }[k]);
  db.banques = [["AFRILAND", "Afriland First Bank", "Courant", 42e6], ["UBA", "UBA Cameroun", "Courant", 9.5e6], ["MOMO", "MTN Mobile Money", "Mobile Money", 650000], ["OM", "Orange Money", "Mobile Money", 380000]].map(([code, nom, type, soldeInit], i) => ({ id: "bq" + i, code, nom, agence: "SIEGE", type, soldeInit, soldeMin: i < 2 ? 1e6 : 0, compte: "521" + (i + 1), depot: "Oui", vente: "Oui", achat: i < 2 ? "Oui" : "Non", regul: "Oui", devise: "XAF", codeBanque: i < 2 ? "1000" + (i + 5) : "", codeAgence: "", numero: "", cle: "", swift: "", iban: "", telephone: "", email: "" }));
  db.caisses = [["CENTRALE", "Caisse centrale Bertoua", 2.5e6, "Oui"], ["BOUTIQUE", "Boutique pièces (comptoir)", 150000, "Oui"], ["DOUALA", "Caisse atelier Douala", 300000, "Non"]].map(([code, nom, soldeInit, achat], i) => ({ id: "cs" + i, code, nom, agence: i === 2 ? "DLA" : "BTA", soldeInit, soldeMin: 0, compte: "571" + (i + 1), devise: "XAF", depot: "Oui", vente: "Oui", achat, regul: "Oui", statut: "Ouverte", billetage: {}, gestionnaires: ["caissier.boutique", "admin"] }));
  const ART = [
    ["FH-YUT", "Filtre à huile Yutong ZK6122", "Marchandise", "PIECES", "p", 9500, 14500, 6], ["FG-YUT", "Filtre à gasoil Yutong", "Marchandise", "PIECES", "p", 11000, 16500, 6], ["FA-HYU", "Filtre à air Hyundai County", "Marchandise", "PIECES", "p", 18000, 26000, 4], ["PLAQ-AV", "Jeu de plaquettes de frein AV", "Marchandise", "PIECES", "p", 42000, 61000, 4], ["COUR-ALT", "Courroie d'alternateur", "Marchandise", "PIECES", "p", 15500, 23000, 5], ["BATT-200", "Batterie 12 V 200 Ah", "Marchandise", "PIECES", "p", 138000, 185000, 3], ["AMP-H7", "Ampoule H7 24 V", "Marchandise", "PIECES", "p", 1500, 3000, 20],
    ["PN-315", "Pneu 315/80 R22.5", "Marchandise", "PNEU", "p", 215000, 285000, 6], ["PN-215", "Pneu 215/75 R17.5", "Marchandise", "PNEU", "p", 98000, 135000, 6],
    ["HM-15W40", "Huile moteur 15W40 (bidon 20 L)", "Marchandise", "LUB", "p", 52000, 68000, 8], ["HM-FUT", "Huile moteur 15W40 (fût 208 L)", "Marchandise", "LUB", "fut", 465000, 590000, 1], ["LDR", "Liquide de refroidissement 5 L", "Marchandise", "LUB", "p", 6500, 9500, 10], ["GRAISSE", "Graisse multi-usage 1 kg", "Marchandise", "LUB", "kg", 3200, 5000, 10],
    ["LOC-70", "Location bus 70 places (jour)", "Service", "LOC", "j", 0, 350000, 0], ["LOC-30", "Location car 30 places (jour)", "Service", "LOC", "j", 0, 180000, 0], ["KM-SUP", "Kilomètre supplémentaire", "Service", "LOC", "km", 0, 900, 0],
    ["TRANSP-PERS", "Transport du personnel (forfait mensuel)", "Service", "SERV", "mois", 0, 1250000, 0], ["MESS-ENT", "Messagerie entreprise (forfait mensuel)", "Service", "SERV", "mois", 0, 175000, 0], ["MO-ATEL", "Main d'œuvre atelier (heure)", "Service", "REPAIR", "p", 0, 8500, 0],
    ["RESART", "Recette des réservations", "Service", "RECBUS", "pl", 0, 0, 0], ["BAGART", "Recette des bagages", "Service", "RECBUS", "pl", 0, 0, 0], ["COLART", "Recette des colis", "Service", "RECBUS", "pl", 0, 0, 0]];
  db.articles = ART.map(([ref, nom, type, famille, unite, pua, puv, alerte], i) => ({ id: "ar" + i, ref, nom, type, famille, unite, symbole: "", remplacement: "", dimensions: "", poids: "", fabricant: "", codeFsseur: famille === "PNEU" ? "SUP-002" : famille === "LUB" ? "SUP-003" : famille === "PIECES" ? "SUP-004" : "", garantie: famille === "PIECES" ? 6 : "", pua, puv, pmin: puv ? Math.round(puv * .9 / 500) * 500 : "", pmax: puv ? Math.round(puv * 1.15 / 500) * 500 : "", promo: famille === "PNEU" ? "PNEUS-NOV" : "", alerte, perime: famille === "LUB" ? "Oui" : "Non", dureeStockage: famille === "LUB" ? 36 : "", recurrent: ["TRANSP-PERS", "MESS-ENT"].includes(ref) ? "Oui" : "Non", periodicite: "Mois", nbPeriodes: 12, prorata: "Oui", compteStock: type === "Service" ? "" : "3111", compteVariation: "6031", compteVente: type === "Service" ? "706" : "7011", compteAchat: "6011", gammes: ref === "HM-15W40" ? [{ min: 10, max: 49, type: "Remise (%)", remise: 5, montant: "" }, { min: 50, max: 9999, type: "Remise (%)", remise: 8, montant: "" }] : ref === "AMP-H7" ? [{ min: 20, max: 9999, type: "Montant", remise: "", montant: 2500 }] : [], _log: [] }));
  db.params.last_article = 22;
  db.emballages = [{ id: "em1", ref: "FUT-208", nom: "Fût métallique 208 L (consigné)", type: "Récupérable", famille: "LUB", unite: "fut", prix: 25000, alerte: 2, fabricant: "", compteStock: "3351" }, { id: "em2", ref: "BID-20", nom: "Bidon 20 L", type: "Non récupérable", famille: "LUB", unite: "p", prix: 1500, alerte: 0, fabricant: "", compteStock: "3352" }];
  db.stock = []; db.mvts = []; db.docs = []; db.reglements = []; db.regul = [];

  /* ---- stock engine ---- */
  const isStocked = ref => { const a = db.articles.find(x => x.ref === ref); return a ? a.type !== "Service" : !!db.emballages.find(x => x.ref === ref); };
  E.isStocked = isStocked;
  E.stockOf = ref => db.stock.filter(s => s.ref === ref).reduce((a, s) => a + s.qte, 0);
  E.itemName = ref => (db.articles.find(a => a.ref === ref) || db.emballages.find(a => a.ref === ref) || {}).nom || ref;
  const item = ref => db.articles.find(a => a.ref === ref) || db.emballages.find(a => a.ref === ref);
  const mvt = (o) => { const init = E.stockOf(o.ref) - (o.sens === "Entrée" ? o.qte : -o.qte); db.mvts.unshift(Object.assign({ id: uid("mv"), stockInit: init, stockFinal: E.stockOf(o.ref), marge: 0, detail: "" }, o)); };
  E.stockIn = (ref, qte, pu, date, origine, doc, magasin, local, datePer) => { const a = item(ref) || {}; const per = datePer || (a.perime === "Oui" ? addDays(date, 30 * (+a.dureeStockage || 24)) : ""); db.stock.push({ id: uid("lt"), ref, magasin: magasin || "MAG1", local: local || db.params.localDefaut, qte, pu, dateDepot: date, datePer: per }); mvt({ date, ref, magasin: magasin || "MAG1", local: local || db.params.localDefaut, sens: "Entrée", qte, pu, cout: pu, origine, doc }); };
  E.stockOut = (ref, qte, date, origine, doc, prixVente, magasin) => { let left = qte, cost = 0; const lots = db.stock.filter(s => s.ref === ref && s.qte > 0 && (!magasin || s.magasin === magasin)).sort((x, y) => (x.datePer || "9999").localeCompare(y.datePer || "9999") || x.dateDepot.localeCompare(y.dateDepot)); lots.forEach(l => { if (!left) return; const t = Math.min(left, l.qte); l.qte -= t; left -= t; cost += t * l.pu; }); if (left > 0) { cost += left * ((item(ref) || {}).pua || 0); const l = lots[0] || db.stock.find(s => s.ref === ref); if (l) l.qte -= left; } db.stock = db.stock.filter(s => s.qte !== 0 || s.dateDepot > addDays(TODAY, -60)); const cu = qte ? Math.round(cost / qte) : 0; mvt({ date, ref, magasin: magasin || (lots[0] || {}).magasin || "MAG1", local: (lots[0] || {}).local || "", sens: "Sortie", qte, pu: prixVente != null ? prixVente : cu, cout: cu, origine, doc, marge: prixVente != null ? Math.round((prixVente - cu) * qte) : 0 }); return cost; };
  E.reservedOf = ref => db.docs.filter(d => d.sens === "vente" && d.type === "commande" && ["Non livrée", "Partiellement livrée"].includes(d.statut)).reduce((a, d) => a + d.lignes.filter(l => l.article === ref).reduce((b, l) => b + Math.max(0, l.qte - (l.livre || 0)), 0), 0);
  E.consignOf = ref => db.mvts.filter(m => m.ref === ref && m.origine === "Consigne").reduce((a, m) => a + (m.sens === "Sortie" ? m.qte : -m.qte), 0);
  E.billTotal = b => [["b10000", 10000], ["b5000", 5000], ["b2000", 2000], ["b1000", 1000], ["b500", 500], ["p500", 500], ["p100", 100], ["p50", 50], ["p25", 25]].reduce((a, [k, v]) => a + (+((b || {})[k]) || 0) * v, 0);

  /* ---- document maths (Cameroon taxes as parametrised) ---- */
  E.lineTotal = l => Math.round((+l.qte || 0) * (+l.pu || 0) * (1 - (+l.rem || 0) / 100));
  E.docTotals = d => {
    const brut = (d.lignes || []).reduce((a, l) => a + E.lineTotal(l), 0);
    const remise = Math.round(d.remType === "Constant" ? +d.remise || 0 : brut * (+d.remise || 0) / 100);
    const n1 = brut - remise, rabais = Math.round(n1 * (+d.rabais || 0) / 100), n2 = n1 - rabais, escompte = Math.round(n2 * (+d.escompte || 0) / 100), ht = n2 - escompte;
    const da = +d.da ? Math.round(ht * (1 - (+d.abattement || 0) / 100) * (+d.da) / 100) : 0;
    const tva = Math.round((ht + da) * (+d.tva || 0) / 100), precompte = Math.round(ht * (+d.precompte || 0) / 100), transport = +d.transport || 0;
    const ttc = ht + da + tva + precompte + transport;
    return { brut, remise, rabais, escompte, ht, da, tva, precompte, transport, ttc };
  };
  const allocs = docNo => db.reglements.filter(r => r.statut !== "Annulé").reduce((a, r) => a + (r.affect || []).filter(x => x.doc === docNo).reduce((b, x) => b + (+x.montant || 0), 0), 0);
  E.docPaid = d => (+d.avance || 0) + allocs(d.numero);
  E.docRest = d => d.statut === "Annulée" || d.statut === "Annulé" ? 0 : Math.max(0, E.docTotals(d).ttc - E.docPaid(d));
  E.dueDate = d => addDays(d.date, +d.delaiPaiement || 0);
  E.syncInv = d => { if (!["facture", "avoir"].includes(d.type) || /Annul/.test(d.statut)) return; const t = E.docTotals(d).ttc, p = E.docPaid(d); d.statut = d.type === "avoir" ? (p >= t && t > 0 ? "Réglé" : "Non réglé") : p >= t && t > 0 ? "Réglée" : p > 0 ? "Partiellement réglée" : "Non réglée"; };
  const tiersList = sens => sens === "vente" ? db.clients : db.fournisseurs;
  E.tiersName = r => (tiersList(r.sens || "vente").find(t => t.code === r.tiers) || {}).nom || r.tiers || "—";
  E.tiersBal = (sens, code) => { let b = 0; db.docs.forEach(d => { if (d.sens !== sens || d.tiers !== code || /Annul/.test(d.statut)) return; if (d.type === "facture") b += E.docTotals(d).ttc - (+d.avance || 0); if (d.type === "avoir") b -= E.docTotals(d).ttc; }); db.reglements.forEach(r => { if (r.sens === sens && r.tiers === code && r.statut !== "Annulé") b -= (+r.montant || 0) + (+r.retenue || 0); }); db.regul.forEach(o => { if (o.statut !== "Validée" || o.tiers !== code) return; if ((sens === "vente" && o.type === "client") || (sens === "achat" && o.type === "fsseur")) b += /^(Débit \(augmente|Crédit \(augmente)/.test(o.sensOp) ? +o.montant : -o.montant; }); return b; };
  E.tresBal = code => { const t = db.banques.concat(db.caisses).find(x => x.code === code) || {}; let b = +t.soldeInit || 0; db.reglements.forEach(r => { if (r.tresor !== code || r.statut !== "Encaissé") return; b += (r.sens === "vente" ? 1 : -1) * ((+r.montant || 0) - (+r.frais || 0) * (r.sens === "vente" ? 1 : -1)); }); db.docs.forEach(d => { if (d.type === "facture" && d.tresor === code && +d.avance && !/Annul/.test(d.statut)) b += (d.sens === "vente" ? 1 : -1) * d.avance; }); db.regul.forEach(o => { if (o.statut !== "Validée") return; if (o.type === "depense" && o.tresor === code) b -= +o.montant; if (o.type === "recette" && o.tresor === code) b += +o.montant; if (o.type === "transfert") { if (o.tresor === code) b -= +o.montant; if (o.contrepartie === code) b += +o.montant; } if ((o.type === "client" || o.type === "fsseur") && o.contrepartie === code) b += (o.type === "client" ? (/^Crédit/.test(o.sensOp) ? 1 : -1) : (/^Débit/.test(o.sensOp) ? -1 : 1)) * +o.montant; }); return b; };
  E.caCommercial = code => db.docs.filter(d => d.sens === "vente" && d.type === "facture" && !/Annul/.test(d.statut) && (db.clients.find(c => c.code === d.tiers) || {}).commercial === code).reduce((a, d) => a + E.docTotals(d).ht, 0);
  E.articleInfo = r => { const s = E.stockOf(r.ref); const mg = (+r.puv || 0) - (+r.pua || 0); return r.type === "Service" ? [["Type", "Service (sans stock)"], ["Prix de vente", +r.puv || 0], ["Récurrent", r.recurrent || "Non"]] : [["Stock réel", s + " " + (r.unite || "")], ["Réservé", E.reservedOf(r.ref)], ["Marge unitaire", mg], ["Taux de marque", r.puv ? Math.round(mg / r.puv * 100) + " %" : "—"], ["Valeur du stock", s * (+r.pua || 0)]]; };
  E.unitPrice = (ref, qte, sens, date) => { const a = db.articles.find(x => x.ref === ref); if (!a) { const e = db.emballages.find(x => x.ref === ref); return { pu: e ? e.prix : 0, rem: 0 }; } if (sens === "achat") return { pu: +a.pua || 0, rem: 0 }; let pu = +a.puv || 0, rem = 0; (a.gammes || []).forEach(g => { if (qte >= +g.min && qte <= +g.max) { if (g.type === "Montant") pu = +g.montant; else rem = +g.remise; } }); const pr = db.promos.find(p => p.code === a.promo && (date || TODAY) >= p.debut && (date || TODAY) <= p.fin); if (pr && pr.remise > rem) rem = pr.remise; return { pu, rem }; };

  /* ---- seed generation (2026) ---- */
  const L = (ref, qte, sens, date) => { const p = E.unitPrice(ref, qte, sens, date); return { article: ref, designation: E.itemName(ref), qte, pu: p.pu, rem: p.rem }; };
  const mkDoc = (o) => { const d = Object.assign({ id: uid("dc"), agence: "BTA", statut: "", source: "", remType: "Pourcentage", remise: 0, rabais: 0, escompte: 0, tva: 19.25, precompte: 0, da: 0, abattement: 10, transport: 0, validite: 30, modeLivraison: "", nomLivraison: "", adresseLivraison: "", telLivraison: "", emballage: "Aucun", delaiConsigne: "", modePaiement: "", tresor: "", delaiPaiement: 0, avance: 0, motif: "", observation: "", verrou: "Non", pieces: [], lignes: [], _log: [] }, o); if (!d.numero) d.numero = E.nextNum(d.type, d.date, d.agence); const t = tiersList(d.sens).find(x => x.code === d.tiers); if (t && d.type !== "demande") { if (!o.precompte && o.precompte !== 0) d.precompte = t.inscrit === "Oui" ? db.params.precompteInscrit : db.params.precompteNonInscrit; if (!o.delaiPaiement) d.delaiPaiement = +t.delaiPaiement || 0; } log(d, "Créé", d.sens === "vente" ? "commercial1" : "admin", fdate(d.date)); db.docs.push(d); return d; };
  const mkPay = (o) => { const r = Object.assign({ id: uid("rg"), agence: "SIEGE", typeReg: "Règlement de factures", frais: 0, retenue: 0, echeance: "", affect: [], _log: [] }, o); if (!r.piece) r.piece = E.nextNum("recu", r.date); if (!r.statut) r.statut = ["Chèque", "Effet de commerce"].includes(r.mode) && r.date > addDays(TODAY, -20) ? "En portefeuille" : "Encaissé"; log(r, "Enregistré", "comptable", fdate(r.date)); db.reglements.push(r); return r; };
  const mkReg = (o) => { const r = Object.assign({ id: uid("od"), agence: "SIEGE", statut: "Validée", tva: 0, devise: "XAF", detail: "", contrepartie: "", tiers: "", sensOp: "", pieces: [], _log: [] }, o); if (!r.piece) r.piece = E.nextNum(r.type === "client" ? "regclt" : r.type === "fsseur" ? "regfss" : r.type, r.date); log(r, "Saisie", "comptable", fdate(r.date)); db.regul.push(r); return r; };
  // opening stock
  db.articles.filter(a => a.type !== "Service").forEach(a => E.stockIn(a.ref, a.alerte * 2 + btw(0, 6), a.pua, "2026-01-02", "Inventaire", "INV-INIT-2026", a.famille === "LUB" ? "MAG1" : rnd() < .7 ? "MAG1" : "MAG2", a.famille === "PNEU" ? "B" + btw(1, 3) : "A" + btw(1, 6)));
  E.stockIn("FUT-208", 12, 25000, "2026-01-02", "Inventaire", "INV-INIT-2026", "MAG1", "C1"); E.stockIn("BID-20", 40, 1500, "2026-01-02", "Inventaire", "INV-INIT-2026", "MAG1", "C2");
  const PIECES = ["FH-YUT", "FG-YUT", "FA-HYU", "PLAQ-AV", "COUR-ALT", "BATT-200", "AMP-H7", "PN-315", "PN-215", "HM-15W40", "LDR", "GRAISSE"];
  const supOf = ref => ({ PNEU: "SUP-002", LUB: "SUP-003", PIECES: "SUP-004" })[(db.articles.find(a => a.ref === ref) || {}).famille] || "SUP-001";
  const corp = db.clients.filter(c => c.type === "Morale"), indiv = db.clients.filter(c => c.type === "Physique" && c.code !== "CPT");
  // contracts
  const CT = [["CLT-178101", "TRANSP-PERS", 1, "2026-01-01"], ["CLT-178106", "TRANSP-PERS", 2, "2026-02-01"], ["CLT-178104", "TRANSP-PERS", 1, "2026-03-01"], ["CLT-178109", "MESS-ENT", 1, "2026-01-01"], ["CLT-178102", "MESS-ENT", 1, "2026-05-01"]];
  const contracts = CT.map(([tiers, ref, q, debut], i) => mkDoc({ sens: "vente", type: "contrat", tiers, date: addDays(debut, -12), debut, fin: "2026-12-31", reference: debut, typeContrat: i % 2 ? "Postpayé" : "Prépayé", periodicite: "Mois", nbPeriodes: 12, decalage: 0, statut: "En cours", modePaiement: "Virement", lignes: [L(ref, q, "vente", debut)], agence: "BTA" }));
  contracts[4].statut = "Suspendu"; log(contracts[4], "En cours → Suspendu · Fermeture annuelle du site (août)", "commercial1", "01 août 2026");
  for (let m = 1; m <= 11; m++) {
    const ym = "2026-" + p2(m), last = new Date(Date.UTC(2026, m, 0)).getUTCDate(), nov = m === 11, D = d => ym + "-" + p2(Math.min(d, nov ? 27 : last));
    // purchases: replenishment cycle
    const need = PIECES.filter(r => E.stockOf(r) <= (db.articles.find(a => a.ref === r).alerte) * 1.6 || rnd() < .18).slice(0, 5);
    const bySup = {}; need.forEach(r => (bySup[supOf(r)] = bySup[supOf(r)] || []).push(r));
    Object.entries(bySup).forEach(([sup, refs], k) => {
      const d0 = 3 + k * 4, lines = refs.map(r => L(r, (db.articles.find(a => a.ref === r).alerte) * 2 + btw(0, 4), "achat", D(d0)));
      const dev = m % 3 === 1 ? mkDoc({ sens: "achat", type: "devis", tiers: sup, date: D(d0 - 2 > 0 ? d0 - 2 : 1), statut: "Validé", lignes: JSON.parse(JSON.stringify(lines)) }) : null;
      const cmd = mkDoc({ sens: "achat", type: "commande", tiers: sup, date: D(d0), source: dev ? dev.numero : "", statut: "Non livrée", lignes: JSON.parse(JSON.stringify(lines)) });
      if (nov && k > 0) return;
      const liv = mkDoc({ sens: "achat", type: "livraison", tiers: sup, date: D(d0 + 3), source: cmd.numero, statut: "Livrée", magasin: "MAG1", lignes: JSON.parse(JSON.stringify(lines)) });
      lines.forEach(l => E.stockIn(l.article, l.qte, l.pu, liv.date, "Livraison", liv.numero, "MAG1", "A" + btw(1, 6))); cmd.statut = "Livrée"; cmd.lignes.forEach(l => l.livre = l.qte); log(cmd, "Non livrée → Livrée (" + liv.numero + ")", "magasinier", fdate(liv.date));
      if (nov) return;
      const fac = mkDoc({ sens: "achat", type: "facture", tiers: sup, date: D(d0 + 4), source: liv.numero, statut: "Non réglée", lignes: JSON.parse(JSON.stringify(lines)), precompte: 0 });
      const t = E.docTotals(fac).ttc, due = E.dueDate(fac);
      if (due < "2026-11-10") mkPay({ sens: "achat", tiers: sup, mode: "Virement", date: due > TODAY ? TODAY : due, tresor: "AFRILAND", montant: t, affect: [{ doc: fac.numero, montant: t }] });
      else if (rnd() < .4) mkPay({ sens: "achat", tiers: sup, mode: "Virement", date: addDays(fac.date, 10), tresor: "AFRILAND", montant: Math.round(t / 2), affect: [{ doc: fac.numero, montant: Math.round(t / 2) }] });
    });
    if (m === 4 || m === 9) mkDoc({ sens: "achat", type: "demande", tiers: "SUP-002", date: D(20), statut: m === 9 ? "Non traitée" : "Traitée", lignes: [L("PN-315", 12, "achat", D(20)), L("PN-215", 8, "achat", D(20))].map(l => Object.assign(l, { pu: 0 })) });
    // sales: corporate invoices (rentals + parts), with delivery for goods
    const nb = 3 + (m % 3);
    for (let k = 0; k < nb; k++) {
      const c = corp[(m * 3 + k) % corp.length], dd = 2 + k * 6;
      const rent = rnd() < .55, lines = rent ? [L(pick(["LOC-70", "LOC-30"]), btw(1, 3), "vente", D(dd)), L("KM-SUP", btw(0, 3) * 50, "vente", D(dd))].filter(l => l.qte) : [L(pick(PIECES), btw(2, 6), "vente", D(dd)), L(pick(PIECES), btw(1, 4), "vente", D(dd)), L("MO-ATEL", btw(2, 8), "vente", D(dd))];
      let src = "";
      if (k === 0 && m % 2) { const dv = mkDoc({ sens: "vente", type: "devis", tiers: c.code, date: D(Math.max(1, dd - 3)), statut: "Validé", lignes: JSON.parse(JSON.stringify(lines)), commercial: c.commercial }); src = dv.numero; }
      if (!rent && lines.some(l => isStocked(l.article))) {
        const cmd = mkDoc({ sens: "vente", type: "commande", tiers: c.code, date: D(dd), source: src, statut: "Non livrée", lignes: JSON.parse(JSON.stringify(lines)) });
        if (nov && k >= nb - 1) continue;
        const ok = lines.every(l => !isStocked(l.article) || E.stockOf(l.article) >= l.qte); if (!ok) continue;
        const liv = mkDoc({ sens: "vente", type: "livraison", tiers: c.code, date: D(dd + 1), source: cmd.numero, statut: "Livrée", magasin: "MAG1", lignes: JSON.parse(JSON.stringify(lines)) });
        lines.filter(l => isStocked(l.article)).forEach(l => E.stockOut(l.article, l.qte, liv.date, "Livraison", liv.numero, Math.round(l.pu * (1 - l.rem / 100)))); cmd.statut = "Livrée"; cmd.lignes.forEach(l => l.livre = l.qte); src = liv.numero;
      }
      const fac = mkDoc({ sens: "vente", type: "facture", tiers: c.code, date: D(dd + 1), source: src, statut: "Non réglée", modePaiement: "Virement", lignes: JSON.parse(JSON.stringify(lines)), remise: c.code === "CLT-178106" ? 5 : 0 });
      const t = E.docTotals(fac).ttc, due = E.dueDate(fac);
      if (due < addDays(TODAY, -25) && rnd() < .88) mkPay({ sens: "vente", tiers: c.code, mode: rnd() < .7 ? "Virement" : "Chèque", date: addDays(due, btw(-5, 12)) > TODAY ? TODAY : addDays(due, btw(-5, 12)), tresor: rnd() < .8 ? "AFRILAND" : "UBA", montant: t, affect: [{ doc: fac.numero, montant: t }], retenue: 0 });
      else if (due < TODAY && rnd() < .3) mkPay({ sens: "vente", tiers: c.code, mode: "Chèque", date: addDays(due, 3), tresor: "AFRILAND", montant: Math.round(t * .5), affect: [{ doc: fac.numero, montant: Math.round(t * .5) }] });
    }
    // counter sales (POS)
    for (let k = 0; k < 7 + (m % 4); k++) {
      const c = rnd() < .6 ? db.clients[0] : pick(indiv.concat([db.clients[7], db.clients[8]])), d = D(1 + k * 3);
      const lines = [L(pick(PIECES), btw(1, 4), "vente", d)].concat(rnd() < .4 ? [L(pick(["AMP-H7", "LDR", "GRAISSE"]), btw(1, 6), "vente", d)] : []).filter(l => E.stockOf(l.article) >= l.qte);
      if (!lines.length) continue;
      const fac = mkDoc({ sens: "vente", type: "facture", tiers: c.code, date: d, source: "POS", statut: "Non réglée", modePaiement: "Espèces", tresor: "", lignes: lines, agence: "BTA", precompte: 0, pos: "BOUTIQUE" });
      lines.forEach(l => E.stockOut(l.article, l.qte, d, "Vente comptoir", fac.numero, Math.round(l.pu * (1 - l.rem / 100)))); fac.stockMoved = true;
      const t = E.docTotals(fac).ttc; mkPay({ sens: "vente", tiers: c.code, mode: rnd() < .8 ? "Espèces" : "Mobile Money", date: d, tresor: rnd() < .8 ? "BOUTIQUE" : "MOMO", montant: t, affect: [{ doc: fac.numero, montant: t }], agence: "BTA" });
    }
    // subscriptions: invoices (definitive up to Oct; Nov temporary)
    contracts.forEach(ct => { if (ct.debut > D(1) || (ct === contracts[4] && m >= 8)) return; const deb = ym + "-01", fin = D(31); const doc = { sens: "vente", type: nov ? "factemp" : "facture", tiers: ct.tiers, date: ct.typeContrat === "Prépayé" ? deb : fin, contrat: ct.numero, debut: deb, fin, statut: nov ? "À valider" : "Non réglée", modePaiement: "Virement", delaiPaiement: 15, lignes: JSON.parse(JSON.stringify(ct.lignes)) }; if (nov) doc.numero = "TMP-" + ct.numero.replace("/", "-") + "-11"; const f = mkDoc(doc); if (!nov && addDays(f.date, 15) < addDays(TODAY, -10)) { const t = E.docTotals(f).ttc; mkPay({ sens: "vente", tiers: ct.tiers, mode: "Virement", date: addDays(f.date, btw(8, 20)), tresor: "AFRILAND", montant: t, affect: [{ doc: f.numero, montant: t }] }); } });
    // misc operations
    mkReg({ type: "depense", date: D(6), tresor: "AFRILAND", contrepartie: "Facture électricité", libelle: "ENEO · magasin et atelier " + window.BIZ_MOIS[m - 1], montant: r5(180000 + rnd() * 60000) });
    mkReg({ type: "depense", date: D(10), tresor: "CENTRALE", contrepartie: "Fournitures de bureau", libelle: "Papeterie et cartouches", montant: r5(35000 + rnd() * 40000) });
    if (m % 3 === 1) mkReg({ type: "depense", date: D(5), tresor: "AFRILAND", contrepartie: "Location de bâtiment", libelle: "Loyer trimestriel atelier Douala", montant: 1350000 });
    if (m % 2 === 0) mkReg({ type: "recette", date: D(14), tresor: "CENTRALE", contrepartie: "Bonis sur reprises d'emballages", libelle: "Reprise de fûts consignés", montant: r5(40000 + rnd() * 60000) });
    mkReg({ type: "transfert", date: D(nov ? 21 : 28), tresor: "BOUTIQUE", contrepartie: "AFRILAND", libelle: "Versement recettes boutique", montant: r5(nov ? 900000 : 1300000 + rnd() * 600000) });
  }
  // a return and credit note, a sales quote waiting, a pending demand
  { const f = db.docs.find(d => d.sens === "vente" && d.type === "facture" && d.source.startsWith("BL") && d.date > "2026-09-01"); if (f) { const lv = db.docs.find(d => d.numero === f.source); const l0 = Object.assign({}, lv.lignes.find(l => isStocked(l.article)) || lv.lignes[0], { qte: 1 }); const rt = mkDoc({ sens: "vente", type: "retour", tiers: f.tiers, date: addDays(f.date, 6), source: lv.numero, statut: "Retourné", lignes: [l0] }); E.stockIn(l0.article, 1, (db.articles.find(a => a.ref === l0.article) || {}).pua || 0, rt.date, "Retour", rt.numero, "MAG1", "R1"); mkDoc({ sens: "vente", type: "avoir", tiers: f.tiers, date: addDays(f.date, 7), source: rt.numero, motif: "Retour d'articles", statut: "Non réglé", lignes: [l0] }); } }
  { const lv = db.docs.find(d => d.sens === "achat" && d.type === "livraison" && d.date > "2026-08-01" && d.lignes.some(l => isStocked(l.article))); if (lv) { const l0 = Object.assign({}, lv.lignes.find(l => isStocked(l.article)), { qte: 1 }); const rt = mkDoc({ sens: "achat", type: "retour", tiers: lv.tiers, date: addDays(lv.date, 5), source: lv.numero, statut: "Retourné", lignes: [l0], observation: "Article livré défectueux" }); E.stockOut(l0.article, 1, rt.date, "Retour", rt.numero); mkDoc({ sens: "achat", type: "avoir", tiers: lv.tiers, date: addDays(lv.date, 9), source: rt.numero, motif: "Retour d'articles", statut: "Non réglé", lignes: [l0], precompte: 0 }); } }
  mkDoc({ sens: "achat", type: "retour", tiers: "SUP-003", date: "2026-11-25", source: "", statut: "Non retourné", lignes: [L("LDR", 2, "achat", "2026-11-25")], observation: "Bidons percés à retourner" });
  mkReg({ type: "fsseur", date: "2026-06-30", tiers: "SUP-001", contrepartie: "", sensOp: "Débit (diminue la dette)", libelle: "Remise de fin de semestre accordée par le garage", montant: 150000 });
  mkReg({ type: "fsseur", date: "2026-10-15", tiers: "SUP-004", contrepartie: "AFRILAND", sensOp: "Débit (diminue la dette)", libelle: "Compensation avoir commercial", montant: 60000, statut: "Brouillon" });
  mkDoc({ sens: "vente", type: "avoir", tiers: "CLT-178106", date: "2026-10-31", source: "", motif: "Réductions hors facture", statut: "Non réglé", lignes: [{ article: "TRANSP-PERS", designation: "Ristourne fidélité 2026 (5 %)", qte: 1, pu: 125000, rem: 0 }] });
  mkDoc({ sens: "vente", type: "devis", tiers: "CLT-178105", date: "2026-11-20", statut: "Non validé", validite: 30, lignes: [L("LOC-70", 2, "vente", "2026-11-20"), L("KM-SUP", 400, "vente", "2026-11-20")], observation: "Sortie pédagogique Garoua-Boulaï, 2 bus" });
  mkDoc({ sens: "vente", type: "demande", tiers: "CLT-178110", date: "2026-11-24", statut: "Non traitée", lignes: [{ article: "LOC-30", designation: "Location car 30 places (jour)", qte: 3, pu: 0, rem: 0 }] });
  mkReg({ type: "client", date: "2026-09-30", tiers: "CLT-178108", contrepartie: "", sensOp: "Débit (augmente la créance)", libelle: "Refacturation casse siège (sinistre du 12/09)", montant: 85000 });
  mkReg({ type: "depense", date: "2026-11-26", tresor: "CENTRALE", contrepartie: "Fournitures d'entretien", libelle: "Produits de nettoyage (à valider)", montant: 42500, statut: "Brouillon" });
  db.docs.forEach(E.syncInv);
  db.docs.sort((a, b) => b.date.localeCompare(a.date)); db.reglements.sort((a, b) => b.date.localeCompare(a.date)); db.regul.sort((a, b) => b.date.localeCompare(a.date)); db.mvts.sort((a, b) => b.date.localeCompare(a.date));
  db.reglements.forEach(r => { if (r.statut === "Encaissé") log(r, "Encaissé", "comptable", fdate(r.date)); });
  [["BATT-200", 1], ["PN-315", 2], ["AMP-H7", 0]].forEach(([ref, keep]) => { const q = E.stockOf(ref) - keep; if (q > 0) E.stockOut(ref, q, "2026-11-26", "Sortie manuelle", "SOR-ATEL-1126", null); db.mvts[0].detail = "Consommation atelier (révisions flotte)"; });
  { const mv = Array.from({ length: 12 }, (_, i) => db.docs.filter(d => d.sens === "vente" && d.type === "facture" && d.date.startsWith("2026-" + p2(i + 1))).reduce((a, d) => a + E.docTotals(d).ht, 0)); const avg = mv.slice(0, 10).reduce((a, x) => a + x, 0) / 10; db.ca2025 = [.82, .78, .86, .84, .9, .93, .88, 1.02, .91, .95, .97, 1.12].map((k, i) => Math.round(avg * k * (.92 + (i % 3) * .03))); }

  E.hooks = {
    blank(s, r) {
      if (["part-clients", "part-fournisseurs"].includes(s.id)) Object.assign(r, { type: "Morale", agence: "BTA", devise: "XAF", modePaiement: "Virement", delaiPaiement: db.params.delaiPaiement, encours: s.id === "part-clients" ? db.params.seuilEndettement : 0, gestionnaires: ["commercial1"], inscrit: "Oui" });
      if (s.id === "art-articles") Object.assign(r, { type: "Marchandise", unite: "p", gammes: [], recurrent: "Non", perime: "Non", periodicite: "Mois", nbPeriodes: 12, prorata: "Non", alerte: 5 });
      if (s.id === "art-emballages") Object.assign(r, { type: "Récupérable", unite: "p" });
      if (s.id === "art-promos") Object.assign(r, { debut: TODAY, fin: addDays(TODAY, 30), remise: 10 });
      if (s.coll === "regul") Object.assign(r, { type: s.odType, date: TODAY, agence: "SIEGE", statut: "Brouillon", tva: 0, devise: "XAF", sensOp: s.odType === "client" ? "Débit (augmente la créance)" : "Crédit (augmente la dette)" });
      if (s.id === "tres-caisses") Object.assign(r, { statut: "Ouverte", billetage: {}, soldeInit: 0, depot: "Oui", vente: "Oui", achat: "Non", regul: "Oui", gestionnaires: [] });
      if (s.id === "tres-banques") Object.assign(r, { soldeInit: 0, depot: "Oui", vente: "Oui", achat: "Oui", regul: "Oui", devise: "XAF" });
      if (s.id === "stock-magasins") Object.assign(r, { gestionnaires: ["magasinier"] });
    },
    validate(s, r, errs, keys) {
      const has = k => keys.includes(k);
      if (s.id === "art-articles" && has("ref") && r.ref && db.articles.some(a => a.ref === r.ref && a.id !== r.id)) errs.ref = "Cette référence existe déjà";
      if (s.id === "art-articles" && has("pmin") && r.pmin && r.puv && +r.pmin > +r.puv) errs.pmin = "Le prix minimal dépasse le prix de vente";
      if (s.id === "art-articles" && has("pmax") && r.pmax && r.puv && +r.pmax < +r.puv) errs.pmax = "Le prix maximal est inférieur au prix de vente";
      if (s.id === "art-promos" && has("remise") && !(+r.remise > 0 && +r.remise <= 90)) errs.remise = "Entre 0 et 90 %";
      if (s.id === "art-promos" && has("fin") && r.fin < r.debut) errs.fin = "La fin précède le début";
      if (s.id === "od-transferts" && has("contrepartie") && r.contrepartie === r.tresor) errs.contrepartie = "Choisissez une trésorerie différente";
      if (["part-clients", "part-fournisseurs"].includes(s.id) && has("code") && r.code && db[s.coll].some(x => x.code === r.code && x.id !== r.id)) errs.code = "Ce code existe déjà";
    },
    sample(s, r) {
      if (s.id === "art-articles") { Object.assign(r, { nom: r.nom || "Rétroviseur extérieur droit", puv: 38000, pua: 26000, pmin: 34000, pmax: 44000, famille: "PIECES", type: "Marchandise", ref: "" }); }
      if (["part-clients", "part-fournisseurs"].includes(s.id)) Object.assign(r, { nom: r.nom || "ÉTABLISSEMENTS EXEMPLE SARL", telephone: r.telephone || "+237 677 00 00 00" });
      if (s.id === "part-commerciaux") Object.assign(r, { nom: r.nom || "MANGA", prenom: r.prenom || "Estelle" });
      if (s.coll === "regul") Object.assign(r, { libelle: r.libelle || "Opération d'exemple", montant: r.montant || 25000, contrepartie: s.odType === "transfert" ? "UBA" : r.contrepartie, tiers: r.tiers || (s.odType === "fsseur" ? db.fournisseurs[0].code : db.clients[1].code) });
      if (s.id === "tres-caisses") Object.assign(r, { nom: r.nom || "Caisse exemple" });
    },
    afterSave(s, r, isNew) {
      const key = { "part-clients": "client", "part-fournisseurs": "fsseur", "part-commerciaux": "commercial", "tres-banques": "banque", "tres-caisses": "caisse", "art-articles": "article", "art-emballages": "emballage", "stock-magasins": "magasin" }[s.id];
      if (isNew && key && !r[key === "article" || key === "emballage" ? "ref" : "code"] && db.params["gen_" + key] !== "Manuel") r[key === "article" || key === "emballage" ? "ref" : "code"] = E.nextNum(key);
      if (s.id === "art-articles" && isNew) r.gammes = r.gammes || [];
    },
    guard(s, r, w) {
      if (s.coll === "docs" && w.id === "deliver" && r.sens === "vente" && db.params.stockNegatif !== "Oui") { const short = r.lignes.filter(l => isStocked(l.article) && E.stockOf(l.article) < l.qte); if (short.length) return "Stock insuffisant : " + short.map(l => `${l.article} (${E.stockOf(l.article)} disponible(s), ${l.qte} demandé(s))`).join(", ") + "."; }
      if (s.coll === "docs" && w.id === "ret" && r.sens === "achat") { const short = r.lignes.filter(l => isStocked(l.article) && E.stockOf(l.article) < l.qte); if (short.length) return "Stock insuffisant pour retourner : " + short.map(l => l.article).join(", ") + "."; }
      if (s.coll === "docs" && w.id === "cancel" && r.type === "facture" && E.docPaid(r) > 0) return "Cette facture a déjà reçu des règlements : établissez un avoir.";
      if (s.coll === "docs" && r.verrou === "Oui" && w.id === "cancel") return "La facture est verrouillée.";
      if (s.coll === "regul" && w.id === "validate" && ["depense", "transfert"].includes(r.type)) { const t = db.banques.concat(db.caisses).find(x => x.code === r.tresor); if (t && E.tresBal(t.code) - r.montant < (+t.soldeMin || 0)) return `Solde insuffisant sur ${t.nom} : ${money(E.tresBal(t.code))} XAF disponibles (solde minimal ${money(t.soldeMin)}).`; }
      if (s.coll === "regul" && w.id === "validate" && r.type !== "transfert" && !(+r.montant > 0)) return "Le montant doit être positif.";
      return "";
    }
  };
  E.nextNo = (s, r) => s.coll === "regul" ? E.nextNum({ client: "regclt", fsseur: "regfss" }[r.type] || r.type, r.date) : "N-" + Date.now() % 100000;
  E.dirty = () => { };
  const ADD_ICONS = { tag: "M3 12V3h9l9 9-9 9zM7.5 7.5h.01", cart: "M3 4h2l2.5 11h11L21 7H6.2M9 20h.01M18 20h.01", box: "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10", up: "M12 20V8M6 14l6-6 6 6M4 4h16", chart: "M4 20V10M10 20V4M16 20v-7M22 20H2", minus: "M5 12h14", scan: "M4 7V4h3M17 4h3v3M20 17v3h-3M7 20H4v-3M7 12h10", bank: "M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18M12 3l9 5H3z" }; Object.assign(P, ADD_ICONS);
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
  const rowLabel = (s, r) => (r.ref && r.nom ? r.ref + " · " + r.nom : "") || (r.code && r.nom ? r.code + " · " + r.nom : "") || r.ticket || r.numero || r.piece || r.immat || r.libelle || r.designation || r.nom || (r.trajet ? r.trajet + " · " + (r.debut || r.arrivee || "") : "") || r.libelle || r.nom || r.intitule || r.motif || r.code || r.typeDepense || "Enregistrement";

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
      <div class="side-mod"><span>Module</span><b>G-Business</b></div>
      <button class="side-search" id="b-pal" title="Rechercher (⌘K)">${ic("search")}<span>Rechercher</span><kbd class="kbd">⌘K</kbd></button>
      <nav class="side-nav" aria-label="Menus">${MENUS.map(m => {
        const subs = SCREENS.filter(x => x.menu === m.id && !x.hidden), single = subs.length === 1, on = m.id === s.menu, exp = !!SB.exp[m.id];
        return `<div class="sg ${on ? "on" : ""} ${exp ? "exp" : ""}"><button class="sg-h ${single && on ? "cur" : ""}" ${single ? `data-go="${subs[0].id}"` : `data-exp="${m.id}" aria-expanded="${exp}"`} title="${esc(m.label)}">${ic(MENU_IC[m.id])}<span>${esc(m.label)}</span>${m.id === "abo" && db.docs.some(o => o.type === "factemp") ? `<em class="badge num" title="Factures temporaires à valider">${db.docs.filter(o => o.type === "factemp").length}</em>` : ""}${single ? "" : `<i class="sg-c">${ic("chev")}</i>`}</button>
        ${single ? "" : `<div class="sg-l"><div>${subs.map(x => `<button class="si ${x.id === curId ? "on" : ""}" data-go="${x.id}" ${x.id === curId ? 'aria-current="page"' : ""}>${esc(x.title)}</button>`).join("")}</div></div>`}</div>`;
      }).join("")}</nav>
      <div class="side-foot"><span class="avatar">AD</span><div class="sf-t"><b>Admin</b><span>Responsable commercial · Bertoua</span></div><button class="icon-btn" id="b-mini" title="${SB.mini ? "Déployer" : "Réduire"} la barre latérale" aria-label="Réduire la barre latérale">${ic(SB.mini ? "dright" : "dleft")}</button></div>`;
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
    const R = { dashboard, settings, report, pos }[s.kind] || crud;
    main.innerHTML = `<div class="page">${s.kind !== "dashboard" ? header(s) : ""}<div id="body"></div></div>`;
    R(s, $("#body"));
  }
  const header = (s, actions = "") => `<header class="ph"><div class="ph-txt"><div class="eyebrow">${esc(MENUS.find(m => m.id === s.menu).label)}</div><h1 class="h1">${esc(s.title)}</h1><p class="sub">${esc(s.subtitle || "")}</p></div><div class="ph-act" id="ph-act">${actions}</div></header>`;

  /* ============================================================
     GENERIC CRUD
     ============================================================ */
  function rowsOf(s) {
    const v = V(s.id); let rows = (s.scope ? db[s.coll].filter(r => s.scope(r, db)) : db[s.coll]).slice();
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
      ${fvals ? `<div class="seg" role="tablist" aria-label="Filtre">${["", ...fvals].map(x => `<button class="${v.filter === x ? "on" : ""}" data-f="${esc(x)}">${x ? esc((s.filter && s.filter.labels && s.filter.labels[x]) || x) + ` <span class="tiny num">${db[s.coll].filter(r => (!s.scope || s.scope(r, db)) && String(r[fk.k]) === x).length}</span>` : "Tout"}</button>`).join("")}</div>` : ""}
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
    if (s.viewer && RUN[s.viewer]) return RUN[s.viewer](s, r);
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


  const refreshCur = s => { if (E.cur && E.cur.coll) { crud(E.cur, $("#body")); } else render(); };
  const TYPEL = { demande: "Demande de prix", devis: "Devis", commande: "Bon de commande", livraison: "Bon de livraison", retour: "Bon de retour", facture: "Facture", avoir: "Facture d'avoir", contrat: "Contrat d'abonnement", factemp: "Facture temporaire" };
  const screenOf = d => SCREENS.find(s => s.coll === "docs" && s.scope && s.scope(d, db)) || byId[d.sens + "-" + d.type];
  const docHtml = d => {
    const T = E.docTotals(d), t = tiersList(d.sens).find(x => x.code === d.tiers) || {}, noPrice = d.type === "demande";
    return `<div class="ph2"><div><h2>${esc(TYPEL[d.type] || d.type)}${d.sens === "achat" && d.type !== "facture" ? " fournisseur" : ""}</h2><div style="color:#666">${esc(db.company.nom)} · ${esc(db.company.adresse)} · NIU ${esc(db.company.niu)}</div></div><div style="text-align:right"><b style="font-size:16px">${esc(d.numero)}</b><br><span style="color:#666">${fdate(d.date)}${d.source ? " · réf. " + esc(d.source) : ""}</span></div></div>
      <div class="meta"><div><span>${d.sens === "vente" ? "Client" : "Fournisseur"}</span>${esc(t.nom || d.tiers)}</div><div><span>Code</span>${esc(d.tiers)}</div><div><span>NIU</span>${esc(t.niu || "—")}</div>${d.type === "facture" ? `<div><span>Échéance</span>${fdate(E.dueDate(d))}</div>` : d.type === "devis" ? `<div><span>Valable</span>${d.validite} jours</div>` : d.type === "contrat" ? `<div><span>Période</span>${fdate(d.debut)} → ${fdate(d.fin)}</div>` : ""}${d.contrat ? `<div><span>Contrat</span>${esc(d.contrat)} · ${fdate(d.debut)} → ${fdate(d.fin)}</div>` : ""}</div>
      <table><thead><tr><th>Réf.</th><th>Désignation</th><th class="r">Qté</th>${noPrice ? "" : `<th class="r">P.U.</th><th class="r">Rem.</th><th class="r">Total HT</th>`}</tr></thead><tbody>${d.lignes.map(l => `<tr><td>${esc(l.article)}</td><td>${esc(l.designation)}</td><td class="r">${l.qte}</td>${noPrice ? "" : `<td class="r">${money(l.pu)}</td><td class="r">${+l.rem ? l.rem + " %" : ""}</td><td class="r">${money(E.lineTotal(l))}</td>`}</tr>`).join("")}</tbody></table>
      ${noPrice ? "" : `<table class="tot"><tbody><tr><td>Total brut HT</td><td class="r">${money(T.brut)}</td></tr>${T.remise ? `<tr><td>Remise${d.remType === "Pourcentage" ? " " + d.remise + " %" : ""}</td><td class="r">−${money(T.remise)}</td></tr>` : ""}${T.rabais ? `<tr><td>Rabais ${d.rabais} %</td><td class="r">−${money(T.rabais)}</td></tr>` : ""}${T.escompte ? `<tr><td>Escompte ${d.escompte} %</td><td class="r">−${money(T.escompte)}</td></tr>` : ""}<tr><td><b>Net HT</b></td><td class="r"><b>${money(T.ht)}</b></td></tr>${T.da ? `<tr><td>Droit d'accise ${d.da} % (abattement ${d.abattement} %)</td><td class="r">${money(T.da)}</td></tr>` : ""}<tr><td>TVA ${String(+d.tva).replace(".", ",")} %</td><td class="r">${money(T.tva)}</td></tr>${T.precompte ? `<tr><td>Précompte ${d.precompte} %</td><td class="r">${money(T.precompte)}</td></tr>` : ""}${T.transport ? `<tr><td>Transport</td><td class="r">${money(T.transport)}</td></tr>` : ""}<tr style="font-weight:700"><td>Net à payer TTC</td><td class="r">${money(T.ttc)} XAF</td></tr>${d.type === "facture" ? `<tr><td>Déjà réglé</td><td class="r">${money(E.docPaid(d))}</td></tr><tr style="font-weight:700"><td>Reste à payer</td><td class="r">${money(E.docRest(d))} XAF</td></tr>` : ""}</tbody></table>`}
      ${d.observation ? `<p style="color:#666;margin-top:12px">${esc(d.observation)}</p>` : ""}`;
  };
  const docLink = (d, next) => { const sc = byId[d.sens + "-" + next]; go(sc.id); setTimeout(() => RUN.docEditor(sc, null, { tiers: d.tiers, agence: d.agence, source: d.numero, remType: d.remType, remise: d.remise, rabais: d.rabais, escompte: d.escompte, tva: d.tva, precompte: d.precompte, da: d.da, abattement: d.abattement, transport: next === "livraison" || next === "retour" ? 0 : d.transport, delaiPaiement: d.delaiPaiement, modePaiement: d.modePaiement, motif: next === "avoir" ? (d.type === "retour" ? "Retour d'articles" : "Réductions hors facture") : "", lignes: d.lignes.map(l => { const q = next === "livraison" ? Math.max(0, l.qte - (l.livre || 0)) : l.qte; return { article: l.article, designation: l.designation, qte: q, pu: next === "devis" && !l.pu ? E.unitPrice(l.article, l.qte, d.sens).pu : l.pu, rem: l.rem }; }).filter(l => l.qte > 0) }), 60); };
  const RUN = {
    attach: (s, r) => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Pièces jointes</div><h2 class="sh-t">Joindre un document</h2><div class="sh-s">${esc(rowLabel(s, r))}</div></div></div><div class="sh-b"><label class="rep-empty" style="min-height:160px;cursor:pointer" for="up"><div>${ic("clip")}<div style="margin-top:8px"><b>Déposez un fichier</b><br><span class="tiny">PDF, JPG, PNG · 10 Mo max</span></div></div></label><input type="file" id="up" hidden>${(r.pieces || []).length ? `<div class="tiny" style="margin-top:12px">Déjà jointes : ${r.pieces.map(esc).join(", ")}</div>` : ""}</div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Joindre</button></div></div>`); $("#c", m).onclick = m._close; $("#up", m).onchange = e => { const f = e.target.files[0]; if (f) $("label.rep-empty b", m).textContent = f.name; }; $("#o", m).onclick = () => { const n = ($("#up", m).files[0] || {}).name || "piece-jointe.pdf"; (r.pieces = r.pieces || []).push(n); log(r, "Pièce jointe : " + n); m._close(); E.toast("Document joint", "clip"); if (E.cur && E.cur.coll) table(E.cur, r.id); }; },
    printDoc: (s, d) => paper(docHtml(d), (TYPEL[d.type] || "") + " " + d.numero),
    viewDoc: (s, d) => {
      s = screenOf(d) || s;
      const wf = (s.workflow || []).filter(w => w.from.includes(d.statut));
      const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true" style="width:min(1060px,100%)"><div class="sh-h"><div class="h"><div class="eyebrow">${esc(s.title)} · ${esc(d.numero)}</div><h2 class="sh-t">${esc(E.tiersName(d))}</h2><div class="sh-s">${pill(d.statut, s.status.map)} &nbsp;${fdate(d.date)}${d.type !== "demande" ? " · " + money(E.docTotals(d).ttc) + " XAF TTC" : ""}${d.verrou === "Oui" ? " · verrouillée" : ""}</div></div><button class="btn btn-o btn-sm" id="v-act">${ic("more")}Actions</button><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="sh-b"><div class="grid2" style="grid-template-columns:1.7fr 1fr"><div class="paper" style="padding:26px">${docHtml(d)}</div><div>${d.type === "facture" ? `<h4 class="eyebrow" style="margin:4px 0 8px">Règlements</h4><div class="alist">${db.reglements.filter(r => r.statut !== "Annulé" && (r.affect || []).some(a => a.doc === d.numero)).map(r => `<div class="al"><span class="ic">${ic("cash")}</span><div class="tx"><b>${money(r.affect.find(a => a.doc === d.numero).montant)} XAF</b><span>${fdate(r.date)} · ${esc(r.mode)} · ${esc(r.piece)}</span></div></div>`).join("") || '<div class="tiny">Aucun règlement</div>'}</div>` : ""}<h4 class="eyebrow" style="margin:14px 0 8px">Chaîne documentaire</h4><div class="flowline">${chain(d).map(x => `<button data-open="${x.id}" class="${x === d ? "on" : ""}">${esc((TYPEL[x.type] || x.type).replace("Bon de ", "") + " " + x.numero)}</button>`).join("")}</div><h4 class="eyebrow" style="margin:14px 0 8px">Historique</h4><div class="tl">${(d._log || []).map(l => `<div class="tl-i">${esc(l.txt)}<span>${esc(l.t)} · ${esc(l.u)}</span></div>`).join("")}</div></div></div></div>
        <div class="sh-f"><div class="sp"></div>${wf.map(w => `<button class="btn ${w.primary ? "btn-p" : "btn-o"}" data-w="${w.id}">${ic(w.icon)}${esc(w.label)}</button>`).join("")}${editable(d) ? `<button class="btn ${wf.some(w => w.primary) ? "btn-s" : "btn-p"}" id="v-ed">${ic("edit")}Modifier</button>` : ""}</div></div>`);
      $("#x", m).onclick = m._close; const ed = $("#v-ed", m); if (ed) ed.onclick = () => { m._close(); RUN.docEditor(s, d); };
      $$("[data-w]", m).forEach(b => b.onclick = () => { m._close(); doWf(s, d, s.workflow.find(w => w.id === b.dataset.w)); });
      $$("[data-open]", m).forEach(b => b.onclick = () => { const x = db.docs.find(y => y.id === b.dataset.open); if (x && x !== d) { m._close(); RUN.viewDoc(null, x); } });
      $("#v-act", m).onclick = e => popMenu(e.currentTarget, rowMenu(s, d).filter(x => x === "-" || x.h || !/^Détail$/.test(x.label)).map(x => x.run ? Object.assign({}, x, { run: () => { m._close(); x.run(); } }) : x));
    },
    toggleLock: async (s, d) => { const on = d.verrou === "Oui"; if (!await E.alert({ title: on ? "Déverrouiller la facture ?" : "Verrouiller la facture ?", text: on ? "La facture redevient modifiable (droit spécifique)." : "La facture ne pourra plus être modifiée ni supprimée ; toute correction passera par un avoir.", ok: on ? "Déverrouiller" : "Verrouiller" })) return; d.verrou = on ? "Non" : "Oui"; log(d, on ? "Déverrouillée" : "Verrouillée"); E.toast(d.numero + (on ? " déverrouillée" : " verrouillée"), "lock"); if (E.cur && E.cur.coll) table(E.cur, d.id); },
    convert_devis: (s, d) => docLink(d, "devis"), convert_commande: (s, d) => { if (d.type === "devis" && d.date && addDays(d.date, +d.validite || 30) < TODAY) return E.alert({ title: "Devis expiré", text: `Ce devis était valable jusqu'au ${fdate(addDays(d.date, +d.validite || 30))}. Dupliquez-le pour établir une nouvelle offre.`, ok: "Compris", cancel: "" }); docLink(d, "commande"); }, convert_livraison: (s, d) => { if (d.lignes.every(l => (l.livre || 0) >= l.qte)) return E.toast("Commande entièrement livrée", "x"); docLink(d, "livraison"); }, convert_facture: (s, d) => { if (db.docs.some(x => x.type === "facture" && x.source === d.numero && !/Annul/.test(x.statut))) return E.alert({ title: "Déjà facturé", text: "Une facture existe déjà pour " + d.numero + ".", ok: "Compris", cancel: "" }); docLink(d, "facture"); }, convert_retour: (s, d) => d.statut !== "Livrée" ? E.toast("Seule une livraison validée peut faire l'objet d'un retour", "x") : docLink(d, "retour"), convert_avoir: (s, d) => docLink(d, "avoir"),
    docEditor: (s, rec, preset) => {
      const P = db.params, type = s.dtype, sens = s.sens, isNew = !rec;
      if (rec && !editable(rec)) { E.toast(rec.verrou === "Oui" ? "Document verrouillé" : "Document " + rec.statut.toLowerCase() + " : non modifiable", "lock"); return RUN.viewDoc(s, rec); }
      const t0 = tiersList(sens).find(x => x.code !== "CPT");
      let d = JSON.parse(JSON.stringify(rec || Object.assign({ sens, type, agence: "BTA", tiers: t0.code, date: TODAY, source: "", remType: "Pourcentage", remise: 0, rabais: 0, escompte: 0, tva: P.tva, precompte: t0.inscrit === "Oui" ? P.precompteInscrit : P.precompteNonInscrit, da: 0, abattement: 10, transport: 0, validite: 30, emballage: "Aucun", delaiConsigne: "", modePaiement: t0.modePaiement || "Virement", tresor: "", delaiPaiement: +t0.delaiPaiement || 0, avance: 0, motif: type === "avoir" ? "Retour d'articles" : "", observation: "", verrou: "Non", pieces: [], lignes: [], debut: TODAY, fin: addDays(TODAY, 364), reference: TODAY, typeContrat: "Prépayé", periodicite: "Mois", nbPeriodes: 12, decalage: 0 }, preset || {})));
      if (type === "demande") { d.tva = 0; d.precompte = 0; }
      if (!d.lignes.length) d.lignes.push({ article: "", designation: "", qte: 1, pu: 0, rem: 0 });
      let errs = [];
      const items = db.articles.filter(a => type !== "contrat" || a.recurrent === "Oui").map(a => [a.ref, a.nom, a.type === "Service" ? "Service" : "Stock " + E.stockOf(a.ref)]).concat(type === "contrat" ? [] : db.emballages.map(e => [e.ref, e.nom, "Emballage · stock " + E.stockOf(e.ref)]));
      const m = openModal(`<form class="sheet wide dedit" role="dialog" aria-modal="true" novalidate style="width:min(1240px,100%)"></form>`); const F = $("form", m);
      const noPrice = type === "demande";
      const sel = (k, o, lbl) => `<div class="f"><label for="d-${k}">${lbl}</label><select class="in" id="d-${k}" data-h="${k}">${o.map(x => Array.isArray(x) ? x : [x, x]).map(([v, l]) => `<option value="${esc(v)}" ${String(v) === String(d[k]) ? "selected" : ""}>${esc(l)}</option>`).join("")}</select></div>`;
      const inp = (k, lbl, ty, extra) => `<div class="f"><label for="d-${k}">${lbl}</label><input class="in ${ty === "num" ? "num" : ""}" id="d-${k}" data-h="${k}" ${ty === "date" ? 'type="date"' : ""} value="${esc(ty === "num" && d[k] !== "" ? d[k] : d[k] || "")}" ${extra || ""}></div>`;
      const tot = () => { const T = E.docTotals(d); const b = $("#d-tot", F); if (!b) return; b.innerHTML = `<div><span>Brut HT</span><b>${money(T.brut)}</b></div>${T.remise ? `<div><span>Remise</span><b>−${money(T.remise)}</b></div>` : ""}${T.rabais ? `<div><span>Rabais</span><b>−${money(T.rabais)}</b></div>` : ""}${T.escompte ? `<div><span>Escompte</span><b>−${money(T.escompte)}</b></div>` : ""}<div><span>Net HT</span><b>${money(T.ht)}</b></div>${T.da ? `<div><span>Droit d'accise</span><b>${money(T.da)}</b></div>` : ""}<div><span>TVA</span><b>${money(T.tva)}</b></div>${T.precompte ? `<div><span>Précompte</span><b>${money(T.precompte)}</b></div>` : ""}${T.transport ? `<div><span>Transport</span><b>${money(T.transport)}</b></div>` : ""}<div class="ttc"><span>Net à payer</span><b>${money(T.ttc)} <small>XAF</small></b></div>${type === "facture" && +d.avance ? `<div><span>Avance</span><b>−${money(d.avance)}</b></div><div><span>Reste</span><b>${money(T.ttc - d.avance)}</b></div>` : ""}`; $$("[data-lt]", F).forEach(c => { c.textContent = money(E.lineTotal(d.lignes[+c.dataset.lt])); }); };
      const paint = () => {
        const tl = tiersList(sens).filter(x => x.code !== "CPT" || type === "facture"), tt = tl.find(x => x.code === d.tiers) || {}, bal = E.tiersBal(sens, d.tiers);
        F.innerHTML = `<div class="sh-h"><div class="h"><div class="eyebrow">${esc(s.title)} · ${isNew ? "Nouveau" : esc(d.numero)}</div><h2 class="sh-t">${esc(TYPEL[type])}${d.source ? " · depuis " + esc(d.source) : ""}</h2><div class="sh-s">${esc(tt.nom || "")}${sens === "vente" && tt.encours ? ` · encours ${money(bal)} / ${money(tt.encours)} XAF` : sens === "achat" ? ` · dette ${money(bal)} XAF` : ""}</div></div><button type="button" class="icon-btn" id="d-x" aria-label="Fermer">${ic("x")}</button></div>
          <div class="sh-b"><datalist id="it-dl">${items.map(([r, n, x]) => `<option value="${esc(r)}">${esc(n + " · " + x)}</option>`).join("")}</datalist>
          <div class="dhead">${sel("agence", db.agences.map(a => [a.code, a.code + " · " + a.nom]), "Agence")}${sel("tiers", tl.map(x => [x.code, x.nom]), sens === "vente" ? "Client" : "Fournisseur")}${inp("date", type === "contrat" ? "Date de signature" : "Date", "date")}${type === "devis" ? inp("validite", "Validité (jours)", "num") : ""}${type === "avoir" ? sel("motif", ["Retour d'articles", "Emballages", "Réductions hors facture"], "Motif") : ""}${type === "contrat" ? inp("debut", "Début", "date") + inp("fin", "Fin", "date") + sel("typeContrat", ["Prépayé", "Postpayé"], "Type") + sel("periodicite", ["Jour", "Semaine", "Mois", "Année"], "Périodicité") : ""}${type === "factemp" ? inp("debut", "Période du", "date") + inp("fin", "au", "date") : ""}</div>
          <div class="dbody"><div><div class="tw dlines"><table class="t"><thead><tr><th style="width:150px">Article</th><th>Désignation</th><th class="r" style="width:84px">Qté</th>${noPrice ? "" : `<th class="r" style="width:120px">P.U. HT</th><th class="r" style="width:70px">Rem. %</th><th class="r" style="width:120px">Total</th>`}<th style="width:44px"></th></tr></thead><tbody>${d.lignes.map((l, i) => { const st = isStocked(l.article) ? E.stockOf(l.article) : null; const a = db.articles.find(x => x.ref === l.article); const warn = sens === "vente" && st != null && ["livraison", "facture", "commande"].includes(type) && st < l.qte ? "Stock : " + st : a && sens === "vente" && !noPrice && ((a.pmin && l.pu < a.pmin) || (a.pmax && l.pu > a.pmax)) ? `Prix hors [${money(a.pmin)} ; ${money(a.pmax)}]` : ""; return `<tr class="${errs.lines && errs.lines[i] ? "lerr" : ""}"><td><input class="in mono" list="it-dl" data-l="${i}" data-f="article" value="${esc(l.article)}" aria-label="Article ${i + 1}" autocomplete="off"><div class="acc-n">${esc((errs.lines && errs.lines[i]) || warn || (st != null ? "En stock : " + st : l.article ? "" : ""))}</div></td><td><input class="in" data-l="${i}" data-f="designation" value="${esc(l.designation)}" aria-label="Désignation ${i + 1}"></td><td><input class="in num r" data-l="${i}" data-f="qte" value="${esc(l.qte)}" inputmode="decimal" aria-label="Quantité ${i + 1}"></td>${noPrice ? "" : `<td><input class="in num r" data-l="${i}" data-f="pu" value="${l.pu ? money(l.pu) : ""}" inputmode="numeric" aria-label="Prix ${i + 1}"></td><td><input class="in num r" data-l="${i}" data-f="rem" value="${+l.rem || ""}" inputmode="decimal" aria-label="Remise ${i + 1}"></td><td class="r num"><b data-lt="${i}"></b></td>`}<td><button type="button" class="icon-btn" data-rm="${i}" aria-label="Retirer" ${d.lignes.length < 2 ? "disabled" : ""}>${ic("x")}</button></td></tr>`; }).join("")}</tbody></table></div>
            <button type="button" class="btn btn-s btn-sm" id="d-add" style="margin-top:10px">${ic("plus")}Ajouter un article</button>
            ${errs.msg ? `<div class="eerr" style="margin-top:12px">${errs.msg.map(x => `<span>${esc(x)}</span>`).join("")}</div>` : ""}
            <details class="dmore" ${["livraison", "commande", "devis"].includes(type) && d.modeLivraison ? "open" : ""}><summary>Livraison et emballages</summary><div class="dhead">${inp("modeLivraison", "Mode de livraison")}${inp("nomLivraison", "Destinataire")}${inp("adresseLivraison", "Adresse")}${inp("telLivraison", "Téléphone")}${["devis", "commande", "livraison", "facture"].includes(type) ? sel("emballage", ["Aucun", "Emballages consignés", "Emballages vendus"], "Emballages") + inp("delaiConsigne", "Délai de consignation (j)", "num") : ""}</div></details>
            <div class="f" style="margin-top:12px"><label for="d-observation">Observation</label><input class="in" id="d-observation" data-h="observation" value="${esc(d.observation || "")}"></div></div>
          ${noPrice ? "" : `<aside class="dside"><div class="dhead one">${sel("remType", ["Pourcentage", "Constant"], "Type de remise")}${inp("remise", d.remType === "Constant" ? "Remise (XAF)" : "Remise (%)", "num")}${inp("rabais", "Rabais (%)", "num")}${inp("escompte", "Escompte (%)", "num")}${sel("tva", [[0, "0 %"], [19.25, "19,25 %"]], "TVA")}${sel("precompte", [[0, "0 %"], [1, "1 %"], [5, "5 %"]], "Précompte")}${sel("da", [[0, "0 %"], [25, "25 %"]], "Droit d'accise")}${+d.da ? sel("abattement", [[10, "10 %"], [15, "15 %"]], "Abattement") : ""}${inp("transport", "Frais de transport", "num")}${type === "facture" || type === "contrat" ? sel("modePaiement", ["Espèces", "Chèque", "Virement", "Versement", "Mobile Money", "Effet de commerce"], "Mode de paiement") + inp("delaiPaiement", "Délai de paiement (j)", "num") : ""}${type === "facture" ? sel("tresor", [["", "—"]].concat(db.banques.concat(db.caisses).filter(x => x[sens] === "Oui").map(x => [x.code, x.nom])), "Trésorerie de l'avance") + inp("avance", "Avance (XAF)", "num") : ""}</div><div class="dtot" id="d-tot"></div></aside>`}</div></div>
          <div class="sh-f"><button type="button" class="btn btn-s" id="d-c">Annuler</button><button type="button" class="btn btn-l" id="d-v">${ic("eye")}Aperçu</button><div class="sp"></div><button type="button" class="btn btn-p" id="d-s">${ic("check")}${isNew ? "Créer" : "Enregistrer"}</button></div>`;
        bind(); tot();
      };
      const num = x => +String(x).replace(/\s/g, "").replace(",", ".").replace(/[^\d.-]/g, "") || 0;
      const bind = () => {
        $$("[data-h]", F).forEach(i => { i.oninput = () => { const k = i.dataset.h; d[k] = ["remise", "rabais", "escompte", "transport", "avance", "validite", "delaiPaiement", "delaiConsigne"].includes(k) ? num(i.value) : i.value; tot(); }; i.onchange = () => { const k = i.dataset.h; if (k === "tiers") { const t = tiersList(sens).find(x => x.code === d.tiers) || {}; if (type !== "demande") d.precompte = t.inscrit === "Oui" ? P.precompteInscrit : P.precompteNonInscrit; d.delaiPaiement = +t.delaiPaiement || 0; d.modePaiement = t.modePaiement || d.modePaiement; } if (["tva", "precompte", "da", "abattement"].includes(k)) d[k] = +i.value; if (["tiers", "remType", "da", "date"].includes(k)) paint(); else tot(); }; });
        $$("[data-l]", F).forEach(i => { const idx = +i.dataset.l, k = i.dataset.f; i.oninput = () => { const l = d.lignes[idx]; l[k] = ["qte", "pu", "rem"].includes(k) ? num(i.value) : i.value.trim(); if (k === "qte" && l.article && sens === "vente") { const p = E.unitPrice(l.article, l.qte, sens, d.date); l.rem = Math.max(+l.rem || 0, p.rem); if (p.pu !== (db.articles.find(a => a.ref === l.article) || {}).puv) l.pu = p.pu; } tot(); }; i.onchange = () => { if (k === "article") { const l = d.lignes[idx]; let a = item(l.article); if (!a && l.article) { const q = l.article.toLowerCase(); a = db.articles.find(x => x.nom.toLowerCase().includes(q)) || db.emballages.find(x => x.nom.toLowerCase().includes(q)); if (a) l.article = a.ref; } if (a) { const p = E.unitPrice(a.ref, l.qte || 1, sens, d.date); Object.assign(l, { designation: a.nom, pu: noPrice ? 0 : p.pu, rem: p.rem }); if (!d.lignes[idx + 1]) d.lignes.push({ article: "", designation: "", qte: 1, pu: 0, rem: 0 }); } paint(); const n = $(`[data-l="${idx}"][data-f="qte"]`, F); n && (n.focus(), n.select()); } if (k === "pu") i.value = d.lignes[idx].pu ? money(d.lignes[idx].pu) : ""; }; });
        $$("[data-rm]", F).forEach(b => b.onclick = () => { d.lignes.splice(+b.dataset.rm, 1); paint(); });
        $("#d-add", F).onclick = () => { d.lignes.push({ article: "", designation: "", qte: 1, pu: 0, rem: 0 }); paint(); const ins = $$('[data-f="article"]', F); ins[ins.length - 1].focus(); };
        $("#d-x", F).onclick = $("#d-c", F).onclick = m._close;
        $("#d-v", F).onclick = () => paper(docHtml(Object.assign({ numero: d.numero || "(brouillon)" }, d)), "Aperçu");
        $("#d-s", F).onclick = save;
      };
      const save = () => {
        d.lignes = d.lignes.filter(l => l.article || l.designation);
        errs = { msg: [], lines: {} };
        if (!d.tiers) errs.msg.push("Choisissez le " + (sens === "vente" ? "client." : "fournisseur."));
        if (!d.date) errs.msg.push("Saisissez la date.");
        if (!d.lignes.length) errs.msg.push("Ajoutez au moins un article.");
        d.lignes.forEach((l, i) => { const a = item(l.article); if (l.article && !a) errs.lines[i] = "Article inconnu"; else if (!(+l.qte > 0)) errs.lines[i] = "Quantité invalide"; else if (!noPrice && !(+l.pu >= 0)) errs.lines[i] = "Prix invalide"; else if (!noPrice && sens === "vente" && a && a.pmin && +l.pu < +a.pmin && type !== "avoir") errs.lines[i] = "Prix < minimum " + money(a.pmin); else if (type === "contrat" && a && a.recurrent !== "Oui") errs.lines[i] = "Article non récurrent"; });
        if (Object.keys(errs.lines).length) errs.msg.push(Object.keys(errs.lines).length + " ligne(s) en erreur.");
        if (type === "contrat" && d.fin && d.fin <= d.debut) errs.msg.push("La fin du contrat doit suivre le début.");
        if (sens === "vente" && ["commande", "facture"].includes(type) && P.autoriserDepassement !== "Oui") { const t = tiersList(sens).find(x => x.code === d.tiers) || {}; if (t.encours && E.tiersBal(sens, d.tiers) - (isNew ? 0 : E.docTotals(rec).ttc) + E.docTotals(d).ttc > t.encours) errs.msg.push(`Seuil d'endettement dépassé : encours ${money(E.tiersBal(sens, d.tiers))} + ${money(E.docTotals(d).ttc)} > ${money(t.encours)} XAF.`); }
        if (type === "facture" && +d.avance > E.docTotals(d).ttc) errs.msg.push("L'avance dépasse le montant de la facture.");
        if (type === "facture" && +d.avance && !d.tresor) errs.msg.push("Choisissez la trésorerie qui reçoit l'avance.");
        if (type === "facture" && sens === "vente" && isNew && !srcDoc(d) && P.stockNegatif !== "Oui") { const short = d.lignes.filter(l => isStocked(l.article) && E.stockOf(l.article) < l.qte); if (short.length) errs.msg.push("Stock insuffisant (facture directe) : " + short.map(l => l.article + " (" + E.stockOf(l.article) + ")").join(", ") + "."); }
        if (!errs.msg.length) { const src = srcDoc(d); if (src && type === "livraison" && src.type === "commande") d.lignes.forEach(l => { const cl = src.lignes.find(x => x.article === l.article); if (cl && l.qte > cl.qte - (cl.livre || 0)) errs.msg.push(`${l.article} : ${l.qte} > reste à livrer ${cl.qte - (cl.livre || 0)}.`); }); if (src && type === "retour") d.lignes.forEach(l => { const cl = src.lignes.find(x => x.article === l.article); if (!cl || l.qte > cl.qte) errs.msg.push(`${l.article} : quantité retournée supérieure à la quantité livrée.`); }); }
        if (errs.msg.length) { paint(); E.toast(errs.msg[0], "x"); return; }
        const first = Object.keys(s.status.map)[0];
        if (isNew) { d.id = uid("dc"); d.numero = type === "factemp" ? "TMP-" + Date.now() % 100000 : E.nextNum(type, d.date, d.agence); d.statut = type === "contrat" ? "En cours" : first; d._log = []; log(d, d.source ? "Créé depuis " + d.source : "Créé"); db.docs.unshift(d); afterDoc(d); }
        else { log(rec, "Modifié"); Object.assign(rec, d); E.syncInv(rec); }
        m._close(); E.toast((isNew ? "Créé · " : "Enregistré · ") + d.numero, "check");
        const sc = screenOf(isNew ? d : rec); if (E.cur !== sc) go(sc.id); else { const v = V(sc.id); if (isNew) { v.q = ""; v.filter = ""; v.page = 1; } crud(sc, $("#body")); } table(sc, isNew ? d.id : rec.id);
      };
      paint(); setTimeout(() => { const f = $('[data-f="article"]', F); f && f.focus(); }, 60);
    },
    payDoc: (s, d) => { const sc = byId["regl-" + d.sens]; go(sc.id); setTimeout(() => RUN.payEditor(sc, null, { tiers: d.tiers, montant: E.docRest(d) || E.docTotals(d).ttc, focusDoc: d.numero, sensAvoir: d.type === "avoir" }), 60); },
    payEditor: (s, rec, preset) => {
      const sens = s.id === "regl-achat" ? "achat" : "vente", isNew = !rec;
      if (rec && rec.statut === "Annulé") { E.toast("Règlement annulé : non modifiable", "lock"); return detail(s, rec); }
      const tl = tiersList(sens);
      let r = JSON.parse(JSON.stringify(rec || Object.assign({ sens, agence: "SIEGE", tiers: tl[1].code, typeReg: "Règlement de factures", mode: sens === "vente" ? "Espèces" : "Virement", piece: "", date: TODAY, tresor: "", montant: 0, frais: 0, retenue: 0, echeance: "", affect: [] }, preset || {})));
      const m = openModal(`<form class="sheet wide" role="dialog" aria-modal="true" novalidate style="width:min(1060px,100%)"></form>`); const F = $("form", m);
      const opens = () => db.docs.filter(d => d.sens === sens && d.type === "facture" && d.tiers === r.tiers && !/Annul/.test(d.statut) && (E.docRest(d) > 0 || (r.affect || []).some(a => a.doc === d.numero))).sort((a, b) => a.date.localeCompare(b.date));
      const restOf = d => E.docRest(d) + (isNew ? 0 : ((rec.affect || []).find(a => a.doc === d.numero) || {}).montant || 0);
      const auto = () => { let left = +r.montant || 0; const out = []; const L = opens(); const f = L.find(d => d.numero === r.focusDoc); (f ? [f].concat(L.filter(x => x !== f)) : L).forEach(d => { if (left <= 0) return; const a = Math.min(left, restOf(d)); if (a > 0) { out.push({ doc: d.numero, montant: a }); left -= a; } }); r.affect = out; };
      if (isNew && r.typeReg === "Règlement de factures" && !preset?.sensAvoir) auto();
      const tres = db.banques.concat(db.caisses).filter(t => t[sens] === "Oui" && (t.statut || "Ouverte") === "Ouverte");
      if (!r.tresor) r.tresor = (r.mode === "Espèces" ? tres.find(t => db.caisses.includes(t)) : r.mode === "Mobile Money" ? tres.find(t => t.type === "Mobile Money") : tres[0] || {}).code || "";
      const paint = err => {
        const L = opens(), aff = (r.affect || []).reduce((a, x) => a + (+x.montant || 0), 0), dep = (+r.montant || 0) - aff;
        F.innerHTML = `<div class="sh-h"><div class="h"><div class="eyebrow">${esc(s.title)} · ${isNew ? "Nouveau" : esc(r.piece)}</div><h2 class="sh-t">${sens === "vente" ? "Encaissement" : "Paiement"} · ${esc(E.tiersName(r))}</h2><div class="sh-s">${sens === "vente" ? "Créance" : "Dette"} actuelle : ${money(E.tiersBal(sens, r.tiers))} XAF</div></div><button type="button" class="icon-btn" id="p-x" aria-label="Fermer">${ic("x")}</button></div>
          <div class="sh-b"><div class="fg">
            <div class="f s2"><label for="p-t">${sens === "vente" ? "Client" : "Fournisseur"}</label><select class="in" id="p-t" ${isNew ? "" : "disabled"}>${tl.filter(t => t.code !== "CPT").map(t => `<option value="${t.code}" ${t.code === r.tiers ? "selected" : ""}>${esc(t.nom)}</option>`).join("")}</select></div>
            <div class="f s2"><label for="p-ty">Type de règlement</label><select class="in" id="p-ty">${["Règlement de factures", "Dépôt sur compte tiers"].map(x => `<option ${x === r.typeReg ? "selected" : ""}>${x}</option>`).join("")}</select></div>
            <div class="f s2"><label for="p-d">Date</label><input class="in" type="date" id="p-d" value="${esc(r.date)}"></div>
            <div class="f s2"><label for="p-m">Mode</label><select class="in" id="p-m">${["Espèces", "Chèque", "Virement", "Versement", "Mobile Money", "Effet de commerce"].map(x => `<option ${x === r.mode ? "selected" : ""}>${x}</option>`).join("")}</select></div>
            <div class="f s2"><label for="p-tr">Trésorerie</label><select class="in" id="p-tr">${tres.map(t => `<option value="${t.code}" ${t.code === r.tresor ? "selected" : ""}>${esc(t.nom)}</option>`).join("")}</select></div>
            <div class="f s2"><label for="p-pc">N° reçu / chèque / virement</label><input class="in" id="p-pc" value="${esc(r.piece)}" placeholder="Auto si vide"></div>
            <div class="f s2"><label for="p-mt">Montant <span class="req">*</span></label><div class="unit"><input class="in num" id="p-mt" value="${r.montant ? money(r.montant) : ""}" inputmode="numeric"><em>XAF</em></div></div>
            <div class="f s2"><label for="p-fr">Frais bancaires</label><div class="unit"><input class="in num" id="p-fr" value="${r.frais ? money(r.frais) : ""}" inputmode="numeric"><em>XAF</em></div></div>
            <div class="f s2"><label for="p-re">Retenue à la source</label><div class="unit"><input class="in num" id="p-re" value="${r.retenue ? money(r.retenue) : ""}" inputmode="numeric"><em>XAF</em></div></div>
            ${["Chèque", "Effet de commerce"].includes(r.mode) ? `<div class="f s3"><label for="p-ec">Échéance</label><input class="in" type="date" id="p-ec" value="${esc(r.echeance || "")}"></div>` : ""}</div>
            ${r.typeReg === "Règlement de factures" ? `<div class="card-h" style="padding:18px 0 8px"><h3 class="card-t" style="font-size:15px">Factures ouvertes</h3><button type="button" class="btn btn-l btn-sm" id="p-auto">${ic("wand")}Répartir automatiquement</button></div><div class="tw"><table class="t"><thead><tr><th>Facture</th><th>Date</th><th>Échéance</th><th class="r">TTC</th><th class="r">Reste dû</th><th class="r" style="width:160px">Affecté</th></tr></thead><tbody>${L.map(d => { const a = (r.affect || []).find(x => x.doc === d.numero); const late = E.dueDate(d) < TODAY; return `<tr><td style="font-family:var(--mono);font-size:12.5px">${esc(d.numero)}</td><td>${fdate(d.date)}</td><td>${fdate(E.dueDate(d))}${late ? ' <span class="chip">échue</span>' : ""}</td><td class="r num">${money(E.docTotals(d).ttc)}</td><td class="r num">${money(restOf(d))}</td><td><input class="in num r" data-af="${esc(d.numero)}" value="${a ? money(a.montant) : ""}" inputmode="numeric" aria-label="Affecter à ${esc(d.numero)}"></td></tr>`; }).join("") || '<tr><td colspan="6" class="empty"><b>Aucune facture ouverte</b>Le montant sera enregistré en dépôt sur le compte du tiers.</td></tr>'}</tbody></table></div>` : ""}
            <div class="fcalc" style="margin-top:14px"><span>Affecté <b>${money(aff)}</b></span><span>${dep >= 0 ? "Dépôt sur compte" : "Dépassement"} <b>${money(Math.abs(dep))}</b></span><span>Statut <b>${["Chèque", "Effet de commerce"].includes(r.mode) ? "En portefeuille" : "Encaissé"}</b></span></div>
            ${err ? `<div class="eerr" style="margin-top:12px"><span>${esc(err)}</span></div>` : ""}</div>
          <div class="sh-f"><button type="button" class="btn btn-s" id="p-c">Annuler</button><div class="sp"></div><button type="button" class="btn btn-p" id="p-s">${ic("check")}Enregistrer</button></div>`;
        const n = x => +String(x).replace(/[^\d]/g, "") || 0;
        $("#p-x", F).onclick = $("#p-c", F).onclick = m._close;
        const pt = $("#p-t", F); if (pt) pt.onchange = e => { r.tiers = e.target.value; r.affect = []; r.focusDoc = ""; auto(); paint(); };
        $("#p-ty", F).onchange = e => { r.typeReg = e.target.value; if (r.typeReg !== "Règlement de factures") r.affect = []; else auto(); paint(); };
        $("#p-d", F).onchange = e => r.date = e.target.value; $("#p-tr", F).onchange = e => r.tresor = e.target.value; $("#p-pc", F).oninput = e => r.piece = e.target.value;
        $("#p-m", F).onchange = e => { r.mode = e.target.value; const t = r.mode === "Espèces" ? tres.find(t => db.caisses.includes(t)) : r.mode === "Mobile Money" ? tres.find(t => t.type === "Mobile Money") : tres.find(t => db.banques.includes(t) && t.type !== "Mobile Money"); if (t) r.tresor = t.code; paint(); };
        $("#p-mt", F).onchange = e => { r.montant = n(e.target.value); if (r.typeReg === "Règlement de factures") auto(); paint(); };
        $("#p-fr", F).onchange = e => { r.frais = n(e.target.value); }; $("#p-re", F).onchange = e => { r.retenue = n(e.target.value); };
        const ec = $("#p-ec", F); if (ec) ec.onchange = e => r.echeance = e.target.value;
        $$("[data-af]", F).forEach(i => i.onchange = () => { const v = n(i.value); r.affect = (r.affect || []).filter(x => x.doc !== i.dataset.af); if (v) r.affect.push({ doc: i.dataset.af, montant: v }); paint(); });
        const au = $("#p-auto", F); if (au) au.onclick = () => { auto(); paint(); };
        $("#p-s", F).onclick = () => {
          if (!(+r.montant > 0)) return paint("Saisissez un montant positif.");
          if (!r.tresor) return paint("Choisissez la trésorerie.");
          const over = (r.affect || []).find(a => { const d = db.docs.find(x => x.numero === a.doc); return d && a.montant > restOf(d); }); if (over) return paint(`L'affectation sur ${over.doc} dépasse le reste dû.`);
          if ((r.affect || []).reduce((a, x) => a + x.montant, 0) > r.montant) return paint("Le total affecté dépasse le montant du règlement.");
          if (sens === "achat") { const t = db.banques.concat(db.caisses).find(x => x.code === r.tresor); if (t && E.tresBal(t.code) - r.montant < (+t.soldeMin || 0)) return paint(`Solde insuffisant sur ${t.nom} : ${money(E.tresBal(t.code))} XAF.`); }
          r.statut = ["Chèque", "Effet de commerce"].includes(r.mode) ? "En portefeuille" : "Encaissé";
          if (isNew) { r.id = uid("rg"); if (!r.piece) r.piece = E.nextNum("recu", r.date); r._log = []; delete r.focusDoc; delete r.sensAvoir; log(r, "Enregistré · " + (r.affect.length ? r.affect.map(a => a.doc + " " + money(a.montant)).join(", ") : "dépôt sur compte")); db.reglements.unshift(r); } else { log(rec, "Modifié"); Object.assign(rec, r); }
          db.docs.forEach(E.syncInv); m._close(); E.toast("Règlement enregistré · " + money(r.montant) + " XAF", "cash");
          if (E.cur !== s) go(s.id); else crud(s, $("#body")); table(s, isNew ? r.id : rec.id);
          if (isNew) setTimeout(() => RUN.printReceipt(s, r), 250);
        };
      };
      paint();
    },
    printReceipt: (s, r) => paper(`<div class="ph2"><div><h2>Reçu de ${r.sens === "vente" ? "règlement" : "paiement"}</h2><div style="color:#666">${esc(db.company.nom)} · ${esc(db.company.adresse)}</div></div><div style="text-align:right"><b>${esc(r.piece)}</b><br><span style="color:#666">${fdate(r.date)}</span></div></div><div class="meta"><div><span>${r.sens === "vente" ? "Reçu de" : "Payé à"}</span>${esc(E.tiersName(r))}</div><div><span>Mode</span>${esc(r.mode)}</div><div><span>Trésorerie</span>${esc(r.tresor)}</div><div><span>Montant</span>${money(r.montant)} XAF</div></div><table><thead><tr><th>Facture</th><th class="r">Montant affecté</th></tr></thead><tbody>${(r.affect || []).map(a => `<tr><td>${esc(a.doc)}</td><td class="r">${money(a.montant)}</td></tr>`).join("") || '<tr><td colspan="2">Dépôt sur compte</td></tr>'}</tbody></table><p style="margin-top:28px;color:#666">Signature et cachet</p>`, "Reçu " + r.piece),
    tiersStatement: (s, t) => { const v = V("stat-partenaires"); v.f = { type: s.id === "part-fournisseurs" ? "fsseur" : "client", tiers: t.code, du: "2026-01-01", au: "2026-12-31" }; v.out = ""; go("stat-partenaires"); setTimeout(() => { const g = $("#rp-g"); g && g.click(); }, 60); },
    tresStatement: (s, t) => { const v = V("stat-tresorerie"); v.f = { tresor: t.code, du: "2026-01-01", au: "2026-12-31" }; v.out = ""; go("stat-tresorerie"); setTimeout(() => { const g = $("#rp-g"); g && g.click(); }, 60); },
    newInvoiceFor: (s, c) => { const sc = byId["vente-facture"]; go(sc.id); setTimeout(() => RUN.docEditor(sc, null, { tiers: c.code, precompte: c.inscrit === "Oui" ? db.params.precompteInscrit : db.params.precompteNonInscrit, delaiPaiement: +c.delaiPaiement || 0 }), 60); },
    contractInvoices: (s, c) => { const v = V("abo-definitives"); v.q = c.numero; v.filter = ""; go("abo-definitives"); },
    billetage: (s, c) => { const B = [["b10000", "Billet 10 000", 10000], ["b5000", "Billet 5 000", 5000], ["b2000", "Billet 2 000", 2000], ["b1000", "Billet 1 000", 1000], ["b500", "Billet 500", 500], ["p500", "Pièce 500", 500], ["p100", "Pièce 100", 100], ["p50", "Pièce 50", 50], ["p25", "Pièce 25", 25]]; const cnt = Object.assign({}, c.billetage || {}); const m = openModal(`<form class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Billetage · ${esc(c.code)}</div><h2 class="sh-t">${esc(c.nom)}</h2><div class="sh-s">Solde théorique ${money(E.tresBal(c.code))} XAF</div></div></div><div class="sh-b"><div class="bill">${B.map(([k, l, v]) => `<label class="bill-r" for="b-${k}"><span>${l}</span><input class="in num" id="b-${k}" data-b="${k}" data-v="${v}" value="${cnt[k] || ""}" inputmode="numeric" placeholder="0"><b class="num" id="bt-${k}"></b></label>`).join("")}</div><div class="fcalc" id="b-sum" style="margin-top:14px"></div></div><div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">${ic("check")}Enregistrer</button></div></form>`); const sum = () => { let t = 0; $$("[data-b]", m).forEach(i => { const n = +i.value.replace(/\D/g, "") || 0; cnt[i.dataset.b] = n; t += n * +i.dataset.v; $("#bt-" + i.dataset.b, m).textContent = money(n * +i.dataset.v); }); const g = t - E.tresBal(c.code); $("#b-sum", m).innerHTML = `<span>Compté <b>${money(t)} XAF</b></span><span>Écart <b>${g > 0 ? "+" : g < 0 ? "−" : ""}${money(Math.abs(g))} XAF</b></span>`; }; $$("input", m).forEach(i => i.oninput = sum); sum(); $("#c", m).onclick = m._close; $("form", m).onsubmit = e => { e.preventDefault(); c.billetage = cnt; log(c, "Billetage : " + money(E.billTotal(cnt)) + " XAF"); m._close(); E.toast("Billetage enregistré", "cash"); if (E.cur === s) table(s, c.id); }; },
    genSubInvoices: async (s) => {
      const todo = [];
      db.docs.filter(c => c.type === "contrat" && c.statut === "En cours").forEach(c => { for (let mo = 1; mo <= 12; mo++) { const ym = "2026-" + p2(mo); if (c.debut.slice(0, 7) > ym || (c.fin || "9999").slice(0, 7) < ym || ym > TODAY.slice(0, 7).replace(/-(\d+)$/, (x, m) => "-" + p2(+m + 1))) continue; if (db.docs.some(d => d.contrat === c.numero && d.debut && d.debut.slice(0, 7) === ym && !/Annul/.test(d.statut))) continue; todo.push([c, ym]); } });
      if (!todo.length) return E.alert({ title: "Rien à générer", text: "Toutes les périodes échues des contrats en cours ont déjà leur facture.", ok: "Compris", cancel: "" });
      if (!await E.alert({ title: "Générer " + todo.length + " facture(s) temporaire(s) ?", text: todo.map(([c, ym]) => c.numero + " · " + E.tiersName(c) + " · " + window.BIZ_MOIS[+ym.slice(5) - 1]).join(" ; "), ok: "Générer" })) return;
      todo.forEach(([c, ym]) => { const last = new Date(Date.UTC(+ym.slice(0, 4), +ym.slice(5), 0)).getUTCDate(); const d = JSON.parse(JSON.stringify(c)); Object.assign(d, { id: uid("dc"), type: "factemp", numero: "TMP-" + c.numero.replace("/", "-") + "-" + ym.slice(5), contrat: c.numero, debut: ym + "-01", fin: ym + "-" + p2(last), date: c.typeContrat === "Prépayé" ? ym + "-01" : ym + "-" + p2(last), statut: "À valider", delaiPaiement: 15, verrou: "Non", pieces: [], _log: [] }); log(d, "Générée depuis " + c.numero); db.docs.unshift(d); });
      E.toast(todo.length + " facture(s) générée(s)", "bolt"); refreshCur();
    },
    priceRange: (s, a) => { let G = JSON.parse(JSON.stringify(a.gammes || [])); const m = openModal(`<div class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Gamme de prix · ${esc(a.ref)}</div><h2 class="sh-t">${esc(a.nom)}</h2><div class="sh-s">Prix de vente ${money(a.puv)} XAF</div></div></div><div class="sh-b" id="g"></div><div class="sh-f"><button class="btn btn-s btn-sm" id="add">${ic("plus")}Ajouter une tranche</button><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Enregistrer</button></div></div>`); const paint = err => { $("#g", m).innerHTML = `<div class="tw"><table class="t"><thead><tr><th>Qté min</th><th>Qté max</th><th>Type</th><th>Remise %</th><th>Prix fixe</th><th></th></tr></thead><tbody>${G.map((g, i) => `<tr><td><input class="in num" data-i="${i}" data-k="min" value="${g.min}"></td><td><input class="in num" data-i="${i}" data-k="max" value="${g.max}"></td><td><select class="in" data-i="${i}" data-k="type"><option ${g.type === "Remise (%)" ? "selected" : ""}>Remise (%)</option><option ${g.type === "Montant" ? "selected" : ""}>Montant</option></select></td><td><input class="in num" data-i="${i}" data-k="remise" value="${g.remise}"></td><td><input class="in num" data-i="${i}" data-k="montant" value="${g.montant}"></td><td><button class="icon-btn" data-rm="${i}" aria-label="Retirer">${ic("x")}</button></td></tr>`).join("") || '<tr><td colspan="6" class="empty"><b>Aucune tranche</b>Le prix de vente s\'applique à toutes les quantités.</td></tr>'}</tbody></table></div>${err ? `<div class="eerr" style="margin-top:10px"><span>${esc(err)}</span></div>` : ""}`; $$("[data-k]", m).forEach(i => i.onchange = () => { G[+i.dataset.i][i.dataset.k] = i.dataset.k === "type" ? i.value : +i.value || ""; }); $$("[data-rm]", m).forEach(b => b.onclick = () => { G.splice(+b.dataset.rm, 1); paint(); }); }; paint(); $("#add", m).onclick = () => { const mx = G.length ? +G[G.length - 1].max + 1 : 10; G.push({ min: mx, max: mx + 39, type: "Remise (%)", remise: 5, montant: "" }); paint(); }; $("#c", m).onclick = m._close; $("#o", m).onclick = () => { const s2 = G.slice().sort((x, y) => x.min - y.min); for (let i = 0; i < s2.length; i++) { if (!(s2[i].min >= 1 && s2[i].max >= s2[i].min)) return paint("Tranche " + (i + 1) + " : min ≤ max requis."); if (i && s2[i].min <= s2[i - 1].max) return paint("Les tranches se chevauchent."); } a.gammes = s2; log(a, "Gamme de prix : " + s2.length + " tranche(s)"); m._close(); E.toast("Gamme de prix enregistrée", "list"); }; },
    itemSheet: (s, a) => paper(`<div class="ph2"><div><h2>${esc(a.nom)}</h2><div style="color:#666">${esc(a.ref)} · ${esc(a.type)} · famille ${esc(a.famille || "—")} · unité ${esc(a.unite)}</div></div><div style="text-align:right"><b>${money(a.puv)} XAF</b><br><span style="color:#666">prix de vente HT</span></div></div><div class="meta"><div><span>Prix d'achat</span>${money(a.pua)}</div><div><span>Min / max</span>${money(a.pmin)} / ${money(a.pmax)}</div><div><span>Stock</span>${a.type === "Service" ? "—" : E.stockOf(a.ref)}</div><div><span>Alerte</span>${a.alerte || "—"}</div><div><span>Promotion</span>${esc(a.promo || "—")}</div></div><table><thead><tr><th>Magasin</th><th>Emplacement</th><th>Dépôt</th><th>Péremption</th><th class="r">Qté</th><th class="r">Coût</th></tr></thead><tbody>${db.stock.filter(l => l.ref === a.ref && l.qte).map(l => `<tr><td>${esc(l.magasin)}</td><td>${esc(l.local)}</td><td>${fdate(l.dateDepot)}</td><td>${fdate(l.datePer)}</td><td class="r">${l.qte}</td><td class="r">${money(l.pu)}</td></tr>`).join("") || '<tr><td colspan="6">Aucun lot</td></tr>'}</tbody></table>${(a.gammes || []).length ? `<h3 style="font-size:14px;margin:18px 0 6px">Gamme de prix</h3><table><tbody>${a.gammes.map(g => `<tr><td>${g.min} à ${g.max}</td><td class="r">${g.type === "Montant" ? money(g.montant) + " XAF" : "−" + g.remise + " %"}</td></tr>`).join("")}</tbody></table>` : ""}`, "Fiche article " + a.ref),
    stockIn: (s, pre) => stockModal("in", pre && pre.ref && db.articles.includes(pre) ? pre.ref : ""),
    stockOut: (s, lot) => stockModal("out", lot && lot.magasin ? lot.ref : "", lot && lot.magasin ? lot : null),
    transform: () => stockModal("tr", ""),
    physicalCount: () => { const lots = db.stock.filter(l => l.qte > 0).sort((a, b) => (a.magasin + a.ref).localeCompare(b.magasin + b.ref)); const m = openModal(`<div class="sheet wide" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Gestion du stock</div><h2 class="sh-t">Inventaire physique</h2><div class="sh-s">Saisissez les quantités comptées ; les écarts sont régularisés.</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="tw" style="max-height:420px;overflow:auto"><table class="t"><thead><tr><th>Magasin</th><th>Empl.</th><th>Réf.</th><th>Article</th><th class="r">Théorique</th><th class="r" style="width:120px">Compté</th><th class="r">Écart</th></tr></thead><tbody>${lots.map(l => `<tr><td>${esc(l.magasin)}</td><td>${esc(l.local)}</td><td style="font-family:var(--mono);font-size:12.5px">${esc(l.ref)}</td><td>${esc(E.itemName(l.ref))}</td><td class="r num">${l.qte}</td><td><input class="in num r" data-lot="${l.id}" value="${l.qte}" inputmode="numeric"></td><td class="r num" id="g-${l.id}">0</td></tr>`).join("")}</tbody></table></div></div><div class="sh-f"><span class="tiny" id="pc-n"></span><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("check")}Régulariser</button></div></div>`); const upd = () => { let n = 0; $$("[data-lot]", m).forEach(i => { const l = lots.find(x => x.id === i.dataset.lot), g = (+i.value || 0) - l.qte; if (g) n++; $("#g-" + l.id, m).textContent = (g > 0 ? "+" : "") + g; }); $("#pc-n", m).textContent = n + " écart(s)"; }; $$("[data-lot]", m).forEach(i => i.oninput = upd); upd(); $("#x", m).onclick = $("#c", m).onclick = m._close; $("#o", m).onclick = () => { let n = 0; const no = "INV-" + TODAY.replace(/-/g, ""); $$("[data-lot]", m).forEach(i => { const l = lots.find(x => x.id === i.dataset.lot), g = (+i.value || 0) - l.qte; if (!g) return; n++; l.qte += g; mvt({ date: TODAY, ref: l.ref, magasin: l.magasin, local: l.local, sens: g > 0 ? "Entrée" : "Sortie", qte: Math.abs(g), pu: l.pu, cout: l.pu, origine: "Inventaire", doc: no, detail: "Écart d'inventaire" }); }); m._close(); E.toast(n ? n + " écart(s) régularisé(s) · " + no : "Aucun écart", "check"); refreshCur(); }; }
  };
  E.RUN = RUN;
  function stockModal(mode, ref, lot) {
    const ART = db.articles.filter(a => a.type !== "Service").concat(db.emballages);
    const first = (ART.find(a => db.stock.some(l => l.ref === a.ref && l.qte > 0 && l.magasin === "MAG1")) || ART[0]).ref;
    const st = { ref: ref || first, ref2: ART.find(a => a.ref !== (ref || first)).ref, magasin: lot ? lot.magasin : "MAG1", local: lot ? lot.local : db.params.localDefaut, qte: 1, qte2: 1, pu: (item(ref || first) || {}).pua || 0, date: TODAY, per: "", motif: mode === "in" ? "Achat hors circuit" : mode === "out" ? "Consommation atelier" : "" };
    const m = openModal(`<form class="sheet" role="dialog" aria-modal="true" novalidate></form>`); const F = $("form", m);
    const paint = err => {
      const avail = db.stock.filter(l => l.ref === st.ref && l.magasin === st.magasin).reduce((a, l) => a + l.qte, 0);
      F.innerHTML = `<div class="sh-h"><div class="h"><div class="eyebrow">Inventaire</div><h2 class="sh-t">${mode === "in" ? "Entrée en stock" : mode === "out" ? "Sortie de stock" : "Transformation de stock"}</h2><div class="sh-s">${mode === "in" ? "Mouvement de stock (Ajouter)" : mode === "out" ? `Disponible dans ${esc(st.magasin)} : ${avail}` : "Un article utilisé en produit un autre"}</div></div></div><div class="sh-b"><div class="fg">
        <div class="f s6"><label for="s-r">${mode === "tr" ? "Article utilisé" : "Article ou emballage"}</label><select class="in" id="s-r">${ART.map(a => `<option value="${a.ref}" ${a.ref === st.ref ? "selected" : ""}>${esc(a.ref + " · " + a.nom)} (${E.stockOf(a.ref)})</option>`).join("")}</select></div>
        ${mode === "tr" ? `<div class="f s6"><label for="s-r2">Transformer en</label><select class="in" id="s-r2">${ART.map(a => `<option value="${a.ref}" ${a.ref === st.ref2 ? "selected" : ""}>${esc(a.ref + " · " + a.nom)}</option>`).join("")}</select></div>` : ""}
        <div class="f s3"><label for="s-m">Magasin</label><select class="in" id="s-m">${db.magasins.map(g => `<option value="${g.code}" ${g.code === st.magasin ? "selected" : ""}>${esc(g.nom)}</option>`).join("")}</select></div>
        <div class="f s3"><label for="s-l">Emplacement</label><input class="in" id="s-l" value="${esc(st.local)}"></div>
        <div class="f s2"><label for="s-q">${mode === "tr" ? "Qté utilisée" : "Quantité"}</label><input class="in num" id="s-q" value="${st.qte}" inputmode="numeric"></div>
        ${mode === "tr" ? `<div class="f s2"><label for="s-q2">Qté produite</label><input class="in num" id="s-q2" value="${st.qte2}" inputmode="numeric"></div>` : ""}
        ${mode === "in" ? `<div class="f s2"><label for="s-p">Prix unitaire</label><input class="in num" id="s-p" value="${st.pu}" inputmode="numeric"></div><div class="f s2"><label for="s-pe">Péremption</label><input class="in" type="date" id="s-pe" value="${st.per}"></div>` : ""}
        <div class="f s2"><label for="s-d">Date</label><input class="in" type="date" id="s-d" value="${st.date}"></div>
        ${mode !== "tr" ? `<div class="f s4"><label for="s-mo">Motif</label><input class="in" id="s-mo" value="${esc(st.motif)}"></div>` : ""}</div>${err ? `<div class="eerr" style="margin-top:12px"><span>${esc(err)}</span></div>` : ""}</div>
        <div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">${ic("check")}Valider</button></div>`;
      const n = x => +String(x).replace(/[^\d]/g, "") || 0;
      $("#s-r", F).onchange = e => { st.ref = e.target.value; st.pu = (item(st.ref) || {}).pua || (item(st.ref) || {}).prix || 0; paint(); };
      const r2 = $("#s-r2", F); if (r2) r2.onchange = e => st.ref2 = e.target.value;
      $("#s-m", F).onchange = e => { st.magasin = e.target.value; paint(); }; $("#s-l", F).oninput = e => st.local = e.target.value; $("#s-q", F).oninput = e => st.qte = n(e.target.value); const q2 = $("#s-q2", F); if (q2) q2.oninput = e => st.qte2 = n(e.target.value);
      const sp = $("#s-p", F); if (sp) sp.oninput = e => st.pu = n(e.target.value); const pe = $("#s-pe", F); if (pe) pe.onchange = e => st.per = e.target.value; $("#s-d", F).onchange = e => st.date = e.target.value; const mo = $("#s-mo", F); if (mo) mo.oninput = e => st.motif = e.target.value;
      $("#c", F).onclick = m._close;
      F.onsubmit = e => { e.preventDefault(); if (!(st.qte > 0)) return paint("Quantité invalide."); if (mode !== "in" && db.params.stockNegatif !== "Oui" && st.qte > avail) return paint(`Stock insuffisant dans ${st.magasin} : ${avail} disponible(s).`); if (mode === "tr" && (!(st.qte2 > 0) || st.ref === st.ref2)) return paint("Choisissez un article produit différent et une quantité produite."); const no = (mode === "in" ? "ENT-" : mode === "out" ? "SOR-" : "TRF-") + Date.now() % 100000; if (mode === "in") E.stockIn(st.ref, st.qte, st.pu, st.date, "Entrée manuelle", no, st.magasin, st.local, st.per); if (mode === "out") E.stockOut(st.ref, st.qte, st.date, "Sortie manuelle", no, null, st.magasin); if (mode === "tr") { const c = E.stockOut(st.ref, st.qte, st.date, "Transformation", no, null, st.magasin); E.stockIn(st.ref2, st.qte2, Math.round(c / st.qte2), st.date, "Transformation", no, st.magasin, st.local); } if (db.mvts[0]) db.mvts[0].detail = st.motif || ""; m._close(); E.toast((mode === "in" ? "Entrée" : mode === "out" ? "Sortie" : "Transformation") + " enregistrée · " + no, "check"); refreshCur(); };
    };
    paint();
  }
  const srcDoc = d => d.source && d.source !== "POS" ? db.docs.find(x => x.numero === d.source) : null;
  const chain = d => { const out = new Set(); const up = x => { const s = srcDoc(x); if (s && !out.has(s)) { up(s); } out.add(x); }; up(d); const down = x => db.docs.filter(y => y.source === x.numero).forEach(y => { if (!out.has(y)) { out.add(y); down(y); } }); [...out].forEach(down); return [...out]; };
  const editable = d => d.verrou !== "Oui" && (["Non traitée", "Non validé", "Non livrée", "Non retourné", "Non réglé", "À valider", "En cours"].includes(d.statut) || (d.statut === "Non réglée" && !E.docPaid(d)));
  const afterDoc = d => {
    const src = srcDoc(d);
    if (src && src.type === "demande" && src.statut === "Non traitée") { src.statut = "Traitée"; log(src, "Non traitée → Traitée (" + d.numero + ")"); }
    if (src && src.type === "devis" && src.statut === "Non validé") { src.statut = "Validé"; log(src, "Non validé → Validé (" + d.numero + ")"); }
    if (d.type === "facture" && !src && d.lignes.some(l => isStocked(l.article))) { d.lignes.filter(l => isStocked(l.article)).forEach(l => d.sens === "vente" ? E.stockOut(l.article, l.qte, d.date, "Facture directe", d.numero, Math.round(l.pu * (1 - (+l.rem || 0) / 100))) : E.stockIn(l.article, l.qte, Math.round(l.pu * (1 - (+l.rem || 0) / 100)), d.date, "Facture directe", d.numero)); d.stockMoved = true; log(d, "Facture directe : stock mis à jour"); }
    E.syncInv(d);
  };
  E.afterDoc = afterDoc;
  const EFFECT = {
    deliver(d) { const src = srcDoc(d); d.lignes.filter(l => isStocked(l.article)).forEach(l => d.sens === "achat" ? E.stockIn(l.article, l.qte, Math.round(l.pu * (1 - (+l.rem || 0) / 100)), TODAY, "Livraison", d.numero, d.magasin || "MAG1") : E.stockOut(l.article, l.qte, TODAY, "Livraison", d.numero, Math.round(l.pu * (1 - (+l.rem || 0) / 100)), null)); if (d.emballage === "Emballages consignés") { const n = d.lignes.filter(l => /FUT|fût/i.test(l.article + l.designation)).reduce((a, l) => a + l.qte, 0); if (n) mvt({ date: TODAY, ref: "FUT-208", magasin: "MAG1", local: "", sens: "Sortie", qte: n, pu: 25000, cout: 25000, origine: "Consigne", doc: d.numero }); } if (src && src.type === "commande") { d.lignes.forEach(l => { const cl = src.lignes.find(x => x.article === l.article); if (cl) cl.livre = (cl.livre || 0) + l.qte; }); const all = src.lignes.every(l => (l.livre || 0) >= l.qte); src.statut = all ? "Livrée" : "Partiellement livrée"; log(src, "→ " + src.statut + " (" + d.numero + ")"); } },
    undeliver(d) { d.lignes.filter(l => isStocked(l.article)).forEach(l => d.sens === "achat" ? E.stockOut(l.article, l.qte, TODAY, "Livraison", d.numero + " (annulation)") : E.stockIn(l.article, l.qte, (item(l.article) || {}).pua || 0, TODAY, "Livraison", d.numero + " (annulation)")); const src = srcDoc(d); if (src && src.type === "commande") { d.lignes.forEach(l => { const cl = src.lignes.find(x => x.article === l.article); if (cl) cl.livre = Math.max(0, (cl.livre || 0) - l.qte); }); src.statut = src.lignes.some(l => l.livre) ? "Partiellement livrée" : "Non livrée"; } },
    doReturn(d) { d.lignes.filter(l => isStocked(l.article)).forEach(l => d.sens === "achat" ? E.stockOut(l.article, l.qte, TODAY, "Retour", d.numero) : E.stockIn(l.article, l.qte, (item(l.article) || {}).pua || 0, TODAY, "Retour", d.numero, "MAG1", "R1")); },
    cancelInvoice(d) { if (d.stockMoved) { d.lignes.filter(l => isStocked(l.article)).forEach(l => d.sens === "vente" ? E.stockIn(l.article, l.qte, (item(l.article) || {}).pua || 0, TODAY, "Facture directe", d.numero + " (annulation)") : E.stockOut(l.article, l.qte, TODAY, "Facture directe", d.numero + " (annulation)")); d.stockMoved = false; } },
    releaseReserve() { },
    finalize(d) { const old = d.numero; d.type = "facture"; d.numero = E.nextNum("facture", d.date); d.statut = "Non réglée"; log(d, "Rendue définitive (ex " + old + ")"); },
    cancelPayment() { db.docs.forEach(E.syncInv); }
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
     G-BUSINESS — DASHBOARD
     ============================================================ */
  const MX = v => Math.abs(v) >= 1e9 ? (v / 1e9).toFixed(2).replace(".", ",") + "<small>Md XAF</small>" : (v / 1e6).toFixed(1).replace(".", ",") + "<small>M XAF</small>";
  function dashboard(s, body) {
    const y = "2026", inv = db.docs.filter(d => d.type === "facture" && d.date.startsWith(y) && !/Annul/.test(d.statut));
    const sales = inv.filter(d => d.sens === "vente"), buys = inv.filter(d => d.sens === "achat"), av = db.docs.filter(d => d.type === "avoir" && d.sens === "vente" && !/Annul/.test(d.statut));
    const ca = sales.reduce((a, d) => a + E.docTotals(d).ht, 0) - av.reduce((a, d) => a + E.docTotals(d).ht, 0);
    const cr = db.clients.reduce((a, c) => a + Math.max(0, E.tiersBal("vente", c.code)), 0), dt = db.fournisseurs.reduce((a, f) => a + Math.max(0, E.tiersBal("achat", f.code)), 0);
    const bq = db.banques.reduce((a, b) => a + E.tresBal(b.code), 0), cs = db.caisses.reduce((a, c) => a + E.tresBal(c.code), 0);
    const stockV = db.stock.reduce((a, l) => a + l.qte * l.pu, 0), alerts = db.articles.filter(a => a.type !== "Service" && E.stockOf(a.ref) <= +a.alerte);
    const months = Array.from({ length: 12 }, (_, i) => { const ym = y + "-" + p2(i + 1); return { l: window.BIZ_MOIS[i].slice(0, 3), v: sales.filter(d => d.date.startsWith(ym)).reduce((a, d) => a + E.docTotals(d).ht, 0), p: db.ca2025[i] }; });
    const max = Math.max(1, ...months.map(x => Math.max(x.v, x.p)));
    const age = sens => { const B = { "0-30": 0, "31-60": 0, "61-90": 0, "91+": 0, Échu: 0 }; db.docs.filter(d => d.sens === sens && d.type === "facture" && !/Annul/.test(d.statut)).forEach(d => { const r = E.docRest(d); if (!r) return; const a = daysBetween(d.date, TODAY); B[a <= 30 ? "0-30" : a <= 60 ? "31-60" : a <= 90 ? "61-90" : "91+"] += r; if (E.dueDate(d) < TODAY) B.Échu += r; }); return B; };
    const AC = age("vente"), AF = age("achat"), acmax = Math.max(1, ...Object.values(AC), ...Object.values(AF));
    const tax = list => list.reduce((a, d) => { const T = E.docTotals(d); a.tva += T.tva; a.pre += T.precompte; a.da += T.da; return a; }, { tva: 0, pre: 0, da: 0 });
    const TV = tax(sales), TA = tax(buys), red = sales.reduce((a, d) => { const T = E.docTotals(d); a.rem += T.remise + d.lignes.reduce((b, l) => b + Math.round(l.qte * l.pu * (+l.rem || 0) / 100), 0); a.rab += T.rabais; a.esc += T.escompte; return a; }, { rem: 0, rab: 0, esc: 0 });
    red.rist = av.filter(d => d.motif === "Réductions hors facture").reduce((a, d) => a + E.docTotals(d).ht, 0);
    const late = db.docs.filter(d => d.sens === "vente" && d.type === "facture" && E.docRest(d) > 0 && E.dueDate(d) < TODAY);
    const bar = (B, k) => `<div class="hbar"><span>${k}</span><div class="tr"><i style="width:${B[k] / acmax * 100}%"></i></div><span class="tiny num" style="text-align:right">${money(B[k])}</span></div>`;
    body.innerHTML = `<header class="ph"><div class="ph-txt"><div class="eyebrow">Activité commerciale · ${fdate(TODAY)}</div><h1 class="h1">Ventes, achats, stock.</h1><p class="sub">${sales.length} factures de vente en 2026 · ${late.length} échue(s) non réglée(s) · ${alerts.length} article(s) sous le seuil.</p></div>
      <div class="ph-act"><button class="btn btn-s" data-go2="regl-vente">${ic("cash")}Encaisser</button><button class="btn btn-s" data-go2="pdv-comptoir">${ic("cart")}Point de vente</button><button class="btn btn-p" data-newinv>${ic("plus")}Nouvelle facture</button></div></header>
      <div class="kpis" data-tour="kpis">
        <button class="kpi" data-go2="stat-ventes"><span class="kpi-l">Chiffre d'affaires HT</span><span class="kpi-v">${MX(ca)}</span><span class="kpi-d">2026, avoirs déduits</span></button>
        <button class="kpi" data-go2="part-clients"><span class="kpi-l">Créances clients</span><span class="kpi-v">${MX(cr)}</span><span class="kpi-d">${money(AC.Échu)} échus</span></button>
        <button class="kpi" data-go2="part-fournisseurs"><span class="kpi-l">Dettes fournisseurs</span><span class="kpi-v">${MX(dt)}</span><span class="kpi-d">${money(AF.Échu)} échus</span></button>
        <button class="kpi" data-go2="tres-banques"><span class="kpi-l">Trésorerie</span><span class="kpi-v">${MX(bq + cs)}</span><span class="kpi-d">banques ${MX(bq).replace(/<small>.*<\/small>/, "M")} · caisses ${MX(cs).replace(/<small>.*<\/small>/, "M")}</span></button>
        <button class="kpi" data-go2="stock-inventaire"><span class="kpi-l">Valeur du stock</span><span class="kpi-v">${MX(stockV)}</span><span class="kpi-d">${db.stock.filter(l => l.qte > 0).length} lots</span></button>
        <button class="kpi dark" data-go2="art-articles"><span class="kpi-l">Articles en alerte</span><span class="kpi-v">${alerts.length}</span><span class="kpi-d">${alerts.filter(a => E.stockOf(a.ref) <= 0).length} en rupture</span></button>
      </div>
      <div class="grid2" style="margin-bottom:16px;grid-template-columns:1.5fr 1fr">
        <section class="card"><div class="card-h"><h2 class="card-t">Chiffre d'affaires</h2><div class="legend"><span><i style="background:var(--fg)"></i>2026</span><span><i style="background:var(--fill3)"></i>2025</span></div></div><div class="card-b"><svg class="chart" viewBox="0 0 640 230" width="100%" role="img" aria-label="Chiffre d'affaires mensuel">${[0, .5, 1].map(f => `<line class="grid" x1="40" x2="630" y1="${190 - f * 165}" y2="${190 - f * 165}"/><text x="34" y="${194 - f * 165}" text-anchor="end">${Math.round(max * f / 1e6)}M</text>`).join("")}${months.map((x, i) => { const bw = 590 / 12, X = 44 + i * bw, w2 = (bw - 10) / 2, h1 = x.p / max * 165, h2 = x.v / max * 165; return `<rect x="${X}" y="${190 - h1}" width="${w2}" height="${h1}" rx="3" fill="var(--fill3)"><title>2025 · ${money(x.p)}</title></rect><rect class="bar" x="${X + w2}" y="${190 - h2}" width="${w2}" height="${h2}" rx="3"><title>${window.BIZ_MOIS[i]} 2026 · ${money(x.v)}</title></rect><text x="${X + w2}" y="210" text-anchor="middle">${x.l}</text>`; }).join("")}</svg></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Soldes des comptes</h2></div><div class="card-b alist" style="padding-top:6px">${[["bank", "Banques et Mobile Money", bq, "tres-banques"], ["cash", "Caisses", cs, "tres-caisses"], ["users", "Clients", cr, "part-clients"], ["down", "Fournisseurs", -dt, "part-fournisseurs"]].map(([i, l, v, g]) => `<button class="al" data-go2="${g}" style="width:100%;border:0;background:none;text-align:left"><span class="ic">${ic(i)}</span><div class="tx"><b>${l}</b><span>${v < 0 ? "à payer" : "disponible / à recevoir"}</span></div><b class="num">${money(v)}</b></button>`).join("")}</div></section></div>
      <div class="grid3" style="margin-bottom:16px">
        <section class="card"><div class="card-h"><h2 class="card-t">Échéancier clients</h2><span class="tiny">reste dû par ancienneté</span></div><div class="card-b">${Object.keys(AC).map(k => bar(AC, k)).join("")}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Échéancier fournisseurs</h2></div><div class="card-b">${Object.keys(AF).map(k => bar(AF, k)).join("")}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Impôts et taxes · 2026</h2></div><div class="card-b"><div class="tw"><table class="t"><thead><tr><th></th><th class="r">Ventes</th><th class="r">Achats</th></tr></thead><tbody><tr><td>TVA</td><td class="r num">${money(TV.tva)}</td><td class="r num">${money(TA.tva)}</td></tr><tr><td>Précompte</td><td class="r num">${money(TV.pre)}</td><td class="r num">${money(TA.pre)}</td></tr><tr><td>Droit d'accise</td><td class="r num">${money(TV.da)}</td><td class="r num">${money(TA.da)}</td></tr><tr><td><b>TVA à reverser</b></td><td class="r num" colspan="2"><b>${money(TV.tva - TA.tva)}</b></td></tr></tbody></table></div><h4 class="eyebrow" style="margin:16px 0 6px">Réductions accordées</h4><div class="tw"><table class="t"><tbody><tr><td>Remises sur facture</td><td class="r num">${money(red.rem)}</td></tr><tr><td>Ristournes (avoirs)</td><td class="r num">${money(red.rist)}</td></tr><tr><td>Escomptes</td><td class="r num">${money(red.esc)}</td></tr><tr><td>Rabais</td><td class="r num">${money(red.rab)}</td></tr></tbody></table></div></div></section></div>
      <div class="grid2">
        <section class="card"><div class="card-h"><h2 class="card-t">Articles sous le seuil</h2><button class="btn btn-l btn-sm" data-go2="art-articles">Catalogue ${ic("chev")}</button></div><div class="card-b alist" style="padding-top:6px">${alerts.slice(0, 6).map(a => `<div class="al"><span class="ic">${ic("box")}</span><div class="tx"><b>${esc(a.nom)}</b><span>${esc(a.ref)} · stock ${E.stockOf(a.ref)} / seuil ${a.alerte}</span></div><button class="btn btn-l btn-sm" data-cmd="${esc(a.ref)}">Commander ${ic("chev")}</button></div>`).join("") || '<div class="empty">Aucun article sous le seuil</div>'}</div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Factures échues</h2><button class="btn btn-l btn-sm" data-go2="regl-vente">Règlements ${ic("chev")}</button></div><div class="card-b alist" style="padding-top:6px">${late.sort((a, b) => a.date.localeCompare(b.date)).slice(0, 6).map(d => `<div class="al"><span class="ic">${ic("clock")}</span><div class="tx"><b>${esc(d.numero)} · ${esc(E.tiersName(d))}</b><span>échue le ${fdate(E.dueDate(d))} · reste ${money(E.docRest(d))} XAF</span></div><button class="btn btn-l btn-sm" data-pay="${d.id}">Encaisser ${ic("chev")}</button></div>`).join("") || '<div class="empty">Aucune facture échue</div>'}</div></section></div>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2));
    $("[data-newinv]", body).onclick = () => { go("vente-facture"); setTimeout(() => RUN.docEditor(byId["vente-facture"], null), 60); };
    $$("[data-pay]", body).forEach(b => b.onclick = () => RUN.payDoc(null, db.docs.find(d => d.id === b.dataset.pay)));
    $$("[data-cmd]", body).forEach(b => b.onclick = () => { const a = db.articles.find(x => x.ref === b.dataset.cmd); const sc = byId["achat-commande"]; go(sc.id); setTimeout(() => RUN.docEditor(sc, null, { tiers: a.codeFsseur || db.fournisseurs[0].code, lignes: [{ article: a.ref, designation: a.nom, qte: Math.max(1, a.alerte * 2 - E.stockOf(a.ref)), pu: a.pua, rem: 0 }] }), 60); });
  }

  /* ============================================================
     POINT OF SALE
     ============================================================ */
  function pos(s, body) {
    const v = V("pos"); if (!v.init) Object.assign(v, { init: 1, q: "", fam: "", cart: [], client: "CPT", caisse: "BOUTIQUE", mode: "Comptant", recu: "", livraison: "Non", transport: 0 });
    const P = db.params;
    const arts = db.articles.filter(a => a.puv > 0 && a.recurrent !== "Oui" && (!v.fam || a.famille === v.fam) && (!v.q || (a.ref + " " + a.nom).toLowerCase().includes(v.q.toLowerCase())));
    const d = { sens: "vente", type: "facture", tva: P.tva, precompte: 0, da: 0, abattement: 10, remType: "Pourcentage", remise: 0, rabais: 0, escompte: 0, transport: v.livraison === "Oui" ? +v.transport || 0 : 0, lignes: v.cart };
    const T = E.docTotals(d), recu = +String(v.recu).replace(/\D/g, "") || 0;
    const today = db.docs.filter(x => x.source === "POS" && x.date === TODAY);
    const cais = db.caisses.filter(c => c.vente === "Oui");
    body.innerHTML = `<div class="posb"><section class="card"><div class="card-b"><div class="tb" style="padding:0 0 12px;border:0"><label class="search" style="flex:1">${ic("search")}<input id="pq" placeholder="Rechercher un article ou scanner un code" value="${esc(v.q)}" aria-label="Rechercher un article" autocomplete="off"></label></div><div class="chips" style="background:none;padding:0 0 12px">${[["", "Tout"]].concat(db.familles.filter(f => db.articles.some(a => a.famille === f.code && a.puv && a.recurrent !== "Oui")).map(f => [f.code, f.nom])).map(([c, n]) => `<button type="button" class="${v.fam === c ? "on" : ""}" data-fam="${c}">${esc(n)}</button>`).join("")}</div>
        <div class="tiles">${arts.map(a => { const st = a.type === "Service" ? null : E.stockOf(a.ref), p = E.unitPrice(a.ref, 1, "vente"); return `<button type="button" class="tile" data-add="${a.ref}" ${st !== null && st <= 0 && P.stockNegatif !== "Oui" ? "disabled" : ""}><span class="tile-r">${esc(a.ref)}</span><b>${esc(a.nom)}</b><span class="tile-p">${money(p.pu)}${p.rem ? ` <small>−${p.rem} %</small>` : ""}</span><span class="tile-s">${st === null ? "Service" : st <= 0 ? "Rupture" : "Stock " + st}</span></button>`; }).join("") || '<div class="empty">Aucun article</div>'}</div></div></section>
      <section class="card cart" data-tour="cart"><div class="card-h"><h2 class="card-t">Vente en cours</h2><span class="tiny">${v.cart.length} ligne(s)</span></div><div class="card-b">
        <div class="cart-l">${v.cart.map((l, i) => `<div class="cl"><div><b>${esc(l.designation)}</b><span>${money(l.pu)}${+l.rem ? " · −" + l.rem + " %" : ""} · ${esc(l.article)}</span></div><div class="qty"><button type="button" class="icon-btn" data-dec="${i}" aria-label="Moins">${ic("minus")}</button><b class="num">${l.qte}</b><button type="button" class="icon-btn" data-inc="${i}" aria-label="Plus">${ic("plus")}</button></div><b class="num">${money(E.lineTotal(l))}</b></div>`).join("") || '<div class="empty" style="padding:24px 8px"><b>Panier vide</b>Touchez un article pour l\'ajouter.</div>'}</div>
        <div class="fg" style="margin-top:14px"><div class="f s3"><label for="pc">Client</label><select class="in" id="pc">${db.clients.map(c => `<option value="${c.code}" ${c.code === v.client ? "selected" : ""}>${esc(c.nom)}</option>`).join("")}</select></div><div class="f s3"><label for="pk">Caisse</label><select class="in" id="pk">${cais.map(c => `<option value="${c.code}" ${c.code === v.caisse ? "selected" : ""}>${esc(c.nom)}${c.statut !== "Ouverte" ? " (fermée)" : ""}</option>`).join("")}</select></div>
          <div class="f s6"><label>Type de règlement</label><div class="seg" style="height:38px">${["Comptant", "Partiel", "Crédit"].map(x => `<button type="button" style="flex:1" class="${v.mode === x ? "on" : ""}" data-mode="${x}">${x}</button>`).join("")}</div></div>
          <div class="f s3"><label>Livraison</label><div class="seg" style="height:38px">${["Non", "Oui"].map(x => `<button type="button" style="flex:1" class="${v.livraison === x ? "on" : ""}" data-liv="${x}">${x}</button>`).join("")}</div></div>${v.livraison === "Oui" ? `<div class="f s3"><label for="ptr">Transport</label><input class="in num" id="ptr" value="${v.transport || ""}" inputmode="numeric"></div>` : ""}</div>
        <div class="due" style="margin-top:14px"><div><span>HT ${money(T.ht)} · TVA ${money(T.tva)}${T.transport ? " · transport " + money(T.transport) : ""}</span><b class="num">${money(T.ttc)} <small>XAF</small></b></div>${v.mode !== "Crédit" ? `<div class="f" style="flex:1"><label for="pr">${v.mode === "Comptant" ? "Montant perçu" : "Avance perçue"}</label><input class="in num" id="pr" value="${esc(v.recu)}" inputmode="numeric"><div class="fh" id="prd">${v.mode === "Comptant" && recu ? (recu >= T.ttc ? "Monnaie : " + money(recu - T.ttc) + " XAF" : "Insuffisant") : v.mode === "Partiel" && recu ? "Reste : " + money(Math.max(0, T.ttc - recu)) + " XAF" : ""}</div></div>` : ""}</div>
        <div style="display:flex;gap:8px;margin-top:14px"><button type="button" class="btn btn-s" id="pn" title="Alt+N">Vider</button><button type="button" class="btn btn-p" id="pv" style="flex:1;height:48px;font-size:16px" title="Alt+V">${ic("check")}Encaisser · ${money(T.ttc)}</button></div></div></section></div>
      <section class="card" style="margin-top:16px"><div class="card-h"><h2 class="card-t">Ventes du jour · ${esc(v.caisse)}</h2><div style="display:flex;gap:8px"><span class="tiny num" style="align-self:center">${today.length} vente(s) · ${money(today.reduce((a, x) => a + E.docTotals(x).ttc, 0))} XAF</span><button class="btn btn-o btn-sm" id="pclose">${ic("lock")}Fermer la journée</button></div></div><div class="tw"><table class="t"><thead><tr><th>N°</th><th>Client</th><th>Articles</th><th>Règlement</th><th class="r">Montant</th><th></th></tr></thead><tbody>${today.map(x => `<tr><td style="font-family:var(--mono);font-size:12.5px">${esc(x.numero)}</td><td>${esc(E.tiersName(x))}</td><td class="wrap">${esc(x.lignes.map(l => l.qte + " × " + l.designation).join(", "))}</td><td>${pill(x.statut, byId["vente-facture"].status.map)}</td><td class="r num">${money(E.docTotals(x).ttc)}</td><td class="r"><button class="icon-btn" data-tk="${x.id}" aria-label="Ticket">${ic("doc")}</button></td></tr>`).join("") || '<tr><td colspan="6" class="empty"><b>Aucune vente aujourd\'hui</b></td></tr>'}</tbody></table></div></section>`;
    const re = () => pos(s, body);
    const q = $("#pq"); q.oninput = () => { v.q = q.value; re(); const n = $("#pq"); n.focus(); n.setSelectionRange(v.q.length, v.q.length); };
    q.onkeydown = e => { if (e.key === "Enter") { const a = db.articles.find(x => x.ref.toLowerCase() === v.q.toLowerCase()) || arts[0]; if (a) { addArt(a.ref); v.q = ""; re(); $("#pq").focus(); } } };
    const addArt = ref => { const l = v.cart.find(x => x.article === ref); if (l) l.qte++; else { const p = E.unitPrice(ref, 1, "vente"); v.cart.push({ article: ref, designation: E.itemName(ref), qte: 1, pu: p.pu, rem: p.rem }); } const x = v.cart.find(y => y.article === ref), p = E.unitPrice(ref, x.qte, "vente"); x.pu = p.pu; x.rem = p.rem; };
    $$("[data-fam]", body).forEach(b => b.onclick = () => { v.fam = b.dataset.fam; re(); });
    $$("[data-add]", body).forEach(b => b.onclick = () => { const ref = b.dataset.add; const l = v.cart.find(x => x.article === ref); if (isStocked(ref) && P.stockNegatif !== "Oui" && (l ? l.qte : 0) + 1 > E.stockOf(ref)) return E.toast("Stock insuffisant : " + E.stockOf(ref), "x"); addArt(ref); re(); });
    $$("[data-inc]", body).forEach(b => b.onclick = () => { const l = v.cart[+b.dataset.inc]; if (isStocked(l.article) && P.stockNegatif !== "Oui" && l.qte + 1 > E.stockOf(l.article)) return E.toast("Stock insuffisant", "x"); addArt(l.article); re(); });
    $$("[data-dec]", body).forEach(b => b.onclick = () => { const l = v.cart[+b.dataset.dec]; l.qte--; if (!l.qte) v.cart.splice(+b.dataset.dec, 1); else { const p = E.unitPrice(l.article, l.qte, "vente"); l.pu = p.pu; l.rem = p.rem; } re(); });
    $("#pc").onchange = e => { v.client = e.target.value; re(); }; $("#pk").onchange = e => { v.caisse = e.target.value; re(); };
    $$("[data-mode]", body).forEach(b => b.onclick = () => { v.mode = b.dataset.mode; re(); }); $$("[data-liv]", body).forEach(b => b.onclick = () => { v.livraison = b.dataset.liv; re(); });
    const tr = $("#ptr"); if (tr) tr.onchange = e => { v.transport = +e.target.value.replace(/\D/g, "") || 0; re(); };
    const pr = $("#pr"); if (pr) pr.oninput = e => { v.recu = e.target.value; const r = +v.recu.replace(/\D/g, "") || 0; $("#prd").textContent = v.mode === "Comptant" ? (r ? (r >= T.ttc ? "Monnaie : " + money(r - T.ttc) + " XAF" : "Insuffisant") : "") : r ? "Reste : " + money(Math.max(0, T.ttc - r)) + " XAF" : ""; };
    $("#pn").onclick = () => { Object.assign(v, { cart: [], recu: "", client: "CPT", mode: "Comptant", livraison: "Non", transport: 0 }); re(); };
    $("#pv").onclick = () => {
      const fail = t => E.alert({ title: "Vente impossible", text: t, ok: "Compris", cancel: "" });
      const r = +String(v.recu).replace(/\D/g, "") || 0, cs = db.caisses.find(c => c.code === v.caisse), cl = db.clients.find(c => c.code === v.client);
      if (!v.cart.length) return fail("Le panier est vide.");
      if (!cs || cs.statut !== "Ouverte") return fail("La caisse " + v.caisse + " est fermée.");
      if (v.mode === "Comptant" && r && r < T.ttc) return fail("Le montant perçu est inférieur au total.");
      if (v.mode === "Partiel" && !(r > 0 && r < T.ttc)) return fail("Saisissez une avance inférieure au total.");
      if (v.mode !== "Comptant" && v.client === "CPT") return fail("Une vente à crédit ou partielle exige un client identifié.");
      if (v.mode !== "Comptant" && cl.encours && E.tiersBal("vente", cl.code) + T.ttc - (v.mode === "Partiel" ? r : 0) > cl.encours && P.autoriserDepassement !== "Oui") return fail(`Seuil d'endettement dépassé pour ${cl.nom} (encours ${money(E.tiersBal("vente", cl.code))} / ${money(cl.encours)} XAF).`);
      const f = { id: uid("dc"), sens: "vente", type: "facture", numero: E.nextNum("facture", TODAY), date: TODAY, tiers: v.client, agence: "BTA", source: "POS", statut: "Non réglée", remType: "Pourcentage", remise: 0, rabais: 0, escompte: 0, tva: P.tva, precompte: 0, da: 0, abattement: 10, transport: d.transport, modeLivraison: v.livraison === "Oui" ? "Livraison" : "", emballage: "Aucun", modePaiement: "Espèces", tresor: "", delaiPaiement: v.mode === "Crédit" ? (+cl.delaiPaiement || 30) : 0, avance: 0, verrou: "Non", pieces: [], lignes: JSON.parse(JSON.stringify(v.cart)), pos: v.caisse, stockMoved: true, _log: [] };
      log(f, "Vente comptoir · " + v.mode + " · caisse " + v.caisse); db.docs.unshift(f);
      f.lignes.filter(l => isStocked(l.article)).forEach(l => E.stockOut(l.article, l.qte, TODAY, "Vente comptoir", f.numero, Math.round(l.pu * (1 - (+l.rem || 0) / 100))));
      const paid = v.mode === "Comptant" ? T.ttc : v.mode === "Partiel" ? r : 0;
      if (paid) db.reglements.unshift({ id: uid("rg"), sens: "vente", piece: E.nextNum("recu", TODAY), tiers: v.client, agence: "BTA", typeReg: "Règlement de factures", mode: "Espèces", date: TODAY, tresor: v.caisse, montant: paid, frais: 0, retenue: 0, statut: "Encaissé", echeance: "", affect: [{ doc: f.numero, montant: paid }], _log: [{ t: "", u: "caissier.boutique", txt: "Encaissé au comptoir" }] });
      E.syncInv(f);
      E.toast("Vente " + f.numero + " · " + money(T.ttc) + " XAF" + (v.mode === "Comptant" && r > T.ttc ? " · monnaie " + money(r - T.ttc) : ""), "check");
      Object.assign(v, { cart: [], recu: "", client: "CPT", mode: "Comptant", livraison: "Non", transport: 0 }); re();
      ticket(f);
    };
    $$("[data-tk]", body).forEach(b => b.onclick = () => ticket(db.docs.find(x => x.id === b.dataset.tk)));
    $("#pclose").onclick = () => { const tot = today.reduce((a, x) => a + E.docTotals(x).ttc, 0), cash = db.reglements.filter(r => r.tresor === v.caisse && r.date === TODAY && r.statut === "Encaissé").reduce((a, r) => a + r.montant, 0); E.alert({ title: "Clôture de la journée · " + v.caisse, text: `${today.length} vente(s) pour ${money(tot)} XAF · encaissé ${money(cash)} XAF · crédit ${money(tot - cash)} XAF. Faites le billetage de la caisse (Trésorerie › Caisses) puis versez les fonds (Opérations diverses › Transferts).`, ok: "Compris", cancel: "" }); };
    document.onkeydown = e => { if (E.cur !== s || !e.altKey) return; const k = e.key.toLowerCase(); if (k === "v") { e.preventDefault(); $("#pv") && $("#pv").click(); } if (k === "n") { e.preventDefault(); $("#pn") && $("#pn").click(); } if (k === "l") { e.preventDefault(); go("vente-facture"); } if (k === "p" && today[0]) { e.preventDefault(); ticket(today[0]); } };
  }
  const ticket = f => { const T = E.docTotals(f); paper(`<div class="tkt80"><b>${esc(db.company.nom)}</b><span>${esc(db.company.adresse)}</span><span>NIU ${esc(db.company.niu)}</span><hr><span>Ticket ${esc(f.numero)} · ${fdate(f.date)}</span><span>Client : ${esc(E.tiersName(f))}</span><hr>${f.lignes.map(l => `<div class="tl2"><span>${l.qte} × ${esc(l.designation)}</span><b>${money(E.lineTotal(l))}</b></div>`).join("")}<hr><div class="tl2"><span>Total HT</span><b>${money(T.ht)}</b></div><div class="tl2"><span>TVA 19,25 %</span><b>${money(T.tva)}</b></div>${T.transport ? `<div class="tl2"><span>Transport</span><b>${money(T.transport)}</b></div>` : ""}<div class="tl2 big"><span>TOTAL TTC</span><b>${money(T.ttc)}</b></div><div class="tl2"><span>Payé</span><b>${money(E.docPaid(f))}</b></div><hr><span>Merci de votre visite.</span></div>`, "Ticket " + f.numero); };

  /* ============================================================
     REPORTS
     ============================================================ */
  const inP = (d, f) => (!f.du || d >= f.du) && (!f.au || d <= f.au);
  const per = f => `du ${fdate(f.du)} au ${fdate(f.au)}`;
  const tbl = (H, rows, foot, R) => `<table><thead><tr>${H.map((h, i) => `<th class="${(R || []).includes(i) ? "r" : ""}">${esc(h)}</th>`).join("")}</tr></thead><tbody>${rows.map(r => r.gh ? `<tr class="gh"><td colspan="${H.length}">${esc(r.gh)}</td></tr>` : `<tr>${r.map((x, i) => `<td class="${(R || []).includes(i) ? "r" : ""}">${typeof x === "number" ? money(x) : esc(x)}</td>`).join("")}</tr>`).join("") || `<tr><td colspan="${H.length}">Aucune donnée pour ces paramètres</td></tr>`}</tbody>${foot ? `<tfoot><tr>${foot.map((x, i) => `<td class="${(R || []).includes(i) ? "r" : ""}">${typeof x === "number" ? money(x) : esc(x)}</td>`).join("")}</tr></tfoot>` : ""}</table>`;
  const sum = (rows, i) => rows.filter(Array.isArray).reduce((a, r) => a + (+r[i] || 0), 0);
  const statement = (sens, code, f) => { const ev = []; db.docs.forEach(d => { if (d.sens !== sens || d.tiers !== code || /Annul/.test(d.statut) || !["facture", "avoir"].includes(d.type)) return; const t = E.docTotals(d).ttc; ev.push({ date: d.date, piece: d.numero, lib: (d.type === "facture" ? "Facture" : "Avoir") + (d.contrat ? " abonnement" : d.source === "POS" ? " comptoir" : ""), d: d.type === "facture" ? t : 0, c: d.type === "avoir" ? t : 0 }); if (d.type === "facture" && +d.avance) ev.push({ date: d.date, piece: d.numero, lib: "Avance", d: 0, c: +d.avance }); }); db.reglements.forEach(r => { if (r.sens === sens && r.tiers === code && r.statut !== "Annulé") ev.push({ date: r.date, piece: r.piece, lib: "Règlement " + r.mode.toLowerCase(), d: 0, c: (+r.montant || 0) + (+r.retenue || 0) }); }); db.regul.forEach(o => { if (o.statut === "Validée" && o.tiers === code && ((sens === "vente" && o.type === "client") || (sens === "achat" && o.type === "fsseur"))) { const up = /augmente/.test(o.sensOp); ev.push({ date: o.date, piece: o.piece, lib: o.libelle, d: up ? +o.montant : 0, c: up ? 0 : +o.montant }); } }); ev.sort((a, b) => a.date.localeCompare(b.date)); const prev = ev.filter(e => e.date < f.du).reduce((a, e) => a + e.d - e.c, 0); let run = prev; const rows = ev.filter(e => inP(e.date, f)).map(e => { run += e.d - e.c; return [fdate(e.date), e.piece, e.lib, e.d, e.c, run]; }); return { prev, rows, run }; };
  const REPORTS = {
    partenaires(f) { const sens = f.type === "fsseur" ? "achat" : "vente"; if (f.type === "commercial") { const H = ["Commercial", "Clients", "Factures", "CA HT", "Encaissé", "Créance"]; const rows = db.commerciaux.map(c => { const cl = db.clients.filter(x => x.commercial === c.code).map(x => x.code); const fs = db.docs.filter(d => d.sens === "vente" && d.type === "facture" && cl.includes(d.tiers) && inP(d.date, f) && !/Annul/.test(d.statut)); return [c.nom + " " + c.prenom, cl.length, fs.length, fs.reduce((a, d) => a + E.docTotals(d).ht, 0), fs.reduce((a, d) => a + E.docPaid(d), 0), cl.reduce((a, x) => a + E.tiersBal("vente", x), 0)]; }); return { html: head("Relevé des commerciaux", per(f)) + tbl(H, rows, ["Total", sum(rows, 1), sum(rows, 2), sum(rows, 3), sum(rows, 4), sum(rows, 5)], [1, 2, 3, 4, 5]), csv: csvOf(H, rows) }; } const list = tiersList(sens).filter(t => !f.tiers || t.code === f.tiers); if (!f.tiers) { const H = ["Code", "Nom", "Solde antérieur", "Débit", "Crédit", "Solde"]; const rows = list.map(t => { const S = statement(sens, t.code, f); return [t.code, t.nom, S.prev, sum(S.rows, 3), sum(S.rows, 4), S.run]; }).filter(r => r[2] || r[3] || r[4]); return { html: head(sens === "vente" ? "Balance clients" : "Balance fournisseurs", per(f)) + tbl(H, rows, ["Total", "", sum(rows, 2), sum(rows, 3), sum(rows, 4), sum(rows, 5)], [2, 3, 4, 5]), csv: csvOf(H, rows) }; } const t = list[0] || {}; const S = statement(sens, t.code, f); const H = ["Date", "Pièce", "Libellé", "Débit", "Crédit", "Solde"]; const rows = [["", "", "Solde antérieur", 0, 0, S.prev]].concat(S.rows); return { html: head("Relevé " + (sens === "vente" ? "client" : "fournisseur"), (t.code || "") + " · " + (t.nom || "") + " · " + per(f)) + `<div class="meta"><div><span>Solde antérieur</span>${money(S.prev)}</div><div><span>Débit</span>${money(sum(S.rows, 3))}</div><div><span>Crédit</span>${money(sum(S.rows, 4))}</div><div><span>Solde</span>${money(S.run)}</div></div>` + tbl(H, rows, ["Total", "", "", sum(S.rows, 3), sum(S.rows, 4), S.run], [3, 4, 5]), csv: csvOf(H, rows) }; },
    tresorerie(f) { const code = f.tresor || db.banques[0].code, t = db.banques.concat(db.caisses).find(x => x.code === code) || {}; const ev = []; db.reglements.forEach(r => { if (r.tresor === code && r.statut === "Encaissé") ev.push([r.date, r.piece, (r.sens === "vente" ? "Encaissement " : "Paiement ") + E.tiersName(r), r.sens === "vente" ? r.montant : 0, r.sens === "achat" ? r.montant : 0]); }); db.docs.forEach(d => { if (d.type === "facture" && d.tresor === code && +d.avance && !/Annul/.test(d.statut)) ev.push([d.date, d.numero, "Avance " + E.tiersName(d), d.sens === "vente" ? +d.avance : 0, d.sens === "achat" ? +d.avance : 0]); }); db.regul.forEach(o => { if (o.statut !== "Validée") return; if (o.tresor === code) ev.push([o.date, o.piece, o.libelle, o.type === "recette" ? +o.montant : 0, ["depense", "transfert"].includes(o.type) ? +o.montant : 0]); if (o.type === "transfert" && o.contrepartie === code) ev.push([o.date, o.piece, o.libelle, +o.montant, 0]); }); ev.sort((a, b) => a[0].localeCompare(b[0])); const prev = (+t.soldeInit || 0) + ev.filter(e => e[0] < f.du).reduce((a, e) => a + e[3] - e[4], 0); let run = prev; const rows = ev.filter(e => inP(e[0], f)).map(e => { run += e[3] - e[4]; return [fdate(e[0]), e[1], e[2], e[3], e[4], run]; }); const H = ["Date", "Pièce", "Libellé", "Entrée", "Sortie", "Solde"]; return { html: head("Relevé · " + (t.nom || code), per(f)) + `<div class="meta"><div><span>Solde initial</span>${money(prev)}</div><div><span>Entrées</span>${money(sum(rows, 3))}</div><div><span>Sorties</span>${money(sum(rows, 4))}</div><div><span>Solde final</span>${money(run)}</div></div>` + tbl(H, rows.slice(-400), ["Total", "", "", sum(rows, 3), sum(rows, 4), run], [3, 4, 5]), csv: csvOf(H, rows) }; },
    articles(f) { if (f.type === "emb") { const H = ["Réf.", "Désignation", "Type", "Stock", "Consignés", "Prix"]; const rows = db.emballages.map(e => [e.ref, e.nom, e.type, E.stockOf(e.ref), E.consignOf(e.ref), e.prix]); return { html: head("Liste des emballages", rows.length + " emballages") + tbl(H, rows, null, [3, 4, 5]), csv: csvOf(H, rows) }; } const L = db.articles.filter(a => !f.famille || a.famille === f.famille); if (f.type === "prix") { const H = ["Réf.", "Désignation", "Achat", "Vente", "Min", "Max", "Marge", "Taux de marque", "Gamme"]; const rows = L.map(a => [a.ref, a.nom, +a.pua || 0, +a.puv || 0, +a.pmin || 0, +a.pmax || 0, (+a.puv || 0) - (+a.pua || 0), a.puv && a.pua ? Math.round(((a.puv - a.pua) / a.puv) * 100) + " %" : "—", (a.gammes || []).map(g => g.min + "-" + g.max + ":" + (g.type === "Montant" ? g.montant : "−" + g.remise + "%")).join(" ")]); return { html: head("Fiche de prix", rows.length + " articles") + tbl(H, rows, null, [2, 3, 4, 5, 6]), csv: csvOf(H, rows) }; } const H = ["Réf.", "Désignation", "Type", "Famille", "Unité", "Stock", "Prix de vente", "Valeur stock"]; const rows = L.map(a => [a.ref, a.nom, a.type, a.famille, a.unite, a.type === "Service" ? "—" : String(E.stockOf(a.ref)), +a.puv || 0, a.type === "Service" ? 0 : E.stockOf(a.ref) * (+a.pua || 0)]); return { html: head("Liste des articles", rows.length + " articles") + tbl(H, rows, ["Total", "", "", "", "", "", "", sum(rows, 7)], [6, 7]), csv: csvOf(H, rows) }; },
    stock(f) { if (f.type === "histo") { const xs = db.mvts.filter(m => inP(m.date, f) && (!f.magasin || m.magasin === f.magasin)).slice().reverse(); const H = ["Date", "Réf.", "Article", "Origine", "Document", "Entrée", "Sortie", "Prix", "Stock final", "Marge"]; const rows = xs.map(m => [fdate(m.date), m.ref, E.itemName(m.ref), m.origine, m.doc, m.sens === "Entrée" ? String(m.qte) : "", m.sens === "Sortie" ? String(m.qte) : "", m.pu, String(m.stockFinal), m.marge || 0]); return { html: head("Historique de stock", per(f) + " · " + xs.length + " mouvements") + tbl(H, rows.slice(-500), ["Total", "", "", "", "", "", "", "", "", sum(rows, 9)], [5, 6, 7, 8, 9]), csv: csvOf(H, rows) }; } const H = ["Magasin", "Réf.", "Article", "Qté", "Coût moyen", "Valeur", "Seuil", "État"]; const g = {}; db.stock.filter(l => l.qte && (!f.magasin || l.magasin === f.magasin)).forEach(l => { const k = l.magasin + "|" + l.ref; const x = g[k] = g[k] || { m: l.magasin, r: l.ref, q: 0, v: 0 }; x.q += l.qte; x.v += l.qte * l.pu; }); const rows = Object.values(g).sort((a, b) => (a.m + a.r).localeCompare(b.m + b.r)).map(x => { const a = item(x.r) || {}; return [x.m, x.r, a.nom || x.r, String(x.q), Math.round(x.v / (x.q || 1)), x.v, String(a.alerte || ""), E.stockOf(x.r) <= (+a.alerte || 0) ? "Alerte" : "OK"]; }); return { html: head("Inventaire valorisé", "au " + fdate(TODAY)) + tbl(H, rows, ["Total", "", "", "", "", sum(rows, 5), "", ""], [3, 4, 5, 6]), csv: csvOf(H, rows) }; },
    achats(f) { return docReport("achat", f); }, ventes(f) { return docReport("vente", f); },
    reglements(f) { const xs = db.reglements.filter(r => r.sens === (f.sens || "vente") && inP(r.date, f) && (!f.mode || r.mode === f.mode)); const by = {}; xs.forEach(r => { if (r.statut === "Annulé") return; const k = r.mode + " · " + r.statut; by[k] = (by[k] || 0) + r.montant; }); const H = ["Date", "Pièce", "Tiers", "Mode", "Trésorerie", "Statut", "Factures", "Montant"]; const rows = xs.map(r => [fdate(r.date), r.piece, E.tiersName(r), r.mode, r.tresor, r.statut, (r.affect || []).map(a => a.doc).join(" "), r.statut === "Annulé" ? 0 : r.montant]); return { html: head(f.sens === "achat" ? "Règlements fournisseurs" : "Règlements clients", per(f) + " · " + xs.length + " règlements") + `<div class="meta">${Object.entries(by).map(([k, v]) => `<div><span>${esc(k)}</span>${money(v)}</div>`).join("")}</div>` + tbl(H, rows.slice(0, 400), ["Total", "", "", "", "", "", "", sum(rows, 7)], [7]), csv: csvOf(H, rows) }; },
    od(f) { const xs = db.regul.filter(o => o.statut === "Validée" && (!f.type || o.type === f.type) && inP(o.date, f)); const by = {}; xs.forEach(o => { const k = (o.contrepartie || o.type); by[k] = (by[k] || 0) + +o.montant; }); const H = ["Date", "Pièce", "Type", "Trésorerie", "Contrepartie", "Libellé", "Montant"]; const rows = xs.map(o => [fdate(o.date), o.piece, o.type, o.tresor || E.tiersName({ sens: o.type === "fsseur" ? "achat" : "vente", tiers: o.tiers }), o.contrepartie, o.libelle, +o.montant]); return { html: head("Opérations diverses", per(f)) + `<div class="meta">${Object.entries(by).slice(0, 8).map(([k, v]) => `<div><span>${esc(k)}</span>${money(v)}</div>`).join("")}</div>` + tbl(H, rows, ["Total", "", "", "", "", "", sum(rows, 6)], [6]), csv: csvOf(H, rows) }; }
  };
  function docReport(sens, f) {
    const xs = db.docs.filter(d => d.sens === sens && ["facture", "avoir"].includes(d.type) && !/Annul/.test(d.statut) && inP(d.date, f) && (!f.statut || (f.statut === "regl" ? E.docRest(d) === 0 : E.docRest(d) > 0)));
    const sg = d => d.type === "avoir" ? -1 : 1;
    if (f.type === "analyse") { const g = {}; xs.forEach(d => { const T = E.docTotals(d), k = T.brut ? T.ht / T.brut : 1; d.lignes.forEach(l => { const x = g[l.article] = g[l.article] || { q: 0, ht: 0, cost: 0 }; const ht = E.lineTotal(l) * k * sg(d); x.q += l.qte * sg(d); x.ht += ht; x.cost += l.qte * sg(d) * ((item(l.article) || {}).pua || 0); }); }); const H = sens === "vente" ? ["Réf.", "Article", "Qté", "CA HT", "Coût", "Marge", "Taux"] : ["Réf.", "Article", "Qté", "Achats HT"]; const rows = Object.entries(g).sort((a, b) => b[1].ht - a[1].ht).map(([r, x]) => sens === "vente" ? [r, E.itemName(r), String(x.q), Math.round(x.ht), Math.round(x.cost), Math.round(x.ht - x.cost), x.ht ? Math.round((x.ht - x.cost) / x.ht * 100) + " %" : "—"] : [r, E.itemName(r), String(x.q), Math.round(x.ht)]); return { html: head("Analyse des " + (sens === "vente" ? "ventes" : "achats") + " par article", per(f)) + tbl(H, rows, sens === "vente" ? ["Total", "", "", sum(rows, 3), sum(rows, 4), sum(rows, 5), ""] : ["Total", "", "", sum(rows, 3)], sens === "vente" ? [2, 3, 4, 5] : [2, 3]), csv: csvOf(H, rows) }; }
    if (f.type === "liste") { const H = ["Date", "N°", "Type", "Tiers", "HT", "TVA", "Précompte", "TTC", "Payé", "Reste", "Statut"]; const rows = xs.map(d => { const T = E.docTotals(d); return [fdate(d.date), d.numero, d.type === "avoir" ? "Avoir" : "Facture", E.tiersName(d), T.ht * sg(d), T.tva * sg(d), T.precompte * sg(d), T.ttc * sg(d), d.type === "facture" ? E.docPaid(d) : 0, d.type === "facture" ? E.docRest(d) : 0, d.statut]; }); return { html: head("Liste des " + (sens === "vente" ? "factures de vente" : "factures d'achat"), per(f) + " · " + xs.length + " documents") + tbl(H, rows.slice(0, 400), ["Total", "", "", "", sum(rows, 4), sum(rows, 5), sum(rows, 6), sum(rows, 7), sum(rows, 8), sum(rows, 9), ""], [4, 5, 6, 7, 8, 9]), csv: csvOf(H, rows) }; }
    const g = {}; xs.forEach(d => { const T = E.docTotals(d), x = g[d.tiers] = g[d.tiers] || [0, 0, 0, 0, 0]; x[0] += d.type === "facture" ? 1 : 0; x[1] += T.ht * sg(d); x[2] += T.tva * sg(d); x[3] += T.ttc * sg(d); x[4] += d.type === "facture" ? E.docRest(d) : 0; });
    const H = [sens === "vente" ? "Client" : "Fournisseur", "Factures", "HT", "TVA", "TTC", "Reste dû"]; const rows = Object.entries(g).sort((a, b) => b[1][1] - a[1][1]).map(([t, x]) => [E.tiersName({ sens, tiers: t }), String(x[0]), x[1], x[2], x[3], x[4]]);
    return { html: head("État des " + (sens === "vente" ? "ventes" : "achats"), per(f)) + tbl(H, rows, ["Total", String(rows.reduce((a, r) => a + +r[1], 0)), sum(rows, 2), sum(rows, 3), sum(rows, 4), sum(rows, 5)], [1, 2, 3, 4, 5]), csv: csvOf(H, rows) };
  }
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
            : `<h4>Règles de gestion</h4><ul>${(doc.rules || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul><h4>Implémentation (Django + Next.js)</h4><ul>${(doc.logic || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul>${s.coll ? `<h4>API REST</h4><pre class="code">GET    /api/biz/${s.coll}/?search=&amp;status=&amp;page=
POST   /api/biz/${s.coll}/
GET    /api/biz/${s.coll}/{id}/
PATCH  /api/biz/${s.coll}/{id}/
DELETE /api/biz/${s.coll}/{id}/${(s.workflow || []).map(w => `\nPOST   /api/biz/${s.coll}/{id}/${w.id}/`).join("")}</pre>` : ""}`}</div>`;
      $("#dx", d).onclick = () => d.remove();
      $$("[data-dt]", d).forEach(b => b.onclick = () => { tab = b.dataset.dt; paint(); });
      $$("[data-fl]", d).forEach(b => b.onclick = () => { go(b.dataset.fl); s = byId[b.dataset.fl]; paint(); });
    };
    paint(); document.body.appendChild(d);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { d.remove(); document.removeEventListener("keydown", k); } });
  }
  E.spec = spec;

  function palette() {
    const acts = [{ g: "Actions", t: "Nouvelle facture client", run: () => { go("vente-facture"); setTimeout(() => RUN.docEditor(byId["vente-facture"], null), 60); } }, { g: "Actions", t: "Nouveau devis client", run: () => { go("vente-devis"); setTimeout(() => RUN.docEditor(byId["vente-devis"], null), 60); } }, { g: "Actions", t: "Nouvelle commande fournisseur", run: () => { go("achat-commande"); setTimeout(() => RUN.docEditor(byId["achat-commande"], null), 60); } }, { g: "Actions", t: "Encaisser un client", run: () => { go("regl-vente"); setTimeout(() => RUN.payEditor(byId["regl-vente"], null), 60); } }, { g: "Actions", t: "Ouvrir le point de vente", run: () => go("pdv-comptoir") }, { g: "Actions", t: "Entrée en stock", run: () => RUN.stockIn() }, { g: "Actions", t: "Démarrer la visite guidée", run: () => tour(0) }, { g: "Actions", t: "Changer de thème", run: () => theme.toggle() }];
    const all = SCREENS.filter(s => !s.hidden).map(s => ({ g: "Écrans", t: s.title, sub: MENUS.find(m => m.id === s.menu).label, run: () => go(s.id) })).concat(acts)
      .concat(db.clients.map(c => ({ g: "Clients", t: c.nom, sub: c.code + " · créance " + money(E.tiersBal("vente", c.code)), run: () => { go("part-clients"); setTimeout(() => detail(byId["part-clients"], c), 60); } })))
      .concat(db.fournisseurs.map(c => ({ g: "Fournisseurs", t: c.nom, sub: c.code, run: () => { go("part-fournisseurs"); setTimeout(() => detail(byId["part-fournisseurs"], c), 60); } })))
      .concat(db.articles.map(a => ({ g: "Articles", t: a.ref + " · " + a.nom, sub: a.type === "Service" ? "Service" : "Stock " + E.stockOf(a.ref), run: () => { go("art-articles"); setTimeout(() => detail(byId["art-articles"], a), 60); } })))
      .concat(db.docs.slice(0, 300).map(d => ({ g: "Documents", t: d.numero + " · " + E.tiersName(d), sub: (TYPEL[d.type] || d.type) + " " + d.sens + " · " + d.statut, run: () => RUN.viewDoc(null, d) })));
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, un client, un article, un document…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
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
    { go: "tableau-de-bord", sel: ".side-nav", t: "Tout le commerce, une barre", p: "Partenaires, trésorerie, articles, stock, achats, ventes, abonnements, point de vente, opérations diverses, règlements et statistiques." },
    { go: "tableau-de-bord", sel: "[data-tour=kpis]", t: "La santé commerciale", p: "Chiffre d'affaires, créances et dettes, trésorerie, valeur du stock et ruptures, plus les échéanciers et les taxes juste en dessous." },
    { go: "vente-facture", sel: "[data-tour=new]", t: "Des documents qui s'enchaînent", p: "Devis, commande, livraison, facture, avoir : chaque document se transforme en suivant en un clic, avec ses articles, remises et taxes (TVA, précompte, droit d'accise)." },
    { go: "vente-facture", sel: "[data-tour=rowmenu]", t: "Encaisser depuis la facture", p: "« Enregistrer un règlement » propose le reste dû et répartit le montant sur les factures ouvertes du client, de la plus ancienne à la plus récente." },
    { go: "pdv-comptoir", sel: "[data-tour=cart]", t: "La vente au comptoir", p: "Touchez les articles, choisissez comptant, partiel ou crédit, encaissez : la facture, le règlement, la sortie de stock et le ticket sont créés ensemble." },
    { go: "stock-inventaire", sel: "#ph-act", t: "Un stock par lot", p: "Entrées, sorties FEFO, transformations et inventaire physique. Chaque mouvement est tracé avec son stock initial, final et la marge." },
    { go: "abo-temporaires", sel: "#ph-act", t: "La facturation récurrente", p: "Les contrats d'abonnement génèrent leurs factures chaque période ; vous les vérifiez puis les rendez définitives." },
    { go: "stat-ventes", sel: "[data-tour=generate]", t: "Des chiffres à jour", p: "Relevés clients et fournisseurs, trésorerie, stock valorisé, ventes avec marge par article, règlements et opérations diverses." },
    { go: "stat-ventes", sel: "#b-pal", t: "Tout est à ⌘K", p: "Écrans, clients, articles et documents se retrouvent depuis la recherche. Bonne visite !" }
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
    d.innerHTML = `<div class="rise intro-brand"><img src="${window.HR_MARK || ""}" alt="" width="44" height="44"><span><b>Brainstore</b> G-Business</span></div>
      <h1><span class="word" style="animation-delay:.08s">Acheter.</span> <span class="word" style="animation-delay:.22s;color:var(--fg)">Vendre.</span><br><span class="word" style="animation-delay:.36s">Encaisser.</span></h1>
      <p class="rise" style="animation-delay:.5s">${SCREENS.length} écrans pour la gestion commerciale : catalogue, stock par lot, chaîne d'achat et de vente, abonnements, point de vente, règlements et trésorerie. Une proposition fonctionnelle, sans backend.</p>
      <div class="btns rise" style="animation-delay:.62s"><button class="btn btn-p" id="i-tour">${ic("spark")}Commencer la visite</button><button class="btn btn-o" id="i-open">Ouvrir l'application ${ic("chev")}</button></div>
      <div class="intro-stats rise" style="animation-delay:.76s"><div><b>${db.clients.length}</b><span>clients</span></div><div><b>${db.articles.length}</b><span>articles</span></div><div><b>${db.docs.length}</b><span>documents 2026</span></div><div><b>⌘K</b><span>pour tout trouver</span></div></div>`;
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
