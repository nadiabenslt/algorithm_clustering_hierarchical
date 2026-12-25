# Hierarchical Clustering of Countries (WDI Indicators)

This project groups countries using hierarchical clustering. It uses eight development indicators from the World Bank (World Development Indicators) and shows where Morocco stands.

## Indicators

| WDI Code | Variable |
|---|---|
| `NY.GDP.PCAP.CD` | GDP per capita |
| `SP.DYN.LE00.IN` | Life expectancy |
| `SP.DYN.IMRT.IN` | Infant mortality |
| `SE.SEC.ENRR` | Secondary school enrollment |
| `EG.ELC.ACCS.ZS` | Access to electricity |
| `IT.NET.USER.ZS` | Internet users |
| `SP.DYN.TFRT.IN` | Fertility rate |
| `SP.URB.TOTL.IN.ZS` | Urban population |

## Method

1. **Preparation:** remove regional and income groups, then keep the most recent value of each indicator.
2. **Missing values:** remove countries with more than 2 missing values. For the other countries, fill the gaps with the median.
3. **Transformation:** take the logarithm of GDP per capita, then standardize all variables.
4. **Comparison:** test 7 combinations of linkage method and distance, with K from 2 to 7.
5. **Evaluation:** use silhouette, Davies-Bouldin, Calinski-Harabasz, the cophenetic coefficient and the size of the smallest cluster.
6. **Final model:** Ward method, Euclidean distance, K = 3.
7. **Visualization:** correlation matrix, dendrogram and PCA projection.

## Data

The script needs a file named `wdi.csv` in the same folder. You can get it from the [WDI database](https://databank.worldbank.org/source/world-development-indicators): export the eight indicators above for all countries.

The file must have the columns `Country Name`, `Country Code`, `Series Code` and one column per year (`2022 [YR2022]`, etc.). Missing values are written as `..`.

## Installation

```bash
pip install numpy pandas matplotlib scipy scikit-learn
```

## How to Run

The code was written on Google Colab. Upload `wdi.csv` to the session, then run the code.

On your computer:

```bash
python hierarchical_clustering.py
```

## Outputs

- `images/dendrogramme.png`: dendrogram made with the Ward method
- `resultats_clusters.csv`: indicators and cluster number for each country kept
- Median of each indicator and list of countries in each cluster

## Preview

### Correlation Matrix
![Correlation matrix](images/correlation.png)

### Dendrogram (Ward)
![Dendrogram](images/dendrogramme.png)

### Choosing the Number of Clusters
![Silhouette and Davies-Bouldin](images/metriques.png)

### Cluster Projection (PCA)
![Cluster projection](images/clusters_pca.png)
