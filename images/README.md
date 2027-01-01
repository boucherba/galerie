# 🚔 Voiture de police cartoon — ShapeStudio

Une illustration vectorielle de voiture de police, réalisée à partir de formes géométriques simples dans **ShapeStudio**.

L'objectif artistique est de reproduire une petite voiture de police vue de face, légèrement inclinée, avec des contours sombres épais, un pare-brise clair, deux phares jaunes, des gyrophares rouges et bleus, et un fond rose pastel.

Chaque élément est construit, positionné, coloré et superposé manuellement. Aucun générateur d'images par intelligence artificielle ni modèle de dessin préfabriqué n'est nécessaire.

**Atelier de dessin :** [Ouvrir ShapeStudio](https://boucherba.github.io/shapestudio/)

> Ce README documente la méthode de création et les réglages proposés pour une illustration inspirée de l'image de référence. Le résultat reste une interprétation personnelle à ajuster selon ses préférences.

<!-- Pour présenter l'œuvre finale sur GitHub, ajoutez votre véritable export PNG dans le dossier, puis décommentez et adaptez la ligne ci-dessous. -->
<!-- ![Voiture de police cartoon](voiture-police.png) -->

## 🎨 Caractéristiques artistiques

| Caractéristique | Valeur |
| --- | --- |
| Sujet | Voiture de police |
| Style | Cartoon géométrique, flat design |
| Dimensions du document | 640 × 640 px |
| Inclinaison de la voiture | −10° |
| Formes principales | Rectangles arrondis, cercles et rectangles |
| Nombre de formes proposé | 19 |
| Création | Composition vectorielle manuelle |
| Fond | Rose pastel |
| Formats d'export | PNG, SVG |
| Fichier éditable | Projet ShapeStudio JSON |

## Palette de couleurs

| Élément | Code hexadécimal |
| --- | --- |
| Fond rose pastel | `#CCA4B1` |
| Carrosserie, pneus, rétroviseurs et contour | `#151515` |
| Pare-brise et calandre | `#E9E9E9` |
| Phares jaunes | `#FFD34E` |
| Gyrophare bleu | `#0878EF` |
| Gyrophare rouge | `#D51D45` |

## Préparation

1. Ouvrir [ShapeStudio](https://boucherba.github.io/shapestudio/).
2. Créer un nouveau dessin.
3. Dans la section **Document**, saisir une largeur et une hauteur de 640 px.
4. Choisir la couleur de fond `#CCA4B1`.
5. Désactiver l'aimantation si elle est activée afin de positionner librement les formes.

### Comprendre les réglages

- **X et Y** : coordonnées du centre de la forme.
- **L et H** : largeur et hauteur en pixels.
- **Arrondi** : rayon des coins.
- **Rotation** : angle en degrés.
- **Contour** : ligne autour de la forme.
- **Opacité** : transparence de la forme.

Pour chaque élément, sélectionner l'outil correspondant, créer une forme sur la toile, puis renseigner les valeurs dans Propriétés. Utiliser Tab ou cliquer hors du champ pour valider la saisie.

Les coordonnées ci-dessous tiennent déjà compte de l'inclinaison générale de la voiture. Il est donc nécessaire d'appliquer la rotation indiquée à chaque forme rectangulaire.

## Construction étape par étape

### 1. Dessiner les pneus

Créer deux rectangles arrondis.

| Propriété | Pneu gauche | Pneu droit |
| --- | ---: | ---: |
| X | 175 | 536 |
| Y | 553 | 489 |
| L | 74 | 74 |
| H | 82 | 82 |
| Arrondi | 14 | 14 |
| Rotation | −10° | −10° |

- Remplissage : `#151515`.
- Contour : aucun.
- Opacité : 100 %.

Créer le premier pneu puis utiliser **Dupliquer** et modifier les coordonnées du second. Les pneus seront ensuite partiellement recouverts par la carrosserie.

### 2. Ajouter les gyrophares

Créer deux rectangles arrondis, légèrement espacés.

| Propriété | Bleu | Rouge |
| --- | ---: | ---: |
| X | 250 | 338 |
| Y | 181 | 165 |
| L | 83 | 83 |
| H | 60 | 60 |
| Arrondi | 15 | 15 |
| Rotation | −10° | −10° |

- Remplissage bleu : `#0878EF`.
- Remplissage rouge : `#D51D45`.
- Contour : aucun.
- Opacité : 100 %.

Les gyrophares seront placés derrière la partie supérieure du pare-brise.

### 3. Dessiner les rétroviseurs

Créer deux rectangles arrondis noirs.

| Propriété | Gauche | Droite |
| --- | ---: | ---: |
| X | 102 | 535 |
| Y | 348 | 272 |
| L | 90 | 90 |
| H | 52 | 52 |
| Arrondi | 24 | 24 |
| Rotation | −10° | −10° |

- Remplissage : `#151515`.
- Contour : aucun.
- Opacité : 100 %.

Les rétroviseurs doivent dépasser de chaque côté de la voiture.

### 4. Construire le pare-brise

Créer un rectangle arrondi et configurer :

| Propriété | Valeur |
| --- | ---: |
| X | 313 |
| Y | 279 |
| L | 385 |
| H | 180 |
| Arrondi | 47 |
| Rotation | −10° |
| Épaisseur du contour | 18 px |

- Remplissage : `#E9E9E9`.
- Contour : `#151515`.
- Opacité : 100 %.

Le contour foncé épais sépare nettement la vitre claire de l'environnement. Les coins arrondis permettent de retrouver l'aspect cartoon du modèle.

> Le pare-brise de cette version est un rectangle arrondi, et non un trapèze exact : cette approximation correspond aux formes disponibles dans ShapeStudio.

### 5. Créer la carrosserie

Créer un grand rectangle arrondi au premier plan.

| Propriété | Valeur |
| --- | ---: |
| X | 336 |
| Y | 411 |
| L | 498 |
| H | 190 |
| Arrondi | 40 |
| Rotation | −10° |

- Remplissage : `#151515`.
- Contour : aucun.
- Opacité : 100 %.

La carrosserie doit recouvrir légèrement le bas du pare-brise, le haut des pneus et une partie des rétroviseurs. Si nécessaire, sélectionner la carrosserie dans Calques et utiliser la commande **Tout devant**, avant d'ajouter les phares et la calandre.

### 6. Ajouter les phares

Sélectionner l'outil Cercle et créer deux disques jaunes.

| Propriété | Phare gauche | Phare droit |
| --- | ---: | ---: |
| X | 152 | 513 |
| Y | 423 | 359 |
| L | 63 | 63 |
| H | 63 | 63 |

- Remplissage : `#FFD34E`.
- Contour : aucun.
- Opacité : 100 %.

Les deux phares doivent être entièrement visibles sur la carrosserie. Leur rotation n'a pas d'incidence visuelle, car ce sont des cercles.

### 7. Créer la calandre

Créer deux rectangles clairs et fins.

| Propriété | Barre supérieure | Barre inférieure |
| --- | ---: | ---: |
| X | 335 | 343 |
| Y | 404 | 452 |
| L | 170 | 230 |
| H | 13 | 13 |
| Arrondi | 2 | 2 |
| Rotation | −10° | −10° |

- Remplissage : `#E9E9E9`.
- Contour : aucun.
- Opacité : 100 %.

La barre inférieure est plus longue que la barre supérieure pour donner davantage de caractère à la face avant.

### 8. Dessiner les éclats lumineux

Ajouter sept petits rectangles de **14 × 35 px**, sans contour, avec une opacité de 100 %. Régler éventuellement leur arrondi à 1 ou 2 px.

| Éclat | X | Y | Rotation | Couleur |
| --- | ---: | ---: | ---: | --- |
| 1 | 102 | 158 | −80° | `#D51D45` |
| 2 | 122 | 113 | −45° | `#D51D45` |
| 3 | 182 | 85 | −20° | `#D51D45` |
| 4 | 265 | 73 | −10° | `#0878EF` |
| 5 | 345 | 61 | 0° | `#0878EF` |
| 6 | 423 | 71 | 30° | `#0878EF` |
| 7 | 475 | 109 | 70° | `#0878EF` |

Ces petits accents géométriques évoquent les éclats des gyrophares et donnent une impression de mouvement.

## Ordre des calques

De l'arrière-plan vers le premier plan :

1. Les deux pneus.
2. Les deux gyrophares.
3. Les deux rétroviseurs.
4. Le pare-brise.
5. La carrosserie.
6. Les deux phares.
7. Les deux barres de calandre.
8. Les sept éclats lumineux.

Le fond pastel est la couleur du document et ne nécessite pas de forme supplémentaire.

## Vérification finale

- [ ] Les 19 formes sont présentes.
- [ ] Les pneus touchent et passent derrière la carrosserie.
- [ ] Les rétroviseurs dépassent de part et d'autre.
- [ ] Le pare-brise possède un contour sombre de 18 px.
- [ ] La carrosserie ne laisse pas de vide sous le pare-brise.
- [ ] Les deux phares sont entièrement visibles sur le devant.
- [ ] Les rectangles composant la voiture sont inclinés de −10°.
- [ ] Les gyrophares et les éclats alternent les couleurs rouges et bleues.
- [ ] Le dessin ne contient aucun élément coupé par le bord du document.

## Sauvegarde et exportation

### Sauvegarder le projet modifiable

1. Nommer le dessin `Voiture de police cartoon`.
2. Cliquer sur **Enregistrer**.
3. Conserver le fichier `.shapestudio.json` téléchargé afin de pouvoir modifier l'œuvre ultérieurement.

### Exporter l'illustration

**PNG**

- Échelle 1× : 640 × 640 px.
- Échelle 2× : 1 280 × 1 280 px.
- Échelle 3× : 1 920 × 1 920 px.
- Décocher Fond transparent pour conserver le fond rose pastel, ou cocher cette option pour obtenir une voiture sans arrière-plan.

**SVG**

- Choisir SVG lors de l'export pour conserver les formes vectorielles.
- Ce format peut être ouvert dans un éditeur vectoriel compatible sans perte de qualité à l'agrandissement.

## Présenter l'œuvre sur GitHub

Après avoir exporté votre propre dessin, vous pouvez créer un dossier d'illustration dans votre dépôt, par exemple :

```text
voiture-police-cartoon/
├── README.md
├── voiture-police.png
├── voiture-police.svg
└── voiture-police.shapestudio.json
```

Cette arborescence est suggérée : seuls les fichiers que vous avez réellement exportés doivent être ajoutés.

Pour afficher votre illustration en haut du README, ajoutez la ligne Markdown ci-dessous en remplaçant le nom du fichier si nécessaire :

```markdown
![Voiture de police cartoon réalisée avec ShapeStudio](voiture-police.png)
```

## Démarche artistique

Ce projet explore la création d'une illustration expressive avec un vocabulaire géométrique volontairement limité. L'association de formes simples, de couleurs contrastées et de coins arrondis permet de donner du caractère à un objet sans recourir à des détails réalistes.

La composition peut être personnalisée en modifiant les couleurs, la largeur de la carrosserie, les proportions des roues, les détails de la calandre ou les éclats lumineux.

---

**Outil de création :** [ShapeStudio](https://boucherba.github.io/shapestudio/)  
**Technique :** composition vectorielle manuelle avec formes SVG.
