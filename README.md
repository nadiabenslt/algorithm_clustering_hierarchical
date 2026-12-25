# Clustering hiérarchique des pays (indicateurs WDI)

Classification ascendante hiérarchique (CAH) des pays à partir de huit indicateurs de développement de la Banque mondiale (World Development Indicators), avec une mise en évidence de la position du Maroc.

## Indicateurs utilisés

| Code WDI | Variable |
|---|---|
| `NY.GDP.PCAP.CD` | PIB par habitant |
| `SP.DYN.LE00.IN` | Espérance de vie |
| `SP.DYN.IMRT.IN` | Mortalité infantile |
| `SE.SEC.ENRR` | Scolarisation au secondaire |
| `EG.ELC.ACCS.ZS` | Accès à l'électricité |
| `IT.NET.USER.ZS` | Utilisateurs d'Internet |
| `SP.DYN.TFRT.IN` | Fécondité |
| `SP.URB.TOTL.IN.ZS` | Population urbaine |

## Méthodologie

1. **Préparation** : suppression des agrégats régionaux et de revenu, puis sélection de la valeur la plus récente disponible pour chaque indicateur.
2. **Valeurs manquantes** : les pays avec plus de 2 valeurs manquantes sont écartés, les autres sont complétés par la médiane.
3. **Transformation** : logarithme du PIB par habitant, puis standardisation de toutes les variables.
4. **Comparaison** : 7 combinaisons de méthode d'agrégation et de distance, pour K de 2 à 7.
5. **Évaluation** : silhouette, Davies-Bouldin, Calinski-Harabasz, coefficient cophénétique et taille du plus petit cluster.
6. **Modèle retenu** : méthode de Ward, distance euclidienne, K = 3.
7. **Visualisation** : matrice de corrélation, dendrogramme et projection par ACP (PCA).

## Données

Le script attend un fichier `wdi.csv` placé dans le même dossier. Il s'obtient depuis la [base WDI](https://databank.worldbank.org/source/world-development-indicators) en exportant les huit indicateurs ci-dessus pour tous les pays.

Le fichier doit contenir les colonnes `Country Name`, `Country Code`, `Series Code` et une colonne par année (`2022 [YR2022]`, etc.). Les valeurs manquantes sont notées `..`.

## Installation

```bash
pip install numpy pandas matplotlib scipy scikit-learn
```

## Exécution

Le code a été développé sur Google Colab. Importez `wdi.csv` dans la session, puis exécutez le code.

En local :

```bash
python hierarchical_clustering.py
```

## Résultats produits

- `images/dendrogramme.png` : dendrogramme obtenu avec la méthode de Ward
- `resultats_clusters.csv` : indicateurs de chaque pays retenu et numéro de son cluster
- Médianes des indicateurs et liste des pays par cluster

## Aperçu

### Matrice de corrélation
![Matrice de corrélation](images/correlation.png)

### Dendrogramme (Ward)
![Dendrogramme](images/dendrogramme.png)

### Choix du nombre de clusters
![Silhouette et Davies-Bouldin](images/metriques.png)

### Projection des clusters (ACP)
![Projection des clusters](images/clusters_pca.png)
