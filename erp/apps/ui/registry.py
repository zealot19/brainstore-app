"""Menus de l'application et registre des écrans (barre latérale, fil d'Ariane, ⌘K).

Chaque écran appartient à un module (ADMIN, BOOKING…) ; la barre latérale affiche
les menus du module courant et le bloc « Module » permet d'en changer."""
from dataclasses import dataclass, field

MODULES = [("ADMIN", "Administration"), ("BOOKING", "G-Booking · Transport"), ("HRPAYROLL", "G-HR & Payroll")]

MENUS = [
    {"id": "dash", "label": "Tableau de bord", "lead": "L'état de santé de la plateforme en un coup d'œil."},
    {"id": "conf", "label": "Configuration", "lead": "L'identité de l'entreprise, ses agences, ses devises et ses modèles de documents."},
    {"id": "secu", "label": "Sécurité", "lead": "Qui peut entrer, et ce que chacun peut faire, module par module."},
    {"id": "mail", "label": "Client de messagerie", "lead": "Les serveurs et comptes e-mail utilisés par l'ERP."},
    {"id": "surv", "label": "Surveillance", "lead": "Tracer chaque action, la répliquer entre sites, et l'auditer."},
    {"id": "perso", "label": "Espace personnel", "lead": "Profil, messagerie, calendrier et carnet d'adresses de l'utilisateur connecté."},
    # ── G-Booking (transport)
    {"id": "t-dash", "label": "Tableau de bord", "module": "BOOKING"},
    {"id": "t-conf", "label": "Configuration", "module": "BOOKING"},
    {"id": "voy", "label": "Voyages", "module": "BOOKING"},
    {"id": "bil", "label": "Billetterie", "module": "BOOKING"},
    {"id": "bag", "label": "Bagages", "module": "BOOKING"},
    {"id": "col", "label": "Colisage", "module": "BOOKING"},
    {"id": "tres", "label": "Trésorerie", "module": "BOOKING"},
    {"id": "com", "label": "Communication", "module": "BOOKING"},
    {"id": "stat", "label": "Statistique", "module": "BOOKING"},
    {"id": "hr-dash", "label": "Tableau de bord", "module": "HRPAYROLL", "lead": "Le pouls de l'entreprise en un coup d'œil."},
    {"id": "hr-conf", "label": "Configuration", "module": "HRPAYROLL",
     "lead": "Les règles du jeu : structure, référentiels et moteur de calcul."},
    {"id": "hr-rh", "label": "Gestion des RH", "module": "HRPAYROLL",
     "lead": "Du recrutement au départ, tout le cycle de vie du salarié."},
    {"id": "hr-paie", "label": "Gestion de la Paie", "module": "HRPAYROLL", "lead": "Préparer, simuler, valider, clôturer et payer."},
    {"id": "hr-rap", "label": "Rapports", "module": "HRPAYROLL", "lead": "Les états officiels, prêts à imprimer et à déclarer."},
]
for _m in MENUS:
    _m.setdefault("module", "ADMIN")
MENU_LABEL = {m["id"]: m["label"] for m in MENUS}


@dataclass
class Entry:
    id: str
    menu: str
    title: str
    url_name: str
    subtitle: str = ""
    priv: str = ""          # privilège de lecture requis ("" = tout utilisateur connecté)
    any_prefix: str = ""     # ou : n'importe quel privilège commençant par ce préfixe
    keywords: list = field(default_factory=list)
    url_args: tuple = ()

    @property
    def module(self):
        return MENU_MODULE.get(self.menu, "ADMIN")

    @property
    def url(self):
        from django.urls import reverse
        return reverse(self.url_name, args=self.url_args)

    def allowed(self, user):
        if not user.is_authenticated:
            return False
        if self.module != "ADMIN" and not module_installed(user, self.module):
            return False
        if self.any_prefix:
            from apps.iam.services.privileges import has_any
            return has_any(user, self.any_prefix)
        return not self.priv or user.has_priv(self.priv)


