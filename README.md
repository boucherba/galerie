# 🖼️ Galerie d'images

Une bibliothèque d'images en ligne, simple, rapide et entièrement en français, hébergée sur **GitHub Pages**. Elle centralise les images du dépôt GitHub dans une interface moderne et permet de les consulter, de les télécharger ou de partager leur adresse directe sans hébergeur externe.

**🌐 [Accéder à la galerie](https://boucherba.github.io/galerie/)** · **[Dépôt GitHub](https://github.com/boucherba/galerie)** · **[Déploiements](https://github.com/boucherba/galerie/actions)**

---

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Utiliser la galerie](#utiliser-la-galerie)
- [Partager et intégrer une image](#partager-et-intégrer-une-image)
- [Formats pris en charge](#formats-pris-en-charge)
- [Gestion des images](#gestion-des-images)
- [Fonctionnement technique](#fonctionnement-technique)
- [Structure du projet](#structure-du-projet)
- [Installation et déploiement](#installation-et-déploiement)
- [Personnalisation](#personnalisation)
- [Dépannage](#dépannage)
- [Limites et droits d'utilisation](#limites-et-droits-dutilisation)

## Fonctionnalités

### 🗂️ Catalogue automatique

- Détection des images présentes dans le dépôt, à la racine ou dans ses sous-dossiers.
- Création automatique d'un catalogue JSON lors de chaque génération.
- Affichage sous forme de cartes présentant le nom, le dossier et la taille de chaque fichier (en Ko ou Mo).
- Mise à jour du site après chaque commit sur la branche principale, dès que le déploiement réussit.
- Aucune liste d'images à maintenir manuellement.

### 🔎 Recherche, filtres et tri

| Fonction | Description |
| --- | --- |
| Barre de recherche | Recherche instantanée dans le nom et le chemin des images. |
| Recherche souple | Insensible aux majuscules, minuscules et accents. Par exemple, « telechargement » retrouve « téléchargement ». |
| Filtre par dossier | Affiche les images d'un dossier donné ; les sous-dossiers peuvent être choisis séparément. |
| Tri A–Z / Z–A | Classe les images selon leur chemin complet, avec un tri alphabétique naturel tenant compte des nombres. |
| Compteur | Affiche le nombre d'images visibles et le total lorsqu'un filtre ou une recherche réduit la liste. |

La recherche, le filtre et le tri peuvent être combinés.

### 🔍 Aperçu agrandi

- Un clic sur une miniature ouvre l'image dans une fenêtre de visualisation.
- L'image conserve ses proportions, dans la limite de la taille disponible à l'écran.
- Le nom et le dossier restent visibles.
- Les boutons **Précédente** et **Suivante** permettent de parcourir les résultats affichés.
- Les flèches gauche et droite du clavier permettent la navigation.
- La fenêtre peut être fermée avec le bouton ×, la touche Échap ou un clic à l'extérieur.

### 🔗 Partage par lien direct

- Le bouton **Copier le lien** copie l'URL de l'image elle-même dans le presse-papiers, et non l'adresse de la galerie.
- Une notification confirme la copie.
- Une solution de copie manuelle est proposée si le navigateur bloque l'accès au presse-papiers.
- Les espaces, accents et caractères spéciaux des noms de fichiers sont encodés dans les URL.
- Les liens peuvent être réutilisés dans des sites, des documents Markdown ou des services acceptant les images distantes.

### ⬇️ Téléchargement et ouverture

- Le bouton ↓ télécharge le fichier d'origine.
- Le bouton ↗ ouvre directement l'image dans un nouvel onglet.
- Ces actions sont également accessibles depuis la visualisation agrandie pour la copie du lien et le téléchargement.
- Les images sont servies sans conversion ni compression supplémentaire par le projet.

### 📱 Interface responsive

- Design sombre, avec des cartes aux coins arrondis et des boutons contrastés.
- Grille adaptative selon la largeur de l'écran : ordinateur, tablette ou smartphone.
- Chargement différé des images de la grille pour limiter le chargement initial.
- Contrôles accessibles au clavier, libellés accessibles et messages de statut.
- Messages dédiés lorsque le catalogue est vide, qu'aucun résultat ne correspond à la recherche ou que le chargement échoue.

## Utiliser la galerie

1. Ouvrir [boucherba.github.io/galerie](https://boucherba.github.io/galerie/).
2. Parcourir les images ou saisir un mot dans la barre de recherche.
3. Sélectionner éventuellement un dossier et un ordre de tri.
4. Cliquer sur une miniature pour l'agrandir.
5. Choisir l'action désirée :

| Action | Résultat |
| --- | --- |
| Copier le lien | Placer l'adresse directe de l'image dans le presse-papiers. |
| ↓ | Télécharger l'image originale. |
| ↗ | Ouvrir l'image dans un nouvel onglet. |
| Précédente / Suivante | Parcourir les images correspondant aux filtres actifs. |

## Partager et intégrer une image

Les URL publiques suivent cette structure :

```text
https://boucherba.github.io/galerie/<dossier>/<fichier>
```

Par exemple, le dépôt contient le fichier `images/checkpoint.png`. Après publication, son URL directe est :

```text
https://boucherba.github.io/galerie/images/checkpoint.png
```

### Sur un site HTML

```html
<img
  src="https://boucherba.github.io/galerie/images/checkpoint.png"
  alt="Illustration"
  loading="lazy"
  style="max-width: 100%; height: auto;"
>
```

### Dans un document Markdown

```markdown
![Illustration](https://boucherba.github.io/galerie/images/checkpoint.png)
```

### En tant que lien cliquable

```markdown
[Voir l’image](https://boucherba.github.io/galerie/images/checkpoint.png)
```

Le bouton de copie gère automatiquement les noms avec des espaces ou des accents. Par exemple, `téléchargement (3).png` contient des caractères qui nécessitent un encodage URL.

Les liens restent valables tant que le site est accessible et que les images conservent le même chemin. L'affichage intégré dépend aussi des règles du service de destination.

## Formats pris en charge

| Format | Extension | Usage courant |
| --- | --- | --- |
| PNG | `.png` | Illustrations, logos, transparence |
| JPEG | `.jpg`, `.jpeg` | Photographies |
| GIF | `.gif` | Images animées |
| WebP | `.webp` | Images optimisées pour le Web |
| SVG | `.svg` | Illustrations et logos vectoriels |
| AVIF | `.avif` | Images à compression efficace |
| BMP | `.bmp` | Images matricielles |
| ICO | `.ico` | Icônes |
| APNG | `.apng` | Images PNG animées |

Les extensions sont reconnues quelle que soit leur casse. La visualisation effective dépend de la prise en charge du format par le navigateur.

## Gestion des images

### Ajouter une image

1. Ouvrir le [dossier images](https://github.com/boucherba/galerie/tree/main/images).
2. Cliquer sur **Add file → Upload files**.
3. Choisir les fichiers à ajouter.
4. Valider le commit sur la branche `main`.
5. Attendre la fin du workflow **Publier la galerie** dans l'onglet [Actions](https://github.com/boucherba/galerie/actions).
6. Actualiser la galerie.

Les images peuvent aussi être placées ailleurs dans le dépôt. Pour organiser une grande collection, créer par exemple `images/logos/`, `images/affiches/` ou `images/photos/`. Ces dossiers apparaîtront automatiquement dans le filtre s'ils contiennent des images prises en charge.

### Modifier, renommer ou supprimer une image

Effectuer les changements dans le dépôt puis enregistrer un commit. Après le prochain déploiement réussi, le catalogue reflète ces modifications.

> Attention : renommer ou déplacer une image change son URL. Supprimer une image rend les anciens liens indisponibles. Remplacer son contenu sans changer son chemin conserve son adresse, sous réserve du cache des navigateurs.

### Ce qui est ignoré lors de la génération

Les fichiers non pris en charge, les fichiers de documentation, les liens symboliques, les éléments dont le nom commence par un point, les dossiers `node_modules` et le dossier de sortie `_site` ne sont pas inclus dans le catalogue. Sur GitHub Actions, seuls les fichiers suivis par Git sont examinés.

## Fonctionnement technique

Le projet ne nécessite ni serveur applicatif, ni base de données, ni clé API GitHub, ni dépendance npm.

| Technologie | Rôle |
| --- | --- |
| HTML5 | Structure de la galerie et fenêtre de visualisation |
| CSS3 | Thème sombre, grille responsive et styles |
| JavaScript natif | Chargement du catalogue, recherche, filtres, tri et actions |
| Python | Détection des images et création du catalogue statique |
| JSON | Liste des images et informations sur leurs fichiers |
| GitHub Actions | Génération automatique et déploiement |
| GitHub Pages | Hébergement public du site et des fichiers images |

### Cycle de publication

```mermaid
flowchart TD
    A["Ajout ou modification des images"] --> B["Commit sur la branche principale"]
    B --> C["GitHub Actions : Publier la galerie"]
    C --> D["build.py : détecte les images suivies par Git"]
    D --> E["Création de _site et images.json"]
    E --> F["Déploiement sur GitHub Pages"]
    F --> G["Galerie consultable et liens directs disponibles"]
```

Le script `build.py` conserve le chemin relatif des images, les copie dans le site généré et crée `images.json`. Ce catalogue répertorie le nom, le chemin et la taille en octets de chaque image ainsi que le nom du dépôt.

Le script JavaScript récupère ensuite le catalogue par une requête HTTP et construit dynamiquement les cartes. La recherche et les filtres sont exécutés dans le navigateur, sans contacter une API externe.

Le workflow est déclenché par un push ou manuellement. Le job de publication est limité à la branche par défaut du dépôt.

## Structure du projet

```text
galerie/
├── .github/
│   ├── scripts/
│   │   └── build.py        # Génération du catalogue et du site
│   └── workflows/
│       └── pages.yml       # Déploiement GitHub Actions
├── images/                # Collection d'images
├── index.html             # Interface de la galerie
├── style.css              # Mise en page et thème visuel
├── script.js              # Fonctionnalités interactives
├── .gitignore
└── README.md              # Documentation
```

Le dossier `_site/`, le catalogue `images.json` et le fichier `.nojekyll` sont créés lors de la génération ; ils ne sont pas à ajouter manuellement à la racine du dépôt.

## Installation et déploiement

### Cloner le projet

```bash
git clone https://github.com/boucherba/galerie.git
cd galerie
```

### Tester la galerie localement

Prérequis : Python 3.10 ou supérieur.

```bash
python3 .github/scripts/build.py _site
python3 -m http.server 8000 --directory _site
```

Ouvrir ensuite [http://localhost:8000](http://localhost:8000). Il faut utiliser le serveur HTTP : ouvrir simplement `index.html` depuis l'explorateur de fichiers ne garantit pas que le catalogue puisse être chargé.

Pour reconstruire localement le site après une suppression d'image, supprimer d'abord le dossier de sortie `_site`, puis relancer la génération. Sur GitHub Actions, le déploiement est réalisé depuis une copie fraîche du dépôt.

### Publier une copie sur GitHub Pages

1. Créer un dépôt public et y placer les fichiers du projet, en conservant le dossier caché `.github`.
2. Aller dans **Settings → Pages**.
3. Dans **Build and deployment → Source**, choisir **GitHub Actions** (et non **Deploy from a branch**).
4. Dans **Actions**, ouvrir **Publier la galerie** puis cliquer sur **Run workflow**, sur la branche par défaut.
5. Attendre la réussite du workflow et accéder à l'URL indiquée dans **Settings → Pages**.

Les modifications suivantes apportées sur la branche par défaut déclenchent la publication automatiquement.

## Personnalisation

| Fichier | Modification possible |
| --- | --- |
| `index.html` | Nom de la galerie, titre, description, libellés et pied de page. |
| `style.css` | Couleurs, typographie, taille des cartes et mise en page. Les variables CSS au début du fichier définissent notamment le fond, les panneaux et la couleur d'accent. |
| `script.js` | Logique de recherche, tri, navigation et actions. |
| `build.py` | Formats détectés et règles d'indexation. |
| `pages.yml` | Configuration du workflow de déploiement. |

## Dépannage

| Problème | Solution |
| --- | --- |
| « Impossible de charger les images » | Vérifier que la source de Pages est **GitHub Actions** et que le workflow **Publier la galerie** a réussi. Vérifier le [catalogue JSON](https://boucherba.github.io/galerie/images.json). |
| « Votre galerie est vide » | Vérifier que les fichiers ont été ajoutés, suivis par Git et possèdent une extension prise en charge. |
| Une image n'apparaît pas | Vérifier le commit, le statut du déploiement et le chemin du fichier, puis actualiser la page. |
| Un lien renvoie une erreur 404 | Vérifier que l'image existe toujours au même chemin, avec la bonne casse. Refaire la copie du lien si elle a été renommée. |
| Le bouton de copie est bloqué | Utiliser la copie manuelle proposée ou ouvrir l'image avec ↗ et copier son adresse dans le navigateur. |
| La galerie ne fonctionne pas hors ligne | Générer le site puis démarrer le serveur HTTP local. |

Pour consulter les détails d'une erreur de publication, ouvrir le dernier workflow dans l'onglet Actions, puis examiner les étapes de génération et de déploiement.

## Limites et droits d'utilisation

- La galerie est destinée à la consultation et au partage. Elle ne contient pas d'interface d'administration pour téléverser, modifier ou supprimer des images directement depuis le site.
- Elle ne génère pas de miniatures compressées séparées : la grille charge les images originales à taille d'affichage réduite. Les fichiers volumineux peuvent ralentir la consultation.
- L'utilisation de fichiers Git LFS n'est pas prise en charge par la configuration actuelle de publication.
- Le site et les images publiées sont publics. Ne pas y déposer de fichiers privés, de données personnelles ou de contenus que l'on n'est pas autorisé à diffuser.
- Les images peuvent être soumises à des droits d'auteur distincts de ceux du code de la galerie.
- Respecter les [conditions et limites de GitHub Pages](https://docs.github.com/fr/pages/getting-started-with-github-pages/github-pages-limits).
- Le dépôt fourni ne contient pas de fichier LICENSE ; aucune licence spécifique n'est donc déclarée ici.

---

**Galerie d'images** — un espace centralisé pour retrouver, visualiser et partager des images depuis GitHub Pages.

[Ouvrir la galerie](https://boucherba.github.io/galerie/) · [Voir le dépôt](https://github.com/boucherba/galerie) · [Signaler un problème](https://github.com/boucherba/galerie/issues)
