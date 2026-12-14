"""Données de référence G-Accounting (§16.1) : plan SYSCOHADA révisé (classes, comptes
principaux, divisionnaires et sous-comptes usuels d'une compagnie de transport), journaux
système et standards, modèles de saisie, correspondances d'import. Idempotent : ce qui
existe déjà n'est jamais modifié. Aucune donnée propre à une société (banque, ville…)."""
from datetime import date

from apps.accounting.models import (Account, EntryTemplate, EntryTemplateLine, FiscalYear, Journal)

CHART = """1|Comptes de ressources durables
10|Capital
101|Capital social
1013|Capital souscrit, appelé, versé, non amorti
104|Compte de l'exploitant
11|Réserves
111|Réserve légale
112|Réserves statutaires ou contractuelles
118|Autres réserves
12|Report à nouveau
121|Report à nouveau créditeur
129|Report à nouveau débiteur
13|Résultat net de l'exercice
131|Résultat net : bénéfice
139|Résultat net : perte
14|Subventions d'investissement
15|Provisions réglementées et fonds assimilés
16|Emprunts et dettes assimilées
161|Emprunts obligataires
162|Emprunts et dettes auprès des établissements de crédit
165|Dépôts et cautionnements reçus
17|Dettes de location-acquisition
18|Dettes liées à des participations et comptes de liaison
19|Provisions pour risques et charges
2|Comptes d'actif immobilisé
21|Immobilisations incorporelles
213|Logiciels et sites internet
2132|Logiciels
215|Fonds commercial
22|Terrains
223|Terrains bâtis
23|Bâtiments, installations techniques et agencements
231|Bâtiments industriels, agricoles, administratifs et commerciaux sur sol propre
2313|Bâtiments administratifs et commerciaux (gares, agences)
234|Aménagements, agencements et installations techniques
24|Matériel, mobilier et actifs biologiques
241|Matériel et outillage industriel et commercial
244|Matériel et mobilier
2441|Matériel de bureau
2444|Mobilier de bureau
2445|Matériel informatique
245|Matériel de transport
2451|Matériel automobile (bus et cars)
2452|Matériel automobile (véhicules de service)
25|Avances et acomptes versés sur immobilisations
26|Titres de participation
27|Autres immobilisations financières
275|Dépôts et cautionnements versés
2751|Dépôts pour loyers d'avance
28|Amortissements
281|Amortissements des immobilisations incorporelles
2813|Amortissements des logiciels
283|Amortissements des bâtiments, installations techniques et agencements
2831|Amortissements des bâtiments
284|Amortissements du matériel
2844|Amortissements du matériel et mobilier
2845|Amortissements du matériel de transport
29|Dépréciations des immobilisations
3|Comptes de stocks
31|Marchandises
32|Matières premières et fournitures liées
33|Autres approvisionnements
335|Pièces de rechange
3351|Pièces de rechange des véhicules
336|Carburants et lubrifiants
39|Dépréciations des stocks
4|Comptes de tiers
40|Fournisseurs et comptes rattachés
401|Fournisseurs, dettes en compte
4011|Fournisseurs
4012|Fournisseurs — partenaires transporteurs
408|Fournisseurs, factures non parvenues
409|Fournisseurs débiteurs (avances et acomptes versés)
41|Clients et comptes rattachés
411|Clients
4111|Clients
419|Clients créditeurs (avances reçues)
42|Personnel
421|Personnel, avances et acomptes
4211|Personnel, avances et acomptes
422|Personnel, rémunérations dues
4221|Personnel, rémunérations dues
43|Organismes sociaux
431|Sécurité sociale
4311|Caisse nationale de prévoyance sociale (CNPS)
44|État et collectivités publiques
441|État, impôt sur les bénéfices
443|État, TVA facturée
4431|TVA facturée sur ventes
4432|TVA facturée sur prestations de services
444|État, TVA due ou crédit de TVA
4441|État, TVA due
4449|État, crédit de TVA à reporter
445|État, TVA récupérable
4451|TVA récupérable sur immobilisations
4452|TVA récupérable sur achats
4453|TVA récupérable sur transport
447|État, impôts retenus à la source
4471|Impôt sur les traitements et salaires (IRPP)
4472|Autres impôts et taxes retenus sur salaires
4476|Droits d'accise collectés
4478|Précompte et acomptes sur impôts
45|Organismes internationaux
46|Apporteurs, associés et groupe
47|Débiteurs et créditeurs divers
471|Débiteurs et créditeurs divers
4711|Comptes d'attente à régulariser
476|Charges constatées d'avance
477|Produits constatés d'avance
48|Créances et dettes hors activités ordinaires
49|Dépréciations des comptes de tiers
491|Dépréciations des comptes clients
5|Comptes de trésorerie
50|Titres de placement
51|Valeurs à encaisser
52|Banques
521|Banques locales
53|Établissements financiers et assimilés
55|Instruments de monnaie électronique
553|Monnaie électronique (Mobile Money)
5531|Mobile Money (compte marchand)
56|Banques, crédits de trésorerie et d'escompte
57|Caisse
571|Caisse siège social et agences
5711|Caisse siège social
5712|Caisses des guichets
58|Régies d'avances, accréditifs et virements internes
585|Virements de fonds
5851|Virements de fonds (versements en banque)
59|Dépréciations des comptes de trésorerie
6|Comptes de charges des activités ordinaires
60|Achats et variations de stocks
601|Achats de marchandises
602|Achats de matières premières et fournitures liées
6021|Achats de pièces de rechange
603|Variations des stocks de biens achetés
604|Achats stockés de matières et fournitures consommables
605|Autres achats
6051|Fournitures non stockables — eau
6052|Fournitures non stockables — électricité
6053|Fournitures non stockables — carburants et lubrifiants
6054|Fournitures d'entretien
6055|Fournitures de bureau
61|Transports
612|Transports sur ventes
614|Transports du personnel
618|Autres frais de transport
6181|Voyages et déplacements
6188|Frais de route (péages, rations, rabatteurs)
62|Services extérieurs A
621|Sous-traitance générale
622|Locations et charges locatives
6222|Locations de bâtiments
624|Entretien, réparations et maintenance
6241|Entretien et réparations des biens mobiliers (véhicules)
625|Primes d'assurance
6252|Assurances du matériel de transport
627|Publicité, publications, relations publiques
628|Frais de télécommunications
6281|Frais de téléphone et SMS
63|Services extérieurs B
631|Frais bancaires
6313|Frais de tenue de compte
632|Rémunérations d'intermédiaires et de conseils
6324|Honoraires et commissions
64|Impôts et taxes
641|Impôts et taxes directs
6412|Patentes, licences et taxes de transport
6413|Taxes sur appointements et salaires
646|Droits d'enregistrement
65|Autres charges
651|Pertes sur créances clients
658|Charges diverses
66|Charges de personnel
661|Rémunérations directes versées au personnel national
6611|Appointements, salaires et commissions
6612|Primes et gratifications
663|Indemnités forfaitaires versées au personnel
664|Charges sociales
6641|Charges sociales sur rémunérations (CNPS)
668|Autres charges sociales
67|Frais financiers et charges assimilées
671|Intérêts des emprunts
6712|Intérêts des emprunts bancaires
676|Pertes de change
68|Dotations aux amortissements
681|Dotations aux amortissements d'exploitation
6812|Dotations aux amortissements des immobilisations incorporelles
6813|Dotations aux amortissements des immobilisations corporelles
69|Dotations aux provisions et aux dépréciations
691|Dotations aux provisions et dépréciations d'exploitation
7|Comptes de produits des activités ordinaires
70|Ventes
701|Ventes de marchandises
706|Services vendus
7061|Transport de voyageurs (billetterie)
7062|Transport de bagages
7063|Messagerie (colis et courrier)
707|Produits accessoires
7071|Ports, emballages perdus et frais accessoires facturés
7073|Locations de véhicules
7078|Autres produits accessoires
71|Subventions d'exploitation
75|Autres produits
758|Produits divers
77|Revenus financiers et produits assimilés
771|Intérêts de prêts et créances diverses
7711|Intérêts bancaires créditeurs
776|Gains de change
78|Transferts de charges
79|Reprises de provisions, dépréciations et autres
8|Comptes des autres charges et des autres produits
81|Valeurs comptables des cessions d'immobilisations
812|Valeur comptable des immobilisations corporelles cédées
82|Produits des cessions d'immobilisations
822|Produits des cessions d'immobilisations corporelles
83|Charges hors activités ordinaires
84|Produits hors activités ordinaires
87|Participation des travailleurs
89|Impôts sur le résultat
891|Impôts sur les bénéfices de l'exercice"""