ENTRIES = [
    Entry("tableau-de-bord", "dash", "Tableau de bord", "plateforme:dashboard",
          "Utilisateurs, modules et licences, espace disque, sauvegardes, activité et maintenance.", any_prefix="ADMIN."),
    Entry("conf-parametrage", "conf", "Paramétrage", "core:settings",
          "Les informations légales de l'entreprise, utilisées sur tous les documents, et les règles de sécurité.",
          "ADMIN.parametrage.read"),
    Entry("conf-devises", "conf", "Devises", "conf-devises-list",
          "Les monnaies utilisées et leur taux de conversion vers la devise locale.", "ADMIN.devises.read"),
    Entry("conf-agences", "conf", "Agences", "conf-agences-list",
          "Les sites de l'entreprise. Chaque utilisateur est rattaché à une ou plusieurs agences.", "ADMIN.agences.read"),
    Entry("conf-modeles", "conf", "Modèles de documents", "conf-modeles-list",
          "Les gabarits d'impression de chaque module : en-têtes, pieds de page, tickets, bulletins, factures.",
          "ADMIN.modeles.read"),
    Entry("sec-profils", "secu", "Profils", "sec-profils-list",
          "Les rôles. Chaque profil ouvre des modules, des fonctions dans ces modules, puis des privilèges sur chaque fonction.",
          "ADMIN.profils.read"),
    Entry("sec-utilisateurs", "secu", "Utilisateurs", "sec-utilisateurs-list",
          "Les comptes de connexion, leurs profils et les agences où ils peuvent travailler.", "ADMIN.utilisateurs.read"),
    Entry("sec-modules", "secu", "Modules", "plateforme:modules",
          "Les modules installés, leurs versions, licences et politiques de sauvegarde.", "ADMIN.modules.read"),
    Entry("sec-sauvegardes", "secu", "Sauvegardes", "sec-sauvegardes-list",
          "Les points de restauration de chaque module : données (base) ou fichiers (pièces, documents).",
          "ADMIN.sauvegardes.read"),
    Entry("sec-import-export", "secu", "Import / Export", "sec-import-export-list",
          "Les routines de reprise de données : correspondance entre colonnes d'un fichier et champs des tables.",
          "ADMIN.routines.read"),
    Entry("mail-serveurs", "mail", "Serveurs", "mail-serveurs-list",
          "Les serveurs de réception (IMAP / POP) et d'envoi (SMTP) utilisés par l'ERP.", "ADMIN.messagerie.read"),
    Entry("mail-comptes", "mail", "Comptes e-mail", "mail-comptes-list",
          "Les boîtes aux lettres reliées aux utilisateurs pour envoyer et recevoir depuis l'ERP.", "ADMIN.messagerie.read"),
    Entry("surv-declencheurs", "surv", "Déclencheurs", "surv-declencheurs-list",
          "Les actions à tracer dans l'Historique et à répliquer vers les autres sites.", "ADMIN.declencheurs.read"),
    Entry("surv-historique", "surv", "Historique", "audit:history",
          "Toutes les actions tracées : qui, quand, sur quel site, avec la requête et la réponse.", "ADMIN.historique.read"),
    Entry("surv-replication", "surv", "Réplication", "sync-ui:replication",
          "Synchroniser les données de ce site avec le serveur central.", "ADMIN.replication.read"),
    Entry("perso-profil", "perso", "Mon profil", "espace:profile",
          "Mes informations, préférences, signature e-mail et mot de passe."),
    Entry("perso-messagerie", "perso", "Messagerie", "espace:mailbox",
          "Lire et envoyer des e-mails et des messages internes sans quitter l'ERP."),
    Entry("perso-calendrier", "perso", "Calendrier", "espace:calendar", "Mes tâches et rappels, au mois, avec priorités."),
    Entry("perso-contacts", "perso", "Carnet d'adresses", "perso-contacts-list", "Contacts publics (partagés) et privés."),
]
T = "BOOKING."
ENTRIES += [
    Entry("bk-dashboard", "t-dash", "Tableau de bord", "transport:dashboard",
          "Départs du jour, remplissage, recettes, colis en transit.", any_prefix=T),
    Entry("bk-parametrage", "t-conf", "Paramétrage", "transport:settings",
          "Numérotation, fidélité, archivage, comptes comptables, règles de caisse et de vente.", T + "parametrage.read"),
    Entry("bk-plans", "t-conf", "Plans des bus", "bk-plans-list", "La disposition des sièges de chaque modèle de bus.", T + "plans.read"),
    Entry("bk-stations", "t-conf", "Stations", "bk-stations-list", "Les gares et points d'arrêt du réseau.", T + "stations.read"),
    Entry("bk-partenaires", "t-conf", "Partenaires", "bk-partenaires-list",
          "Les propriétaires des véhicules exploités (flotte propre, sous-traitants).", T + "partenaires.read"),
    Entry("bk-vehicules", "t-conf", "Véhicules", "bk-vehicules-list",
          "La flotte : immatriculation, plan de bus, propriétaire et état.", T + "vehicules.read"),
    Entry("bk-documents", "t-conf", "Documents", "bk-documents-list",
          "Carte grise, assurance, visite technique, carte bleue, patente : dates d'expiration.", T + "documents.read"),
    Entry("bk-pannes", "t-conf", "Pannes", "bk-pannes-list", "Diagnostics et dépannages des véhicules.", T + "pannes.read"),
    Entry("bk-personnels", "t-conf", "Personnels navigants", "bk-personnels-list",
          "Chauffeurs, convoyeurs et coursiers affectés aux voyages.", T + "personnels.read"),
    Entry("bk-categories", "t-conf", "Catégories tarifaires", "bk-categories-list",
          "Les classes de service : Classique, VIP…", T + "categories.read"),
    Entry("bk-natures", "t-conf", "Natures des colis", "bk-natures-list",
          "La nature du contenu déclaré à l'expédition.", T + "natures.read"),
    Entry("bk-types", "t-conf", "Types de colis et bagages", "bk-types-list",
          "Les catégories de colis et de bagages, avec leur fourchette de prix.", T + "typescolis.read"),
    Entry("bk-trajets", "t-conf", "Trajets", "bk-trajets-list", "Les lignes : station de départ, d'arrivée et escales.",
          T + "trajets.read"),
    Entry("bk-tarifs", "t-conf", "Tarification", "bk-tarifs-list",
          "Le prix d'un billet par trajet, destination, catégorie et type de voyage.", T + "tarifs.read"),
    Entry("bk-commissions", "t-conf", "Commissions", "bk-commissions-list",
          "La part de la compagnie sur la recette des véhicules des partenaires.", T + "commissions.read"),
    Entry("bk-frais", "t-conf", "Frais de route", "bk-frais-list",
          "Les frais versés à l'équipage au départ : carburant, ration, rabatteur, péage.", T + "fraisroute.read"),
    Entry("bk-typesop", "t-conf", "Types d'opération", "bk-typesop-list",
          "Les natures de dépenses et de recettes de caisse, par groupe.", T + "typesop.read"),
    Entry("bk-planning", "voy", "Planification", "bk-planning-list",
          "La grille horaire hebdomadaire à partir de laquelle les voyages sont générés.", T + "planification.read"),
    Entry("bk-voyages", "voy", "Voyages", "bk-voyages-list",
          "Créer, modifier, démarrer, retarder, suspendre, annuler et clôturer les voyages.", T + "voyages.read"),
    Entry("bk-controle", "voy", "Contrôle avant départ", "trips:control",
          "La check-list de sécurité du chauffeur et du véhicule avant chaque départ.", T + "controle.read"),
    Entry("bk-vente", "bil", "Vente de billets", "ticketing:sale",
          "Le guichet : choisir le voyage, le siège, le voyageur, encaisser et imprimer.", T + "vente.sell"),
    Entry("bk-billets", "bil", "Billets", "bk-billets-list",
          "Tous les billets : modifier, changer de voyage, annuler, rembourser, réimprimer.", T + "billets.read"),
    Entry("bk-clients", "bil", "Fidélité", "bk-clients-list", "Les voyageurs, leurs points et leurs cadeaux.", T + "fidelite.read"),
    Entry("bk-bagages", "bag", "Bagages", "bk-bagages-list",
          "Enregistrement, chargement et retrait des bagages en soute.", T + "bagages.read"),
    Entry("bk-retrait", "bag", "Retrait des bagages", "courier:bag_lookup",
          "Retrouver un bagage par son ticket et le remettre au voyageur.", T + "bagages.withdraw"),
    Entry("bk-colis", "col", "Colis", "bk-colis-list",
          "Enregistrer un envoi, puis suivre son voyage jusqu'à la livraison.", T + "colis.read"),
    Entry("bk-expedition", "col", "Expédition", "courier:ship", "Charger les colis en attente dans un voyage.", T + "colis.ship"),
    Entry("bk-reception", "col", "Réception", "courier:receive",
          "Pointer les colis arrivés : complets, perdus ou endommagés.", T + "colis.receive"),
    Entry("bk-livraison", "col", "Livraison", "courier:deliver",
          "Retrouver un colis et le remettre au destinataire.", T + "colis.deliver"),
    Entry("bk-caisse", "tres", "Ma caisse", "treasury:till",
          "Ouvrir la session de vente, suivre l'encaissé, compter le billetage et fermer.", T + "macaisse.open"),
    Entry("bk-sessions", "tres", "Journaux de vente", "bk-sessions-list",
          "Toutes les sessions de caisse : ouverture, fermeture, clôture, écarts.", T + "sessions.read"),
    Entry("bk-demandes", "tres", "Demandes d'explication", "bk-demandes-list",
          "Les justifications demandées aux caissiers en cas d'écart.", T + "demandes.read"),
    Entry("bk-operations", "tres", "Opérations", "bk-operations-list",
          "Dépenses et recettes (tiers, agence, messagerie), frais de route, remboursements et transferts.",
          T + "operations.read"),
    Entry("bk-caisses", "tres", "Caisses et banques", "bk-caisses-list",
          "Les caisses de guichet, la caisse centrale, et leurs gestionnaires.", T + "tresoreries.read"),
    Entry("bk-banques", "tres", "Banques", "bk-banques-list",
          "Comptes bancaires et comptes marchands Mobile Money.", T + "tresoreries.read"),
    Entry("bk-sms-envoi", "com", "Envoi de SMS", "sms:send", "Écrire à un contact ou à une liste de diffusion.", T + "sms.send"),
    Entry("bk-sms", "com", "Historique SMS", "bk-sms-list",
          "Tous les SMS envoyés, automatiques ou manuels, et leurs statuts.", T + "sms.read"),
    Entry("bk-smstpl", "com", "SMS prédéfinis", "bk-smstpl-list",
          "Les modèles de messages, dont les SMS automatiques.", T + "sms.templates"),
    Entry("bk-smslistes", "com", "Listes de diffusion", "bk-smslistes-list",
          "Des groupes de destinataires dynamiques ou manuels.", T + "sms.lists"),
    Entry("bk-smscompte", "com", "Compte SMS", "sms:account", "Le crédit SMS et ses recharges.", T + "sms.read"),
]
REPORTS = [("voyages", "Voyages", "Voyages réalisés, remplissage et recette par voyage."),
           ("billets", "Billets", "Billets vendus par trajet, caisse et mode de paiement."),
           ("bagages", "Bagages", "Bagages enregistrés et recettes associées."),
           ("colis", "Colisage", "Colis par destination et statut, délais de livraison."),
           ("recettes", "Recettes", "Toutes les recettes : billets, bagages, colis, recettes diverses."),
           ("depenses", "Dépenses", "Toutes les dépenses : frais de route, tiers, agence, messagerie, remboursements."),
           ("flux", "Flux de trésorerie", "Entrées, sorties et solde par caisse et banque."),
           ("sessions", "Journaux de vente", "Sessions de caisse, écarts, excédents et manquants."),
           ("recap", "État récapitulatif", "Synthèse par jour, trajet, véhicule, catégorie ou caisse."),
           ("analyse", "Analyse financière", "Rentabilité par véhicule et par partenaire : recette, frais, commission, reversement."),
           ("fiscal", "État fiscal", "Chiffre d'affaires et TVA collectée, à partir des ventes réelles.")]
