"""

Clustering
Clustering means dividing data into groups based on similarity.

Example:

A supermarket wants to divide customers into groups based on their spending behavior.

Popular clustering algorithms:
Algorithm	Description
K-Means	Divides data into K clusters
Hierarchical Clustering	Creates a hierarchy of clusters
DBSCAN	Groups dense regions and identifies noise points
Mean Shift	Finds dense regions using moving windows

=====================================================================

Python Practical – Introduction to K-Means Clustering
Problem Statement:

A shopping mall wants to group customers based on their annual income and spending score.

We will use K-Means to discover customer groups.

"""


# Step 1: Install Required Libraries
# pip install pandas numpy matplotlib seaborn scikit-learn

#Step 2: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

#Step 3: Create Sample Dataset
data = {
    "Customer": [
        "C1", "C2", "C3", "C4", "C5",
        "C6", "C7", "C8", "C9", "C10",
        "C11", "C12", "C13", "C14", "C15"
    ],

    "Annual_Income": [
        20, 22, 25, 28, 30,
        45, 48, 50, 52, 55,
        75, 78, 80, 85, 90
    ],

    "Spending_Score": [
        20, 25, 22, 30, 28,
        75, 80, 78, 85, 82,
        20, 25, 30, 22, 28
    ]
}

df = pd.DataFrame(data)
print(df)

# Here:
# - Annual Income represents income in thousands.
# - Spending Score represents a score from 0 to 100.
# - Customer is an identifier, not a feature used for clustering.

#Step 4: Visualize Original Data
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Annual_Income"],
    df["Spending_Score"]
)

plt.xlabel("Annual Income (Thousands)")
plt.ylabel("Spending Score")

plt.title("Customer Data Before Clustering")

plt.grid()
plt.show()

#Step 5: Select Features
X = df[
    ["Annual_Income", "Spending_Score"]
]
#We are selecting only two numerical features.


# Step 6: Apply Feature Scaling
# K-Means uses distance calculations, so scaling is important when features have different scales.

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 7: Apply K-Means Algorithm
# For this demonstration, we will choose three clusters.

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

print(df)

# Explanation:
# - n_clusters=3: Creates three clusters.
# - fit_predict(): Learns the groups and assigns each customer to a cluster.
# - Cluster: Stores the assigned group number.

# Step 8: Visualize Clusters

plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Annual_Income",
    y="Spending_Score",
    hue="Cluster",
    palette="Set1",
    s=100
)

plt.title("Customer Segmentation Using K-Means")

plt.xlabel("Annual Income (Thousands)")
plt.ylabel("Spending Score")

plt.grid()
plt.show()

# Expected learning outcome
# Students should observe that the algorithm identifies three groups based on income and spending behavior.


#Step 9: Calculate Cluster Centers
centers_scaled = kmeans.cluster_centers_

centers_original = scaler.inverse_transform(
    centers_scaled
)

print("Cluster Centers:")
print(centers_original)
#Cluster centers represent the average location of the groups in the feature space.


#Step 10: Understand the Customer Groups

cluster_summary = df.groupby("Cluster")[
    ["Annual_Income", "Spending_Score"]
].mean()

print(cluster_summary)


# Students can interpret the clusters using the average income and spending score.
# For example:
# Group	Possible Interpretation
# Cluster A	Low income, low spending
# Cluster B	Medium income, high spending
# Cluster C	High income, low spending

# The actual cluster numbers may differ. K-Means assigns arbitrary numeric labels;
# Cluster 0 is not inherently better or worse than Cluster 1.