JOURNALS = [  # code, libellé, imputation, comptes de contrepartie, type
    ("AN", "À-nouveaux", "AUTOMATIC", "", Journal.OPENING), ("CLO", "Clôture", "AUTOMATIC", "", Journal.CLOSING),
    ("ACH", "Achats", "MANUAL", "40", Journal.GENERAL), ("VTE", "Ventes et prestations", "AUTOMATIC", "41,70", Journal.GENERAL),
    ("BKG", "Recettes Transvia", "AUTOMATIC", "", Journal.GENERAL), ("BQ", "Banque", "MANUAL", "52", Journal.GENERAL),
    ("MM", "Mobile Money", "MANUAL", "55", Journal.GENERAL), ("CAI", "Caisse", "MANUAL", "57", Journal.GENERAL),
    ("PAIE", "Salaires (Talencia · RH & Paie)", "AUTOMATIC", "42,43,44,66", Journal.GENERAL),
    ("OD", "Opérations diverses", "MANUAL", "", Journal.GENERAL)]

TEMPLATES = [  # code, libellé, groupe, édition, journal, pièces, description, lignes (sens, obligatoire, comptes, libellé)
    ("CARBU", "Achat de carburant", "Achats", "CONTROLLED", "ACH", "Facture fournisseur\nBon de livraison",
     "Facture de carburant avec TVA récupérable.",
     [("DEBIT", True, "6053", "Carburant"), ("DEBIT", True, "4452", "TVA récupérable"),
      ("BALANCE_CREDIT", True, "4011,4012", "Fournisseur")]),
    ("FACT", "Facture fournisseur (services)", "Achats", "FREE", "ACH", "Facture", "",
     [("DEBIT", True, "6241,6222,6281,6052,6055,6324", "Charge"), ("DEBIT", False, "4452", "TVA récupérable"),
      ("BALANCE_CREDIT", True, "4011,4012", "Fournisseur")]),
    ("REGF", "Règlement fournisseur", "Trésorerie", "CONTROLLED", "", "Ordre de virement", "",
     [("DEBIT", True, "4011,4012", "Fournisseur"), ("BALANCE_CREDIT", True, "52,55,57", "Banque / caisse")]),
    ("ENCC", "Encaissement client", "Trésorerie", "CONTROLLED", "", "Avis de crédit", "",
     [("DEBIT", True, "52,55,57", "Banque / caisse"), ("BALANCE_CREDIT", True, "4111", "Client")]),
    ("VERS", "Versement caisse → banque", "Trésorerie", "CONTROLLED", "", "Bordereau de versement", "",
     [("DEBIT", True, "52", "Banque"), ("BALANCE_CREDIT", True, "57", "Caisse")]),
    ("DOTA", "Dotation aux amortissements", "Clôture", "FREE", "OD", "", "Selon le tableau d'amortissement.",
     [("DEBIT", True, "6813", "Dotation immobilisations corporelles"), ("DEBIT", False, "6812", "Dotation incorporelles"),
      ("CREDIT", True, "2845", "Amortissement matériel de transport"), ("BALANCE_CREDIT", False, "28", "Autres amortissements")]),
    ("TVA", "Liquidation de TVA mensuelle", "Fiscalité", "FREE", "OD", "Déclaration de TVA", "",
     [("DEBIT", True, "4431,4432", "TVA facturée"), ("CREDIT", True, "4452,4451,4453", "TVA récupérable"),
      ("BALANCE_CREDIT", True, "4441,4449", "TVA due ou crédit")]),
    ("AFFR", "Affectation du résultat", "Clôture", "FREE", "OD", "Procès-verbal de l'assemblée générale",
     "Après l'assemblée : réserves, report à nouveau, dividendes.",
     [("DEBIT", True, "131", "Résultat de l'exercice"), ("CREDIT", False, "111", "Réserve légale"),
      ("CREDIT", False, "118", "Autres réserves"), ("BALANCE_CREDIT", False, "121,46", "Report à nouveau / associés")]),
]


