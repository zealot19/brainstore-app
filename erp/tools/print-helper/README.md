# Brainstore — impression par poste

Chaque ordinateur de guichet utilise ses propres imprimantes. Le navigateur récupère le HTML du document auprès de l’ERP puis l’envoie à l’agent local sur `http://127.0.0.1:9113`. Les reçus, étiquettes et bordereaux peuvent partir sur trois imprimantes différentes.

## Windows

1. Installer Python 3 et les pilotes des imprimantes. Edge ou Chrome doit être installé.
2. Placer la version portable de SumatraPDF (`SumatraPDF.exe`) à côté de `print_helper.py`. Aucun téléchargement automatique n’est effectué.
3. Lancer `start-print-agent.bat`, puis saisir l’origine exacte de l’ERP (par exemple `https://erp.example.com` ou `http://localhost:8001`). L’origine comprend le protocole et le port, sans chemin.
4. Dans l’ERP : Configuration → Imprimantes de ce poste. Saisir le code de jumelage affiché par l’agent, puis Tester / rafraîchir.
5. Affecter chaque document à une imprimante. Autoriser l’accès au réseau local si le navigateur le demande.

L’agent ne s’installe pas sur le serveur ERP, sauf si ce serveur est également le poste qui imprime. Une imprimante USB ou réseau fonctionne dès lors qu’elle est installée sur le poste.

## macOS / Linux

Chrome/Chromium et CUPS sont nécessaires. Lancer :

```sh
python3 print_helper.py --origin https://erp.example.com
```

`lpstat -a` liste les imprimantes et `lp -d <nom> <fichier.pdf>` soumet le document. Les pilotes et formats papier restent configurés dans le système d’exploitation.

## Configuration et diagnostic

- `--origin` peut être répété pour autoriser plusieurs origines explicites.
- `--port` change le port local. Adapter l’adresse dans l’ERP.
- `EDGE_PATH` / `CHROME_PATH` indiquent le navigateur ; `SUMATRA_PATH` indique SumatraPDF.
- `--state-dir` change le dossier local contenant le code de jumelage et le registre des travaux (par défaut `~/.brainstore-print`). Ne pas partager ce dossier entre ordinateurs.
- Les choix d’imprimante sont conservés par société, origine et profil de navigateur. Effacer les données du site oblige à les refaire. Le code reste sur ce poste, pas sur le serveur.
- Sans affectation ou si l’agent est indisponible avant l’envoi, l’ERP ouvre la boîte d’impression du navigateur.
- Après un envoi dont le résultat est incertain, vérifier la file et la sortie papier avant d’accepter la réimpression. Un identifiant de travail déjà accepté ne sera pas soumis de nouveau implicitement.
- Une réponse positive confirme la soumission à la file système, pas une sortie papier physique.

## Formats papier

Configuration → Configuration des documents permet de choisir les dimensions en millimètres. Hauteur 0 signifie rouleau thermique. Faire un essai avec un document synthétique pour vérifier taille PDF, marges, échelle 100 %, découpe et format du pilote avant utilisation. Le choix d’imprimante et le format papier sont deux réglages indépendants.

## Interfaces

Les requêtes locales nécessitent une origine autorisée et l’en-tête `X-Print-Token` contenant le code de jumelage.

- `GET /printers` → `{"printers":["Receipt Printer","Label Printer"]}`.
- `POST /print` → `{"job_id":"unique-id","printer":"Receipt Printer","html":"<html>…</html>"}`.
- Une soumission confirmée renvoie `{"printed":true,"job_id":"unique-id"}` (compatibilité protocole ; signifie soumis à la file).

L’agent écoute uniquement sur loopback, limite les documents à 2 Mo, valide les noms d’imprimante, utilise des commandes sans shell et garde les identifiants de travaux dans SQLite. Il ne journalise pas le contenu des documents.

## Isolation du rendu

Le HTML reçu est réduit aux balises de présentation et aux images PNG/JPEG/GIF/WebP embarquées en `data:`. Les scripts fournis, formulaires, cadres, redirections, liens et ressources externes sont retirés ou bloqués par une politique CSP fermée. Un seul script intégré à l’agent, autorisé par son empreinte, ajuste la hauteur des rouleaux thermiques ; aucun script du document n’est exécuté. Les images et polices distantes doivent être incorporées au document par l’ERP. Aucun accès réseau ou fichier supplémentaire n’est requis pour le rendu.
