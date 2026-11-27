/* ============================================================
   G-Booking (Transport) — prototype engine (no backend, in-memory)
   ============================================================ */
(function () {
  "use strict";
  const SCREENS = window.BUS_SCREENS, MENUS = window.BUS_MENUS, MOIS = window.BUS_MOIS;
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

  /* ---------------- state (G-Booking · Transport) ---------------- */
  const db = window.BUS_SEED();
  const E = window.HRE = { db, view: {}, cur: null, period: { m: 11, y: 2026 } };
  const V = id => E.view[id] || (E.view[id] = { q: "", filter: "", sort: null, page: 1, sel: new Set(), per: 10 });
  const person = () => null, pname = m => m || "—", contractOf = () => null, posteL = c => c || "—", scale = () => 0;
  const agL = c => (db.agences.find(a => a.code === c) || {}).nom || c || "—";
  const log = (r, txt) => { (r._log = r._log || []).unshift({ t: new Date().toLocaleString("fr-FR", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }), u: "Admin", txt }); };
  const fdt = d => { if (!d) return "—"; const t = new Date(String(d).replace(" ", "T")); return isNaN(t) ? d : t.toLocaleDateString("fr-FR", { day: "2-digit", month: "short" }) + " · " + t.toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" }); };
  const NOW = TODAY + " 09:40";
  const JR = window.BUS_JOURS;
  const p2 = n => String(n).padStart(2, "0");
  const dayIso = off => new Date(Date.parse(TODAY + "T00:00:00Z") + off * 864e5).toISOString().slice(0, 10);
  const jourOf = iso => JR[(new Date(iso + "T00:00:00Z").getUTCDay() + 6) % 7];
  const addMin = (dt, min) => { const t = new Date(dt.replace(" ", "T") + ":00Z"); t.setUTCMinutes(t.getUTCMinutes() + min); return t.toISOString().slice(0, 16).replace("T", " "); };
  const stL = c => (db.stations.find(s => s.code === c) || {}).libelle || c || "—";
  const stS = c => stL(c).split(" (")[0];
  const trj = c => db.trajets.find(t => t.code === c) || db.trajets[0];
  const stops = c => { const t = trj(c); return [t.arrivee].concat(t.escales || []); };
  const veh = im => db.vehicules.find(v => v.immat === im);
  const charte = c => db.chartes.find(x => x.code === c) || db.chartes[0];
  const fmtNo = (fmt, n, size) => String(fmt).replace("%a", "BTA").replace("%n", String(n).padStart(size || 1, "0")).replace("%y", "26");
  const LIVE = ["Réservé", "Payé", "Embarqué", "Non-partant"];
  const fare = (trajet, dest, cat, tv) => db.tarifs.find(t => t.actif === "Oui" && t.trajet === trajet && t.arrivee === dest && t.categorie === cat && t.typeVoyage === (tv || "Aller simple"));
  E.fare = fare;
  let sd = 77; const rnd = () => (sd = sd * 16807 % 2147483647) / 2147483647; const pick = a => a[Math.floor(rnd() * a.length)]; const btw = (a, b) => Math.round(a + rnd() * (b - a));
  const PREN = ["Paul", "Marie", "Jean", "Aïcha", "Ibrahim", "Clarisse", "Brigitte", "Hamadou", "Estelle", "Serge", "Nadège", "Moussa", "Grâce", "Alain", "Fadimatou", "Rodrigue", "Sandrine", "Boris", "Mireille", "Yves"];
  const NOMS = ["NGONO", "ESSOMBA", "MBARGA", "TCHOUPO", "FOTSO", "KAMGA", "NJOYA", "ABENA", "BELLO", "AMADOU", "OUMAROU", "NSANG", "SALI", "ETOUNDI", "MANGA", "NANA", "ABBA", "MVONDO", "ZOA", "ONANA", "DJOMO", "BIYA"];
  const tel = () => "+237 6" + btw(50, 99) + " " + btw(10, 99) + " " + btw(10, 99) + " " + btw(10, 99);

  /* ---- trips ---- */
  let voyNo = 0;
  function mkTrip(slot, iso, vehicule) {
    const t = trj(slot.trajet), ch = charte(slot.charte);
    const dep = iso + " " + slot.debut; let arr = iso + " " + slot.fin; if (slot.fin <= slot.debut) arr = addMin(iso + " " + slot.fin, 1440);
    const code = slot.debut.replace(":", "H") + t.arrivee + iso.slice(8) + iso.slice(5, 7) + iso.slice(2, 4) + (slot.categorie === "VIP" ? "VIP" : "");
    const v = { id: uid("vo"), numero: "", code, trajet: slot.trajet, categorie: slot.categorie, charte: ch.code, vehicule: vehicule || "", dateDepart: iso, heureDepart: slot.debut, dateArrivee: arr.slice(0, 10), heureArrivee: arr.slice(11), depart: dep, arrivee: arr, heure: slot.debut, statut: "En attente", statutMode: "Automatique", fraisRoute: "Automatique", caisseFrais: "CENTRALE", enVente: ch.sieges, resaMax: db.params.reservationsMax, bloquees: 0, attribution: "Manuel", personnels: (slot.personnels || []).slice(), tauxRetenu: (veh(vehicule) || {}).tauxRetenu || 0, layout: ch.layout.slice(), sieges: ch.sieges, _log: [] };
    return v;
  }
  E.mkTrip = mkTrip;
  const crewPool = db.personnels.filter(p => p.statut === "Actif");
  const drivers = crewPool.filter(p => p.poste === "Chauffeur"), conv = crewPool.filter(p => p.poste === "Convoyeur");
  for (let off = -13; off <= 2; off++) {
    const iso = dayIso(off), j = jourOf(iso);
    const used = {};
    db.planning.filter(p => p.statut === "Actif" && p.jours.includes(j)).forEach((slot, k) => {
      const pool = db.vehicules.filter(v => v.statut === "En service" && v.charte === slot.charte && !used[v.immat]);
      const ve = pool[(k + off + 20) % Math.max(1, pool.length)]; if (ve && !(slot.debut >= "13:00")) used[ve.immat] = 1;
      const v = mkTrip(slot, iso, ve ? ve.immat : "");
      v.personnels = [drivers[(k + off + 30) % drivers.length].nom, conv[(k + off + 30) % conv.length].nom];
      if (v.arrivee <= NOW) v.statut = off < 0 && rnd() < 0.035 ? "Annulé" : "Arrivé";
      else if (v.depart <= NOW) v.statut = "Démarré";
      v._log = [{ t: fdate(iso), u: "Système", txt: "Généré depuis la planification" }];
      db.voyages.push(v);
    });
  }
  db.voyages.sort((a, b) => a.depart.localeCompare(b.depart));
  db.voyages.forEach((v, i) => v.numero = fmtNo(db.params.fmtVoy, db.params.dernierVoy - db.voyages.length + 1 + i, db.params.tailleVoy));
  { const w = db.voyages.find(v => v.dateDepart === TODAY && v.statut === "En attente"); if (w) { w.statut = "En retard"; log(w, "En attente → En retard · 20 min, attente de passagers en escale"); } }
  db.voyages.filter(v => v.statut === "Arrivé" || v.statut === "Démarré").forEach(v => { if (v.statut === "Arrivé") log(v, "Démarré → Arrivé"); log(v, "En attente → Démarré"); });
  const tripOf = n => db.voyages.find(v => v.numero === n);
  E.tripOf = tripOf;

  /* ---- sessions: make sure today's guichets are open ---- */
  ["GUICHET33", "GUICHET37", "GUICHET40", "COURRIER2", "BAGAGE6"].forEach((c, i) => { if (!db.sessions.some(s => s.caisse === c && s.statut === "Ouverte")) { db.params.dernierSes++; db.sessions.unshift({ id: uid("se"), numero: fmtNo(db.params.fmtSes, db.params.dernierSes, db.params.tailleSes), caisse: c, ouverture: TODAY + " 0" + (5 + i % 3) + ":1" + i, fermeture: "", cloture: "", fond: 20000, ventes: 0, depenses: 0, soldeFinal: 0, soldeReel: 0, ecart: 0, statut: "Ouverte", billetage: {}, observation: "" }); } });
  const openSess = c => db.sessions.find(s => s.caisse === c && s.statut === "Ouverte");
  E.openSess = openSess;
  const sessOn = (c, iso) => iso === TODAY ? (openSess(c) || {}).numero || "" : (db.sessions.find(s => s.caisse === c && s.ouverture.startsWith(iso)) || {}).numero || "";

  /* ---- tickets ---- */
  const tks = [];
  db.voyages.forEach(v => {
    if (v.statut === "Annulé" && rnd() < 0.5) return;
    const off = Math.round((Date.parse(v.dateDepart) - Date.parse(TODAY)) / 864e5);
    const ratio = off > 0 ? (off === 1 ? 0.25 : 0.08) + rnd() * 0.2 : ["Arrivé", "Démarré", "Annulé"].includes(v.statut) ? 0.55 + rnd() * 0.45 : 0.3 + rnd() * 0.5;
    const n = Math.min(v.enVente, Math.round(v.enVente * ratio));
    const seats = Array.from({ length: v.sieges }, (_, i) => i + 1).sort(() => rnd() - 0.5).slice(0, n);
    const t = trj(v.trajet);
    seats.forEach(seat => {
      const dest = rnd() < 0.78 || !t.escales.length ? t.arrivee : pick(t.escales);
      const tv = rnd() < 0.12 ? "Aller-retour" : "Aller simple";
      const f = fare(v.trajet, dest, v.categorie, tv) || fare(v.trajet, t.arrivee, v.categorie) || { tarif: 5000, transit: 0 };
      const cl = rnd() < 0.35 ? pick(db.clients) : null;
      const cree = off > 0 ? (rnd() < 0.5 ? TODAY : dayIso(off - 1)) : dayIso(off - (rnd() < 0.3 ? 1 : 0));
      const caisse = v.trajet.startsWith("YDE") ? "GUICHET40" : rnd() < 0.55 ? "GUICHET33" : "GUICHET37";
      let statut = "Payé";
      if (v.statut === "Arrivé" || v.statut === "Démarré") statut = rnd() < 0.04 ? "Non-partant" : "Embarqué";
      else if (v.statut === "Annulé") statut = rnd() < 0.6 ? "Remboursé" : "Annulé";
      else if (rnd() < 0.1) statut = "Réservé";
      const montant = f.tarif + (f.transit || 0);
      tks.push({ id: uid("tk"), ticket: "", voyage: v.numero, trajet: v.trajet, destination: dest, categorie: v.categorie, typeVoyage: tv, depart: v.depart, siege: seat, client: cl ? cl.nom : pick(NOMS) + " " + pick(PREN), telephone: cl ? cl.telephone : tel(), typePiece: rnd() < 0.9 ? "CNI" : "Passeport", piece: "1" + btw(10000000, 99999999), caisse, session: sessOn(caisse, cree), mode: rnd() < 0.14 ? "Mobile Money" : "Espèces", tarif: f.tarif, transit: f.transit || 0, avance: statut === "Réservé" ? (rnd() < 0.5 ? 0 : Math.round(montant / 2 / 500) * 500) : montant, montant, rembourse: statut === "Remboursé" ? montant : 0, statut, cree, retard: "Non", observation: "", points: tv === "Aller-retour" ? db.params.pointsAR : db.params.pointsAS, _log: [{ t: fdate(cree), u: caisse.toLowerCase(), txt: "Vendu au guichet" }] });
    });
  });
  tks.sort((a, b) => (a.cree + a.depart).localeCompare(b.cree + b.depart));
  tks.forEach((t, i) => t.ticket = fmtNo(db.params.fmtRes, db.params.dernierRes - tks.length + 1 + i, db.params.tailleRes));
  db.reservations = tks.reverse();
  const tripTickets = v => db.reservations.filter(t => t.voyage === v.numero);
  const sold = v => tripTickets(v).filter(t => LIVE.includes(t.statut));
  E.sold = sold; E.tripTickets = tripTickets;

  /* ---- baggage ---- */
  const bgs = [];
  db.reservations.filter(t => t.cree >= dayIso(-3) && t.depart <= TODAY + " 23:59" && ["Embarqué", "Payé"].includes(t.statut) && rnd() < 0.22).forEach(t => {
    const v = tripOf(t.voyage), extra = rnd() < 0.3;
    let st = v.statut === "Arrivé" ? (v.dateDepart < dayIso(-1) || rnd() < 0.55 ? "Retiré" : "Arrivé") : v.statut === "Démarré" ? "Chargé" : "Enregistré";
    bgs.push({ id: uid("bg"), ticket: "", voyage: t.voyage, ticketPassager: t.ticket, expediteur: t.client, telephone: t.telephone, typeBagage: extra ? "BAGX" : "BAGS", nombre: extra ? 2 : 1, valeur: btw(2, 30) * 5000, montant: extra ? btw(2, 5) * 1000 : 0, description: pick(["Valise noire", "Sac de voyage bleu", "Carton scotché", "Sac de riz 25 kg", "Valise rigide grise", "Glacière", "Matelas roulé"]), mode: "Espèces", caisse: "BAGAGE6", session: sessOn("BAGAGE6", t.cree), saisie: t.cree, retire: st === "Retiré" ? v.dateArrivee : "", statut: st, _log: [{ t: fdate(t.cree), u: "bagage6", txt: "Enregistré" }] });
  });
  bgs.forEach((b, i) => b.ticket = fmtNo(db.params.fmtBag, db.params.dernierBag - bgs.length + 1 + i, db.params.tailleBag));
  db.bagages = bgs.reverse();

  /* ---- parcels ---- */
  const cls = []; const CONT = [["DOC", "Enveloppe de documents", "Dossier administratif"], ["ALIM", "Carton de vivres", "Plantain, macabo"], ["ELEC", "Téléphone emballé", "Smartphone neuf"], ["VET", "Sac de vêtements", "Pagnes"], ["FRAG", "Carton fragile", "Vaisselle"], ["ALIM", "Seau de miel", "Miel 10 L"], ["DOC", "Pli fermé", "Courrier"]];
  const mkParcel = (v, iso, trajet, dest) => { const c = pick(CONT), type = c[0] === "DOC" ? pick(["CE1K", "CE2K"]) : "C50K", tc = db.typescolis.find(x => x.code === type); const poids = c[0] === "DOC" ? 1 : btw(2, 30); const montant = Math.min(tc.max, Math.max(tc.min, Math.round((tc.min + poids * 200) / 500) * 500)); return { id: uid("co"), ticket: "", trajet, destination: dest, type, nature: c[0], expediteur: pick(NOMS) + " " + pick(PREN), telExpediteur: tel(), pieceExpediteur: "1" + btw(10000000, 99999999), destinataire: pick(NOMS) + " " + pick(PREN), telDestinataire: tel(), cniDestinataire: "", nombre: rnd() < 0.8 ? 1 : 2, valeur: btw(1, 40) * 5000, poids, unite: "kg", description: c[1], contenu: c[2], montant, mode: rnd() < 0.15 ? "Payé à l'arrivée" : "Espèces", caisse: rnd() < 0.5 ? "COURRIER2" : "COURRIER4", session: sessOn("COURRIER2", iso), saisie: iso, voyage: v ? v.numero : "", recus: 0, perdus: 0, endommages: 0, livre: "", statut: "Enregistré", _log: [{ t: fdate(iso), u: "courrier2", txt: "Enregistré" }] }; };
  db.voyages.filter(v => v.dateDepart >= dayIso(-6) && v.dateDepart <= TODAY && ["Arrivé", "Démarré"].includes(v.statut)).forEach(v => {
    const k = btw(0, 3); for (let i = 0; i < k; i++) {
      const c = mkParcel(v, v.dateDepart, v.trajet, rnd() < 0.8 ? trj(v.trajet).arrivee : pick(stops(v.trajet)));
      if (v.statut === "Démarré") c.statut = "Expédié";
      else if (v.dateDepart < dayIso(-1)) { c.statut = rnd() < 0.82 ? "Livré" : "Reçu"; }
      else c.statut = rnd() < 0.4 ? "Expédié" : rnd() < 0.5 ? "Reçu" : "Livré";
      if (c.statut !== "Expédié") { c.recus = c.nombre; c._log.unshift({ t: fdate(v.dateArrivee), u: "Agence " + stS(c.destination), txt: "Reçu" }); }
      if (c.statut === "Livré") { c.livre = v.dateArrivee; c.cniDestinataire = "1" + btw(10000000, 99999999); c._log.unshift({ t: fdate(v.dateArrivee), u: "Agence " + stS(c.destination), txt: "Livré au destinataire" }); }
      cls.push(c);
    }
  });
  for (let i = 0; i < 14; i++) { const t = pick(["BTA-YDE", "BTA-YDE", "BTA-DLA", "BTA-GBL", "BTA-BBO", "BTA-AYOS"]); cls.push(mkParcel(null, TODAY, t, rnd() < 0.75 ? trj(t).arrivee : pick(stops(t)))); }
  cls.sort((a, b) => a.saisie.localeCompare(b.saisie)).forEach((c, i) => c.ticket = fmtNo(db.params.fmtCol, db.params.dernierCol - cls.length + 1 + i, db.params.tailleCol));
  db.colis = cls.reverse();

  /* ---- treasury operations ---- */
  let nExp = 2074, nRec = 611, nTrf = 541;
  E.nextPiece = nat => nat === "Recette" ? "REC-" + (++nRec) : nat === "Transfert" ? "TRF-" + (++nTrf) : "EXP-" + (++nExp);
  const typeOp = code => db.typeops.find(t => t.code === code);
  const ruleMatch = (rules, v) => { const ve = veh(v.vehicule) || {}; return rules.filter(r => r.actif === "Oui" && (!r.trajet || r.trajet === v.trajet) && (!r.categorie || r.categorie === v.categorie) && (!r.partenaire || r.partenaire === ve.partenaire) && (!r.charte || r.charte === v.charte) && (!r.vehicule || r.vehicule === v.vehicule) && (!r.depart || r.depart === trj(v.trajet).depart) && (!r.arrivee || r.arrivee === trj(v.trajet).arrivee)).sort((a, b) => a.priorite - b.priorite || ["trajet", "categorie", "partenaire", "charte", "vehicule"].filter(k => b[k]).length - ["trajet", "categorie", "partenaire", "charte", "vehicule"].filter(k => a[k]).length); };
  E.roadFees = v => { const out = {}; ruleMatch(db.fraisroutes, v).forEach(r => { if (!(r.type in out)) out[r.type] = r.montant; }); return out; };
  E.commissionRate = v => { const ve = veh(v.vehicule) || {}; if (!ve.partenaire || ve.partenaire === "TEC") return 0; const r = ruleMatch(db.commissions, v)[0]; if (r) return r.taux; const p = db.partenaires.find(x => x.code === ve.partenaire); return +(v.tauxRetenu || ve.tauxRetenu || (p || {}).tauxRetenu || 0); };
  const mkRoadOps = (v, status) => Object.entries(E.roadFees(v)).map(([code, m]) => ({ id: uid("op"), piece: E.nextPiece("Dépense"), date: v.dateDepart, nature: "Dépense", groupe: "Voyage", operation: (typeOp(code) || {}).libelle || code, tresor: v.caiseFrais || v.caisseFrais || "CENTRALE", contrepartie: "", vehicule: v.vehicule, voyage: v.numero, montant: m, libelle: "Frais de route " + v.numero, detail: "", pj: "", statut: status, _log: [{ t: fdate(v.dateDepart), u: "Système", txt: "Frais de route automatiques" }] }));
  E.mkRoadOps = mkRoadOps;
  db.voyages.filter(v => v.dateDepart >= dayIso(-6) && v.dateDepart <= TODAY && v.statut !== "Annulé").forEach(v => db.operations.push(...mkRoadOps(v, ["Arrivé", "Démarré"].includes(v.statut) ? "Validée" : "Brouillon")));
  [["Dépense", "Véhicule", "LAVAGE", "CENTRALE", "LT 384 HD", 3000, -1, "Lavage complet"], ["Dépense", "Véhicule", "REPAR", "CENTRALE", "LT 280 KR", 85000, -14, "Plaquettes de frein avant"], ["Dépense", "Véhicule", "REPAR", "CENTRALE", "LT 342 JV", 42000, -3, "Réparation alternateur (Bluebird)"], ["Dépense", "Agence", "ENTRET", "CENTRALE", "", 15000, -2, "Nettoyage de la gare"], ["Dépense", "Agence", "FONCT", "CENTRALE", "", 27500, -1, "Électricité ENEO"], ["Dépense", "Messagerie", "PAPIER", "COURRIER2", "", 12000, 0, "Rouleaux thermiques ×24"], ["Recette", "Agence", "PROACC", "CENTRALE", "", 25000, -4, "Location d'espace publicitaire"], ["Recette", "Voyage", "RAMASSAGE", "CENTRALE", "", 6000, -1, "Ramassage en route Ayos"], ["Transfert", "Transfert", "", "CENTRALE", "", 1500000, -1, "Versement banque"], ["Transfert", "Transfert", "", "CENTRALE", "", 1250000, -6, "Versement banque"]].forEach(([nature, groupe, code, tresor, vehicule, montant, off, libelle], i) => db.operations.push({ id: uid("op"), piece: E.nextPiece(nature), date: dayIso(off), nature, groupe, operation: code ? typeOp(code).libelle : "Transfert de fonds", tresor, contrepartie: nature === "Transfert" ? "AFRILAND" : "", vehicule, voyage: "", montant, libelle, detail: "", pj: code === "REPAR" ? "facture-garage.pdf" : "", statut: i === 5 ? "Brouillon" : "Validée", _log: [] }));
  db.operations.sort((a, b) => b.date.localeCompare(a.date) || b.piece.localeCompare(a.piece));

  /* ---- sms, controls, docs ---- */
  db.reservations.filter(t => t.cree === TODAY).slice(0, 18).forEach((t, i) => db.smsHistorique.push({ id: uid("sm"), date: TODAY + " 0" + (6 + i % 3) + ":" + p2(10 + i * 2), nom: t.client, telephone: t.telephone, message: `Bonjour ${t.client}, votre billet ${t.ticket} pour ${stS(t.destination)} le ${fdate(t.depart.slice(0, 10))} à ${t.depart.slice(11)}, siège ${t.siege}. Bon voyage avec TEC.`, sms: 1, auto: "Oui", statut: i === 7 ? "Échec" : i > 15 ? "En file" : "Envoyé" }));
  db.colis.filter(c => c.statut === "Reçu").slice(0, 8).forEach((c, i) => db.smsHistorique.push({ id: uid("sm"), date: dayIso(-1) + " 1" + (i % 9) + ":05", nom: c.destinataire, telephone: c.telDestinataire, message: `Bonjour ${c.destinataire}, votre colis ${c.ticket} est disponible à l'agence de ${stS(c.destination)}. Munissez-vous de votre CNI.`, sms: 1, auto: "Oui", statut: "Envoyé" }));
  db.voyages.filter(v => v.dateDepart === TODAY && ["Démarré", "Arrivé"].includes(v.statut)).forEach(v => db.controles.push({ id: uid("ck"), voyage: v.numero, verdict: "Conforme", bloquants: [], by: "chef.gare", at: addMin(v.depart, -25), items: {} }));
  const docState = r => !r.expire ? "Permanent" : r.expire < TODAY ? "Expiré" : r.expire < dayIso(30) ? "À renouveler" : "Valide";
  db.documents.forEach(d => d._st = docState(d));
  const vehDocIssue = im => db.documents.filter(d => d.vehicule === im && ["Carte grise", "Assurance", "Visite technique"].includes(d.type) && d._st === "Expiré").map(d => d.type);
  E.vehDocIssue = vehDocIssue;
  db.caisses.forEach(c => c.statut = openSess(c.code) ? "Ouverte" : "Fermée");

  /* ---- live totals ---- */
  E.sessTotals = s => {
    if (!s) return { billets: 0, bagages: 0, colis: 0, depenses: 0, n: 0, theo: 0 };
    const tk = db.reservations.filter(t => t.session === s.numero && !["Annulé", "Remboursé"].includes(t.statut));
    const billets = tk.reduce((a, t) => a + (+t.avance || 0), 0), bagages = db.bagages.filter(b => b.session === s.numero && b.statut !== "Annulé").reduce((a, b) => a + (+b.montant || 0), 0), colis = db.colis.filter(c => c.session === s.numero && c.statut !== "Annulé" && c.mode !== "Payé à l'arrivée").reduce((a, c) => a + (+c.montant || 0), 0);
    const depenses = db.operations.filter(o => o.session === s.numero && o.statut === "Validée" && o.nature === "Dépense").reduce((a, o) => a + o.montant, 0);
    if (s.statut !== "Ouverte" && !tk.length) return { billets: s.ventes, bagages: 0, colis: 0, depenses: s.depenses, n: Math.round(s.ventes / 6000), theo: s.soldeFinal };
    return { billets, bagages, colis, depenses, n: tk.length, theo: s.fond + billets + bagages + colis - depenses };
  };
  db.sessions.filter(s => s.statut === "Ouverte").forEach(s => { const t = E.sessTotals(s); s.ventes = t.billets + t.bagages + t.colis; s.soldeFinal = t.theo; });
  E.tripLedger = v => { const tk = tripTickets(v).filter(t => !["Annulé", "Remboursé"].includes(t.statut)); const billets = tk.reduce((a, t) => a + (+t.avance || 0), 0); const bagages = db.bagages.filter(b => b.voyage === v.numero && b.statut !== "Annulé").reduce((a, b) => a + (+b.montant || 0), 0); const colis = db.colis.filter(c => c.voyage === v.numero && c.statut !== "Annulé").reduce((a, c) => a + (+c.montant || 0), 0); const ops = db.operations.filter(o => o.voyage === v.numero && o.statut !== "Invalidée"); const frais = ops.filter(o => o.nature === "Dépense").reduce((a, o) => a + o.montant, 0); const autres = ops.filter(o => o.nature === "Recette").reduce((a, o) => a + o.montant, 0); const brut = billets + bagages + colis + autres; const rate = E.commissionRate(v); const commission = Math.round(brut * rate / 100); return { tk, billets, bagages, colis, autres, brut, frais, ops, rate, commission, net: brut - frais - (rate ? brut - commission : 0), netPart: rate ? brut - commission - frais : 0 }; };
  E.tripInfo = r => { if (!r.numero) { const ch = charte(r.charte); return [["Plan", ch.code + " · " + ch.sieges + " sièges"], ["Places en vente", (+r.enVente || 0) + " / " + Math.max(0, ch.sieges - (+r.bloquees || 0))], ["Frais de route prévus", Object.values(E.roadFees(r)).reduce((a, b) => a + b, 0)], ["Commission", E.commissionRate(r) ? E.commissionRate(r) + " %" : "Flotte propre"]]; } const L = E.tripLedger(r); return [["Places vendues", sold(r).length + " / " + r.enVente], ["Recette billets", L.billets], ["Bagages", L.bagages], ["Colis", L.colis], ["Frais de route", L.frais], ["Commission (" + (L.rate || 0) + " %)", L.rate ? L.commission : "Flotte propre"]]; };
  E.ticketInfo = r => [["Tarif", +r.tarif || 0], ["Transit", +r.transit || 0], ["Montant", +r.montant || 0], ["Payé", +r.avance || 0], ["Reste à payer", Math.max(0, (+r.montant || 0) - (+r.avance || 0))], ["Points fidélité", "+" + (r.points || 0)]];
  E.priceInfo = (r, kind) => { const tc = db.typescolis.find(t => t.code === (kind === "bag" ? r.typeBagage : r.type)) || {}; const ses = openSess(r.caisse); return [["Fourchette du type", money(tc.min) + " – " + money(tc.max) + " XAF"], ["Prix modifiable", tc.editable || "—"], ["Session de caisse", ses ? ses.numero : "Aucune session ouverte"]]; };
  E.parcelPrice = r => { const tc = db.typescolis.find(t => t.code === r.type) || { min: 2000, max: 25000 }; const km = (trj(r.trajet) || {}).km || 300; let p = tc.min + Math.max(0, (+r.poids || 1) - 1) * 200 + (+r.valeur || 0) * 0.01; if (km > 400) p *= 1.4; return Math.min(tc.max, Math.max(tc.min, Math.round(p / 500) * 500)); };
  E.nextNo = (s, r) => { const P = db.params; if (s.coll === "operations") return E.nextPiece(r.nature); if (s.coll === "demandes") return fmtNo(P.fmtDem, ++P.dernierDem, P.tailleDem); return "N-" + Date.now() % 100000; };

  E.hooks = {
    blank(s, r) {
      const today = db.voyages.filter(v => v.dateDepart === TODAY && ["En attente", "En retard"].includes(v.statut));
      if (s.id === "voy-voyages") Object.assign(r, { dateDepart: dayIso(1), heureDepart: "15:00", statutMode: "Automatique", fraisRoute: "Automatique", caisseFrais: "CENTRALE", charte: "BUS30", enVente: charte("BUS30").sieges, resaMax: db.params.reservationsMax, bloquees: 0, attribution: "Manuel", tauxRetenu: 0, categorie: "CLASS" });
      if (s.id === "voy-voyages") E.hooks.derive(s, r, "heureDepart");
      if (s.id === "bag-bagages") Object.assign(r, { voyage: (today[0] || {}).numero || "", ticketPassager: "", nombre: 1, typeBagage: "BAGX", montant: 1000, mode: "Espèces", caisse: "BAGAGE6", valeur: "" });
      if (s.id === "col-colis") { Object.assign(r, { trajet: "BTA-YDE", destination: "YDE", type: "C50K", nature: "DOC", nombre: 1, unite: "kg", poids: 2, valeur: 10000, mode: "Espèces", caisse: "COURRIER2" }); r.montant = E.parcelPrice(r); }
      if (s.id === "tres-operations") Object.assign(r, { nature: "Dépense", groupe: "Agence", date: TODAY, tresor: "CENTRALE", operation: "Dépense d'entretien" });
      if (s.id === "tres-demandes") Object.assign(r, { date: TODAY, delai: db.params.delaiReponse });
      if (s.id === "conf-documents") Object.assign(r, { delivre: TODAY });
      if (s.id === "conf-pannes") Object.assign(r, { diagnostic: TODAY });
      if (s.id === "voy-planification") Object.assign(r, { jours: JR.slice(), debut: "15:00", fin: "21:00", charte: "BUS30" });
      if (["conf-tarifs", "conf-commissions", "conf-frais-route", "conf-types-operation", "tres-banques"].includes(s.id)) r.actif = "Oui";
      if (s.id === "conf-tarifs") Object.assign(r, { tva: 0, transit: 0, trajet: "BTA-BTRE", depart: "BTA", arrivee: "BTRE", categorie: "VIP", typeVoyage: "Aller-retour", actif: "Non" });
      if (["conf-commissions", "conf-frais-route"].includes(s.id)) Object.assign(r, { trajet: "", depart: "", arrivee: "", categorie: "", partenaire: "", charte: "", vehicule: "", priorite: 3 });
      if (s.id === "conf-types-colis") Object.assign(r, { editable: "Oui", min: 1000, max: 5000 });
      if (s.id === "conf-trajets") { r.depart = "BTA"; r.arrivee = "YDE"; r.escales = []; }
      if (s.id === "conf-personnels") r.statut = "Actif";
      if (s.id === "tres-caisses") Object.assign(r, { agence: "BTA", nature: "Guichet", solde: 0, statut: "Fermée", devise: "XAF" });
      if (s.id === "com-predefinis") Object.assign(r, { auto: "Désactivé" });
      if (s.id === "bil-fidelite") Object.assign(r, { points: 0, typePiece: "CNI" });
    },
    derive(s, r, k) {
      if (s.id === "voy-voyages") {
        if (k === "vehicule" && r.vehicule) { const v = veh(r.vehicule); if (v) { r.charte = v.charte; r.tauxRetenu = v.tauxRetenu; k = "charte"; } }
        if (k === "charte") r.enVente = Math.max(0, charte(r.charte).sieges - (+r.bloquees || 0));
        if (k === "bloquees") r.enVente = Math.min(+r.enVente || 0, charte(r.charte).sieges - (+r.bloquees || 0));
        if (["trajet", "heureDepart", "dateDepart", "categorie"].includes(k) && r.dateDepart && r.heureDepart) { const km = trj(r.trajet).km; const a = addMin(r.dateDepart + " " + r.heureDepart, Math.max(15, Math.round(km / 58 * 60 / 15) * 15)); r.dateArrivee = a.slice(0, 10); r.heureArrivee = a.slice(11); r.code = r.heureDepart.replace(":", "H") + trj(r.trajet).arrivee + r.dateDepart.slice(8) + r.dateDepart.slice(5, 7) + r.dateDepart.slice(2, 4) + (r.categorie === "VIP" ? "VIP" : ""); }
      }
      if (s.id === "bag-bagages") {
        if (k === "voyage") r.ticketPassager = "";
        if (k === "ticketPassager" && r.ticketPassager) { const t = db.reservations.find(x => x.ticket === r.ticketPassager); if (t) { r.expediteur = t.client; r.telephone = t.telephone; if (r.typeBagage === "BAGX" && !db.bagages.some(b => b.ticketPassager === t.ticket)) r.typeBagage = "BAGS"; } k = "typeBagage"; }
        if (["typeBagage", "nombre"].includes(k)) { const tc = db.typescolis.find(t => t.code === r.typeBagage) || { min: 0 }; const n = +r.nombre || 1; r.montant = r.typeBagage === "BAGS" ? (r.ticketPassager ? Math.max(0, n - 1) * 1000 : n * 1000) : Math.max(tc.min, 1000) * n; }
      }
      if (s.id === "col-colis") { if (k === "trajet") r.destination = trj(r.trajet).arrivee; if (["trajet", "destination", "type", "poids", "valeur"].includes(k)) r.montant = E.parcelPrice(r); }
      if (s.id === "tres-operations") {
        if (k === "nature") r.groupe = r.nature === "Transfert" ? "Transfert" : r.groupe === "Transfert" ? "Agence" : r.groupe;
        if (["nature", "groupe"].includes(k)) { const o = opts(s.fields.find(f => f.k === "operation"), r); if (!o.some(x => x[0] === r.operation)) r.operation = o.length ? o[0][0] : ""; k = "operation"; }
        if (k === "operation") { const t = db.typeops.find(x => x.libelle === r.operation); if (t && t.montant && !r.montant) r.montant = t.montant; }
      }
      if (s.id === "conf-tarifs" && k === "trajet") { const t = trj(r.trajet); r.depart = t.depart; r.arrivee = t.arrivee; }
    },
    validate(s, r, errs, keys) {
      const has = k => keys.includes(k);
      if (s.id === "voy-voyages") {
        if (has("vehicule") && r.vehicule) { const v = veh(r.vehicule); const d = vehDocIssue(r.vehicule); if (v && v.statut !== "En service") errs.vehicule = "Véhicule hors service"; else if (d.length) errs.vehicule = "Document expiré : " + d.join(", "); else { const dep = r.dateDepart + " " + r.heureDepart, arr = (r.dateArrivee || r.dateDepart) + " " + (r.heureArrivee || r.heureDepart); const c = db.voyages.find(x => x.id !== r.id && x.vehicule === r.vehicule && !["Annulé", "Arrivé"].includes(x.statut) && x.depart < arr && x.arrivee > dep); if (c) errs.vehicule = "Déjà affecté au voyage " + c.numero + " (" + c.heure + ")"; } }
        if (has("enVente") && +r.enVente > charte(r.charte).sieges - (+r.bloquees || 0)) errs.enVente = "Maximum " + (charte(r.charte).sieges - (+r.bloquees || 0)) + " places";
        if (has("dateArrivee") && r.dateArrivee && (r.dateArrivee + r.heureArrivee) <= (r.dateDepart + r.heureDepart)) errs.dateArrivee = "L'arrivée doit suivre le départ";
      }
      if (s.id === "conf-trajets" && has("arrivee") && r.depart === r.arrivee) errs.arrivee = "La station d'arrivée doit différer du départ";
      if (s.id === "conf-trajets" && has("escales") && (r.escales || []).some(x => x === r.depart || x === r.arrivee)) errs.escales = "Une escale ne peut pas être le départ ou l'arrivée";
      if (s.id === "conf-types-colis" && has("max") && +r.min > +r.max) errs.max = "Le maximum doit être ≥ au minimum";
      if (s.id === "conf-tarifs" && has("tarif") && r.actif === "Oui" && db.tarifs.some(t => t.id !== r.id && t.actif === "Oui" && t.trajet === r.trajet && t.arrivee === r.arrivee && t.categorie === r.categorie && t.typeVoyage === r.typeVoyage)) errs.tarif = "Un tarif actif existe déjà pour cette combinaison";
      if (s.id === "conf-documents" && has("expire") && r.expire && r.delivre && r.expire <= r.delivre) errs.expire = "L'expiration doit suivre la délivrance";
      if (s.id === "conf-pannes" && has("depannage") && r.depannage && r.depannage < r.diagnostic) errs.depannage = "Le dépannage ne peut précéder le diagnostic";
      if (s.id === "voy-planification" && has("jours") && !(r.jours || []).length) errs.jours = "Choisissez au moins un jour";
      if (s.id === "conf-personnels" && has("permis") && r.poste === "Chauffeur" && !r.permis) errs.permis = "Permis obligatoire pour un chauffeur";
      if (s.id === "bil-fidelite" && has("telephone") && db.clients.some(c => c.id !== r.id && c.telephone === r.telephone)) errs.telephone = "Ce numéro est déjà enregistré";
      if (["bag-bagages", "col-colis"].includes(s.id) && has("montant")) { const tc = db.typescolis.find(t => t.code === (s.id === "col-colis" ? r.type : r.typeBagage)); if (tc && +r.montant > tc.max) errs.montant = "Maximum " + money(tc.max) + " XAF pour ce type"; if (tc && s.id === "col-colis" && +r.montant < tc.min) errs.montant = "Minimum " + money(tc.min) + " XAF pour ce type"; }
      if (["bag-bagages", "col-colis"].includes(s.id) && has("caisse") && !["Gratuit", "Payé à l'arrivée"].includes(r.mode) && +r.montant > 0 && !openSess(r.caisse)) errs.caisse = "Aucune session ouverte sur cette caisse";
      if (s.id === "tres-operations" && has("contrepartie") && r.nature === "Transfert" && (!r.contrepartie || r.contrepartie === r.tresor)) errs.contrepartie = "Choisissez une trésorerie différente";
      if (s.id === "com-predefinis" && has("message")) { const bad = (String(r.message).match(/\{(\w+)\}/g) || []).filter(x => !["{client}", "{ticket}", "{destination}", "{date}", "{heure}", "{siege}", "{voyage}", "{destinataire}", "{agence}", "{minutes}"].includes(x)); if (bad.length) errs.message = "Variable inconnue : " + bad.join(", "); }
    },
    sample(s, r) {
      const nm = pick(NOMS) + " " + pick(PREN);
      if (s.id === "bag-bagages") Object.assign(r, { expediteur: r.expediteur || nm, telephone: r.telephone || tel(), description: r.description || "Valise rouge à roulettes" });
      if (s.id === "col-colis") Object.assign(r, { expediteur: r.expediteur || nm, telExpediteur: r.telExpediteur || tel(), destinataire: r.destinataire || pick(NOMS) + " " + pick(PREN), telDestinataire: r.telDestinataire || tel(), description: r.description || "Carton de documents", contenu: r.contenu || "Dossiers scolaires" });
      if (s.id === "conf-personnels") Object.assign(r, { nom: r.nom || "MEKONGO Hervé", telephone: r.telephone || tel(), permis: r.permis || "D-482913" });
      if (s.id === "bil-fidelite") Object.assign(r, { nom: r.nom || nm.toUpperCase(), telephone: r.telephone || tel() });
      if (s.id === "conf-vehicules") Object.assign(r, { immat: r.immat || "LT " + btw(100, 999) + " NB", nom: r.nom || "Car Yutong", marque: r.marque || "Yutong ZK6122" });
      if (s.id === "tres-operations") Object.assign(r, { libelle: r.libelle || "Achat de produits d'entretien", montant: r.montant || 18500 });
      if (s.id === "com-predefinis") Object.assign(r, { message: r.message === "Exemple" || !r.message ? "Bonjour {client}, rappel : départ à {heure} pour {destination}." : r.message });
      if (s.id === "conf-documents") Object.assign(r, { expire: dayIso(365), numero: r.numero || "AS-" + btw(100000, 999999) });
      if (s.id === "tres-demandes") Object.assign(r, { objet: r.objet || "Manquant de caisse de 2 500 XAF", caisse: r.caisse || "GUICHET37" });
    },
    afterSave(s, r, isNew) {
      const P = db.params;
      if (s.id === "voy-voyages") {
        r.depart = r.dateDepart + " " + r.heureDepart; r.arrivee = (r.dateArrivee || r.dateDepart) + " " + (r.heureArrivee || r.heureDepart); r.heure = r.heureDepart;
        if (isNew) { const ch = charte(r.charte); Object.assign(r, { numero: fmtNo(P.fmtVoy, ++P.dernierVoy, P.tailleVoy), layout: ch.layout.slice(), sieges: ch.sieges, statut: "En attente" }); if (r.fraisRoute === "Automatique") db.operations.unshift(...mkRoadOps(Object.assign({}, r, { caisseFrais: r.caisseFrais }), "Brouillon")); }
        else tripTickets(r).forEach(t => t.depart = r.depart);
      }
      if (s.id === "bag-bagages" && isNew) Object.assign(r, { ticket: fmtNo(P.fmtBag, ++P.dernierBag, P.tailleBag), saisie: TODAY, session: (openSess(r.caisse) || {}).numero || "", statut: "Enregistré" });
      if (s.id === "col-colis" && isNew) { Object.assign(r, { ticket: fmtNo(P.fmtCol, ++P.dernierCol, P.tailleCol), saisie: TODAY, session: r.mode === "Payé à l'arrivée" ? "" : (openSess(r.caisse) || {}).numero || "", statut: "Enregistré", voyage: "", recus: 0, perdus: 0, endommages: 0 }); smsAuto("Nouveau colis", r.expediteur, r.telExpediteur, { ticket: r.ticket, destinataire: r.destinataire }); }
      if (s.id === "tres-operations" && isNew) r.statut = "Brouillon";
      if (s.id === "conf-documents") r._st = docState(r);
      if (s.id === "conf-plans" && isNew && !(r.layout || []).length) { r.layout = charte("BUS14").layout.slice(); r.sieges = 14; }
      if (s.id === "bil-fidelite" && isNew) { r.code = fmtNo(P.fmtCli, ++P.dernierCli, P.tailleCli); r.points = 0; r.dateCadeau = ""; }
      if (s.id === "tres-demandes" && isNew) { r.statut = "En attente"; r.session = r.session || (openSess(r.caisse) || {}).numero || ""; }
    }
  };
  function smsAuto(event, nom, phone, vars) {
    if (db.params.smsAuto !== "Oui") return;
    const t = db.smsPredefinis.find(x => x.auto === event && x.statut === "Actif"); if (!t) return;
    const msg = t.message.replace(/\{(\w+)\}/g, (m, k) => vars[k] != null ? vars[k] : k === "client" || k === "destinataire" ? nom : m);
    db.smsHistorique.unshift({ id: uid("sm"), date: TODAY + " " + new Date().toTimeString().slice(0, 5), nom, telephone: phone, message: msg, sms: Math.ceil(msg.length / 153), auto: "Oui", statut: "En file" }); db.smsSolde -= Math.ceil(msg.length / 153);
  }
  const ADD_ICONS = { bus: "M5 17V6a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v11M5 17h14M5 11h14M7 17v3M17 17v3M8 14h.01M16 14h.01", ticket: "M3 8a2 2 0 0 0 0 4v0a2 2 0 0 1 0 4v2h18v-2a2 2 0 0 1 0-4 2 2 0 0 0 0-4V6H3zM14 6v12", case: "M4 8h16v11H4zM9 8V5h6v3M9 12h6", box: "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10", chart: "M4 20V10M10 20V4M16 20v-7M22 20H2", mail: "M4 6h16v12H4zM4 7l8 6 8-6", swap: "M7 4L3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7", gift: "M4 11h16v9H4zM3 7h18v4H3zM12 7v13M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0", send: "M22 2L11 13M22 2l-7 20-4-9-9-4z", shield: "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z", wheel: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3.5 10h5.6M14.9 10h5.6M12 15v6", door: "M6 3h12v18H6zM14 12h.01", map: "M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14", phone: "M6 3h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 4 5a2 2 0 0 1 2-2z" }; Object.assign(P, ADD_ICONS);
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
      case "fill": { const n = E.sold(r).length, c = Math.max(1, +r.enVente || 0); return `<td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:70px"><i style="width:${Math.min(100, Math.round(n / c * 100))}%"></i></div><span class="tiny num">${n}/${r.enVente}</span></div></td>`; }
      case "points": { const mx = db.params.pointsMax; return `<td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:70px"><i style="width:${Math.min(100, Math.round(v / mx * 100))}%"></i></div><span class="tiny num">${v}${v >= mx ? " · cadeau" : ""}</span></div></td>`; }
      case "gap": return `<td class="r num">${!v ? "—" : (v > 0 ? "+" : "−") + money(Math.abs(v))}</td>`;
      case "progress": return `<td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:70px"><i style="width:${Math.round(v * 100)}%"></i></div><span class="tiny num">${Math.round(v * 100)} %</span></div></td>`;
      case "person": { const p = person(r.matricule) || {}; const c = contractOf(r.matricule); return `<td><div class="pname"><span class="avatar">${initials((p.nom || "") + " " + (p.prenom || ""))}</span><div><b>${esc(p.nom ? p.nom + " " + p.prenom : r.nom || r.matricule)}</b><span>${esc(c ? posteL(c.poste) : "")}</span></div></div></td>`; }
      default: return `<td class="${col.wrap ? "wrap" : ""}">${esc(v === "" || v == null ? "—" : v)}</td>`;
    }
  };
  const rowLabel = (s, r) => r.ticket || r.numero || r.piece || r.immat || r.libelle || r.designation || r.nom || (r.trajet ? r.trajet + " · " + (r.debut || r.arrivee || "") : "") || r.libelle || r.nom || r.intitule || r.motif || r.code || r.typeDepense || "Enregistrement";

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
      <div class="side-mod"><span>Module</span><b>G-Booking · Transport</b></div>
      <button class="side-search" id="b-pal" title="Rechercher (⌘K)">${ic("search")}<span>Rechercher</span><kbd class="kbd">⌘K</kbd></button>
      <nav class="side-nav" aria-label="Menus">${MENUS.map(m => {
        const subs = SCREENS.filter(x => x.menu === m.id && !x.hidden), single = subs.length === 1, on = m.id === s.menu, exp = !!SB.exp[m.id];
        return `<div class="sg ${on ? "on" : ""} ${exp ? "exp" : ""}"><button class="sg-h ${single && on ? "cur" : ""}" ${single ? `data-go="${subs[0].id}"` : `data-exp="${m.id}" aria-expanded="${exp}"`} title="${esc(m.label)}">${ic(MENU_IC[m.id])}<span>${esc(m.label)}</span>${m.id === "voy" ? `<em class="badge num" title="Départs du jour">${db.voyages.filter(v => v.dateDepart === TODAY && v.statut !== "Annulé").length}</em>` : ""}${single ? "" : `<i class="sg-c">${ic("chev")}</i>`}</button>
        ${single ? "" : `<div class="sg-l"><div>${subs.map(x => `<button class="si ${x.id === curId ? "on" : ""}" data-go="${x.id}" ${x.id === curId ? 'aria-current="page"' : ""}>${esc(x.title)}</button>`).join("")}</div></div>`}</div>`;
      }).join("")}</nav>
      <div class="side-foot"><span class="avatar">AD</span><div class="sf-t"><b>Admin</b><span>Chef de gare · Bertoua</span></div><button class="icon-btn" id="b-mini" title="${SB.mini ? "Déployer" : "Réduire"} la barre latérale" aria-label="Réduire la barre latérale">${ic(SB.mini ? "dright" : "dleft")}</button></div>`;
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
    const R = { dashboard, settings, control, sale, lookup, ship, receive, till, sms, smsaccount, report }[s.kind] || crud;
    main.innerHTML = `<div class="page">${s.kind !== "dashboard" ? header(s) : ""}<div id="body"></div></div>`;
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


  /* ---------------- shared widgets ---------------- */
  function seatMap(v, o) {
    o = o || {}; const occ = {}; sold(v).forEach(t => occ[t.siege] = t);
    const blocked = new Set(Array.from({ length: +v.bloquees || 0 }, (_, i) => v.sieges - i));
    const rows = (v.layout || charte(v.charte).layout).map(r => r.split("|"));
    const w = Math.max(...rows.map(r => r.length));
    return `<div class="seatmap ${o.small ? "sm" : ""}" style="grid-template-columns:repeat(${w},var(--seat))" role="grid" aria-label="Plan de salle">${rows.map(r => r.concat(Array(w - r.length).fill("")).map(c => {
      if (c === "C") return `<span class="seat drv" title="Chauffeur">${ic("wheel")}</span>`;
      if (c === "P") return `<span class="seat door" title="Porte">${ic("door")}</span>`;
      if (!/^\d+$/.test(c)) return `<span class="seat gap"></span>`;
      const n = +c, t = occ[n], b = blocked.has(n), sel = o.sel === n;
      const cls = sel ? "sel" : b ? "blk" : t ? (t.statut === "Réservé" ? "res" : "sold") : "free";
      return `<button type="button" class="seat ${cls}" data-seat="${n}" ${(t || b) && !o.all ? "disabled" : ""} title="Siège ${n}${t ? " · " + esc(t.client) + " · " + t.statut : b ? " · bloqué" : " · libre"}" aria-label="Siège ${n}${t ? " occupé" : ""}">${n}</button>`;
    }).join("")).join("")}</div>`;
  }
  const seatLegend = `<div class="legend" style="margin-top:12px"><span><i class="lg free"></i>Libre</span><span><i class="lg sel"></i>Choisi</span><span><i class="lg sold"></i>Vendu</span><span><i class="lg res"></i>Réservé</span><span><i class="lg blk"></i>Bloqué</span></div>`;
  function qr(str) { let h = 0; for (const c of String(str)) h = (h * 31 + c.charCodeAt(0)) >>> 0; const n = 21, cells = []; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const f = (x < 7 && y < 7) || (x > 13 && y < 7) || (x < 7 && y > 13); let on; if (f) { const fx = x > 13 ? x - 14 : x, fy = y > 13 ? y - 14 : y; on = fx === 0 || fx === 6 || fy === 0 || fy === 6 || (fx > 1 && fx < 5 && fy > 1 && fy < 5); } else { h = (h * 1103515245 + 12345) >>> 0; on = (h >> 16) & 1; } if (on) cells.push(`<rect x="${x}" y="${y}" width="1" height="1"/>`); } return `<svg viewBox="-1 -1 23 23" width="96" height="96" role="img" aria-label="QR code"><rect x="-1" y="-1" width="23" height="23" fill="#fff"/><g fill="#111">${cells.join("")}</g></svg>`; }
  const ticketHtml = t => { const v = tripOf(t.voyage) || {}; return `<div class="tkt"><div class="tkt-h"><div><b>${esc(db.company.nom)}</b><span>NIU ${esc(db.company.niu)} · ${esc(db.company.telephone)}</span></div><div class="tkt-no">${esc(t.ticket)}</div></div>
    <div class="tkt-route"><div><span>De</span><b>${esc(stS(trj(t.trajet).depart))}</b></div><div class="tkt-ar">→</div><div><span>À</span><b>${esc(stS(t.destination))}</b></div></div>
    <div class="tkt-grid"><div><span>Date</span><b>${fdate(t.depart.slice(0, 10))}</b></div><div><span>Départ</span><b>${t.depart.slice(11)}</b></div><div><span>Siège</span><b>${t.siege}</b></div><div><span>Classe</span><b>${esc(t.categorie === "VIP" ? "VIP" : "Classique")}</b></div><div><span>Voyage</span><b>${esc(t.voyage)}</b></div><div><span>Véhicule</span><b>${esc(v.vehicule || "—")}</b></div></div>
    <div class="tkt-p"><div><span>Voyageur</span><b>${esc(t.client)}</b><span>${esc(t.typePiece)} ${esc(t.piece || "")} · ${esc(t.telephone)}</span></div>${qr(t.ticket)}</div>
    <div class="tkt-f"><div><span>${esc(t.typeVoyage)} · ${esc(t.mode)}</span><b>${money(t.montant)} XAF</b></div><div style="text-align:right"><span>Caisse ${esc(t.caisse)} · ${esc(t.session || "—")}</span><span>${t.statut === "Réservé" ? "Réservation · reste " + money(t.montant - t.avance) + " XAF" : "Payé"}</span></div></div>
    <p class="tkt-c">Présentez-vous 30 minutes avant le départ. Billet nominatif, valable uniquement pour le voyage indiqué. Franchise bagage ${db.params.bagageGratuitKg} kg.</p></div>`; };
  const pickTrip = (filter, label) => new Promise(res => { const xs = db.voyages.filter(filter); if (!xs.length) { E.alert({ title: "Aucun voyage disponible", text: "Aucun voyage ne correspond (même trajet, en attente, places libres).", ok: "Compris", cancel: "" }); return res(null); } E.alert({ title: label, text: "", select: { label: "Voyage", options: xs.map(v => `${v.numero} · ${fdate(v.dateDepart)} ${v.heure} · ${v.categorie} · ${v.enVente - sold(v).length} libre(s)`) }, ok: "Choisir" }).then(x => res(x ? xs.find(v => x.startsWith(v.numero + " ")) : null)); });
  const freeSeats = v => { const occ = new Set(sold(v).map(t => t.siege)); return Array.from({ length: v.sieges - (+v.bloquees || 0) }, (_, i) => i + 1).filter(n => !occ.has(n)); };
  E.freeSeats = freeSeats;
  const refresh = s => { if (E.cur === s && s.coll) table(s); else render(); };

  const RUN = {
    attach: (s, r) => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Pièce jointe</div><h2 class="sh-t">Joindre un document</h2><div class="sh-s">${esc(rowLabel(s, r))}</div></div></div><div class="sh-b"><label class="rep-empty" style="min-height:160px;cursor:pointer" for="up"><div>${ic("clip")}<div style="margin-top:8px"><b>Déposez un fichier</b><br><span class="tiny">PDF, JPG, PNG · 10 Mo max</span></div></div></label><input type="file" id="up" hidden></div><div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">Joindre</button></div></div>`); $("#c", m).onclick = m._close; $("#up", m).onchange = e => { const f = e.target.files[0]; if (f) $("label.rep-empty b", m).textContent = f.name; }; $("#o", m).onclick = () => { const n = ($("#up", m).files[0] || {}).name || "justificatif.pdf"; r.pj = n; log(r, "Pièce jointe : " + n); m._close(); E.toast("Document joint", "clip"); if (E.cur === s && s.coll && r.id) table(s, r.id); }; },
    attachReceipt: (s, r) => RUN.attach(s, r),
    seatEditor: (s, c) => {
      let M = (c.layout || []).map(r => r.split("|").map(x => /^\d+$/.test(x) ? "S" : x === "C" ? "C" : x === "P" ? "P" : x === "_" ? "_" : "."));
      if (!M.length) M = [["C", "_", "_", "P"], ["S", "S", "_", "S"]];
      const NEXT = { S: "_", _: "C", C: "P", P: ".", ".": "S" };
      const m = openModal(`<div class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Plan de bus · ${esc(c.code)}</div><h2 class="sh-t">${esc(c.libelle)}</h2><div class="sh-s" id="se-n"></div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="sh-b"><div class="se-tools"><button class="btn btn-s btn-sm" data-se="r+">${ic("plus")}Rangée</button><button class="btn btn-s btn-sm" data-se="r-">Retirer une rangée</button><button class="btn btn-s btn-sm" data-se="c+">${ic("plus")}Colonne</button><button class="btn btn-s btn-sm" data-se="c-">Retirer une colonne</button></div><p class="tiny" style="margin:10px 0 14px">Cliquez une case : siège → allée → chauffeur → porte → vide. Les sièges sont renumérotés automatiquement, de l'avant vers l'arrière.</p><div style="display:flex;justify-content:center"><div id="se-g"></div></div></div>
        <div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("check")}Enregistrer le plan</button></div></div>`);
      const toLayout = () => { let n = 0; return M.map(r => r.map(x => x === "S" ? String(++n) : x === "." ? "." : x).join("|")); };
      const paint = () => { const L = toLayout(); const fake = { layout: L, sieges: 0, bloquees: 0, numero: "_" }; $("#se-g", m).innerHTML = seatMap(fake, { all: true }).replace(/<span class="seat gap"><\/span>/g, '<button type="button" class="seat gap edit"></button>'); $("#se-n", m).textContent = L.join("|").split("|").filter(x => /^\d+$/.test(x)).length + " sièges · " + M.length + " rangées"; let k = 0; $$("#se-g .seat", m).forEach(el => { const i = Math.floor(k / M[0].length), j = k % M[0].length; k++; el.style.cursor = "pointer"; el.onclick = () => { M[i][j] = NEXT[M[i][j]]; paint(); }; }); };
      paint();
      $$("[data-se]", m).forEach(b => b.onclick = () => { const a = b.dataset.se, w = M[0].length; if (a === "r+") M.push(Array(w).fill("S")); if (a === "r-" && M.length > 1) M.pop(); if (a === "c+") M.forEach(r => r.push("S")); if (a === "c-" && w > 2) M.forEach(r => r.pop()); paint(); });
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { const L = toLayout(), n = L.join("|").split("|").filter(x => /^\d+$/.test(x)).length; if (!n) return E.toast("Le plan doit contenir au moins un siège", "x"); c.layout = L; c.sieges = n; log(c, "Plan redessiné · " + n + " sièges"); m._close(); E.toast("Plan enregistré · " + n + " sièges", "grid"); if (E.cur === s) table(s, c.id); };
    },
    partnerStatement: (s, p) => {
      const vs = db.vehicules.filter(v => v.partenaire === p.code).map(v => v.immat);
      const trips = db.voyages.filter(v => vs.includes(v.vehicule) && v.statut === "Arrivé").map(v => ({ v, L: E.tripLedger(v) }));
      const T = k => trips.reduce((a, x) => a + x.L[k], 0);
      paper(`<div class="ph2"><div><h2>Relevé partenaire</h2><div style="color:#666">${esc(p.libelle)} · ${esc(p.code)} · ${vs.length} véhicule(s)</div></div><div style="text-align:right;color:#666">Taux retenu ${p.tauxRetenu} %<br>Solde ${money(p.solde)} XAF</div></div><table><thead><tr><th>Date</th><th>Voyage</th><th>Véhicule</th><th class="r">Recette brute</th><th class="r">Commission</th><th class="r">Frais de route</th><th class="r">Net partenaire</th></tr></thead><tbody>${trips.map(({ v, L }) => `<tr><td>${fdate(v.dateDepart)}</td><td>${esc(v.numero)}</td><td>${esc(v.vehicule)}</td><td class="r">${money(L.brut)}</td><td class="r">${money(L.commission)}</td><td class="r">${money(L.frais)}</td><td class="r">${money(L.netPart)}</td></tr>`).join("") || '<tr><td colspan="7">Aucun voyage terminé</td></tr>'}</tbody><tfoot><tr><td colspan="3">Total</td><td class="r">${money(T("brut"))}</td><td class="r">${money(T("commission"))}</td><td class="r">${money(T("frais"))}</td><td class="r">${money(T("netPart"))}</td></tr></tfoot></table>`, "Relevé · " + p.code);
    },
    generateTrips: () => {
      const m = openModal(`<form class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Planification</div><h2 class="sh-t">Générer les voyages</h2><div class="sh-s">À partir de la grille horaire hebdomadaire</div></div></div><div class="sh-b"><div class="fg">
        <div class="f s6"><label for="g-t">Trajet</label><select class="in" id="g-t"><option value="">Tous les trajets</option>${db.trajets.map(t => `<option value="${t.code}">${esc(t.code + " · " + t.libelle)}</option>`).join("")}</select></div>
        <div class="f s3"><label for="g-c">Catégorie</label><select class="in" id="g-c"><option value="">Toutes</option>${db.categories.map(c => `<option value="${c.code}">${esc(c.libelle)}</option>`).join("")}</select></div>
        <div class="f s3"><label for="g-m">Statut</label><select class="in" id="g-m"><option>Automatique</option><option>Manuel</option></select></div>
        <div class="f s3"><label for="g-d">Date début</label><input class="in" type="date" id="g-d" value="${dayIso(3)}"></div><div class="f s3"><label for="g-f">Date fin</label><input class="in" type="date" id="g-f" value="${dayIso(9)}"></div>
        <div class="fcalc" id="g-p" style="grid-column:1/-1"></div></div></div>
        <div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("bolt")}Générer</button></div></form>`);
      const plan = () => { const t = $("#g-t", m).value, c = $("#g-c", m).value, d = $("#g-d", m).value, f = $("#g-f", m).value; const out = []; let skip = 0; if (!d || !f || f < d) return { out, skip, err: "La date de fin doit suivre la date de début" }; for (let iso = d; iso <= f; iso = new Date(Date.parse(iso + "T00:00:00Z") + 864e5).toISOString().slice(0, 10)) { const j = jourOf(iso); db.planning.filter(p => p.statut === "Actif" && p.jours.includes(j) && (!t || p.trajet === t) && (!c || p.categorie === c)).forEach(p => { if (db.voyages.some(v => v.trajet === p.trajet && v.categorie === p.categorie && v.depart === iso + " " + p.debut)) skip++; else out.push([p, iso]); }); if (out.length > 400) break; } return { out, skip }; };
      const prev = () => { const p = plan(); $("#g-p", m).innerHTML = p.err ? `<span>${esc(p.err)}</span>` : `<span>Voyages à créer <b>${p.out.length}</b></span><span>Déjà existants (ignorés) <b>${p.skip}</b></span>`; };
      $$("select,input", m).forEach(i => i.onchange = prev); prev();
      $("#c", m).onclick = m._close;
      $("form", m).onsubmit = e => { e.preventDefault(); const p = plan(); if (p.err || !p.out.length) return E.toast(p.err || "Aucun voyage à créer", "x"); const mode = $("#g-m", m).value; p.out.forEach(([slot, iso]) => { const v = mkTrip(slot, iso, slot.vehicule); v.statutMode = mode; v.numero = fmtNo(db.params.fmtVoy, ++db.params.dernierVoy, db.params.tailleVoy); log(v, "Généré depuis la planification"); db.voyages.push(v); }); m._close(); E.toast(p.out.length + " voyage(s) générés", "bolt"); V("voy-voyages").filter = "En attente"; go("voy-voyages"); };
    },
    tripLedger: (s, v) => {
      const L = E.tripLedger(v), pa = (veh(v.vehicule) || {}).partenaire;
      paper(`<div class="ph2"><div><h2>Bilan du voyage</h2><div style="color:#666">${esc(v.numero)} · ${esc(trj(v.trajet).libelle)} · ${fdate(v.dateDepart)} ${v.heure} · ${esc(v.vehicule || "sans véhicule")}</div></div><div style="text-align:right;color:#666">${esc(v.statut)}<br>${sold(v).length} / ${v.enVente} places</div></div>
        <div class="meta"><div><span>Billets</span>${money(L.billets)}</div><div><span>Bagages</span>${money(L.bagages)}</div><div><span>Colis</span>${money(L.colis)}</div><div><span>Autres recettes</span>${money(L.autres)}</div><div><span>Recette brute</span>${money(L.brut)}</div><div><span>Frais de route</span>${money(L.frais)}</div></div>
        <table><thead><tr><th>Pièce</th><th>Opération</th><th>Trésorerie</th><th>Statut</th><th class="r">Montant</th></tr></thead><tbody>${L.ops.map(o => `<tr><td>${esc(o.piece)}</td><td>${esc(o.operation)}</td><td>${esc(o.tresor)}</td><td>${esc(o.statut)}</td><td class="r">${o.nature === "Dépense" ? "−" : "+"}${money(o.montant)}</td></tr>`).join("") || '<tr><td colspan="5">Aucune opération</td></tr>'}</tbody></table>
        <table style="margin-top:16px"><tbody><tr><td>Propriétaire</td><td class="r">${esc(pa ? (db.partenaires.find(p => p.code === pa) || {}).libelle : "—")}</td></tr>${L.rate ? `<tr><td>Commission compagnie (${L.rate} %)</td><td class="r">${money(L.commission)}</td></tr><tr><td><b>Net à reverser au partenaire</b></td><td class="r"><b>${money(L.netPart)}</b></td></tr>` : `<tr><td><b>Résultat du voyage (flotte propre)</b></td><td class="r"><b>${money(L.brut - L.frais)}</b></td></tr>`}</tbody></table>`, "Bilan · " + v.numero);
    },
    manifest: (s, v) => { const xs = sold(v).sort((a, b) => a.siege - b.siege); paper(`<div class="ph2"><div><h2>Manifeste passagers</h2><div style="color:#666">${esc(v.numero)} · ${esc(trj(v.trajet).libelle)} · ${fdate(v.dateDepart)} ${v.heure}</div></div><div style="text-align:right;color:#666">Véhicule ${esc(v.vehicule || "—")}<br>Équipage : ${esc((v.personnels || []).join(", ") || "—")}</div></div><table><thead><tr><th>Siège</th><th>Billet</th><th>Voyageur</th><th>Pièce</th><th>Téléphone</th><th>Destination</th><th>Statut</th></tr></thead><tbody>${xs.map(t => `<tr><td>${t.siege}</td><td>${esc(t.ticket)}</td><td>${esc(t.client)}</td><td>${esc(t.typePiece + " " + t.piece)}</td><td>${esc(t.telephone)}</td><td>${esc(stS(t.destination))}</td><td>${esc(t.statut)}</td></tr>`).join("") || '<tr><td colspan="7">Aucun passager</td></tr>'}</tbody></table><p style="color:#666;margin-top:12px">${xs.length} passager(s) · document à remettre au contrôle routier.</p>`, "Manifeste · " + v.numero); },
    tripSeats: (s, v) => { const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Plan de salle</div><h2 class="sh-t">${esc(v.numero)} · ${v.heure}</h2><div class="sh-s">${esc(trj(v.trajet).libelle)} · ${sold(v).length} / ${v.enVente} places</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b" style="display:flex;flex-direction:column;align-items:center">${seatMap(v, { all: true })}${seatLegend}</div></div>`); $("#x", m).onclick = m._close; $$("[data-seat]", m).forEach(b => b.onclick = () => { const t = sold(v).find(x => x.siege === +b.dataset.seat); if (t) { m._close(); detail(byId["bil-billets"], t); } }); },
    transfer: async (s, v) => {
      if (!["En attente", "En retard", "Suspendu", "Démarré"].includes(v.statut)) return E.alert({ title: "Transbordement impossible", text: "Seul un voyage non terminé peut être transbordé.", ok: "Compris", cancel: "" });
      const pax = sold(v).filter(t => t.statut !== "Non-partant"); if (!pax.length) return E.toast("Aucun passager à transborder", "x");
      const tgt = await pickTrip(x => x !== v && x.trajet === v.trajet && ["En attente", "En retard"].includes(x.statut) && freeSeats(x).length > 0, "Voyage de destination"); if (!tgt) return;
      const m = openModal(`<div class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Transbordement</div><h2 class="sh-t">${esc(v.numero)} → ${esc(tgt.numero)}</h2><div class="sh-s">${freeSeats(tgt).length} place(s) libre(s) sur ${esc(tgt.vehicule || "le voyage cible")} · ${fdate(tgt.dateDepart)} ${tgt.heure}</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
        <div class="sh-b"><div class="tb" style="padding:0 0 10px"><label class="tg"><span>Tout sélectionner</span><input type="checkbox" class="sw" id="tr-all"></label><div class="tb-sp"></div><label class="tg"><span>Déplacer aussi bagages et colis</span><input type="checkbox" class="sw" id="tr-bc" checked></label></div><div class="tw" style="max-height:360px;overflow:auto"><table class="t"><thead><tr><th class="ck"></th><th>Siège</th><th>Billet</th><th>Voyageur</th><th>Destination</th><th>Statut</th></tr></thead><tbody>${pax.map(t => `<tr><td class="ck"><input type="checkbox" class="ckb" data-tk="${t.id}" aria-label="Sélectionner"></td><td class="num">${t.siege}</td><td style="font-family:var(--mono);font-size:12.5px">${esc(t.ticket)}</td><td>${esc(t.client)}</td><td>${esc(stS(t.destination))}</td><td>${pill(t.statut, byId["bil-billets"].status.map)}</td></tr>`).join("")}</tbody></table></div></div>
        <div class="sh-f"><span class="tiny" id="tr-n">0 passager</span><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-p" id="o">${ic("swap")}Transborder</button></div></div>`);
      const cnt = () => { $("#tr-n", m).textContent = $$("[data-tk]:checked", m).length + " passager(s) sélectionné(s)"; };
      $$("[data-tk]", m).forEach(c => c.onchange = cnt); $("#tr-all", m).onchange = e => { $$("[data-tk]", m).forEach(c => c.checked = e.target.checked); cnt(); };
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      $("#o", m).onclick = () => { const ids = $$("[data-tk]:checked", m).map(c => c.dataset.tk); const free = freeSeats(tgt); if (!ids.length) return E.toast("Sélectionnez au moins un passager", "x"); if (ids.length > free.length) return E.toast("Seulement " + free.length + " place(s) libre(s)", "x"); ids.forEach((id, i) => { const t = db.reservations.find(x => x.id === id); log(t, `Transbordé de ${v.numero} (siège ${t.siege}) vers ${tgt.numero} (siège ${free[i]})`); Object.assign(t, { voyage: tgt.numero, depart: tgt.depart, siege: free[i] }); if ($("#tr-bc", m).checked) db.bagages.filter(b => b.ticketPassager === t.ticket).forEach(b => b.voyage = tgt.numero); }); if ($("#tr-bc", m).checked) db.colis.filter(c => c.voyage === v.numero && c.statut === "Expédié").forEach(c => { c.voyage = tgt.numero; log(c, "Transbordé vers " + tgt.numero); }); log(v, ids.length + " passager(s) transbordé(s) vers " + tgt.numero); log(tgt, ids.length + " passager(s) reçu(s) de " + v.numero); m._close(); E.toast(ids.length + " passager(s) transbordé(s)", "swap"); refresh(s); };
    },
    latecomers: (s, v) => {
      const xs = sold(v).filter(t => ["Payé", "Réservé"].includes(t.statut)); if (!xs.length) return E.alert({ title: "Aucun retardataire", text: "Tous les passagers de ce voyage sont embarqués ou déjà déclarés.", ok: "Compris", cancel: "" });
      const m = openModal(`<div class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Retardataires / non-partants</div><h2 class="sh-t">${esc(v.numero)} · ${v.heure}</h2><div class="sh-s">Passagers non embarqués</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="tw"><table class="t"><thead><tr><th class="ck"></th><th>Siège</th><th>Billet</th><th>Voyageur</th><th>Téléphone</th><th>Statut</th></tr></thead><tbody>${xs.map(t => `<tr><td class="ck"><input type="checkbox" class="ckb" data-tk="${t.id}" aria-label="Sélectionner"></td><td class="num">${t.siege}</td><td style="font-family:var(--mono);font-size:12.5px">${esc(t.ticket)}</td><td>${esc(t.client)}</td><td>${esc(t.telephone)}</td><td>${pill(t.statut, byId["bil-billets"].status.map)}</td></tr>`).join("")}</tbody></table></div><p class="tiny" style="margin-top:12px">« Mettre en retard » garde le siège et marque le billet (le voyageur est attendu). « Non-partant » libère le droit au voyage : le billet pourra être reporté ou remboursé.</p></div>
        <div class="sh-f"><div class="sp"></div><button class="btn btn-s" id="c">Annuler</button><button class="btn btn-o" id="lt">${ic("clock")}Mettre en retard</button><button class="btn btn-p" id="np">Déclarer non-partants</button></div></div>`);
      $("#x", m).onclick = $("#c", m).onclick = m._close;
      const act = np => { const ids = $$("[data-tk]:checked", m).map(c => c.dataset.tk); if (!ids.length) return E.toast("Sélectionnez au moins un passager", "x"); ids.forEach(id => { const t = db.reservations.find(x => x.id === id); if (np) { log(t, t.statut + " → Non-partant"); t.statut = "Non-partant"; } else { t.retard = "Oui"; log(t, "Marqué retardataire"); } }); m._close(); E.toast(ids.length + (np ? " non-partant(s) déclaré(s)" : " retardataire(s)"), "clock"); refresh(s); };
      $("#lt", m).onclick = () => act(false); $("#np", m).onclick = () => act(true);
    },
    releaseSeats: async (s, v) => { const xs = sold(v).filter(t => t.statut === "Réservé" && +t.avance < +t.montant); if (!xs.length) return E.alert({ title: "Rien à libérer", text: "Aucune réservation non payée sur ce voyage.", ok: "Compris", cancel: "" }); if (!await E.alert({ title: `Libérer ${xs.length} siège(s) ?`, text: `Les réservations non soldées (sièges ${xs.map(t => t.siege).join(", ")}) sont annulées. Les avances éventuelles restent à rembourser.`, ok: "Libérer" })) return; xs.forEach(t => { t.statut = "Annulé"; t.motifAnnulation = "Libération des sièges non payés"; log(t, "Réservé → Annulé · siège libéré"); }); E.toast(xs.length + " siège(s) libéré(s)", "unlock"); refresh(s); },
    tripTickets: (s, v) => { V("bil-billets").q = v.numero; V("bil-billets").filter = ""; go("bil-billets"); },
    printTicket: (s, t) => paper(ticketHtml(t), "Billet · " + t.ticket),
    changeTrip: async (s, t) => { const v = tripOf(t.voyage); if (v && !["En attente", "En retard"].includes(v.statut)) return E.alert({ title: "Changement impossible", text: "Le voyage est " + v.statut.toLowerCase() + ". Un billet ne peut être changé qu'avant le départ.", ok: "Compris", cancel: "" }); if (!LIVE.includes(t.statut) || t.statut === "Embarqué") return E.toast("Billet " + t.statut.toLowerCase() + " : changement impossible", "x"); const tgt = await pickTrip(x => x.numero !== t.voyage && x.trajet === t.trajet && x.categorie === t.categorie && ["En attente", "En retard"].includes(x.statut) && freeSeats(x).length > 0, "Nouveau voyage"); if (!tgt) return; const seat = freeSeats(tgt)[0]; log(t, `Changé de ${t.voyage} vers ${tgt.numero} · siège ${seat}`); Object.assign(t, { voyage: tgt.numero, depart: tgt.depart, siege: seat, statut: t.statut === "Non-partant" ? "Payé" : t.statut }); E.toast("Billet reporté sur " + tgt.numero + " · siège " + seat, "swap"); refresh(s); },
    giveGift: async (s, c) => { const P = db.params; if (c.points < P.pointsMax) return E.alert({ title: "Pas encore", text: `${c.nom} a ${c.points} point(s) sur ${P.pointsMax} requis.`, ok: "Compris", cancel: "" }); if (!await E.alert({ title: "Offrir le cadeau ?", text: `${P.cadeau}. ${P.pointsMax} points seront déduits.`, ok: "Offrir" })) return; c.points -= P.pointsMax; c.dateCadeau = TODAY; log(c, "Cadeau offert · −" + P.pointsMax + " points"); E.toast("Cadeau enregistré · vendez le billet en mode Gratuit", "gift"); refresh(s); },
    resetPoints: async (s, c) => { const m = await E.alert({ title: "Réinitialiser les points ?", text: `${c.nom} · ${c.points} point(s).`, input: "Motif", ok: "Réinitialiser" }); if (!m) return; log(c, "Points remis à zéro (" + c.points + ") · " + m); c.points = 0; E.toast("Points réinitialisés", "refresh"); refresh(s); },
    clientTrips: (s, c) => { const xs = db.reservations.filter(t => t.telephone === c.telephone); paper(`<div class="ph2"><div><h2>Historique des voyages</h2><div style="color:#666">${esc(c.nom)} · ${esc(c.code)} · ${esc(c.telephone)}</div></div><div style="text-align:right;color:#666">${c.points} point(s)</div></div><table><thead><tr><th>Billet</th><th>Départ</th><th>Trajet</th><th>Destination</th><th>Statut</th><th class="r">Montant</th></tr></thead><tbody>${xs.map(t => `<tr><td>${esc(t.ticket)}</td><td>${fdt(t.depart)}</td><td>${esc(t.trajet)}</td><td>${esc(stS(t.destination))}</td><td>${esc(t.statut)}</td><td class="r">${money(t.montant)}</td></tr>`).join("") || '<tr><td colspan="6">Aucun voyage</td></tr>'}</tbody></table>`, "Historique · " + c.nom); },
    bagLabel: (s, b) => paper(`<div class="tkt" style="max-width:360px"><div class="tkt-h"><div><b>${esc(db.company.sigle)} · Bagage</b><span>${esc(b.description)}</span></div><div class="tkt-no">${esc(b.ticket)}</div></div><div class="tkt-route"><div><span>Voyage</span><b>${esc(b.voyage)}</b></div><div class="tkt-ar">→</div><div><span>À</span><b>${esc(stS((tripOf(b.voyage) ? trj(tripOf(b.voyage).trajet) : {}).arrivee))}</b></div></div><div class="tkt-p"><div><span>Propriétaire</span><b>${esc(b.expediteur)}</b><span>${esc(b.telephone)} · ${b.nombre} colis · billet ${esc(b.ticketPassager || "—")}</span></div>${qr(b.ticket)}</div></div>`, "Étiquette · " + b.ticket),
    parcelReceipt: (s, c) => paper(`<div class="tkt"><div class="tkt-h"><div><b>${esc(db.company.nom)} · Messagerie</b><span>Reçu d'expédition</span></div><div class="tkt-no">${esc(c.ticket)}</div></div><div class="tkt-route"><div><span>De</span><b>${esc(stS(trj(c.trajet).depart))}</b></div><div class="tkt-ar">→</div><div><span>À</span><b>${esc(stS(c.destination))}</b></div></div><div class="tkt-grid"><div><span>Expéditeur</span><b>${esc(c.expediteur)}</b></div><div><span>Téléphone</span><b>${esc(c.telExpediteur)}</b></div><div><span>Destinataire</span><b>${esc(c.destinataire)}</b></div><div><span>Téléphone</span><b>${esc(c.telDestinataire)}</b></div><div><span>Contenu</span><b>${esc(c.description)}</b></div><div><span>Poids · nombre</span><b>${c.poids} ${esc(c.unite)} · ${c.nombre}</b></div></div><div class="tkt-p"><div><span>Valeur déclarée</span><b>${money(c.valeur)} XAF</b><span>Retrait sur présentation de la CNI du destinataire</span></div>${qr(c.ticket)}</div><div class="tkt-f"><div><span>${esc(c.mode)}</span><b>${money(c.montant)} XAF</b></div><div style="text-align:right"><span>Saisi le ${fdate(c.saisie)}</span><span>Caisse ${esc(c.caisse)}</span></div></div></div>`, "Reçu · " + c.ticket),
    parcelTrack: (s, c) => { const v = tripOf(c.voyage); const steps = [["Enregistré", fdate(c.saisie), "Agence de " + stS(trj(c.trajet).depart), true], ["Expédié", v ? fdt(v.depart) : "—", v ? "Voyage " + v.numero + " · " + (v.vehicule || "") : "En attente de chargement", ["Expédié", "Reçu", "Livré", "Perdu", "Endommagé"].includes(c.statut)], ["Reçu", v && c.statut !== "Expédié" ? fdt(v.arrivee) : "—", "Agence de " + stS(c.destination), ["Reçu", "Livré", "Endommagé"].includes(c.statut)], ["Livré", c.livre ? fdate(c.livre) : "—", c.livre ? "Remis à " + c.destinataire : "En attente du destinataire", c.statut === "Livré"]]; const m = openModal(`<div class="sheet narrow" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Suivi du colis</div><h2 class="sh-t">${esc(c.ticket)}</h2><div class="sh-s">${esc(c.expediteur)} → ${esc(c.destinataire)} · ${pill(c.statut, byId["col-colis"].status.map)}</div></div><button class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div><div class="sh-b"><div class="track">${steps.map(([t, d, w, on]) => `<div class="tr-s ${on ? "on" : ""}"><i></i><div><b>${t}</b><span>${esc(d)} · ${esc(w)}</span></div></div>`).join("")}</div></div></div>`); $("#x", m).onclick = m._close; },
    sessionJournal: (s, se) => { const tk = db.reservations.filter(t => t.session === se.numero), bg = db.bagages.filter(b => b.session === se.numero), co = db.colis.filter(c => c.session === se.numero), T = E.sessTotals(se); paper(`<div class="ph2"><div><h2>Journal de vente</h2><div style="color:#666">${esc(se.numero)} · ${esc(se.caisse)} · ouverte ${fdt(se.ouverture)}${se.fermeture ? " · fermée " + fdt(se.fermeture) : ""}</div></div><div style="text-align:right;color:#666">${esc(se.statut)}</div></div><div class="meta"><div><span>Fond</span>${money(se.fond)}</div><div><span>Billets</span>${money(T.billets)}</div><div><span>Bagages</span>${money(T.bagages)}</div><div><span>Colis</span>${money(T.colis)}</div><div><span>Dépenses</span>${money(T.depenses)}</div><div><span>Théorique</span>${money(se.statut === "Ouverte" ? T.theo : se.soldeFinal)}</div>${se.statut !== "Ouverte" ? `<div><span>Réel</span>${money(se.soldeReel)}</div><div><span>Écart</span>${money(se.ecart)}</div>` : ""}</div><table><thead><tr><th>Pièce</th><th>Nature</th><th>Client</th><th>Détail</th><th class="r">Montant</th></tr></thead><tbody>${tk.map(t => `<tr><td>${esc(t.ticket)}</td><td>Billet</td><td>${esc(t.client)}</td><td>${esc(t.trajet)} · siège ${t.siege} · ${esc(t.statut)}</td><td class="r">${money(t.avance)}</td></tr>`).concat(bg.map(b => `<tr><td>${esc(b.ticket)}</td><td>Bagage</td><td>${esc(b.expediteur)}</td><td>${esc(b.description)}</td><td class="r">${money(b.montant)}</td></tr>`), co.map(c => `<tr><td>${esc(c.ticket)}</td><td>Colis</td><td>${esc(c.expediteur)}</td><td>${esc(c.description)} → ${esc(stS(c.destination))}</td><td class="r">${money(c.montant)}</td></tr>`)).join("") || '<tr><td colspan="5">Aucune vente détaillée (session antérieure : totaux uniquement)</td></tr>'}</tbody></table>`, "Journal · " + se.numero); },
    tillCount: (s, c) => billetage(c.code, null, total => { E.toast("Billetage de " + c.code + " : " + money(total) + " XAF", "cash"); })
  };
  E.RUN = RUN;
  const BILLS = [["b10000", "Billet 10 000", 10000], ["b5000", "Billet 5 000", 5000], ["b2000", "Billet 2 000", 2000], ["b1000", "Billet 1 000", 1000], ["b500", "Billet 500", 500], ["p500", "Pièce 500", 500], ["p100", "Pièce 100", 100], ["p50", "Pièce 50", 50], ["p25", "Pièce 25", 25]];
  const OTHER = [["bon", "Bons de caisse"], ["devise", "Monnaie étrangère (contre-valeur)"], ["digital", "Monnaie électronique"], ["autres", "Autres valeurs"]];
  function billetage(caisse, theo, done) {
    const cnt = {};
    const m = openModal(`<form class="sheet" role="dialog" aria-modal="true"><div class="sh-h"><div class="h"><div class="eyebrow">Billetage · ${esc(caisse)}</div><h2 class="sh-t">${theo == null ? "Compter la caisse" : "Fermer la session"}</h2>${theo == null ? "" : `<div class="sh-s">Solde théorique ${money(theo)} XAF</div>`}</div><button type="button" class="icon-btn" id="x" aria-label="Fermer">${ic("x")}</button></div>
      <div class="sh-b"><div class="bill">${BILLS.map(([k, l, v]) => `<label class="bill-r" for="bl-${k}"><span>${l}</span><input class="in num" id="bl-${k}" data-bl="${k}" data-v="${v}" inputmode="numeric" placeholder="0" aria-label="Nombre ${l}"><b class="num" id="bt-${k}">0</b></label>`).join("")}${OTHER.map(([k, l]) => `<label class="bill-r" for="bo-${k}"><span>${l}</span><input class="in num" id="bo-${k}" data-bo="${k}" inputmode="numeric" placeholder="0" aria-label="${l}"><b></b></label>`).join("")}</div>
      ${theo == null ? "" : `<div class="fg" style="margin-top:16px"><div class="f s3"><label for="bl-to">Transférer les fonds vers</label><select class="in" id="bl-to">${db.caisses.filter(c => c.nature === "Principal").concat(db.banques).map(c => `<option value="${c.code}">${esc(c.designation)}</option>`).join("")}<option value="">Garder en caisse (report)</option></select></div><div class="f s3"><label for="bl-obs">Observation</label><input class="in" id="bl-obs"></div></div>`}
      <div class="fcalc" id="bl-sum" style="margin-top:16px"></div></div>
      <div class="sh-f"><div class="sp"></div><button type="button" class="btn btn-s" id="c">Annuler</button><button class="btn btn-p">${ic("check")}${theo == null ? "Enregistrer le comptage" : "Fermer la session"}</button></div></form>`);
    const tot = () => { let t = 0; $$("[data-bl]", m).forEach(i => { const n = +i.value.replace(/\D/g, "") || 0; cnt[i.dataset.bl] = n; t += n * +i.dataset.v; $("#bt-" + i.dataset.bl, m).textContent = money(n * +i.dataset.v); }); $$("[data-bo]", m).forEach(i => { const n = +i.value.replace(/\D/g, "") || 0; cnt[i.dataset.bo] = n; t += n; }); const g = theo == null ? null : t - theo; const P = db.params; $("#bl-sum", m).innerHTML = `<span>Total compté <b>${money(t)} XAF</b></span>${g == null ? "" : `<span>Écart <b>${g > 0 ? "+" : g < 0 ? "−" : ""}${money(Math.abs(g))} XAF</b></span><span>${g === 0 ? "Caisse juste" : (g > 0 ? "Excédent" : "Manquant") + (Math.abs(g) > (g > 0 ? P.excedentMax : P.manquantMax) ? " hors tolérance : demande d'explication automatique" : " dans la tolérance")}</span>`}`; return t; };
    $$("input", m).forEach(i => i.oninput = tot); tot();
    $("#x", m).onclick = $("#c", m).onclick = m._close;
    $("form", m).onsubmit = e => { e.preventDefault(); const t = tot(); m._close(); done(t, cnt, $("#bl-to", m) ? $("#bl-to", m).value : "", $("#bl-obs", m) ? $("#bl-obs", m).value : ""); };
    setTimeout(() => $("#bl-b10000", m).focus(), 60);
  }
  const treasury = c => db.caisses.find(x => x.code === c) || db.banques.find(x => x.code === c);
  const EFFECT = {
    fixDate(r) { r.depannage = r.depannage || TODAY; },
    withdrawBag(r, note) { r.retire = TODAY; r.retraitPiece = note; },
    refundBag(r) { if (+r.montant) db.operations.unshift({ id: uid("op"), piece: E.nextPiece("Dépense"), date: TODAY, nature: "Dépense", groupe: "Remboursement", operation: "Remboursement bagage", tresor: r.caisse, contrepartie: "", vehicule: "", voyage: r.voyage, montant: +r.montant, libelle: "Remboursement " + r.ticket, detail: "", pj: "", statut: "Validée", session: (openSess(r.caisse) || {}).numero || "", _log: [] }); },
    tripStart(r) { let e = 0, n = 0; tripTickets(r).forEach(t => { if (t.statut === "Payé") { t.statut = "Embarqué"; e++; } else if (t.statut === "Réservé") { t.statut = "Non-partant"; n++; log(t, "Non-partant au départ"); } }); db.bagages.filter(b => b.voyage === r.numero && b.statut === "Enregistré").forEach(b => b.statut = "Chargé"); db.operations.filter(o => o.voyage === r.numero && o.statut === "Brouillon").forEach(o => { o.statut = "Validée"; log(o, "Validée au départ du voyage"); }); log(r, `${e} embarqué(s), ${n} non-partant(s)`); },
    tripArrive(r) { db.bagages.filter(b => b.voyage === r.numero && b.statut === "Chargé").forEach(b => b.statut = "Arrivé"); },
    tripCancel(r, note) { tripTickets(r).filter(t => ["Payé", "Réservé"].includes(t.statut)).forEach(t => { t.statut = "Annulé"; t.motifAnnulation = "Voyage annulé"; log(t, "Annulé · voyage annulé (" + note + ")"); }); db.colis.filter(c => c.voyage === r.numero && c.statut === "Expédié").forEach(c => { c.statut = "Enregistré"; c.voyage = ""; log(c, "Déchargé · voyage annulé"); }); db.operations.filter(o => o.voyage === r.numero && o.statut === "Brouillon").forEach(o => o.statut = "Invalidée"); },
    payBalance(r) { r.avance = r.montant; r.session = r.session || (openSess(r.caisse) || {}).numero || ""; },
    cancelTicket() { },
    refundTicket(r) { const m = +r.avance || 0; r.rembourse = m; if (m) db.operations.unshift({ id: uid("op"), piece: E.nextPiece("Dépense"), date: TODAY, nature: "Dépense", groupe: "Remboursement", operation: "Remboursement réservation", tresor: r.caisse, contrepartie: "", vehicule: "", voyage: r.voyage, montant: m, libelle: "Remboursement billet " + r.ticket, detail: r.motifAnnulation || "", pj: "", statut: "Validée", session: (openSess(r.caisse) || {}).numero || "", _log: [] }); },
    refundParcel(r) { if (+r.montant && r.mode !== "Payé à l'arrivée") db.operations.unshift({ id: uid("op"), piece: E.nextPiece("Dépense"), date: TODAY, nature: "Dépense", groupe: "Remboursement", operation: "Remboursement colis", tresor: r.caisse, contrepartie: "", vehicule: "", voyage: "", montant: +r.montant, libelle: "Remboursement colis " + r.ticket, detail: "", pj: "", statut: "Validée", session: (openSess(r.caisse) || {}).numero || "", _log: [] }); },
    opValidate(r) { const t = treasury(r.tresor), c = treasury(r.contrepartie), m = +r.montant; if (r.nature === "Recette") { if (t) t.solde += m; } else { if (t) t.solde -= m; if (c && r.nature === "Transfert") c.solde += m; } if (r.groupe === "Véhicule" && r.nature === "Dépense") { const p = db.partenaires.find(x => x.code === (veh(r.vehicule) || {}).partenaire); if (p && p.code !== "TEC") { p.solde -= m; log(p, "Dépense " + r.piece + " imputée : −" + money(m)); } } },
    opInvalidate(r) { const t = treasury(r.tresor), c = treasury(r.contrepartie), m = +r.montant; if (r.nature === "Recette") { if (t) t.solde -= m; } else { if (t) t.solde += m; if (c && r.nature === "Transfert") c.solde -= m; } if (r.groupe === "Véhicule" && r.nature === "Dépense") { const p = db.partenaires.find(x => x.code === (veh(r.vehicule) || {}).partenaire); if (p && p.code !== "TEC") p.solde += m; } }
  };
  E.hooks.guard = (s, r, w) => {
    if (s.id === "voy-voyages" && w.id === "start") { if (!r.vehicule) return "Affectez un véhicule avant le départ."; const d = vehDocIssue(r.vehicule); if (d.length) return "Document du véhicule expiré : " + d.join(", ") + "."; const c = db.controles.filter(x => x.voyage === r.numero).slice(-1)[0]; if (c && c.verdict !== "Conforme") return "Le dernier contrôle avant départ est non conforme : " + c.bloquants.join(", ") + "."; if (!c && db.params.controleObligatoire === "Oui") return "Le contrôle avant départ n'a pas été effectué (Voyages › Contrôle avant départ)."; }
    if (s.id === "tres-operations" && w.id === "validate") { const t = db.typeops.find(x => x.libelle === r.operation); if (t && t.requis === "Oui" && !r.pj) return "Ce type d'opération exige une pièce justificative (menu ••• › Joindre une pièce)."; const tr = treasury(r.tresor); if (tr && r.nature !== "Recette" && tr.solde - r.montant < (+tr.soldeMin || 0)) return `Solde insuffisant sur ${tr.designation} : ${money(tr.solde)} XAF disponibles.`; }
    if (s.id === "bil-billets" && w.id === "pay" && !openSess(r.caisse)) return "Aucune session ouverte sur la caisse " + r.caisse + ".";
    if (s.id === "bil-billets" && w.id === "board") { const v = tripOf(r.voyage); if (v && !["En attente", "En retard", "Démarré"].includes(v.statut)) return "Le voyage est " + v.statut.toLowerCase() + "."; }
    if (s.id === "tres-sessions" && w.id === "reopen" && openSess(r.caisse)) return "La caisse " + r.caisse + " a déjà une session ouverte.";
    return "";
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
     G-BOOKING — DASHBOARD
     ============================================================ */
  function dashboard(s, body) {
    const today = db.voyages.filter(v => v.dateDepart === TODAY).sort((a, b) => a.heure.localeCompare(b.heure));
    const pax = today.reduce((a, v) => a + sold(v).length, 0), cap = today.filter(v => v.statut !== "Annulé").reduce((a, v) => a + v.enVente, 0);
    const rec = iso => db.reservations.filter(t => t.cree === iso && !["Annulé", "Remboursé"].includes(t.statut)).reduce((a, t) => a + (+t.avance || 0), 0) + db.bagages.filter(b => b.saisie === iso && b.statut !== "Annulé").reduce((a, b) => a + (+b.montant || 0), 0) + db.colis.filter(c => c.saisie === iso && c.statut !== "Annulé").reduce((a, c) => a + (+c.montant || 0), 0);
    const days = Array.from({ length: 14 }, (_, i) => { const d = dayIso(i - 13); return { d, l: d.slice(8), v: rec(d), p: db.reservations.filter(t => t.depart.startsWith(d) && ["Embarqué", "Payé", "Non-partant"].includes(t.statut)).length }; });
    const max = Math.max(1, ...days.map(x => x.v)), maxP = Math.max(1, ...days.map(x => x.p));
    const transit = db.colis.filter(c => ["Expédié", "Reçu"].includes(c.statut)).length;
    const byRoute = {}; db.reservations.filter(t => t.depart >= dayIso(-13) && t.depart <= TODAY + " 23:59" && !["Annulé", "Remboursé"].includes(t.statut)).forEach(t => byRoute[t.trajet] = (byRoute[t.trajet] || 0) + t.avance);
    const routes = Object.entries(byRoute).sort((a, b) => b[1] - a[1]).slice(0, 7), rmax = Math.max(1, ...routes.map(x => x[1]));
    const alerts = [];
    db.documents.filter(d => d._st === "Expiré" || d._st === "À renouveler").forEach(d => alerts.push({ i: "doc", t: d.type + " · " + d.vehicule, d: (d._st === "Expiré" ? "Expiré depuis le " : "Expire le ") + fdate(d.expire), g: "conf-documents" }));
    db.pannes.filter(p => p.etat === "Non traitée").forEach(p => alerts.push({ i: "wheel", t: "Panne · " + p.vehicule, d: p.description, g: "conf-pannes" }));
    db.demandes.filter(d => d.statut === "En attente").forEach(d => alerts.push({ i: "cash", t: "Explication attendue · " + d.caisse, d: d.objet, g: "tres-demandes" }));
    const wait = db.colis.filter(c => c.statut === "Reçu"); if (wait.length) alerts.push({ i: "box", t: wait.length + " colis à remettre", d: "Reçus en agence, en attente du destinataire", g: "col-livraison" });
    const bw = db.bagages.filter(b => b.statut === "Arrivé"); if (bw.length) alerts.push({ i: "case", t: bw.length + " bagage(s) à remettre", d: "Arrivés, non retirés", g: "bag-retrait" });
    const BS = byId["voy-voyages"].status.map;
    body.innerHTML = `<header class="ph"><div class="ph-txt"><div class="eyebrow">Mercredi 18 novembre 2026 · ${NOW.slice(11)}</div><h1 class="h1">Gare de Bertoua.</h1><p class="sub">${today.length} départs aujourd'hui · ${pax} voyageurs · ${transit} colis en transit.</p></div>
      <div class="ph-act"><button class="btn btn-s" data-go2="tres-caisse">${ic("cash")}Ma caisse</button><button class="btn btn-s" data-q="col-colis">${ic("box")}Nouveau colis</button><button class="btn btn-p" data-go2="bil-vente">${ic("ticket")}Vendre un billet</button></div></header>
      <div class="kpis" data-tour="kpis">
        <button class="kpi" data-go2="voy-voyages"><span class="kpi-l">Départs du jour</span><span class="kpi-v">${today.length}</span><span class="kpi-d">${today.filter(v => ["Démarré", "Arrivé"].includes(v.statut)).length} partis · ${today.filter(v => v.statut === "En retard").length} en retard</span></button>
        <button class="kpi" data-go2="bil-billets"><span class="kpi-l">Voyageurs</span><span class="kpi-v">${pax}</span><span class="kpi-d">sur ${cap} places</span></button>
        <div class="kpi"><span class="kpi-l">Remplissage</span><span class="kpi-v">${Math.round(pax / Math.max(1, cap) * 100)}<small>%</small></span><span class="kpi-d">moyenne du jour</span></div>
        <button class="kpi" data-go2="col-colis"><span class="kpi-l">Colis en transit</span><span class="kpi-v">${transit}</span><span class="kpi-d">${db.colis.filter(c => c.statut === "Enregistré").length} à expédier</span></button>
        <button class="kpi" data-go2="tres-sessions"><span class="kpi-l">Caisses ouvertes</span><span class="kpi-v">${db.sessions.filter(x => x.statut === "Ouverte").length}</span><span class="kpi-d">sessions en cours</span></button>
        <div class="kpi dark"><span class="kpi-l">Recette du jour</span><span class="kpi-v">${(rec(TODAY) / 1e6).toFixed(2).replace(".", ",")}<small>M XAF</small></span><span class="kpi-d">billets, bagages, colis</span></div>
      </div>
      <section class="card board" style="margin-bottom:16px" data-tour="board"><div class="card-h"><h2 class="card-t">Départs</h2><span class="tiny">Aujourd'hui · cliquez un départ pour le détail</span></div><div class="card-b" style="padding-top:4px"><div class="tw"><table class="t brd"><thead><tr><th>Heure</th><th>Destination</th><th>Voyage</th><th>Classe</th><th>Véhicule</th><th>Remplissage</th><th>Statut</th></tr></thead><tbody>${today.map(v => { const n = sold(v).length; return `<tr data-v="${v.id}" style="cursor:pointer"><td><span class="brd-h">${v.heure}</span></td><td><b>${esc(stS(trj(v.trajet).arrivee))}</b><div class="tiny">${esc(trj(v.trajet).escales.map(stS).join(" · ") || "Direct")}</div></td><td style="font-family:var(--mono);font-size:12.5px">${esc(v.numero)}</td><td><span class="chip">${esc(v.categorie === "VIP" ? "VIP" : "Classique")}</span></td><td>${esc(v.vehicule || "—")}</td><td><div style="display:flex;align-items:center;gap:8px"><div class="prog" style="width:90px"><i style="width:${Math.round(n / Math.max(1, v.enVente) * 100)}%"></i></div><span class="tiny num">${n}/${v.enVente}</span></div></td><td>${pill(v.statut, BS)}</td></tr>`; }).join("")}</tbody></table></div></div></section>
      <div class="grid2" style="margin-bottom:16px">
        <section class="card"><div class="card-h"><h2 class="card-t">Recette et voyageurs · 14 jours</h2><div class="legend"><span><i style="background:var(--fg)"></i>Recette</span><span><i style="background:var(--fill3)"></i>Voyageurs</span></div></div><div class="card-b">
          <svg class="chart" viewBox="0 0 640 230" width="100%" role="img" aria-label="Recette journalière sur 14 jours">${[0, .5, 1].map(f => `<line class="grid" x1="40" x2="630" y1="${190 - f * 165}" y2="${190 - f * 165}"/><text x="34" y="${194 - f * 165}" text-anchor="end">${money(Math.round(max * f / 1000))}k</text>`).join("")}${days.map((x, i) => { const bw = 590 / 14, X = 44 + i * bw, h = x.v / max * 165, hp = x.p / maxP * 165; return `<rect x="${X}" y="${190 - hp}" width="${(bw - 10) / 2}" height="${hp}" rx="3" fill="var(--fill3)"/><rect class="bar" x="${X + (bw - 10) / 2}" y="${190 - h}" width="${(bw - 10) / 2}" height="${h}" rx="3"><title>${fdate(x.d)} · ${money(x.v)} XAF · ${x.p} voyageurs</title></rect><text x="${X + (bw - 10) / 2}" y="210" text-anchor="middle">${x.l}</text>`; }).join("")}</svg></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Billetterie par trajet</h2><span class="tiny">14 derniers jours</span></div><div class="card-b">${routes.map(([k, v]) => `<div class="hbar"><span>${esc(k)}</span><div class="tr"><i style="width:${v / rmax * 100}%"></i></div><span class="tiny num" style="text-align:right">${(v / 1e6).toFixed(1).replace(".", ",")}M</span></div>`).join("")}</div></section>
      </div>
      <section class="card"><div class="card-h"><h2 class="card-t">À traiter</h2><span class="tiny">${alerts.length} élément(s)</span></div><div class="card-b alist" style="padding-top:6px">${alerts.slice(0, 8).map(a => `<div class="al"><span class="ic">${ic(a.i)}</span><div class="tx"><b>${esc(a.t)}</b><span>${esc(a.d)}</span></div><button class="btn btn-l btn-sm" data-go2="${a.g}">Ouvrir ${ic("chev")}</button></div>`).join("") || '<div class="empty">Rien à signaler</div>'}</div></section>`;
    $$("[data-go2]", body).forEach(b => b.onclick = () => go(b.dataset.go2));
    $$("[data-q]", body).forEach(b => b.onclick = () => { go(b.dataset.q); setTimeout(() => E.form(b.dataset.q), 50); });
    $$("tr[data-v]", body).forEach(tr => tr.onclick = () => detail(byId["voy-voyages"], db.voyages.find(v => v.id === tr.dataset.v)));
  }

  /* ============================================================
     G-BOOKING — POINT OF SALE
     ============================================================ */
  function sale(s, body) {
    const v = V("sale"); const P = db.params;
    if (!v.init) Object.assign(v, { init: 1, trajet: "BTA-YDE", dest: "YDE", cat: "CLASS", tv: "Aller simple", day: 0, trip: "", seat: 0, tel: "", nom: "", typePiece: "CNI", piece: "", mode: "Espèces", caisse: "GUICHET33", recu: "", print: P.impressionAuto, sms: P.smsAuto, bag: "Non" });
    const t = trj(v.trajet); if (!stops(v.trajet).includes(v.dest)) v.dest = t.arrivee;
    const iso = dayIso(v.day);
    const trips = db.voyages.filter(x => x.trajet === v.trajet && x.categorie === v.cat && x.dateDepart === iso).sort((a, b) => a.heure.localeCompare(b.heure));
    let trip = trips.find(x => x.id === v.trip);
    if (!trip) { trip = trips.find(x => ["En attente", "En retard"].includes(x.statut) && freeSeats(x).length); v.trip = trip ? trip.id : ""; v.seat = 0; }
    const f = fare(v.trajet, v.dest, v.cat, v.tv);
    const price = f ? f.tarif + (f.transit || 0) : 0, due = v.mode === "Gratuit" ? 0 : price;
    const ses = openSess(v.caisse); const T = E.sessTotals(ses);
    const cl = v.tel ? db.clients.find(c => c.telephone.replace(/\s/g, "") === v.tel.replace(/\s/g, "")) : null;
    const rendu = (+String(v.recu).replace(/\D/g, "") || 0) - due;
    body.innerHTML = `<div class="pos">
      <section class="card"><div class="card-h"><h2 class="card-t">1 · Voyage</h2></div><div class="card-b"><div class="fg">
        <div class="f s6"><label for="ps-t">Trajet</label><select class="in" id="ps-t">${db.trajets.map(x => `<option value="${x.code}" ${x.code === v.trajet ? "selected" : ""}>${esc(x.libelle)}</option>`).join("")}</select></div>
        <div class="f s6"><label for="ps-d">Destination</label><select class="in" id="ps-d">${stops(v.trajet).map(c => `<option value="${c}" ${c === v.dest ? "selected" : ""}>${esc(stS(c))}${c === t.arrivee ? "" : " (escale)"}</option>`).join("")}</select></div>
        <div class="f s6"><label>Classe</label><div class="seg" style="height:38px">${db.categories.map(c => `<button type="button" style="flex:1" class="${v.cat === c.code ? "on" : ""}" data-ps="cat" data-v="${c.code}">${esc(c.libelle)}</button>`).join("")}</div></div>
        <div class="f s6"><label>Type</label><div class="seg" style="height:38px">${["Aller simple", "Aller-retour"].map(x => `<button type="button" style="flex:1" class="${v.tv === x ? "on" : ""}" data-ps="tv" data-v="${x}">${x}</button>`).join("")}</div></div>
        <div class="f s6"><label>Jour</label><div class="seg" style="height:38px">${["Aujourd'hui", "Demain", "Après-demain"].map((x, i) => `<button type="button" style="flex:1" class="${v.day === i ? "on" : ""}" data-ps="day" data-v="${i}">${x}</button>`).join("")}</div></div></div>
        <div class="trips">${trips.map(x => { const fr = freeSeats(x).length, ok = ["En attente", "En retard"].includes(x.statut) && fr > 0; return `<button type="button" class="trip ${x.id === v.trip ? "on" : ""}" data-trip="${x.id}" ${ok ? "" : "disabled"}><span class="trip-h">${x.heure}</span><span class="trip-t"><b>${esc(x.vehicule || "Véhicule à affecter")}</b><span>${esc(x.numero)} · ${x.statut === "En attente" ? fr + " place(s) libre(s)" : x.statut === "En retard" ? "En retard · " + fr + " libre(s)" : x.statut.toLowerCase()}</span></span></button>`; }).join("") || `<div class="empty" style="padding:24px 8px"><b>Aucun départ</b>Pas de voyage ${esc(v.cat === "VIP" ? "VIP" : "Classique")} ce jour-là sur ce trajet.</div>`}</div></div></section>
      <section class="card" data-tour="seatmap"><div class="card-h"><h2 class="card-t">2 · Siège</h2>${trip ? `<span class="tiny">${esc(trip.numero)} · ${trip.heure} · ${sold(trip).length}/${trip.enVente}</span>` : ""}</div><div class="card-b" style="display:flex;flex-direction:column;align-items:center">${trip ? seatMap(trip, { sel: v.seat }) + seatLegend + `<button type="button" class="btn btn-l btn-sm" id="ps-auto" style="margin-top:8px">${ic("wand")}Attribuer automatiquement</button>` : '<div class="empty">Choisissez un départ</div>'}</div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">3 · Voyageur et paiement</h2></div><div class="card-b"><div class="fg">
        <div class="f s6"><label for="ps-tel">Téléphone</label><input class="in" id="ps-tel" inputmode="tel" value="${esc(v.tel)}" placeholder="+237 6XX XX XX XX">${cl ? `<div class="fh">${ic("check")} Client fidèle ${esc(cl.code)} · ${cl.points} point(s)${cl.points >= P.pointsMax ? " · cadeau disponible" : ""}</div>` : ""}</div>
        <div class="f s6"><label for="ps-nom">Nom du voyageur <span class="req">*</span></label><input class="in" id="ps-nom" value="${esc(v.nom)}" style="text-transform:uppercase"></div>
        <div class="f s3"><label for="ps-tp">Pièce</label><select class="in" id="ps-tp">${["CNI", "Passeport", "Carte de séjour", "Récépissé CNI", "Carte d'élève", "Enfant", "Aucune pièce"].map(x => `<option ${x === v.typePiece ? "selected" : ""}>${x}</option>`).join("")}</select></div>
        <div class="f s3"><label for="ps-pc">N° pièce</label><input class="in" id="ps-pc" value="${esc(v.piece)}"></div>
        <div class="f s6"><label>Mode de paiement</label><div class="seg" style="height:38px">${["Espèces", "Mobile Money", "Gratuit"].map(x => `<button type="button" style="flex:1" class="${v.mode === x ? "on" : ""}" data-ps="mode" data-v="${x}">${x}</button>`).join("")}</div></div>
        <div class="f s6"><label for="ps-c">Caisse</label><select class="in" id="ps-c">${db.caisses.filter(c => c.nature === "Guichet").map(c => `<option value="${c.code}" ${c.code === v.caisse ? "selected" : ""}>${esc(c.code + " · " + c.designation)}</option>`).join("")}</select><div class="fh">${ses ? "Session " + esc(ses.numero) + " ouverte" : "Aucune session ouverte : ouvrez la caisse"}</div></div></div>
        <div class="due"><div><span>${esc(f ? stS(t.depart) + " → " + stS(v.dest) : "Pas de tarif")}</span><b class="num">${money(due)} <small>XAF</small></b>${f && f.transit ? `<span>dont transit ${money(f.transit)}</span>` : ""}</div>${v.mode === "Espèces" ? `<div class="f" style="flex:1"><label for="ps-r">Montant reçu</label><input class="in num" id="ps-r" inputmode="numeric" value="${esc(v.recu)}"><div class="fh" id="ps-rd">${rendu >= 0 && v.recu ? "Monnaie à rendre : " + money(rendu) + " XAF" : v.recu ? "Insuffisant" : ""}</div></div>` : ""}</div>
        <div style="display:flex;gap:16px;flex-wrap:wrap;margin:6px 0 14px"><label class="tg"><span>Imprimer</span><input type="checkbox" class="sw" id="ps-pr" ${v.print === "Oui" ? "checked" : ""}></label><label class="tg"><span>SMS</span><input type="checkbox" class="sw" id="ps-sm" ${v.sms === "Oui" ? "checked" : ""}></label></div>
        <button type="button" class="btn btn-p" id="ps-go" style="width:100%;height:48px;font-size:16px">${ic("ticket")}Encaisser${trip && v.seat ? " · siège " + v.seat : ""}</button>
        <button type="button" class="btn btn-l" id="ps-res" style="width:100%;margin-top:6px">Réserver sans paiement</button></div></section></div>
      <div class="posbar num"><span>Session <b>${ses ? esc(ses.numero) : "—"}</b></span><span>Billets de la session <b>${T.n}</b></span><span>Encaissé <b>${money(T.billets + T.bagages + T.colis)} XAF</b></span><span>Réservations sur ce départ <b>${trip ? sold(trip).filter(x => x.statut === "Réservé").length + "/" + trip.resaMax : "—"}</b></span></div>`;
    const re = () => sale(s, body);
    $("#ps-t").onchange = e => { v.trajet = e.target.value; v.trip = ""; re(); };
    $("#ps-d").onchange = e => { v.dest = e.target.value; re(); };
    $("#ps-c").onchange = e => { v.caisse = e.target.value; re(); };
    $("#ps-tp").onchange = e => v.typePiece = e.target.value;
    $$("[data-ps]", body).forEach(b => b.onclick = () => { const k = b.dataset.ps; v[k] = k === "day" ? +b.dataset.v : b.dataset.v; if (k === "cat" || k === "day") v.trip = ""; re(); });
    $$("[data-trip]", body).forEach(b => b.onclick = () => { v.trip = b.dataset.trip; v.seat = 0; re(); });
    $$("[data-seat]", body).forEach(b => b.onclick = () => { v.seat = +b.dataset.seat; re(); });
    const au = $("#ps-auto"); if (au) au.onclick = () => { const fr = freeSeats(trip); if (!fr.length) return E.toast("Plus de place", "x"); v.seat = fr[0]; re(); };
    $("#ps-tel").onchange = e => { v.tel = e.target.value.trim(); const c = db.clients.find(x => x.telephone.replace(/\s/g, "") === v.tel.replace(/\s/g, "")); if (c) { v.nom = c.nom; v.piece = c.piece; v.typePiece = c.typePiece; } re(); };
    $("#ps-nom").oninput = e => v.nom = e.target.value.toUpperCase(); $("#ps-pc").oninput = e => v.piece = e.target.value;
    const r = $("#ps-r"); if (r) r.oninput = e => { v.recu = e.target.value; const g = (+v.recu.replace(/\D/g, "") || 0) - due; $("#ps-rd").textContent = v.recu ? (g >= 0 ? "Monnaie à rendre : " + money(g) + " XAF" : "Insuffisant") : ""; };
    $("#ps-pr").onchange = e => v.print = e.target.checked ? "Oui" : "Non"; $("#ps-sm").onchange = e => v.sms = e.target.checked ? "Oui" : "Non";
    const sell = reserve => {
      const fail = m => { E.alert({ title: "Vente impossible", text: m, ok: "Compris", cancel: "" }); };
      if (!trip) return fail("Choisissez un départ.");
      if (!v.seat) return fail("Choisissez un siège sur le plan.");
      if (!freeSeats(trip).includes(v.seat)) return fail("Le siège " + v.seat + " vient d'être vendu. Choisissez-en un autre.");
      if (!f) return fail("Aucun tarif actif pour ce trajet, cette destination et cette classe (Configuration › Tarification).");
      if (!v.nom.trim()) { $("#ps-nom").classList.add("err"); $("#ps-nom").focus(); return E.toast("Saisissez le nom du voyageur", "x"); }
      if (!ses) return fail("Aucune session ouverte sur " + v.caisse + ". Ouvrez la caisse dans Trésorerie › Ma caisse.");
      if (reserve && sold(trip).filter(x => x.statut === "Réservé").length >= trip.resaMax) return fail("Le nombre de réservations sans paiement autorisées sur ce départ (" + trip.resaMax + ") est atteint.");
      if (!reserve && v.mode === "Espèces" && v.recu && (+String(v.recu).replace(/\D/g, "") || 0) < due) return fail("Le montant reçu est inférieur au prix.");
      const tk = { id: uid("tk"), ticket: fmtNo(P.fmtRes, ++P.dernierRes, P.tailleRes), voyage: trip.numero, trajet: trip.trajet, destination: v.dest, categorie: trip.categorie, typeVoyage: v.tv, depart: trip.depart, siege: v.seat, client: v.nom.trim(), telephone: v.tel || "—", typePiece: v.typePiece, piece: v.piece, caisse: v.caisse, session: ses.numero, mode: v.mode, tarif: f.tarif, transit: f.transit || 0, avance: reserve ? 0 : due, montant: due, rembourse: 0, statut: reserve ? "Réservé" : "Payé", cree: TODAY, retard: "Non", observation: "", points: v.tv === "Aller-retour" ? P.pointsAR : P.pointsAS, _log: [] };
      log(tk, reserve ? "Réservé au guichet" : "Vendu au guichet · " + v.mode);
      db.reservations.unshift(tk);
      if (P.fidelite === "Oui" && v.tel && v.mode !== "Gratuit") { let c = cl; if (!c) { c = { id: uid("cl"), code: fmtNo(P.fmtCli, ++P.dernierCli, P.tailleCli), nom: tk.client, telephone: v.tel, piece: v.piece, typePiece: v.typePiece, civilite: "Monsieur", naissance: "", email: "", points: 0, dateCadeau: "", _log: [] }; db.clients.unshift(c); } c.points += tk.points; }
      if (v.sms === "Oui") db.smsHistorique.unshift({ id: uid("sm"), date: TODAY + " " + new Date().toTimeString().slice(0, 5), nom: tk.client, telephone: tk.telephone, message: `Bonjour ${tk.client}, votre billet ${tk.ticket} pour ${stS(tk.destination)} le ${fdate(iso)} à ${trip.heure}, siège ${tk.siege}. Bon voyage avec TEC.`, sms: 1, auto: "Oui", statut: "En file" });
      ses.ventes = (ses.ventes || 0) + tk.avance;
      E.toast((reserve ? "Réservé · " : "Vendu · ") + tk.ticket + " · siège " + tk.siege, "ticket");
      Object.assign(v, { seat: 0, tel: "", nom: "", piece: "", recu: "" }); re();
      if (v.print === "Oui") RUN.printTicket(s, tk);
    };
    $("#ps-go").onclick = () => sell(false); $("#ps-res").onclick = () => sell(true);
  }

  /* ============================================================
     PRE-DEPARTURE CONTROL
     ============================================================ */
  const CK = [
    ["Équipage", "user", [["alcool", "Consommation d'alcool", "yn"], ["tabac", "Tabac pendant le service", "yn"], ["stup", "Stupéfiants", "yn"], ["medic", "Médicaments incompatibles avec la conduite", "yn"]]],
    ["Documents de bord", "doc", [["Carte grise", "Carte grise", "doc"], ["Assurance", "Assurance", "doc"], ["Visite technique", "Visite technique", "doc"], ["Carte bleue", "Carte bleue", "doc"]]],
    ["Freins", "stop", [["fstat", "Frein de stationnement", "bmb"], ["fprin", "Frein principal", "bmb"], ["fsec", "Frein de secours", "bmb"]]],
    ["Roues et outillage", "wheel", [["roues", "Roues montées", "bmb"], ["rsec", "Roue de secours", "bm"], ["cle", "Clé de roue", "pa"], ["cric", "Cric et manivelle", "pa"], ["cale", "Cale métallique", "pa"]]],
    ["Équipements", "case", [["pharma", "Boîte à pharmacie complète", "pa"], ["outils", "Caisse à outils", "pa"], ["triangle", "Triangle de signalisation", "pa"]]],
    ["Feux", "sun", [["fpos", "Feux de position", "bm"], ["froute", "Feux de route", "bmb"], ["fdir", "Clignotants", "bmb"], ["fgab", "Feux de gabarit", "bm"]]],
    ["Habitacle", "bus", [["sieges", "Salubrité des sièges", "bm"], ["ceint", "Ceintures de sécurité", "bmb"], ["pb", "Pare-brise avant", "bmb"], ["lun", "Lunette arrière", "bm"], ["retro", "Rétroviseurs latéraux", "bmb"], ["chev", "Chevrons avant et arrière", "bm"]]]
  ];
  const CKO = { yn: ["Non", "Oui"], doc: ["Valide", "Expiré"], bm: ["Bon", "Mauvais"], bmb: ["Bon", "Mauvais"], pa: ["Présent", "Absent"] };
  function control(s, body) {
    const v = V("control");
    const trips = db.voyages.filter(x => x.dateDepart === TODAY && x.statut !== "Annulé").sort((a, b) => a.heure.localeCompare(b.heure));
    let trip = trips.find(x => x.id === v.trip) || trips.find(x => ["En attente", "En retard"].includes(x.statut)) || trips[0]; v.trip = trip && trip.id;
    if (!trip) { body.innerHTML = '<div class="empty">Aucun voyage aujourd\'hui</div>'; return; }
    v.items = v.items || {}; const last = db.controles.filter(x => x.voyage === trip.numero).slice(-1)[0];
    const it = v.items[trip.id] = v.items[trip.id] || (last && Object.keys(last.items).length ? Object.assign({}, last.items) : (() => { const o = {}; CK.forEach(([, , rows]) => rows.forEach(([k, , t]) => { o[k] = t === "doc" ? (db.documents.some(d => d.vehicule === trip.vehicule && d.type === k && d._st !== "Expiré") ? "Valide" : "Expiré") : CKO[t][0]; })); return o; })());
    const bloq = [], warn = [];
    CK.forEach(([, , rows]) => rows.forEach(([k, l, t]) => { if (it[k] !== CKO[t][0]) (["yn", "doc", "bmb"].includes(t) ? bloq : warn).push(l); }));
    const ok = !bloq.length && trip.vehicule;
    body.innerHTML = `<div class="ctl">
      <section class="card"><div class="card-h"><h2 class="card-t">Départs du jour</h2></div><div class="card-b trips" style="padding-top:4px">${trips.map(x => { const c = db.controles.filter(y => y.voyage === x.numero).slice(-1)[0]; return `<button type="button" class="trip ${x === trip ? "on" : ""}" data-trip="${x.id}"><span class="trip-h">${x.heure}</span><span class="trip-t"><b>${esc(stS(trj(x.trajet).arrivee))} · ${esc(x.vehicule || "—")}</b><span>${esc(x.numero)} · ${c ? (c.verdict === "Conforme" ? "Contrôlé · conforme" : "Contrôlé · non conforme") : "À contrôler"}</span></span></button>`; }).join("")}</div></section>
      <div><div class="ck-grid">${CK.map(([t, icn, rows]) => `<section class="card"><div class="card-h"><h2 class="card-t">${ic(icn)} ${esc(t)}</h2></div><div class="card-b" style="padding-top:2px">${rows.map(([k, l, ty]) => `<div class="ck-r ${it[k] !== CKO[ty][0] ? "bad" : ""}"><span>${esc(l)}${ty === "doc" ? `<small>${esc((db.documents.find(d => d.vehicule === trip.vehicule && d.type === k) || {}).expire ? "exp. " + fdate(db.documents.find(d => d.vehicule === trip.vehicule && d.type === k).expire) : "")}</small>` : ""}</span><div class="seg">${CKO[ty].map(o => `<button type="button" class="${it[k] === o ? "on" : ""}" data-ck="${esc(k)}" data-v="${o}">${o}</button>`).join("")}</div></div>`).join("")}</div></section>`).join("")}</div></div>
      <section class="card verdict ${ok ? "ok" : "ko"}" data-tour="verdict"><div class="card-b"><div class="eyebrow">${esc(trip.numero)} · ${trip.heure}</div><h2 class="vd-t">${ok ? "Conforme" : "Non conforme"}</h2><p class="tiny">${esc(trj(trip.trajet).libelle)} · ${esc(trip.vehicule || "aucun véhicule")} · ${esc((trip.personnels || []).join(", ") || "équipage non renseigné")}</p>
        ${!trip.vehicule ? '<div class="vd-l"><b>Bloquant</b><span>Aucun véhicule affecté</span></div>' : ""}${bloq.length ? `<div class="vd-l"><b>Points bloquants</b>${bloq.map(x => `<span>${esc(x)}</span>`).join("")}</div>` : ""}${warn.length ? `<div class="vd-l"><b>À corriger</b>${warn.map(x => `<span>${esc(x)}</span>`).join("")}</div>` : ""}${!bloq.length && !warn.length && trip.vehicule ? '<div class="vd-l"><span>Les 29 points sont conformes.</span></div>' : ""}
        ${last ? `<p class="tiny" style="margin-top:12px">Dernier contrôle : ${fdt(last.at)} · ${esc(last.by)} · ${esc(last.verdict)}</p>` : ""}
        <div style="display:flex;flex-direction:column;gap:8px;margin-top:16px"><button class="btn btn-p" id="ck-ok" ${ok ? "" : "disabled"}>${ic("check")}Autoriser le départ</button><button class="btn btn-o" id="ck-ko">${ic("x")}Enregistrer : départ bloqué</button>${ok && ["En attente", "En retard"].includes(trip.statut) ? `<button class="btn btn-l" id="ck-st">${ic("play")}Autoriser et démarrer</button>` : ""}</div></div></section></div>`;
    $$("[data-trip]", body).forEach(b => b.onclick = () => { v.trip = b.dataset.trip; control(s, body); });
    $$("[data-ck]", body).forEach(b => b.onclick = () => { it[b.dataset.ck] = b.dataset.v; control(s, body); });
    const save = verdict => { const c = { id: uid("ck"), voyage: trip.numero, items: Object.assign({}, it), verdict, bloquants: bloq.concat(trip.vehicule ? [] : ["Aucun véhicule"]), by: "chef.gare", at: TODAY + " " + new Date().toTimeString().slice(0, 5) }; db.controles.push(c); log(trip, "Contrôle avant départ : " + verdict + (c.bloquants.length ? " (" + c.bloquants.join(", ") + ")" : "")); return c; };
    $("#ck-ok").onclick = () => { save("Conforme"); E.toast("Départ autorisé · " + trip.numero, "shield"); control(s, body); };
    $("#ck-ko").onclick = () => { save("Non conforme"); E.toast("Départ bloqué · " + trip.numero, "x"); control(s, body); };
    const st = $("#ck-st"); if (st) st.onclick = () => { save("Conforme"); const w = byId["voy-voyages"].workflow.find(x => x.id === "start"); doWf(byId["voy-voyages"], trip, w).then(() => control(s, body)); };
  }

  /* ============================================================
     LOOKUP (baggage withdrawal / parcel delivery)
     ============================================================ */
  function lookup(s, body) {
    const v = V(s.id), isCol = s.lookup === "colis", coll = db[s.lookup], ready = isCol ? "Reçu" : "Arrivé";
    const q = (v.q || "").toLowerCase().replace(/\s/g, "");
    const rows = (q ? coll.filter(r => (r.ticket + (isCol ? r.telDestinataire + r.destinataire + r.telExpediteur : r.telephone + r.expediteur + r.ticketPassager)).toLowerCase().replace(/\s/g, "").includes(q)) : coll.filter(r => r.statut === ready)).slice(0, 12);
    body.innerHTML = `<div class="lk"><label class="search lk-s">${ic("search")}<input id="lq" placeholder="${isCol ? "N° de colis, téléphone ou nom du destinataire" : "N° de ticket bagage, billet, téléphone ou nom"}" value="${esc(v.q)}" aria-label="Rechercher" autocomplete="off"></label>
      <p class="tiny" style="margin:10px 4px 18px">${q ? rows.length + " résultat(s)" : coll.filter(r => r.statut === ready).length + (isCol ? " colis reçu(s), en attente du destinataire" : " bagage(s) arrivé(s), en attente de retrait")} · compatible lecteur de code-barres / QR</p>
      <div class="lk-grid">${rows.map(r => { const tr = tripOf(r.voyage); return `<section class="card lk-c"><div class="card-b"><div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><div><div class="eyebrow">${esc(isCol ? "Colis" : "Bagage")} · ${esc(r.ticket)}</div><h3 class="lk-t">${esc(isCol ? r.destinataire : r.expediteur)}</h3><span class="tiny">${esc(isCol ? r.telDestinataire : r.telephone)}</span></div>${pill(r.statut, s.lookup === "colis" ? byId["col-colis"].status.map : byId["bag-bagages"].status.map)}</div>
        <dl class="kv" style="margin-top:12px">${isCol ? `<dt>Expéditeur</dt><dd>${esc(r.expediteur)}</dd><dt>Contenu</dt><dd>${esc(r.description)} · ${r.nombre} colis · ${r.poids} ${esc(r.unite)}</dd><dt>Trajet</dt><dd>${esc(stS(trj(r.trajet).depart))} → ${esc(stS(r.destination))}</dd><dt>Voyage</dt><dd>${esc(r.voyage || "Non expédié")}${tr ? " · " + fdt(tr.arrivee) : ""}</dd><dt>Paiement</dt><dd>${esc(r.mode)}${r.mode === "Payé à l'arrivée" ? " · <b>" + money(r.montant) + " XAF à encaisser</b>" : ""}</dd>` : `<dt>Description</dt><dd>${esc(r.description)} · ${r.nombre} colis</dd><dt>Billet</dt><dd>${esc(r.ticketPassager || "—")}</dd><dt>Voyage</dt><dd>${esc(r.voyage)}${tr ? " · " + esc(tr.statut) : ""}</dd>`}</dl>
        <div style="margin-top:14px">${r.statut === ready ? `<button class="btn btn-p" data-give="${r.id}" style="width:100%">${ic("check")}${isCol ? "Livrer au destinataire" : "Remettre au voyageur"}</button>` : `<div class="tiny">${r.statut === (isCol ? "Livré" : "Retiré") ? "Déjà " + (isCol ? "livré" : "retiré") + (r.livre || r.retire ? " le " + fdate(r.livre || r.retire) : "") : r.statut === "Annulé" ? "Annulé" : "Pas encore arrivé à destination"}</div>`}</div></div></section>`; }).join("") || `<div class="empty"><b>Aucun résultat</b>Vérifiez le numéro ou le téléphone.</div>`}</div></div>`;
    const lq = $("#lq"); lq.oninput = () => { v.q = lq.value; lookup(s, body); const n = $("#lq"); n.focus(); n.setSelectionRange(v.q.length, v.q.length); };
    $$("[data-give]", body).forEach(b => b.onclick = async () => {
      const r = coll.find(x => x.id === b.dataset.give);
      if (isCol && r.mode === "Payé à l'arrivée" && !openSess("COURRIER2")) return E.alert({ title: "Caisse fermée", text: "Ce colis est payable à l'arrivée : ouvrez une session de caisse messagerie.", ok: "Compris", cancel: "" });
      const id = await E.alert({ title: isCol ? "Livrer " + r.ticket : "Remettre " + r.ticket, text: isCol ? `Vérifiez la CNI de ${r.destinataire}.${r.mode === "Payé à l'arrivée" ? " Encaissez " + money(r.montant) + " XAF." : ""}` : `Vérifiez le ticket et la pièce de ${r.expediteur}.`, input: "N° de pièce de la personne qui retire", ok: isCol ? "Livrer" : "Remettre" });
      if (!id) return;
      if (isCol) { r.statut = "Livré"; r.livre = TODAY; r.cniDestinataire = id; if (r.mode === "Payé à l'arrivée") { r.session = openSess("COURRIER2").numero; r.caisse = "COURRIER2"; } log(r, "Reçu → Livré · pièce " + id); }
      else { r.statut = "Retiré"; r.retire = TODAY; r.retraitPiece = id; log(r, "Arrivé → Retiré · pièce " + id); }
      E.toast((isCol ? "Livré · " : "Remis · ") + r.ticket, "check"); lookup(s, body);
    });
    setTimeout(() => { const n = $("#lq"); if (n && document.activeElement === document.body) n.focus(); }, 50);
  }

  /* ============================================================
     PARCEL SHIPPING / RECEPTION
     ============================================================ */
  function ship(s, body) {
    const v = V("ship");
    const trips = db.voyages.filter(x => x.dateDepart === TODAY && ["En attente", "En retard"].includes(x.statut)).sort((a, b) => a.heure.localeCompare(b.heure));
    const trip = trips.find(x => x.id === v.trip) || trips.find(x => db.colis.some(c => c.statut === "Enregistré" && stops(x.trajet).includes(c.destination))) || trips[0]; v.trip = trip && trip.id;
    $("#ph-act").innerHTML = trip ? `<button class="btn btn-s" id="sh-m">${ic("doc")}Bordereau de chargement</button>` : "";
    if (!trip) { body.innerHTML = '<div class="empty"><b>Aucun départ en attente aujourd\'hui</b>Les colis ne peuvent être chargés que sur un voyage qui n\'est pas encore parti.</div>'; return; }
    const st = stops(trip.trajet);
    const left = db.colis.filter(c => c.statut === "Enregistré" && st.includes(c.destination)), right = db.colis.filter(c => c.voyage === trip.numero && c.statut === "Expédié");
    const row = (c, dir) => `<div class="dl-r"><div><b>${esc(c.ticket)}</b><span>${esc(c.description)} · ${c.nombre} × ${c.poids} ${esc(c.unite)} → ${esc(stS(c.destination))}</span><span>${esc(c.expediteur)} → ${esc(c.destinataire)}</span></div><button class="icon-btn" data-mv="${c.id}" data-dir="${dir}" aria-label="${dir === "in" ? "Charger" : "Décharger"}">${ic(dir === "in" ? "right" : "left")}</button></div>`;
    body.innerHTML = `<div class="trips hz" style="margin-bottom:16px">${trips.map(x => `<button type="button" class="trip ${x === trip ? "on" : ""}" data-trip="${x.id}"><span class="trip-h">${x.heure}</span><span class="trip-t"><b>${esc(stS(trj(x.trajet).arrivee))}</b><span>${esc(x.numero)} · ${esc(x.vehicule || "—")} · ${db.colis.filter(c => c.voyage === x.numero && c.statut === "Expédié").length} colis</span></span></button>`).join("")}</div>
      <div class="dual2"><section class="card"><div class="card-h"><h2 class="card-t">En attente · ${esc(st.map(stS).join(", "))}</h2><button class="btn btn-l btn-sm" id="sh-all" ${left.length ? "" : "disabled"}>Tout charger ${ic("right")}</button></div><div class="card-b dl">${left.map(c => row(c, "in")).join("") || '<div class="empty">Aucun colis en attente pour ces destinations</div>'}</div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">Chargés · ${esc(trip.numero)} · ${esc(trip.vehicule || "")}</h2><span class="tiny num">${right.length} colis · ${right.reduce((a, c) => a + (+c.poids || 0), 0)} kg</span></div><div class="card-b dl">${right.map(c => row(c, "out")).join("") || '<div class="empty">Aucun colis chargé</div>'}</div></section></div>`;
    const re = () => ship(s, body);
    $$("[data-trip]", body).forEach(b => b.onclick = () => { v.trip = b.dataset.trip; re(); });
    $$("[data-mv]", body).forEach(b => b.onclick = () => { const c = db.colis.find(x => x.id === b.dataset.mv); if (b.dataset.dir === "in") { c.statut = "Expédié"; c.voyage = trip.numero; log(c, "Expédié · " + trip.numero); } else { c.statut = "Enregistré"; c.voyage = ""; log(c, "Déchargé de " + trip.numero); } re(); });
    $("#sh-all").onclick = () => { left.forEach(c => { c.statut = "Expédié"; c.voyage = trip.numero; log(c, "Expédié · " + trip.numero); }); E.toast(left.length + " colis chargés sur " + trip.numero, "box"); re(); };
    $("#sh-m").onclick = () => paper(`<div class="ph2"><div><h2>Bordereau de chargement</h2><div style="color:#666">${esc(trip.numero)} · ${esc(trj(trip.trajet).libelle)} · ${trip.heure} · ${esc(trip.vehicule || "")}</div></div><div style="text-align:right;color:#666">${right.length} colis</div></div><table><thead><tr><th>N°</th><th>Destination</th><th>Expéditeur</th><th>Destinataire</th><th>Contenu</th><th class="r">Nb</th><th class="r">Poids</th></tr></thead><tbody>${right.map(c => `<tr><td>${esc(c.ticket)}</td><td>${esc(stS(c.destination))}</td><td>${esc(c.expediteur)}</td><td>${esc(c.destinataire)} · ${esc(c.telDestinataire)}</td><td>${esc(c.description)}</td><td class="r">${c.nombre}</td><td class="r">${c.poids} ${esc(c.unite)}</td></tr>`).join("")}</tbody></table><p style="color:#666;margin-top:24px">Signature du chauffeur : ____________________ &nbsp;&nbsp; Signature de l'agent : ____________________</p>`, "Bordereau · " + trip.numero);
  }
  function receive(s, body) {
    const rows = db.colis.filter(c => c.statut === "Expédié").map(c => ({ c, t: tripOf(c.voyage) })).sort((a, b) => (b.t ? b.t.arrivee : "").localeCompare(a.t ? a.t.arrivee : ""));
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="rc-all">${ic("check")}Réceptionner tout (voyages arrivés)</button>`;
    body.innerHTML = `<section class="card"><div class="tw"><table class="t"><thead><tr><th>N° colis</th><th>Voyage</th><th>Arrivée</th><th>Destination</th><th>Destinataire</th><th>Contenu</th><th class="r">Nb</th><th class="r">Reçus</th><th class="r">Perdus</th><th class="r">Endommagés</th><th></th></tr></thead><tbody>${rows.map(({ c, t }) => { const ok = t && t.statut === "Arrivé"; return `<tr data-rc="${c.id}"><td style="font-family:var(--mono);font-size:12.5px">${esc(c.ticket)}</td><td>${esc(c.voyage)}</td><td>${t ? (ok ? fdt(t.arrivee) : pill(t.statut, byId["voy-voyages"].status.map)) : "—"}</td><td>${esc(stS(c.destination))}</td><td>${esc(c.destinataire)}</td><td class="wrap">${esc(c.description)}</td><td class="r num">${c.nombre}</td><td><input class="in num rcn" data-f="recus" value="${c.nombre}" ${ok ? "" : "disabled"} aria-label="Reçus"></td><td><input class="in num rcn" data-f="perdus" value="0" ${ok ? "" : "disabled"} aria-label="Perdus"></td><td><input class="in num rcn" data-f="endommages" value="0" ${ok ? "" : "disabled"} aria-label="Endommagés"></td><td class="r"><button class="btn btn-o btn-sm" data-go-rc="${c.id}" ${ok ? "" : "disabled"}>Réceptionner</button></td></tr>`; }).join("") || '<tr><td colspan="11" class="empty"><b>Aucun colis en transit</b>Les colis expédiés apparaissent ici dès que leur voyage est parti.</td></tr>'}</tbody></table></div></section>`;
    const doRc = id => { const tr = $(`tr[data-rc="${id}"]`, body), c = db.colis.find(x => x.id === id); const g = k => +$(`[data-f="${k}"]`, tr).value || 0; const a = g("recus"), p = g("perdus"), d = g("endommages"); if (a + p + d !== +c.nombre) { $$(".rcn", tr).forEach(i => i.classList.add("err")); E.toast("Reçus + perdus + endommagés doit faire " + c.nombre, "x"); return false; } Object.assign(c, { recus: a, perdus: p, endommages: d, statut: p === +c.nombre ? "Perdu" : d > 0 && a === 0 ? "Endommagé" : "Reçu" }); log(c, `Réceptionné : ${a} reçu(s), ${p} perdu(s), ${d} endommagé(s)`); if (c.statut === "Reçu") db.smsHistorique.unshift({ id: uid("sm"), date: TODAY + " " + new Date().toTimeString().slice(0, 5), nom: c.destinataire, telephone: c.telDestinataire, message: `Bonjour ${c.destinataire}, votre colis ${c.ticket} est disponible à l'agence de ${stS(c.destination)}. Munissez-vous de votre CNI.`, sms: 1, auto: "Oui", statut: "En file" }); return true; };
    $$("[data-go-rc]", body).forEach(b => b.onclick = () => { if (doRc(b.dataset.goRc)) { E.toast("Colis réceptionné · SMS au destinataire", "check"); receive(s, body); } });
    $("#rc-all").onclick = () => { const ids = rows.filter(x => x.t && x.t.statut === "Arrivé").map(x => x.c.id); if (!ids.length) return E.toast("Aucun colis de voyage arrivé", "x"); let n = 0; ids.forEach(id => doRc(id) && n++); E.toast(n + " colis réceptionnés", "check"); receive(s, body); };
  }

  /* ============================================================
     MY TILL (cash session)
     ============================================================ */
  function till(s, body) {
    const v = V("till"); v.caisse = v.caisse || "GUICHET33"; const P = db.params;
    const c = db.caisses.find(x => x.code === v.caisse), se = openSess(v.caisse), T = E.sessTotals(se);
    const pend = db.demandes.filter(d => d.caisse === v.caisse && d.statut === "En attente").length;
    $("#ph-act").innerHTML = `<select class="in" id="tl-c" style="height:38px;width:auto" aria-label="Caisse">${db.caisses.filter(x => x.nature !== "Principal").map(x => `<option value="${x.code}" ${x.code === v.caisse ? "selected" : ""}>${esc(x.code + " · " + x.designation)}</option>`).join("")}</select>`;
    if (!se) {
      body.innerHTML = `<section class="card till-off" data-tour="till"><div class="card-b"><span class="till-ic">${ic("lock")}</span><h2 class="h2">Caisse fermée</h2><p class="sub" style="margin:4px 0 18px">${esc(c.designation)} · ${esc(agL(c.agence))}${pend ? ` · ${pend} demande(s) d'explication en attente` : ""}</p>
        <div class="fg" style="max-width:420px;margin:0 auto"><div class="f s6"><label for="tl-f">Fond de caisse</label><div class="unit"><input class="in num" id="tl-f" value="20 000" inputmode="numeric"><em>XAF</em></div></div></div>
        <button class="btn btn-p" id="tl-o" style="margin-top:16px;min-width:240px">${ic("unlock")}Ouvrir la session</button></div></section>`;
      $("#tl-o").onclick = () => { if (pend >= P.maxDemandes) return E.alert({ title: "Ouverture refusée", text: `${pend} demandes d'explication sont en attente pour cette caisse (maximum ${P.maxDemandes}). Le chef de caisse doit les traiter.`, ok: "Compris", cancel: "" }); const fond = +$("#tl-f").value.replace(/\D/g, "") || 0; P.dernierSes++; const n = { id: uid("se"), numero: fmtNo(P.fmtSes, P.dernierSes, P.tailleSes), caisse: v.caisse, ouverture: TODAY + " " + new Date().toTimeString().slice(0, 5), fermeture: "", cloture: "", fond, ventes: 0, depenses: 0, soldeFinal: fond, soldeReel: 0, ecart: 0, statut: "Ouverte", billetage: {}, observation: "", _log: [] }; log(n, P.libOuverture + " · fond " + money(fond)); db.sessions.unshift(n); c.statut = "Ouverte"; E.toast("Session " + n.numero + " ouverte", "unlock"); till(s, body); };
    } else {
      const tk = db.reservations.filter(t => t.session === se.numero).slice(0, 8);
      body.innerHTML = `<div class="kpis" data-tour="till"><div class="kpi"><span class="kpi-l">Fond de caisse</span><span class="kpi-v">${money(se.fond)}</span><span class="kpi-d">ouvert ${fdt(se.ouverture)}</span></div><div class="kpi"><span class="kpi-l">Billets</span><span class="kpi-v">${money(T.billets)}</span><span class="kpi-d">${T.n} billet(s)</span></div><div class="kpi"><span class="kpi-l">Bagages</span><span class="kpi-v">${money(T.bagages)}</span><span class="kpi-d">XAF</span></div><div class="kpi"><span class="kpi-l">Colis</span><span class="kpi-v">${money(T.colis)}</span><span class="kpi-d">XAF</span></div><div class="kpi"><span class="kpi-l">Dépenses</span><span class="kpi-v">${money(T.depenses)}</span><span class="kpi-d">remboursements inclus</span></div><div class="kpi dark"><span class="kpi-l">Solde théorique</span><span class="kpi-v">${money(T.theo)}</span><span class="kpi-d">${esc(se.numero)}</span></div></div>
        <div class="grid2" style="grid-template-columns:1.6fr 1fr"><section class="card"><div class="card-h"><h2 class="card-t">Derniers billets de la session</h2><button class="btn btn-l btn-sm" id="tl-j">Journal complet ${ic("chev")}</button></div><div class="card-b" style="padding-top:6px"><div class="tw"><table class="t"><tbody>${tk.map(t => `<tr><td style="font-family:var(--mono);font-size:12.5px">${esc(t.ticket)}</td><td>${esc(t.client)}</td><td>${esc(t.trajet)} · ${t.siege}</td><td class="r num">${money(t.avance)}</td></tr>`).join("") || '<tr><td class="empty"><b>Aucune vente</b>Vendez un billet depuis Billetterie › Vente.</td></tr>'}</tbody></table></div></div></section>
        <section class="card"><div class="card-h"><h2 class="card-t">Session ${esc(se.numero)}</h2></div><div class="card-b"><dl class="kv"><dt>Caisse</dt><dd>${esc(c.designation)}</dd><dt>Ouverture</dt><dd>${fdt(se.ouverture)}</dd><dt>Tolérance</dt><dd>+${money(P.excedentMax)} / −${money(P.manquantMax)} XAF</dd><dt>Demandes en attente</dt><dd>${pend}</dd></dl><button class="btn btn-p" id="tl-x" style="width:100%;margin-top:16px">${ic("lock")}Compter et fermer la session</button><button class="btn btn-l" id="tl-s" style="width:100%;margin-top:6px">${ic("ticket")}Aller à la vente</button></div></section></div>`;
      $("#tl-j").onclick = () => RUN.sessionJournal(s, se); $("#tl-s").onclick = () => { V("sale").caisse = v.caisse; go("bil-vente"); };
      $("#tl-x").onclick = () => billetage(v.caisse, T.theo, (total, cnt, to, obs) => {
        const gap = total - T.theo;
        Object.assign(se, { statut: "Fermée", fermeture: TODAY + " " + new Date().toTimeString().slice(0, 5), ventes: T.billets + T.bagages + T.colis, depenses: T.depenses, soldeFinal: T.theo, soldeReel: total, ecart: gap, billetage: cnt, observation: obs }); log(se, P.libFermeture + " · compté " + money(total) + " · écart " + money(gap));
        if (gap) db.operations.unshift({ id: uid("op"), piece: E.nextPiece(gap > 0 ? "Recette" : "Dépense"), date: TODAY, nature: gap > 0 ? "Recette" : "Dépense", groupe: "Agence", operation: gap > 0 ? P.objetExcedent : P.objetManquant, tresor: v.caisse, contrepartie: "", vehicule: "", voyage: "", montant: Math.abs(gap), libelle: (gap > 0 ? P.objetExcedent : P.objetManquant) + " · " + se.numero, detail: "Compte " + (gap > 0 ? P.cptExcedent : P.cptManquant), pj: "", statut: "Validée", _log: [] });
        if (Math.abs(gap) > (gap > 0 ? P.excedentMax : P.manquantMax)) { const d = { id: uid("de"), numero: fmtNo(P.fmtDem, ++P.dernierDem, P.tailleDem), session: se.numero, caisse: v.caisse, date: TODAY, objet: (gap > 0 ? P.objetExcedent : P.objetManquant) + " de " + money(Math.abs(gap)) + " XAF", delai: P.delaiReponse, contenu: "Merci de justifier l'écart constaté à la fermeture de la session " + se.numero + ".", reponse: "", dateReponse: "", statut: "En attente", _log: [] }; db.demandes.unshift(d); }
        if (to && total) db.operations.unshift({ id: uid("op"), piece: E.nextPiece("Transfert"), date: TODAY, nature: "Transfert", groupe: "Transfert", operation: "Fermeture de caisse", tresor: v.caisse, contrepartie: to, vehicule: "", voyage: "", montant: total, libelle: "Versement " + se.numero, detail: "", pj: "", statut: "Validée", _log: [] }), (treasury(to) || {}).solde += total;
        c.statut = "Fermée"; E.toast(gap === 0 ? "Session fermée · caisse juste" : "Session fermée · écart " + (gap > 0 ? "+" : "−") + money(Math.abs(gap)) + " XAF", gap === 0 ? "check" : "x"); till(s, body);
      });
    }
    $("#tl-c").onchange = e => { v.caisse = e.target.value; till(s, body); };
  }

  /* ============================================================
     SMS
     ============================================================ */
  const listContacts = l => l.type === "Clients" ? db.clients.filter(c => c.points > 50).map(c => [c.nom, c.telephone]) : l.type === "Personnels" ? db.personnels.filter(p => p.statut === "Actif").map(p => [p.nom, p.telephone]) : l.type === "Réservations" ? db.reservations.filter(t => t.depart.startsWith(TODAY)).map(t => [t.client, t.telephone]) : (l.contacts || []).map(c => [c.nom, c.telephone]);
  function sms(s, body) {
    const v = V("sms"); if (!v.init) Object.assign(v, { init: 1, to: "Liste", liste: "FIDELES", nom: "", tel: "", msg: "" });
    const l = db.smsListes.find(x => x.code === v.liste) || db.smsListes[0];
    const rec = v.to === "Liste" ? listContacts(l) : v.tel ? [[v.nom, v.tel]] : [];
    const seg = v.msg.length <= 160 ? 1 : Math.ceil(v.msg.length / 153), total = rec.length * seg;
    body.innerHTML = `<div class="grid2" style="grid-template-columns:1.5fr 1fr"><section class="card"><div class="card-b"><div class="fg">
      <div class="f s6"><label>Destinataires</label><div class="seg" style="height:38px">${["Liste", "Contact"].map(x => `<button type="button" style="flex:1" class="${v.to === x ? "on" : ""}" data-to="${x}">${x === "Liste" ? "Liste de diffusion" : "Un contact"}</button>`).join("")}</div></div>
      ${v.to === "Liste" ? `<div class="f s6"><label for="sm-l">Liste</label><select class="in" id="sm-l">${db.smsListes.map(x => `<option value="${x.code}" ${x.code === v.liste ? "selected" : ""}>${esc(x.libelle)}</option>`).join("")}</select></div>` : `<div class="f s3"><label for="sm-n">Nom</label><input class="in" id="sm-n" value="${esc(v.nom)}"></div><div class="f s3"><label for="sm-t">Téléphone</label><input class="in" id="sm-t" value="${esc(v.tel)}" inputmode="tel"></div>`}
      <div class="f s6"><label for="sm-p">SMS prédéfini</label><select class="in" id="sm-p"><option value="">Message libre</option>${db.smsPredefinis.filter(x => x.statut === "Actif").map(x => `<option value="${x.id}">${esc(x.libelle)}</option>`).join("")}</select></div>
      <div class="f s6"><label for="sm-m">Message</label><textarea class="in" id="sm-m" rows="6" maxlength="918">${esc(v.msg)}</textarea><div class="fh" id="sm-c">${v.msg.length} caractère(s) · ${seg} SMS par destinataire</div></div></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:16px"><button class="btn btn-p" id="sm-go">${ic("send")}Envoyer à ${rec.length} destinataire(s)</button></div></div></section>
      <section class="card"><div class="card-h"><h2 class="card-t">Récapitulatif</h2></div><div class="card-b"><dl class="kv"><dt>Compte</dt><dd>TEC · expéditeur « TEC »</dd><dt>Solde</dt><dd class="num">${money(db.smsSolde)} SMS</dd><dt>Destinataires</dt><dd class="num">${rec.length}</dd><dt>SMS à débiter</dt><dd class="num" id="sm-tot">${total}</dd></dl><div class="phone"><div class="bubble" id="sm-b">${esc(v.msg || "Votre message apparaîtra ici.")}</div></div></div></section></div>`;
    const re = () => sms(s, body);
    $$("[data-to]", body).forEach(b => b.onclick = () => { v.to = b.dataset.to; re(); });
    const sl = $("#sm-l"); if (sl) sl.onchange = e => { v.liste = e.target.value; re(); };
    const sn = $("#sm-n"); if (sn) { sn.oninput = e => v.nom = e.target.value; $("#sm-t").onchange = e => { v.tel = e.target.value; re(); }; }
    $("#sm-p").onchange = e => { const t = db.smsPredefinis.find(x => x.id === e.target.value); if (t) { v.msg = t.message; re(); } };
    $("#sm-m").oninput = e => { v.msg = e.target.value; const sg = v.msg.length <= 160 ? 1 : Math.ceil(v.msg.length / 153); $("#sm-c").textContent = v.msg.length + " caractère(s) · " + sg + " SMS par destinataire"; $("#sm-b").textContent = v.msg || "Votre message apparaîtra ici."; $("#sm-tot").textContent = rec.length * sg; };
    $("#sm-go").onclick = async () => { const sg = v.msg.length <= 160 ? 1 : Math.ceil(v.msg.length / 153), tot = rec.length * sg; if (!v.msg.trim()) return E.toast("Écrivez un message", "x"); if (!rec.length) return E.toast("Aucun destinataire", "x"); if (tot > db.smsSolde) return E.alert({ title: "Crédit insuffisant", text: `${tot} SMS nécessaires, ${db.smsSolde} disponibles. Rechargez le compte.`, ok: "Compris", cancel: "" }); if (!await E.alert({ title: `Envoyer ${tot} SMS ?`, text: `${rec.length} destinataire(s) · ${sg} SMS chacun. Le crédit sera débité.`, ok: "Envoyer" })) return; const now = TODAY + " " + new Date().toTimeString().slice(0, 5); rec.forEach(([n, t]) => db.smsHistorique.unshift({ id: uid("sm"), date: now, nom: n, telephone: t, message: v.msg.replace(/\{client\}|\{destinataire\}/g, n), sms: sg, auto: "Non", statut: "Envoyé" })); db.smsSolde -= tot; if (v.to === "Liste") db.campagnes.unshift({ id: uid("cp"), liste: l.code, nom: "Envoi manuel " + now, expediteur: "TEC", debut: now, fin: now, total: rec.length, envoyes: rec.length, erreurs: 0, coef: sg, statut: "Terminée", message: v.msg }); E.toast(tot + " SMS envoyés", "send"); v.msg = ""; re(); };
  }
  function smsaccount(s, body) {
    const month = db.smsHistorique.filter(m => m.date.startsWith("2026-11")).reduce((a, m) => a + m.sms, 0);
    $("#ph-act").innerHTML = `<button class="btn btn-p" id="sa-r">${ic("plus")}Recharger</button>`;
    body.innerHTML = `<div class="kpis"><div class="kpi dark"><span class="kpi-l">Crédit disponible</span><span class="kpi-v">${money(db.smsSolde)}</span><span class="kpi-d">SMS</span></div><div class="kpi"><span class="kpi-l">Consommés en novembre</span><span class="kpi-v">${month}</span><span class="kpi-d">SMS</span></div><div class="kpi"><span class="kpi-l">Dernière recharge</span><span class="kpi-v">${money(db.smsRecharges[0].montant)}</span><span class="kpi-d">${fdate(db.smsRecharges[0].date)}</span></div></div>
      <section class="card"><div class="card-h"><h2 class="card-t">Recharges</h2></div><div class="tw"><table class="t"><thead><tr><th>Date</th><th class="r">Ancien solde</th><th class="r">Montant</th><th class="r">Nouveau solde</th></tr></thead><tbody>${db.smsRecharges.map(r => `<tr><td>${fdate(r.date)}</td><td class="r num">${money(r.ancien)}</td><td class="r num">+${money(r.montant)}</td><td class="r num">${money(r.nouveau)}</td></tr>`).join("")}</tbody></table></div></section>`;
    $("#sa-r").onclick = async () => { const x = await E.alert({ title: "Recharger le compte SMS", text: "Nombre de SMS achetés auprès de l'agrégateur.", input: "Nombre de SMS", ok: "Recharger" }); if (!x) return; const n = +x.replace(/\D/g, ""); if (!(n > 0)) return E.toast("Montant invalide", "x"); db.smsRecharges.unshift({ id: uid("sr"), date: TODAY, ancien: db.smsSolde, montant: n, nouveau: db.smsSolde + n }); db.smsSolde += n; E.toast("Compte rechargé · +" + money(n) + " SMS", "check"); smsaccount(s, body); };
  }

  /* ============================================================
     REPORTS
     ============================================================ */
  const inP = (d, f) => (!f.du || d >= f.du) && (!f.au || d <= f.au);
  const tripF = (v, f) => inP(v.dateDepart, f) && (!f.depart || trj(v.trajet).depart === f.depart) && (!f.arrivee || trj(v.trajet).arrivee === f.arrivee) && (!f.categorie || v.categorie === f.categorie) && (!f.vehicule || v.vehicule === f.vehicule) && (!f.partenaire || (veh(v.vehicule) || {}).partenaire === f.partenaire);
  const tbl = (H, rows, foot, right) => `<table><thead><tr>${H.map((h, i) => `<th class="${(right || []).includes(i) ? "r" : ""}">${esc(h)}</th>`).join("")}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((x, i) => `<td class="${(right || []).includes(i) ? "r" : ""}">${typeof x === "number" ? money(x) : esc(x)}</td>`).join("")}</tr>`).join("") || `<tr><td colspan="${H.length}">Aucune donnée pour ces paramètres</td></tr>`}</tbody>${foot ? `<tfoot><tr>${foot.map((x, i) => `<td class="${(right || []).includes(i) ? "r" : ""}">${typeof x === "number" ? money(x) : esc(x)}</td>`).join("")}</tr></tfoot>` : ""}</table>`;
  const sum = (rows, i) => rows.reduce((a, r) => a + (+r[i] || 0), 0);
  const per = f => `du ${fdate(f.du)} au ${fdate(f.au)}`;
  const REPORTS = {
    voyages(f) { const xs = db.voyages.filter(v => tripF(v, f) && v.dateDepart <= TODAY); const H = ["Date", "Heure", "Voyage", "Trajet", "Cat.", "Véhicule", "Statut", "Passagers", "Remplissage", "Billets", "Bagages", "Colis", "Total"]; const rows = xs.map(v => { const L = E.tripLedger(v), n = sold(v).length; return [fdate(v.dateDepart), v.heure, v.numero, v.trajet, v.categorie, v.vehicule || "—", v.statut, n, Math.round(n / Math.max(1, v.enVente) * 100) + " %", L.billets, L.bagages, L.colis, L.billets + L.bagages + L.colis]; }); const R = [7, 9, 10, 11, 12]; return { html: head("État des voyages", per(f) + " · " + xs.length + " voyages") + `<div class="meta"><div><span>Voyages</span>${xs.length}</div><div><span>Passagers</span>${sum(rows, 7)}</div><div><span>Billets</span>${money(sum(rows, 9))}</div><div><span>Bagages</span>${money(sum(rows, 10))}</div><div><span>Colis</span>${money(sum(rows, 11))}</div></div>` + tbl(H, rows, ["Total", "", "", "", "", "", "", sum(rows, 7), "", sum(rows, 9), sum(rows, 10), sum(rows, 11), sum(rows, 12)], R), csv: csvOf(H, rows) }; },
    reservations(f) { const xs = db.reservations.filter(t => inP(t.cree, f) && (!f.depart || trj(t.trajet).depart === f.depart) && (!f.arrivee || t.destination === f.arrivee) && (!f.categorie || t.categorie === f.categorie) && (!f.caisse || t.caisse === f.caisse) && (!f.mode || t.mode === f.mode) && (!f.statut || t.statut === f.statut)); const byM = {}; xs.forEach(t => byM[t.mode] = (byM[t.mode] || 0) + (+t.avance || 0)); const H = ["Billet", "Vendu le", "Voyageur", "Trajet", "Destination", "Départ", "Siège", "Caisse", "Mode", "Statut", "Montant", "Payé"]; const rows = xs.slice(0, 400).map(t => [t.ticket, fdate(t.cree), t.client, t.trajet, stS(t.destination), fdt(t.depart), String(t.siege), t.caisse, t.mode, t.statut, t.montant, t.avance]); return { html: head("État des billets", per(f) + " · " + xs.length + " billets") + `<div class="meta">${Object.entries(byM).map(([k, v]) => `<div><span>${esc(k)}</span>${money(v)}</div>`).join("")}<div><span>Total encaissé</span>${money(xs.reduce((a, t) => a + (+t.avance || 0), 0))}</div></div>` + tbl(H, rows, ["Total", "", "", "", "", "", "", "", "", "", sum(rows, 10), sum(rows, 11)], [10, 11]) + (xs.length > 400 ? `<p style="color:#666">400 premières lignes affichées · export CSV complet.</p>` : ""), csv: csvOf(H, xs.map(t => [t.ticket, t.cree, t.client, t.trajet, t.destination, t.depart, t.siege, t.caisse, t.mode, t.statut, t.montant, t.avance])) }; },
    bagages(f) { const xs = db.bagages.filter(b => inP(b.saisie, f) && (!f.caisse || b.caisse === f.caisse)); const H = ["Ticket", "Saisi le", "Voyageur", "Voyage", "Type", "Description", "Nb", "Statut", "Montant"]; const rows = xs.map(b => [b.ticket, fdate(b.saisie), b.expediteur, b.voyage, b.typeBagage, b.description, String(b.nombre), b.statut, b.montant]); return { html: head("État des bagages", per(f) + " · " + xs.length + " bagages") + tbl(H, rows, ["Total", "", "", "", "", "", "", "", sum(rows, 8)], [8]), csv: csvOf(H, rows) }; },
    colis(f) { const xs = db.colis.filter(c => inP(c.saisie, f) && (!f.caisse || c.caisse === f.caisse) && (!f.statut || c.statut === f.statut) && (!f.arrivee || c.destination === f.arrivee) && (!f.depart || trj(c.trajet).depart === f.depart)); const liv = xs.filter(c => c.livre); const H = ["N°", "Saisi le", "Destination", "Expéditeur", "Destinataire", "Contenu", "Voyage", "Statut", "Mode", "Montant"]; const rows = xs.map(c => [c.ticket, fdate(c.saisie), stS(c.destination), c.expediteur, c.destinataire, c.description, c.voyage || "—", c.statut, c.mode, c.montant]); return { html: head("État du colisage", per(f) + " · " + xs.length + " colis") + `<div class="meta"><div><span>Colis</span>${xs.length}</div><div><span>Livrés</span>${liv.length}</div><div><span>Délai moyen de livraison</span>${liv.length ? (liv.reduce((a, c) => a + (Date.parse(c.livre) - Date.parse(c.saisie)) / 864e5, 0) / liv.length).toFixed(1).replace(".", ",") + " j" : "—"}</div><div><span>Chiffre d'affaires</span>${money(sum(rows, 9))}</div></div>` + tbl(H, rows, ["Total", "", "", "", "", "", "", "", "", sum(rows, 9)], [9]), csv: csvOf(H, rows) }; },
    recettes(f) { const days = {}; const add = (d, k, m) => { if (!inP(d, f)) return; days[d] = days[d] || { b: 0, g: 0, c: 0, a: 0 }; days[d][k] += m; }; db.reservations.filter(t => !["Annulé", "Remboursé"].includes(t.statut) && (!f.caisse || t.caisse === f.caisse)).forEach(t => add(t.cree, "b", +t.avance || 0)); db.bagages.filter(b => b.statut !== "Annulé" && (!f.caisse || b.caisse === f.caisse)).forEach(b => add(b.saisie, "g", +b.montant || 0)); db.colis.filter(c => c.statut !== "Annulé" && (!f.caisse || c.caisse === f.caisse)).forEach(c => add(c.saisie, "c", +c.montant || 0)); db.operations.filter(o => o.nature === "Recette" && o.statut === "Validée" && (!f.caisse || o.tresor === f.caisse)).forEach(o => add(o.date, "a", o.montant)); const H = ["Date", "Billets", "Bagages", "Colis", "Autres recettes", "Total"]; const rows = Object.keys(days).sort().map(d => { const x = days[d]; return [fdate(d), x.b, x.g, x.c, x.a, x.b + x.g + x.c + x.a]; }); return { html: head("Liste des recettes", per(f)) + tbl(H, rows, ["Total", sum(rows, 1), sum(rows, 2), sum(rows, 3), sum(rows, 4), sum(rows, 5)], [1, 2, 3, 4, 5]), csv: csvOf(H, rows) }; },
    depenses(f) { const xs = db.operations.filter(o => o.nature === "Dépense" && o.statut === "Validée" && inP(o.date, f) && (!f.caisse || o.tresor === f.caisse)); const byG = {}; xs.forEach(o => byG[o.groupe] = (byG[o.groupe] || 0) + o.montant); const H = ["Date", "Pièce", "Groupe", "Opération", "Trésorerie", "Voyage / véhicule", "Libellé", "Montant"]; const rows = xs.map(o => [fdate(o.date), o.piece, o.groupe, o.operation, o.tresor, o.voyage || o.vehicule || "—", o.libelle, o.montant]); return { html: head("Liste des dépenses", per(f) + " · " + xs.length + " opérations") + `<div class="meta">${Object.entries(byG).map(([k, v]) => `<div><span>${esc(k === "Voyage" ? "Frais de route" : k)}</span>${money(v)}</div>`).join("")}</div>` + tbl(H, rows, ["Total", "", "", "", "", "", "", sum(rows, 7)], [7]), csv: csvOf(H, rows) }; },
    flux(f) { const all = db.caisses.concat(db.banques); const H = ["Trésorerie", "Entrées", "Sorties", "Variation", "Solde actuel"]; const rows = all.map(t => { let i = 0, o = 0; db.operations.filter(x => x.statut === "Validée" && inP(x.date, f)).forEach(x => { if (x.tresor === t.code) { if (x.nature === "Recette") i += x.montant; else o += x.montant; } if (x.contrepartie === t.code && x.nature === "Transfert") i += x.montant; }); db.sessions.filter(se => se.caisse === t.code && inP(se.ouverture.slice(0, 10), f)).forEach(se => i += se.ventes || 0); return [t.designation, i, o, i - o, t.solde]; }).filter(r => r[1] || r[2] || r[4]); return { html: head("Flux de trésorerie", per(f)) + tbl(H, rows, ["Total", sum(rows, 1), sum(rows, 2), sum(rows, 3), sum(rows, 4)], [1, 2, 3, 4]), csv: csvOf(H, rows) }; },
    sessions(f) { const xs = db.sessions.filter(se => inP(se.ouverture.slice(0, 10), f) && (!f.caisse || se.caisse === f.caisse)); const H = ["Session", "Caisse", "Ouverture", "Fermeture", "Fond", "Ventes", "Théorique", "Réel", "Excédent", "Manquant", "Statut"]; const rows = xs.map(se => { const T = E.sessTotals(se); return [se.numero, se.caisse, fdt(se.ouverture), fdt(se.fermeture), se.fond, se.statut === "Ouverte" ? T.billets + T.bagages + T.colis : se.ventes, se.statut === "Ouverte" ? T.theo : se.soldeFinal, se.statut === "Ouverte" ? 0 : se.soldeReel, se.ecart > 0 ? se.ecart : 0, se.ecart < 0 ? -se.ecart : 0, se.statut]; }); return { html: head("Journaux de vente", per(f) + " · " + xs.length + " sessions") + tbl(H, rows, ["Total", "", "", "", sum(rows, 4), sum(rows, 5), sum(rows, 6), sum(rows, 7), sum(rows, 8), sum(rows, 9), ""], [4, 5, 6, 7, 8, 9]), csv: csvOf(H, rows) }; },
    recap(f) { const g = f.grouper || "jour"; const G = {}; db.voyages.filter(v => tripF(v, f) && v.dateDepart <= TODAY && v.statut !== "Annulé").forEach(v => { const k = g === "jour" ? v.dateDepart : g === "trajet" ? v.trajet : g === "vehicule" ? v.vehicule || "—" : g === "categorie" ? v.categorie : "—"; const L = E.tripLedger(v); const x = G[k] = G[k] || [0, 0, 0, 0, 0, 0, 0]; x[0]++; x[1] += sold(v).length; x[2] += L.billets; x[3] += L.bagages; x[4] += L.colis; x[5] += L.frais; x[6] += L.commission; }); if (g === "caisse") { Object.keys(G).forEach(k => delete G[k]); db.reservations.filter(t => inP(t.cree, f) && !["Annulé", "Remboursé"].includes(t.statut)).forEach(t => { const x = G[t.caisse] = G[t.caisse] || [0, 0, 0, 0, 0, 0, 0]; x[1]++; x[2] += +t.avance || 0; }); } const H = [{ jour: "Jour", trajet: "Trajet", vehicule: "Véhicule", categorie: "Catégorie", caisse: "Caisse" }[g], "Voyages", "Passagers", "Billets", "Bagages", "Colis", "Frais de route", "Commission", "Net"]; const rows = Object.keys(G).sort().map(k => { const x = G[k]; return [g === "jour" ? fdate(k) : k, x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[2] + x[3] + x[4] - x[5]]; }); return { html: head("État récapitulatif", per(f) + " · par " + H[0].toLowerCase()) + tbl(H, rows, ["Total"].concat([1, 2, 3, 4, 5, 6, 7, 8].map(i => sum(rows, i))), [1, 2, 3, 4, 5, 6, 7, 8]), csv: csvOf(H, rows) }; },
    analyse(f) { const H = ["Véhicule", "Partenaire", "Voyages", "Km", "Recette brute", "Frais de route", "Dépenses véhicule", "Commission", "Net partenaire", "Résultat compagnie"]; const rows = db.vehicules.filter(v => (!f.vehicule || v.immat === f.vehicule) && (!f.partenaire || v.partenaire === f.partenaire)).map(ve => { const xs = db.voyages.filter(v => v.vehicule === ve.immat && inP(v.dateDepart, f) && v.dateDepart <= TODAY && v.statut !== "Annulé"); let b = 0, fr = 0, c = 0, km = 0; xs.forEach(v => { const L = E.tripLedger(v); b += L.brut; fr += L.frais; c += L.commission; km += trj(v.trajet).km; }); const dv = db.operations.filter(o => o.vehicule === ve.immat && o.groupe === "Véhicule" && o.statut === "Validée" && inP(o.date, f)).reduce((a, o) => a + o.montant, 0); const own = ve.partenaire === "TEC"; return [ve.immat, ve.partenaire, xs.length, km, b, fr, dv, own ? 0 : c, own ? 0 : b - c - fr - dv, own ? b - fr - dv : c]; }).filter(r => r[2]); return { html: head("Analyse financière", per(f)) + tbl(H, rows, ["Total", "", sum(rows, 2), sum(rows, 3), sum(rows, 4), sum(rows, 5), sum(rows, 6), sum(rows, 7), sum(rows, 8), sum(rows, 9)], [2, 3, 4, 5, 6, 7, 8, 9]) + `<p style="color:#666;margin-top:12px">Flotte propre (TEC) : résultat = recette − frais − dépenses. Véhicules de partenaires : la compagnie conserve la commission, le reste est reversé.</p>`, csv: csvOf(H, rows) }; },
    fiscal(f) { const tva = db.params.tvaMessagerie / 100; const lines = []; const tk = db.reservations.filter(t => inP(t.cree, f) && !["Annulé", "Remboursé"].includes(t.statut)); const byRate = {}; tk.forEach(t => { const fr = fare(t.trajet, t.destination, t.categorie, t.typeVoyage) || { tva: 0 }; const r = +fr.tva || 0; byRate[r] = (byRate[r] || 0) + (+t.avance || 0); }); Object.entries(byRate).forEach(([r, ttc]) => lines.push(["Transport de voyageurs", r + " %", Math.round(ttc / (1 + r / 100)), Math.round(ttc - ttc / (1 + r / 100)), ttc])); const msg = db.colis.filter(c => inP(c.saisie, f) && c.statut !== "Annulé").reduce((a, c) => a + (+c.montant || 0), 0) + db.bagages.filter(b => inP(b.saisie, f) && b.statut !== "Annulé").reduce((a, b) => a + (+b.montant || 0), 0); lines.push(["Messagerie (colis, bagages)", db.params.tvaMessagerie + " %", Math.round(msg / (1 + tva)), Math.round(msg - msg / (1 + tva)), msg]); const oth = db.operations.filter(o => o.nature === "Recette" && o.statut === "Validée" && inP(o.date, f)).reduce((a, o) => a + o.montant, 0); lines.push(["Autres produits", "—", oth, 0, oth]); const H = ["Nature de recette", "Taux de TVA", "Base HT", "TVA collectée", "TTC"]; return { html: head("État fiscal", per(f)) + `<p style="color:#666;margin:0 0 12px">Calculé exclusivement sur les ventes et opérations réelles validées du module. Taux selon la Tarification et le Paramétrage ; à rapprocher de la déclaration établie dans G-Accounting.</p>` + tbl(H, lines, ["Total", "", sum(lines, 2), sum(lines, 3), sum(lines, 4)], [2, 3, 4]), csv: csvOf(H, lines) }; }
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
            : `<h4>Règles de gestion</h4><ul>${(doc.rules || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul><h4>Implémentation (Django + Angular/Next.js)</h4><ul>${(doc.logic || []).map(x => `<li>${esc(x)}</li>`).join("") || "<li>—</li>"}</ul>${s.coll ? `<h4>API REST</h4><pre class="code">GET    /api/bus/${s.coll}/?search=&amp;status=&amp;page=
