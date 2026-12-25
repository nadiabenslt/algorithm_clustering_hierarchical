# -*- coding: utf-8 -*-


import numpy as np, pandas as pd, matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster, cophenet
from scipy.spatial.distance import pdist
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

import glob

raw = pd.read_csv("wdi.csv", na_values="..", encoding="utf-8-sig", encoding_errors="replace")
raw.head()

noms = {"NY.GDP.PCAP.CD": "PIB_hab", "SP.DYN.LE00.IN": "Esperance_vie",
        "SP.DYN.IMRT.IN": "Mortalite_inf", "SE.SEC.ENRR": "Scolarisation_sec",
        "EG.ELC.ACCS.ZS": "Electricite", "IT.NET.USER.ZS": "Internet",
        "SP.DYN.TFRT.IN": "Fecondite", "SP.URB.TOTL.IN.ZS": "Pop_urbaine"}

# Régions et groupes de revenu (pas des pays)
AGREGATS = """AFE AFW ARB CEB CSS EAP EAR EAS ECA ECS EMU EUU FCS FCV HIC HPC IBD IBT IDA IDB IDX
INX LAC LCN LDC LIC LMC LMY LTE MEA MIC MNA NAC OED OSS PRE PSS PST SAS SSA SSF SST TEA TEC
TLA TMN TSA TSS UMC WLD""".split()

raw = raw.dropna(subset=["Series Code"])
raw = raw[~raw["Country Code"].isin(AGREGATS)]
annees = sorted(c for c in raw.columns if "[YR" in c)
valeurs = raw[annees].apply(pd.to_numeric, errors="coerce")
raw = raw.assign(valeur=valeurs.ffill(axis=1).iloc[:, -1])   # valeur la plus récente
df = raw.pivot_table(index="Country Name", columns="Series Code", values="valeur")
df = df.rename(columns=noms)[list(noms.values())]
print(df.shape)
df.head()

print(df.isna().sum())
data = df[df.isna().sum(axis=1) <= 2]
data = data.fillna(data.median())
X = data.copy()
X["PIB_hab"] = np.log(X["PIB_hab"])
Z = StandardScaler().fit_transform(X)
print("Pays retenus :", len(data))

plt.figure(figsize=(8, 6))
plt.imshow(X.corr(), cmap="coolwarm", vmin=-1, vmax=1)
plt.xticks(range(X.shape[1]), X.columns, rotation=90)
plt.yticks(range(X.shape[1]), X.columns)
plt.colorbar()
plt.title("Matrice de corrélation")
plt.show()

configs = [("single", "euclidean"), ("complete", "euclidean"), ("average", "euclidean"),
           ("ward", "euclidean"), ("complete", "cityblock"), ("average", "cityblock"),
           ("average", "cosine")]
res = []
for methode, metrique in configs:
    D = pdist(Z, metric=metrique)
    L = linkage(D, method=methode)
    coph = cophenet(L, D)[0]
    for k in range(2, 8):
        lab = fcluster(L, k, criterion="maxclust")
        if len(set(lab)) < 2:
            continue
        res.append({"linkage": methode, "distance": metrique, "K": k,
                    "silhouette": silhouette_score(Z, lab, metric=metrique),
                    "davies_bouldin": davies_bouldin_score(Z, lab),
                    "calinski": calinski_harabasz_score(Z, lab),
                    "cophenetique": coph,
                    "plus_petit_cluster": np.bincount(lab)[1:].min()})
res = pd.DataFrame(res)
res.sort_values("silhouette", ascending=False).head(10)

L = linkage(Z, method="ward")
K = 3
seuil = (L[-K, 2] + L[-K + 1, 2]) / 2

plt.figure(figsize=(16, 7))
dendrogram(L, labels=data.index.tolist(), leaf_font_size=5, color_threshold=seuil)
plt.axhline(seuil, color="red", linestyle="--")
plt.title("Dendrogramme (Ward)")
plt.ylabel("Distance")
plt.tight_layout()
plt.savefig("dendrogramme.png", dpi=250)
plt.show()

ward = res[res.linkage == "ward"]
fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].plot(ward.K, ward.silhouette, "o-")
ax[0].set_title("Silhouette (plus haut = mieux)")
ax[1].plot(ward.K, ward.davies_bouldin, "o-")
ax[1].set_title("Davies-Bouldin (plus bas = mieux)")
plt.show()

data = data.assign(Cluster=fcluster(L, K, criterion="maxclust"))
pca = PCA(n_components=2)
P = pca.fit_transform(Z)
plt.figure(figsize=(9, 6))
for k in sorted(data.Cluster.unique()):
    m = (data.Cluster == k).values
    plt.scatter(P[m, 0], P[m, 1], label=f"Cluster {k}", s=25)
if "Morocco" in data.index:
    i = data.index.get_loc("Morocco")
    plt.annotate("Maroc", P[i], fontsize=11, fontweight="bold")
plt.xlabel(f"CP1 ({pca.explained_variance_ratio_[0]:.0%})")
plt.ylabel(f"CP2 ({pca.explained_variance_ratio_[1]:.0%})")
plt.legend()
plt.title("Projection des clusters")
plt.show()

print("Effectifs :", data.Cluster.value_counts().to_dict())
display(data.groupby("Cluster").median().round(2))
for k, g in data.groupby("Cluster"):
    print(f"\nCluster {k} :", ", ".join(g.index))
data.to_csv("resultats_clusters.csv")

