"""

What is Hierarchical Clustering?
Hierarchical Clustering is an unsupervised machine learning algorithm used to group similar data points into clusters by creating a hierarchy or tree-like structure.

Simple definition: Hierarchical Clustering groups similar data points and creates a tree showing how clusters are formed or divided.
Real-world examples
- Grouping customers based on purchasing behavior.
- Grouping students based on academic performance.
- Grouping documents based on content similarity.
- Grouping products based on features.
- Biological classification of animals and plants.


3. Types of Hierarchical Clustering
There are two main types:

1. Agglomerative
Bottom-Up
Starts with individual data points and gradually merges them into larger clusters.

2. Divisive
Top-Down
Starts with one large cluster and gradually divides it into smaller clusters.

Agglomerative vs Divisive

Feature	            Agglomerative	                    Divisive
Approach	        Bottom-up	                        Top-down
Starting point	    Individual data points	            One large cluster
Operation	        Merging	                            Splitting
Initial clusters	Each point is separate	            All points together
Common usage	    More common	                        Less common
Complexity	        Can be expensive	                Often computationally expensive


"""

# 9. Python Practical – Agglomerative Hierarchical Clustering
# Objective: Group customers using annual income and spending score.

# Step 1: Install libraries
# pip install numpy pandas matplotlib seaborn scipy scikit-learn

# Step 2: Import libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering

from scipy.cluster.hierarchy import (
    linkage,
    dendrogram
)

# Step 3: Create sample customer data
# We will generate synthetic customer data for learning.

np.random.seed(42)

group1 = np.random.normal(
    loc=[25, 30],
    scale=5,
    size=(30, 2)
)

group2 = np.random.normal(
    loc=[70, 80],
    scale=5,
    size=(30, 2)
)

group3 = np.random.normal(
    loc=[50, 45],
    scale=5,
    size=(30, 2)
)

X = np.vstack([group1, group2, group3])

df = pd.DataFrame(
    X,
    columns=["Annual_Income", "Spending_Score"]
)

print(df.head())
print("Dataset Shape:", df.shape)
#We have 90 customers with two features.


# Step 4: Visualize original data
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Annual_Income"],
    df["Spending_Score"]
)

plt.title("Original Customer Dataset")

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")

plt.show()


#Step 5: Apply feature scaling

scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# Why scaling?
# Annual income and spending score may have different scales. 
# Scaling ensures that neither feature dominates the distance calculation simply because of its numerical range.



# Step 6: Create Dendrogram

linked = linkage(
    X_scaled,
    method="ward"
)

plt.figure(figsize=(12, 6))

dendrogram(
    linked,
    truncate_mode="lastp",
    p=20,
    show_leaf_counts=True
)

plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Cluster / Sample")
plt.ylabel("Euclidean Distance")
plt.show()


# Explanation:
# - linkage() builds the hierarchical merging structure.
# - method="ward" uses Ward linkage.
# - dendrogram() visualizes the merging process.
# - truncate_mode="lastp" displays a simplified dendrogram.
# - p=20 limits the displayed terminal groups.
# Note: This truncated dendrogram is useful for visualization, but it hides some individual observations and intermediate merges.


# Step 7: Apply Agglomerative Clustering
# Based on the synthetic data, we will try three clusters.

hc = AgglomerativeClustering(
    n_clusters=3,
    metric="euclidean",
    linkage="ward"
)

labels = hc.fit_predict(X_scaled)

df["Cluster"] = labels

print(df.head())



# Step 8: Visualize final clusters

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Annual_Income",
    y="Spending_Score",
    hue="Cluster",
    palette="Set1",
    s=80
)

plt.title("Agglomerative Hierarchical Clustering")

plt.show()


# Step 9: Analyze cluster groups
cluster_summary = df.groupby("Cluster").agg(
    Customer_Count=("Annual_Income", "count"),
    Average_Income=("Annual_Income", "mean"),
    Average_Spending=("Spending_Score", "mean")
)
print(cluster_summary.round(2))

# Interpretation:

# Use the average income and spending score to understand the characteristics of each group.

# For example:
# - A cluster with high income and high spending may represent high-value customers.
# - A cluster with low income and low spending may represent low-spending customers.
# - A cluster with moderate income and spending may represent another customer segment.
# The actual interpretation must come from the calculated cluster averages. Cluster numbers themselves have no fixed meaning.


# 10. Evaluate Hierarchical Clustering
# We can use internal clustering evaluation metrics to assess the result.
# Silhouette Score


from sklearn.metrics import silhouette_score # davies_bouldin_score / calinski_harabasz_score

score = silhouette_score(
    X_scaled,
    labels
)
print("Silhouette Score:", score)

#Higher values generally indicate better separation.