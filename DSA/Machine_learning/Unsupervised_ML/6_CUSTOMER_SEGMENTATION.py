"""

CUSTOMER SEGMENTATION CASE STUDY
9. Real-World Case Study: Mall Customer Segmentation

Business Problem
A shopping mall wants to understand customer purchasing behavior.

The management wants to divide customers into meaningful groups 
to improve marketing strategies.



Dataset
Customer ID	Age	Annual Income	Spending Score
101	22	25	80
102	25	28	75
103	45	75	30
104	48	80	25
105	30	50	55
106	32	53	60


Values are illustrative.
Business objectives
1. Identify high-value customers.
2. Identify low-spending customers.
3. Understand customer behavior.
4. Create targeted marketing campaigns.
5. Improve customer retention.

"""

#Step 1: Load CSV dataset




import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import (
    silhouette_score,
    davies_bouldin_score,
    calinski_harabasz_score
)

from scipy.cluster.hierarchy import linkage, dendrogram

# Step 1: Load CSV
df = pd.read_csv("Mall_Customers.csv")

df.columns = df.columns.str.strip()

print(df.head())
print(df.info())
print(df.isnull().sum())

# Step 2: Select relevant features
X = df[
    [
        "Age",
        "Annual Income",
        "Spending Score"
    ]
]

# Step 3: Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 4: Generate dendrogram
Z = linkage(
    X_scaled,
    method="ward"
)

plt.figure(figsize=(14, 6))

dendrogram(
    Z,
    truncate_mode="lastp",
    p=25
)

plt.title("Mall Customer Dendrogram")
plt.xlabel("Customer Groups")
plt.ylabel("Euclidean Distance")
plt.show()

# Step 5: Apply Hierarchical Clustering
hc = AgglomerativeClustering(
    n_clusters=5,
    metric="euclidean",
    linkage="ward"
)

df["Cluster"] = hc.fit_predict(X_scaled)

print("\nCluster Results:")
print(df.head())

# Step 6: Evaluate clustering
labels = df["Cluster"]

print("\nSilhouette Score:",
      silhouette_score(X_scaled, labels))

print("Davies-Bouldin Score:",
      davies_bouldin_score(X_scaled, labels))

print("Calinski-Harabasz Score:",
      calinski_harabasz_score(X_scaled, labels))

# Step 7: Visualize customer segments
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Annual Income",
    y="Spending Score",
    hue="Cluster",
    palette="Set1",
    s=80
)

plt.title("Hierarchical Customer Segmentation")
plt.show()

# Step 8: Analyze clusters
print("\nCustomer Segment Analysis:")

print(
    df.groupby("Cluster")[
        ["Age", "Annual Income", "Spending Score"]
    ].mean().round(2)
)