POST   /api/bus/${s.coll}/
GET    /api/bus/${s.coll}/{id}/
PATCH  /api/bus/${s.coll}/{id}/
DELETE /api/bus/${s.coll}/{id}/${(s.workflow || []).map(w => `\nPOST   /api/bus/${s.coll}/{id}/${w.id}/`).join("")}</pre>` : ""}`}</div>`;
      $("#dx", d).onclick = () => d.remove();
      $$("[data-dt]", d).forEach(b => b.onclick = () => { tab = b.dataset.dt; paint(); });
      $$("[data-fl]", d).forEach(b => b.onclick = () => { go(b.dataset.fl); s = byId[b.dataset.fl]; paint(); });
    };
    paint(); document.body.appendChild(d);
    document.addEventListener("keydown", function k(e) { if (e.key === "Escape") { d.remove(); document.removeEventListener("keydown", k); } });
  }
  E.spec = spec;

  function palette() {
    const acts = [{ g: "Actions", t: "Vendre un billet", run: () => go("bil-vente") }, { g: "Actions", t: "Nouveau colis", run: () => { go("col-colis"); setTimeout(() => E.form("col-colis"), 50); } }, { g: "Actions", t: "Ouvrir ou fermer ma caisse", run: () => go("tres-caisse") }, { g: "Actions", t: "Contrôle avant départ", run: () => go("voy-controle") }, { g: "Actions", t: "Générer les voyages", run: () => RUN.generateTrips() }, { g: "Actions", t: "Démarrer la visite guidée", run: () => tour(0) }, { g: "Actions", t: "Changer de thème", run: () => theme.toggle() }];
    const all = SCREENS.filter(s => !s.hidden).map(s => ({ g: "Écrans", t: s.title, sub: MENUS.find(m => m.id === s.menu).label, run: () => go(s.id) })).concat(acts)
      .concat(db.voyages.filter(v => v.dateDepart >= dayIso(-1) && v.dateDepart <= dayIso(1)).map(v => ({ g: "Voyages", t: v.numero + " · " + v.heure + " " + stS(trj(v.trajet).arrivee), sub: fdate(v.dateDepart) + " · " + v.statut, run: () => { go("voy-voyages"); setTimeout(() => detail(byId["voy-voyages"], v), 60); } })))
      .concat(db.reservations.slice(0, 300).map(t => ({ g: "Billets", t: t.ticket + " · " + t.client, sub: t.trajet + " · " + t.statut, run: () => { go("bil-billets"); setTimeout(() => detail(byId["bil-billets"], t), 60); } })))
      .concat(db.colis.map(c => ({ g: "Colis", t: c.ticket + " · " + c.destinataire, sub: stS(c.destination) + " · " + c.statut, run: () => { go("col-colis"); setTimeout(() => detail(byId["col-colis"], c), 60); } })));
    const m = openModal(`<div class="pal" role="dialog" aria-modal="true" aria-label="Recherche"><input id="pi" placeholder="Rechercher un écran, un voyage, un billet, un colis…" aria-label="Rechercher"><div class="pal-l" id="pl"></div></div>`);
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
    { go: "tableau-de-bord", sel: ".side-nav", t: "Toute la gare, neuf espaces", p: "Configuration, Voyages, Billetterie, Bagages, Colisage, Trésorerie, Communication et Statistique. Le badge compte les départs du jour." },
    { go: "tableau-de-bord", sel: "[data-tour=board]", t: "Le tableau des départs", p: "Heure, destination, véhicule, remplissage et statut de chaque départ du jour. Cliquez une ligne pour le détail et les actions." },
    { go: "bil-vente", sel: "[data-tour=seatmap]", t: "Vendre en trois gestes", p: "Choisissez le départ, touchez un siège libre sur le plan, saisissez le voyageur : le prix vient de la grille tarifaire, le ticket s'imprime avec son QR code." },
    { go: "voy-controle", sel: "[data-tour=verdict]", t: "Pas de départ sans contrôle", p: "29 points de sécurité. Le verdict se calcule en direct ; un point bloquant interdit de démarrer le voyage." },
    { go: "voy-voyages", sel: "[data-tour=rowmenu]", t: "Le cycle de vie d'un voyage", p: "Démarrer, retarder, suspendre, terminer, annuler, mais aussi transborder, déclarer les non-partants, libérer les sièges, voir le bilan et le manifeste." },
    { go: "col-expedition", sel: ".dual2", t: "Les colis suivent les bus", p: "Chargez les colis en attente dans le départ du jour, puis réceptionnez-les à l'arrivée et livrez-les sur présentation de la CNI. Chaque étape envoie un SMS." },
    { go: "tres-caisse", sel: "[data-tour=till]", t: "Une caisse, une session", p: "Ouverture avec fond, suivi en direct de l'encaissé, billetage à la fermeture. Un écart hors tolérance crée une demande d'explication." },
    { go: "stat-analyse", sel: "[data-tour=generate]", t: "Des chiffres justes", p: "Onze états : voyages, billets, colis, recettes, dépenses, flux, sessions, récapitulatif, rentabilité par véhicule et état fiscal, tous calculés sur les opérations réelles." },
    { go: "stat-analyse", sel: "#b-pal", t: "Tout est à ⌘K", p: "Écrans, voyages, billets et colis se retrouvent depuis la recherche. Bonne visite !" }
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
    const today = db.voyages.filter(v => v.dateDepart === TODAY).length;
    d.innerHTML = `<div class="rise intro-brand"><img src="${window.HR_MARK || ""}" alt="" width="44" height="44"><span><b>Brainstore</b> G-Booking</span></div>
      <h1><span class="word" style="animation-delay:.08s">Les départs.</span> <span class="word" style="animation-delay:.22s;color:var(--fg)">Les billets.</span><br><span class="word" style="animation-delay:.36s">Les colis.</span></h1>
      <p class="rise" style="animation-delay:.5s">${SCREENS.length} écrans pour faire tourner une gare routière : planification, guichet, contrôle de sécurité, messagerie, caisses et états. Une proposition fonctionnelle, sans backend.</p>
      <div class="btns rise" style="animation-delay:.62s"><button class="btn btn-p" id="i-tour">${ic("spark")}Commencer la visite</button><button class="btn btn-o" id="i-open">Ouvrir l'application ${ic("chev")}</button></div>
      <div class="intro-stats rise" style="animation-delay:.76s"><div><b>${today}</b><span>départs aujourd'hui</span></div><div><b>${db.vehicules.length}</b><span>véhicules</span></div><div><b>${db.trajets.length}</b><span>lignes</span></div><div><b>⌘K</b><span>pour tout trouver</span></div></div>`;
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