def seed_chart(company):
    from apps.accounting.services import rebuild_tree
    existing = set(Account.objects.filter(company=company).values_list("number", flat=True))
    new = [Account(company=company, number=n, label=lab, class_digit=n[:1])
           for n, lab in (l.split("|") for l in CHART.splitlines()) if n not in existing]
    Account.objects.bulk_create(new)
    rebuild_tree(company)
    return len(new)


def seed_company(company):
    from apps.accounting.imports import seed_sources
    from apps.accounting.services import settings_for
    seed_chart(company)
    journals = {}
    for code, label, mode, accs, kind in JOURNALS:
        j, _ = Journal.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "posting_mode": mode, "allowed_accounts": accs, "kind": kind,
            "number_format": f"{code}-%n/%y", "number_size": 4})
        journals[code] = j
    for code, label, group, mode, jcode, docs, desc, lines in TEMPLATES:
        t, created = EntryTemplate.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "group": group, "edit_mode": mode, "default_journal": journals.get(jcode),
            "required_documents": "", "description": desc + (f"\nPièces habituelles : {docs.replace(chr(10), ', ')}." if docs else "")})
        if created:
            for i, (side, req, accs, lab) in enumerate(lines):
                EntryTemplateLine.objects.create(template=t, position=i, side=side, required=req, allowed_accounts=accs, label=lab)
    seed_sources(company)
    st = settings_for(company)
    if st.opening_journal_id is None:
        st.opening_journal = journals["AN"]
    if st.closing_journal_id is None:
        st.closing_journal = journals["CLO"]
    if not FiscalYear.objects.filter(company=company).exists():  # l'exercice civil en cours, pour pouvoir saisir
        y = date.today().year
        st.current_year = FiscalYear.objects.create(company=company, year=y, start_date=date(y, 1, 1), end_date=date(y, 12, 31))
    elif st.current_year_id is None:
        st.current_year = FiscalYear.objects.filter(company=company, status=FiscalYear.OPEN).order_by("year").first()
    st.save()
