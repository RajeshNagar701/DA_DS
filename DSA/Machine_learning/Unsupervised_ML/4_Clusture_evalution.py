"""
CLUSTERING EVALUATION
9. What is Clustering Evaluation?
Clustering Evaluation is the process of checking how good the clusters created by a clustering algorithm are.

In supervised learning, we have actual labels to compare with predictions.

In unsupervised learning, actual labels are often unavailable.

Therefore, we use different evaluation techniques.
What makes a good cluster?
A good clustering result generally has:
1. High similarity between points in the same cluster.
2. Clear separation between different clusters.
3. Meaningful patterns that make sense for the application.


When to Use PCA Before Clustering?
PCA can be useful before clustering when:

- The dataset contains many numerical features.
- Several features are strongly correlated.
- Distance calculations become less meaningful in high dimensions.
- You want to visualize high-dimensional clusters in 2D or 3D.


10. Types of Clustering Evaluation Metrics
Clustering metrics can be grouped into three categories.

Type	    Meaning	Example
Internal	Uses the data and cluster assignments	        Silhouette Score
External	Compares clusters with known true labels	    Adjusted Rand Index
Relative	Compares different clustering configurations	Compare scores across K or parameters

Common clustering evaluation metrics
1. Silhouette Score
2. Davies-Bouldin Index
3. Calinski-Harabasz Index
4. Adjusted Rand Index (ARI)
5. Normalized Mutual Information (NMI)
"""

# 16. Practical – Evaluate K-Means Clustering
# Now let's combine clustering and evaluation metrics in one practical.

#Step 1: Create a dataset
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

X, y_true = make_blobs(
    n_samples=500,
    centers=4,
    cluster_std=1.2,
    random_state=42
)

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

#Step 2: Apply K-Means

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

labels = kmeans.fit_predict(X_scaled)


#Step 3: Calculate evaluation metrics

from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score,
    adjusted_rand_score,
    normalized_mutual_info_score
)

print(
    "Silhouette Score:",
    silhouette_score(X_scaled, labels)
)

print(
    "Davies-Bouldin Index:",
    davies_bouldin_score(X_scaled, labels)
)

print(
    "Calinski-Harabasz Score:",
    calinski_harabasz_score(X_scaled, labels)
)

print(
    "Adjusted Rand Index:",
    adjusted_rand_score(y_true, labels)
)

print(
    "Normalized Mutual Information:",
    normalized_mutual_info_score(y_true, labels)
)

#Step 4: Visualize clusters

plt.figure(figsize=(9, 6))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="viridis",
    s=40
)

plt.title("K-Means Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.show()


#Step 5: Compare different K values

results = []

for k in range(2, 9):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    cluster_labels = model.fit_predict(X_scaled)

    results.append({
        "K": k,
        "Inertia": model.inertia_,
        "Silhouette": silhouette_score(
            X_scaled,
            cluster_labels
        ),
        "Davies_Bouldin": davies_bouldin_score(
            X_scaled,
            cluster_labels
        ),
        "Calinski_Harabasz": calinski_harabasz_score(
            X_scaled,
            cluster_labels
        )
    })

results_df = pd.DataFrame(results)

print(results_df.round(3))



#Step 6: Visualize Silhouette Score

plt.figure(figsize=(8, 5))

plt.plot(
    results_df["K"],
    results_df["Silhouette"],
    marker="o"
)

plt.xlabel("Number of Clusters (K)")
plt.ylabel("Silhouette Score")

plt.title("Silhouette Score Comparison")

plt.grid()
plt.show()

#Interpretation:
# - Compare the Silhouette Scores for different K values.
# - Higher is generally better.
# - Check Davies-Bouldin Index and Calinski-Harabasz Index too.
# - Consider whether the clusters make business sense.
# Do not choose K using only one metric.


