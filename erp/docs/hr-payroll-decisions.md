# G-HR & Payroll — choix de conception

Quand la maquette (HR-Payroll-Build-Reference) et la spécification backend divergeaient,
la solution retenue est celle d'un logiciel moderne, conforme et auditable.

| Sujet | Retenu | Pourquoi |
|---|---|---|
| Moteur de paie | Entièrement piloté par la configuration (assiettes, rubriques, retenues, barèmes, réglementations) ; aucun taux en dur | Une loi de finances se met à jour sans développement. L'exemple chiffré de la spécification (brut 738 760 → net 603 915, charges 112 196) est un test automatique. |
| Formules (Réglementations) | Interpréteur maison d'un sous-ensemble sûr de JavaScript (la syntaxe de la maquette), jamais `eval` ; limite d'exécution ; versions conservées | Sécurité, et chaque bulletin garde la version de règle utilisée. |
| Trésorerie | Banques et caisses **partagées** avec G-Booking ; un paiement validé passe une écriture dans le journal de trésorerie (contre-passée à l'invalidation) | Un seul solde par caisse, quel que soit le module qui décaisse. |
| Allocation de congé | Moyenne de l'assiette SALCONGE des 12 derniers bulletins clôturés (méthode légale), salaire actuel à défaut d'historique ; réglable | La maquette citait la moyenne, la spécification v1 le salaire actuel. |
| Absences non payées | Réduisent les jours payés (mois de 30 j) ; « N j payés » sur le bulletin, pas de ligne négative | Méthode de la spécification ; c'est elle qui donne l'exemple chiffré exact. |
| Échéancier de prêt | Mensualité arrondie au franc, la dernière absorbe l'arrondi ; retenues comptabilisées à la clôture seulement, annulées à la réouverture | Reproductible, sans écart d'arrondi. |
| Verrou de période | Une paie clôturée met en lecture seule congés, absences, mises à pied, missions et éléments variables du mois | Un mois payé ne bouge plus. |
| Séparation des tâches | Celui qui a validé les bulletins ne peut pas valider leur paiement (réglable) | Contrôle interne (spécification §13.2). |
| Retenues manuelles (mutuelle) | Souscrites sur le contrat (« Retenues souscrites ») | La spécification les supposait « attribuées » sans dire où. |
| Solde de tout compte | Calculé à l'arrêt (prorata, congés non pris, indemnité de licenciement INDLIC, prêts restant dus) et versé par le dernier bulletin | Pas de calcul parallèle hors paie. |
| Documents du salarié | Fichiers PDF/JPEG/PNG ≤ 10 Mo avec type et date d'expiration (alimente l'alerte « à renouveler ») | Spécification §5.5. |
| Simulation | Synchrone (pas de Celery dans cette pile), verrouillée par période ; étapes affichées | Adapté aux effectifs d'une PME ; à passer en tâche de fond au-delà de quelques milliers de contrats. |

## Commandes

- `python manage.py enable_hr` — installe le module (droits, profil ADMINISTRATEUR, configuration réglementaire par défaut). Idempotent.
- `python manage.py hr_daily` — chaque nuit : applique promotions et transferts arrivés à leur date d'effet.

## Points à valider avec l'entreprise (spécification §16.6)

Taux et barèmes de l'année (IRPP, plafond CNPS, groupe AT, CFC/FNE, RAV/TDL), politique de 13e mois,
préavis et indemnités conventionnelles, format officiel de la DIPE de l'année.
