# Résoudre les difficultés courantes

### Le bouton indiqué n’apparaît pas
Vérifiez le module actif, votre agence et le statut de la fiche. Consultez les prérequis de la tâche. Transmettez à l’administrateur votre identifiant, la référence concernée et le nom du bouton ; ne transmettez pas votre mot de passe. Un bouton réservé à un autre rôle n’est pas accessible avec votre compte.

### Un champ reste rouge ou refuse la valeur
Relisez le message sous le champ. Vérifiez le format de date, les chiffres, le choix dans la liste et les champs devenus obligatoires après une sélection. Corrigez la valeur puis enregistrez une fois. Une référence déjà utilisée exige de rechercher la fiche existante.

### La liste ou l’état est vide
Effacez la recherche et les filtres, vérifiez l’agence et les dates, puis rechargez. Pour un état, appliquez les paramètres avec son bouton de génération. Une liste vide ne signifie pas que les données ont été supprimées.

### Une erreur apparaît après un encaissement ou une validation
Notez la référence et le message. Consultez le détail, l’historique et le journal concerné avant de réessayer. Sur une installation SQLite, des écritures simultanées peuvent échouer. Une erreur à l’écran ne prouve pas l’absence de mouvement : ne répétez pas un paiement sans contrôle.

### Le document ne sort pas ou le message n’arrive pas
Vérifiez l’aperçu/PDF, les téléchargements et la file d’impression. Pour un e-mail ou SMS, consultez son statut et son erreur. « En attente » ou « envoyé » n’atteste pas à lui seul la réception effective. Demandez au destinataire ou au responsable du service de vérifier.

# Comprendre les termes

### Agence
Site de travail qui limite les données et les opérations visibles. Une entreprise peut posséder plusieurs agences.

### Profil et privilège
Un profil réunit des droits. Un privilège autorise une action précise. Avoir accès à un module ne donne pas automatiquement tous ses droits.

### Brouillon, validation et clôture
Un brouillon est une préparation. La validation applique les effets prévus par la tâche. Une clôture verrouille une période ou une session ; elle ne remplace pas un règlement.

### Historique
Trace des actions sur une fiche : auteur, date et opération. Vérifiez aussi le journal financier quand de l’argent est concerné.

### XAF
Franc CFA d’Afrique centrale. Saisissez un nombre dans les champs monétaires, sans écrire « XAF » dans la valeur.

### Un lot de paie reste Partiel
Ouvrez les opérations du lot et relevez les erreurs. Un cas connu oppose les préfixes autorisés du journal PAIE (42, 43, 44, 66) à une opération 6412 vers 5711. Faites approuver la correction de correspondance/journal ; ne payez pas une seconde fois les salariés. Réessayez seulement les opérations concernées après correction.

### L’import mensuel n’apparaît pas dans mon état hebdomadaire
L’import peut être daté de la fin du mois. Vérifiez la date comptable des opérations et les bornes de l’état ; une période arrêtée plus tôt les exclut.

### Exercice et période clôturée
L’exercice est l’année comptable de référence. Une période clôturée est verrouillée pour les opérations concernées. Une réouverture exige le droit et les contrôles décrits par la procédure ; ne changez pas une date pour contourner le verrouillage.

### Contre-passation
Nouvelle écriture de sens inverse qui corrige une écriture validée tout en conservant la trace. Le brouillon inverse doit être contrôlé puis validé séparément.

### Journal, compte et pièce
Le journal regroupe une catégorie d’écritures. Le compte classe leur nature. La pièce justifie l’opération. Les contraintes du journal et du modèle peuvent limiter les comptes autorisés.
