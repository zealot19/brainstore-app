# Choisir le contenu et la mise en page des documents en HTML

Les modèles HTML contrôlent le contenu réellement imprimé, avec les propriétés propres à chaque document. Les 38 types comprennent les billets voyageurs, bagages, colis, manifestes, journaux de caisse, rapports, documents commerciaux, écritures comptables, bulletins et pièces RH.

## Créer et modifier un modèle

1. Ouvrir **Administration → Configuration → Mise en page HTML** (`/configuration/modeles/html/`). Le profil doit avoir les droits de lecture, création et modification du fichier des modèles.
2. Choisir le document, par exemple **Billet voyageur**, puis **Créer le modèle HTML**. Un modèle de départ est créé pour ce type.
3. Dans **Propriétés disponibles**, cliquer sur une propriété pour l’insérer à la position du curseur. Le billet expose `ticket`, les factures `invoice` et `lines`, les bulletins `payslip`, `employee`, `gains` et `deductions`. Les rapports disposent de leurs tableaux, groupes et totaux.
4. Modifier **HTML et CSS du document**. Supprimer les propriétés à masquer ; déplacer celles à réordonner ; ajouter titres, couleurs, colonnes, tableaux ou conditions. L’aperçu se met à jour avec des données d’exemple.
5. Cliquer sur **Enregistrer**. Chaque enregistrement crée une version. Fermer puis rouvrir le modèle pour vérifier le code sauvegardé.
6. Ouvrir un vrai document dans son module et utiliser son aperçu ou son bouton d’impression. Les valeurs du document remplacent les données d’exemple ; le modèle enregistré détermine le contenu.

## Copier les variables (14 décembre 2026)

- **Une variable :** cliquer sur l’icône de copie à droite de la variable. Son expression complète est copiée ; cliquer sur le nom continue à l’insérer dans le code HTML.
- **Plusieurs variables :** cocher les variables voulues puis cliquer sur **Copier la sélection (N)**. Les expressions sont séparées par des retours à la ligne ; les boucles conservent leur syntaxe complète.
- **Toutes les variables :** cliquer sur **Copier toutes les variables**. Cela inclut les groupes repliés et ne dépend pas de la sélection. **Tout sélectionner** permet aussi de cocher ou décocher la liste entière.
- **Copie manuelle :** ouvrir **Liste à copier**, sélectionner le texte voulu et utiliser Ctrl+C ou ⌘C. Cette liste affiche la sélection, ou toutes les variables lorsqu’aucune n’est cochée. Si le navigateur refuse la copie automatique, le texte à copier est automatiquement affiché et sélectionné.

Vérification : 33 tests JavaScript réussis (dont cinq sur la copie/sélection et son repli manuel), quatre tests Django de modèles réussis. Contrôle navigateur sur un billet : copie individuelle confirmée par le navigateur, sélection de deux expressions exacte, sélection/désélection des 46 variables, copie globale incluant les propriétés du voyage dans un groupe replié. Largeur mobile vérifiée à 390 px sans débordement. Aucun modèle enregistré n’a été modifié lors de ces contrôles.

[Vue ordinateur](evidence/copy-variables-desktop.png) · [Vue mobile](evidence/copy-variables-mobile.png).

## Exemple : billet avec deux colonnes

```html
<style>
  .billet { display: grid; grid-template-columns: 2fr 1fr; gap: 12px;
            border: 2px solid #134e4a; padding: 12px; }
  .nom { font-size: 22px; font-weight: bold; color: #134e4a; }
</style>
<h1>{{ entreprise.nom }}</h1>
<div class="billet">
  <div>
    <div class="nom">{{ ticket.passenger_name }}</div>
    <p>{{ ticket.from_station }} → {{ ticket.to_station }}</p>
    <b>{{ ticket.amount|money }} FCFA</b>
    {% if ticket.phone %}<p>Téléphone : {{ ticket.phone }}</p>{% endif %}
  </div>
  <div>
    <h2>Place {{ ticket.seat_number }}</h2>
    {{ ticket.qr }}
  </div>
</div>
```

