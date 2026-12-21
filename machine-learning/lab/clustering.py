"""
Unsupervised learning lab: K-means (by hand and sklearn), elbow, silhouette,
hierarchical clustering + dendrogram, DBSCAN.
    python clustering.py                       # past-paper points + make_blobs demo
    python clustering.py --csv Mall_Customers.csv --cols "Annual Income (k$)" "Spending Score (1-100)"
"""
import argparse
import os

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import linkage, dendrogram

OUT = "outputs"
os.makedirs(OUT, exist_ok=True)


def kmeans_by_hand(X, centroids, iters=10, metric="euclidean"):
    """The exact exam procedure: assign to nearest centroid, move centroid to mean, repeat."""
    C = np.array(centroids, float)
    for it in range(1, iters + 1):
        if metric == "manhattan":
            d = np.abs(X[:, None, :] - C[None, :, :]).sum(axis=2)
        else:
            d = np.sqrt(((X[:, None, :] - C[None, :, :]) ** 2).sum(axis=2))
        labels = d.argmin(axis=1)                       # ties go to the lower-numbered centroid
        newC = np.array([X[labels == k].mean(axis=0) for k in range(len(C))])
        print(f"iter {it}: labels={labels.tolist()} centroids={newC.round(3).tolist()}")
        if np.allclose(newC, C):
            break
        C = newC
    sse = sum(((X[labels == k] - C[k]) ** 2).sum() for k in range(len(C)))
    return labels, C, sse


def past_paper():
    print("=== Past paper points A..E, K=2, start A and C ===")
    X = np.array([[1, 1], [1, 0], [0, 2], [2, 4], [3, 5]], float)
    for m in ["euclidean", "manhattan"]:
        print(m)
        labels, C, sse = kmeans_by_hand(X, [X[0], X[2]], metric=m)
        print("  final clusters:", labels.tolist(), "SSE:", round(sse, 3))
    km = KMeans(n_clusters=2, init=np.array([X[0], X[2]]), n_init=1).fit(X)
    print("sklearn KMeans labels:", km.labels_.tolist(), "centroids:", km.cluster_centers_.round(3).tolist(),
          "inertia:", round(km.inertia_, 3))

    print("\n=== Hierarchical, points A..F ===")
    P = np.array([[1, 1], [1.5, 1.5], [5, 5], [3, 4], [4, 4], [3, 3.5]])
    for method in ["single", "complete", "average"]:
        Z = linkage(P, method=method, metric="euclidean")
        print(method, "merge heights:", Z[:, 2].round(3).tolist())
        plt.figure(figsize=(6, 4))
        dendrogram(Z, labels=list("ABCDEF"))
        plt.title(f"Dendrogram ({method} linkage)")
        plt.savefig(f"{OUT}/dendrogram_{method}.png", bbox_inches="tight")
        plt.close()
    print("Agglomerative (complete, 3 clusters):",
          AgglomerativeClustering(n_clusters=3, linkage="complete").fit_predict(P).tolist())


def demo(csv, cols):
    if csv:
        X = pd.read_csv(csv)[cols].dropna().values
    else:
        X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.8, random_state=7)
    X = StandardScaler().fit_transform(X)           # scale before distance-based clustering

    print("\n=== Choosing K: elbow + silhouette ===")
    wcss, sil = [], []
    for k in range(1, 9):
        km = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=42).fit(X)
        wcss.append(km.inertia_)
        sil.append(silhouette_score(X, km.labels_) if k > 1 else np.nan)
        print(f"K={k}: WCSS={km.inertia_:.1f}" + (f"  silhouette={sil[-1]:.3f}" if k > 1 else ""))
    best_k = int(np.nanargmax(sil)) + 1
    print("Best K by silhouette:", best_k)
    plt.plot(range(1, 9), wcss, marker="o"); plt.xlabel("K"); plt.ylabel("WCSS"); plt.title("Elbow method")
    plt.savefig(f"{OUT}/elbow.png", bbox_inches="tight"); plt.close()

    km = KMeans(n_clusters=best_k, n_init=10, random_state=42).fit(X)
    plt.scatter(X[:, 0], X[:, 1], c=km.labels_, s=12)
    plt.scatter(*km.cluster_centers_.T, c="red", marker="X", s=150)
    plt.title(f"K-means, K={best_k}"); plt.savefig(f"{OUT}/kmeans.png", bbox_inches="tight"); plt.close()

    print("\n=== DBSCAN ===")
    for eps in [0.2, 0.3, 0.5]:
        db = DBSCAN(eps=eps, min_samples=5).fit(X)
        labels = db.labels_                         # -1 = noise
        n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
        print(f"eps={eps}: clusters={n_clusters}, noise points={int((labels == -1).sum())}, "
              f"core points={len(db.core_sample_indices_)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv"); ap.add_argument("--cols", nargs=2)
    a = ap.parse_args()
    past_paper()
    demo(a.csv, a.cols)