ENTRIES += [Entry(f"bk-stat-{k}", "stat", t, "stats:report", d, T + "statistique.read", url_args=(k,)) for k, t, d in REPORTS]

H = "HRPAYROLL."
ENTRIES += [
    Entry("hr-dashboard", "hr-dash", "Tableau de bord", "hr:dashboard",
          "Effectifs, masse salariale, paiements et alertes RH du mois en cours.", H + "tableau_de_bord.read"),
    Entry("hr-parametrage", "hr-conf", "Paramétrage", "hr:settings",
          "Les paramètres globaux qui pilotent l'immatriculation, la paie, les congés et les alertes.", H + "parametrage.read"),
    Entry("hr-departements", "hr-conf", "Départements", "hr-departements-list",
          "L'organigramme : chaque département peut dépendre d'un département parent.", H + "departements.read"),
    Entry("hr-postes", "hr-conf", "Postes", "hr-postes-list",
          "Les emplois de l'entreprise, leur catégorie de la grille et leur emploi du temps.", H + "postes.read"),
    Entry("hr-tresorerie", "hr-conf", "Trésorerie", "hr-tresorerie-list",
          "Banques et caisses depuis lesquelles les salaires et dépenses sont payés (partagées avec G-Booking).",
          H + "tresorerie.read"),
    Entry("hr-grades", "hr-conf", "Grades", "hr-grades-list", "Les niveaux hiérarchiques, du plus bas au plus élevé.",
          H + "grades.read"),
    Entry("hr-categories", "hr-conf", "Grille salariale", "hr-categories-list",
          "Les catégories de la convention collective et leur salaire minimum.", H + "categories.read"),
    Entry("hr-partenaires", "hr-conf", "Partenaires", "hr-partenaires-list",
          "Organismes bénéficiaires des retenues : CNPS, impôts, mutuelles, sociétés de mise à disposition.",
          H + "partenaires.read"),
    Entry("hr-typescontrat", "hr-conf", "Types de contrat", "hr-typescontrat-list",
          "CDI, CDD, temporaire, occasionnel, saisonnier : durée et renouvellement.", H + "types_contrat.read"),
    Entry("hr-typesdepense", "hr-conf", "Types de dépense", "hr-typesdepense-list",
          "Catégories de sorties d'argent liées au personnel et leur compte de charge.", H + "types_depense.read"),
    Entry("hr-assiettes", "hr-conf", "Assiettes de salaire", "hr-assiettes-list",
          "Les bases de calcul : quels éléments de rémunération entrent dans chaque base.", H + "assiettes.read"),
    Entry("hr-avantages", "hr-conf", "Avantages de salaire", "hr-avantages-list",
          "Les rubriques de gains du bulletin : salaire de base, primes, indemnités, avantages en nature.", H + "avantages.read"),
    Entry("hr-retenues", "hr-conf", "Retenues sur salaire", "hr-retenues-list",
          "Cotisations, impôts, taxes et remboursements, avec parts salariale et patronale.", H + "retenues.read"),
    Entry("hr-permissions", "hr-conf", "Permissions", "hr-permissions-list",
          "Absences autorisées et payées (événements familiaux).", H + "permissions.read"),
    Entry("hr-emploidutemps", "hr-conf", "Emploi du temps", "hr-emploidutemps-list",
          "Plannings de travail hebdomadaires, jusqu'à 4 plages horaires par jour.", H + "emploi_du_temps.read"),
    Entry("hr-baremes", "hr-conf", "Barèmes", "hr-baremes-list", "Tables par tranches : IRPP, RAV, TDL, indemnités, mutuelle.",
          H + "baremes.read"),
    Entry("hr-reglementations", "hr-conf", "Réglementations", "hr-reglementations-list",
          "Formules de calcul scriptables appelées par les rubriques automatiques.", H + "reglementations.read"),
    Entry("hr-personnel", "hr-rh", "Personnel", "hr-personnel-list",
          "Le dossier administratif de chaque personne : identité, pièces, contacts, famille.", H + "personnel.read"),
    Entry("hr-dossier", "hr-rh", "Dossier salarié", "hr:dossier_pick",
          "Vue 360° d'un salarié : contrat, carrière, famille, documents, historique.", H + "personnel.read"),
    Entry("hr-contrats", "hr-rh", "Personnel employé", "hr-contrats-list",
          "Les contrats de travail : classement, rémunération et avantages permanents.", H + "personnel_employe.read"),
    Entry("hr-exterieurs", "hr-rh", "Personnel extérieur", "hr-exterieurs-list",
          "Intérimaires, consultants, sous-traitants, personnel prêté ou détaché.", H + "exterieurs.read"),
    Entry("hr-stagiaires", "hr-rh", "Stagiaires", "hr-stagiaires-list",
          "Conventions de stage : école, thème, encadreur, gratification.", H + "stagiaires.read"),
    Entry("hr-conges", "hr-rh", "Congés", "hr-conges-list",
          "Demandes de congé, validation hiérarchique et paiement de l'allocation.", H + "conges.read"),
    Entry("hr-absences", "hr-rh", "Absences", "hr-absences-list",
          "Absences justifiées ou non, payées ou retenues, imputables ou non sur le congé.", H + "absences.read"),
    Entry("hr-suspensions", "hr-rh", "Suspensions", "hr-suspensions-list",
          "Mises à pied disciplinaires : jours non payés sur un mois donné.", H + "suspensions.read"),
    Entry("hr-joursnonouvrables", "hr-rh", "Jours non-ouvrables", "hr-joursnonouvrables-list",
          "Jours fériés et fermetures : exclus du calcul des congés, majorés pour les heures travaillées.",
          H + "jours_non_ouvrables.read"),
    Entry("hr-promotions", "hr-rh", "Promotions", "hr-promotions-list",
          "Promotions, rétrogradations, intérims, rotations et reclassements.", H + "promotions.read"),
    Entry("hr-transferts", "hr-rh", "Transferts", "hr-transferts-list",
          "Mutations, affectations et détachements entre agences et départements.", H + "transferts.read"),
    Entry("hr-missions", "hr-rh", "Missions", "hr-missions-list",
          "Ordres de mission, frais et remboursement en caisse ou sur salaire.", H + "missions.read"),
    Entry("hr-formations", "hr-rh", "Formations", "hr-formations-list",
          "Formations internes et externes, coûts et certifications.", H + "formations.read"),
    Entry("hr-elements", "hr-paie", "Éléments de paie", "payroll:items",
          "Attribuer primes et indemnités à un salarié (ou un élément à plusieurs salariés), permanents ou du mois.",
          H + "elements_de_paie.read"),
    Entry("hr-prets", "hr-paie", "Prêts / Avances", "hr-prets-list",
          "Acomptes, avances et prêts remboursés par retenue mensuelle sur salaire.", H + "prets_avances.read"),
    Entry("hr-salaires", "hr-paie", "Salaires", "payroll:salaries",
          "Simuler, contrôler, valider et clôturer la paie du mois. Chaque ligne est un bulletin.", H + "salaires.read"),
    Entry("hr-paiements", "hr-paie", "Paiements", "hr-paiements-list",
          "Décaissements : salaires, allocations de congé, frais de mission, prêts. Validation par la trésorerie.",
          H + "paiements.read"),
]
from apps.payroll.reports import REPORTS as HR_REPORTS  # noqa: E402
ENTRIES += [Entry(f"hr-rap-{k}", "hr-rap", t, "payroll:report", d, H + "rapports.read", url_args=(k,)) for k, t, d in HR_REPORTS]

MENU_MODULE = {m["id"]: m["module"] for m in MENUS}
URL_ALIASES = {"hr:dossier": "hr:dossier_pick"}  # pages qui appartiennent à une entrée de menu sans en être l'URL
BY_ID = {e.id: e for e in ENTRIES}


def module_installed(user, code):
    from apps.plateforme.models import InstalledModule
    return InstalledModule.objects.filter(company_id=user.company_id, code=code).exclude(
        status=InstalledModule.UNINSTALLED).exists()


def entry(screen_id):
    return BY_ID[screen_id]


def home_for(user):
    """Module préféré de l'utilisateur s'il y a accès, sinon premier écran autorisé."""
    pref = getattr(user, "preferred_module", "") or ""
    if pref:
        for e in ENTRIES:
            if e.module == pref and e.allowed(user):
                return e
    for e in ENTRIES:
        if e.allowed(user):
            return e
    return BY_ID["perso-profil"]