Pour ne pas imprimer le téléphone, supprimer sa ligne. Pour afficher le numéro du billet, ajouter `{{ ticket.number }}` à l’endroit voulu. `{{ contenu }}` insère l’ancien corps standard : l’omettre pour choisir librement tout le contenu.

## Exemple : lignes d’une facture

```html
<h1>Facture {{ invoice.number }}</h1>
<p>{{ invoice.partner }}</p>
<table>
  <thead><tr><th>Article</th><th>Quantité</th><th>Montant</th></tr></thead>
  <tbody>
    {% for line in lines %}
    <tr><td>{{ line.label }}</td><td>{{ line.qty }}</td>
        <td>{{ line.line_total|money }}</td></tr>
    {% endfor %}
  </tbody>
</table>
<p>Total : {{ invoice.total_ttc|money }} FCFA</p>
```

Les variables, conditions et boucles utilisent la syntaxe Jinja ; le HTML/CSS détermine l’apparence. `|money` affiche les montants avec séparateurs de milliers. Les valeurs sont échappées automatiquement. Les scripts et ressources externes sont bloqués ; utiliser des images intégrées en `data:` si nécessaire.

## Format papier, portée et versions

Dans **Modèles de documents**, modifier les paramètres du modèle :

```text
largeur_mm=80;hauteur_mm=0;marges=3
```

`hauteur_mm=0` adapte la hauteur au contenu pour le thermique ; un document A4 utilise `largeur_mm=210;hauteur_mm=297;marges=10`. `orientation=paysage` inverse les dimensions d’un format portrait fixe. Les dimensions physiques des modèles HTML utilisent ces paramètres en millimètres ; les anciens champs de dimensions en pixels concernent les modèles historiques. Les polices, tailles et couleurs se règlent dans le CSS.

Le modèle peut être limité à une agence et à des utilisateurs via sa fiche. Le type commercial générique **Documents commerciaux** s’applique lorsqu’aucun modèle du type précis, par exemple **Facture**, n’est disponible pour l’utilisateur. Les modèles restent limités à leur entreprise et module.

**Versions** permet de restaurer une version antérieure en créant une nouvelle version. **Restaurer la version enregistrée** annule uniquement les modifications locales du champ source. Décocher **Actif** dans la fiche retire le modèle de la résolution ; un autre modèle applicable peut alors prendre sa place, sinon le document standard est utilisé.

## Vérification du 13 décembre 2026

- Au checkpoint `d8b1394`, suite complète : **525 réussites, 4 tests PostgreSQL ignorés** ; JavaScript : **28 réussites**. Après conservation des balises HTML sémantiques, suite documents : **73 réussites** ; après alignement du helper, ses tests et le test sémantique : **7 réussites**. Contrôle Django sans anomalie et aucune migration à générer.
- Navigateur, base QA isolée MOGHAMO : création du modèle billet, modification/sauvegarde/réouverture, insertion d’une propriété, annulation locale et restauration de versions enregistrées, aperçu d’exemple et rendu canonique avec vraies valeurs, deux colonnes avec regroupements `<section>` conservés, gras, QR et absence des champs omis.
- Facture réelle QA `INV-001` : client, article « Filtre à huile », quantité, montant de ligne et total issus de la facture ; rendu HTML enregistré et PDF.
- Éditeur contrôlé à 1440 px et 390 px ; sa largeur ne déborde pas du viewport mobile. Aperçu dans un iframe isolé.
- Régressions spécifiques : isolation entreprise/module et en-tête, accès aux coûts d’achat, impression canonique, types bagage distincts, rapport avec groupes/tableaux/totaux, repli commercial générique, politique de ressources des bulletins en lot et dimensions thermiques du helper.
- Les PDFs et captures ci-joints sont issus du navigateur QA. Aucun travail d’impression physique, déploiement ou transaction de production n’a été effectué. Les quatre tests ignorés nécessitent PostgreSQL ; le rendu sur imprimante matérielle reste à vérifier sur le poste concerné.

Voir les [preuves navigateur](evidence/). Les journaux locaux détaillés sont dans `erp/var/reference-adoption-recovery/html-*.log`.
