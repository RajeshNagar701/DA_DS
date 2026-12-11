"""

DBSCAN & Density-Based Clustering 

2. What is Density-Based Clustering?

Density-based clustering is an unsupervised machine learning technique that groups data points based on how
closely packed they are.

Simple definition: Points that are located close to each other in a dense region form a cluster. 
Points located in sparse regions may be treated as noise or outliers.

Real-world examples

Identifying customers with similar purchasing behavior.
Detecting unusual banking transactions.
Grouping geographical locations.
Detecting unusual network activity.
Finding unusual patterns in sensor data.


How does DBSCAN work?
Imagine customers visiting different locations in a shopping mall.
- Areas with many nearby customers form clusters.
- Customers near a cluster but not in its dense center may be border points.
- Customers far away from other customers may be noise points.
Unlike K-Means, DBSCAN does not require us to specify the number of clusters beforehand.

Important DBSCAN Terminology
DBSCAN mainly uses two parameters:

A. Epsilon (eps)
Epsilon defines the maximum distance between two points for them to be considered neighbors.
DBSCAN(eps=0.5) : This means points within a distance of 0.5 can be considered neighbors.


MinPts
MinPts defines the minimum number of points required within the epsilon neighborhood for a point to be considered a Core Point.

For example:
DBSCAN(eps=0.5, min_samples=5)
A point needs at least 5 points in its neighborhood, including itself, to qualify as a core point in Scikit-learn.


Three Types of Points in DBSCAN

1. Core Point
A point that has at least MinPts points within its epsilon neighborhood, including itself.

2. Border Point
A point that does not have enough neighbors to be a core point but lies within the epsilon neighborhood of a core point.

3. Noise Point
A point that is neither a core point nor density-reachable from a core point. It is treated as an outlier.

"""

# Python Practical – DBSCAN Clustering
# Objective: Create customer groups using DBSCAN and identify noise points.

# Step 1: Install required libraries
# pip install numpy pandas matplotlib seaborn scikit-learn

#Step 2: Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score

# Step 3: Create a sample dataset
# We will use make_moons() to create two curved clusters.

X, y = make_moons(
    n_samples=500,
    noise=0.08,
    random_state=42
)

df = pd.DataFrame(
    X,
    columns=["Feature_1", "Feature_2"]
)

print(df.head())

# Explanation:
# - n_samples=500: Creates 500 data points.
# - noise=0.08: Adds a small amount of random variation.
# - random_state=42: Makes the example reproducible.
# The y variable is only available because this is a generated teaching dataset. We will not use it to train DBSCAN.

# Step 4: Visualize original dataset

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Feature_1"],
    df["Feature_2"]
)

plt.title("Original Dataset")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.show()

# Step 5: Apply feature scaling
# DBSCAN uses distances, so feature scaling is important when features have different scales.

# Why scaling?
# Suppose one feature ranges from 0 to 100 and another ranges from 0 to 1,000,000. The larger-scale feature could dominate distance calculations.
# StandardScaler brings numerical features to comparable scales.

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 6: Apply DBSCAN

dbscan = DBSCAN(
    eps=0.3,
    min_samples=5
)

labels = dbscan.fit_predict(X_scaled)

df["Cluster"] = labels

print(df.head(10))

# Understanding the output:
# - 0, 1, 2 etc. represent cluster labels.
# - -1 represents noise points.
# - The number of clusters is determined by DBSCAN.


# Step 7: Count clusters and noise points
print("Cluster Distribution:")
print(df["Cluster"].value_counts().sort_index())

n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)

print("Number of Clusters:", n_clusters)
print("Number of Noise Points:", n_noise)

#Step 8: Visualize DBSCAN results
plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=df,
    x="Feature_1",
    y="Feature_2",
    hue="Cluster",
    palette="tab10",
    s=50
)

plt.title("DBSCAN Clustering Results")
plt.show()


# Interpretation:
# - Each color represents a detected cluster.
# - Points labeled -1 are noise.
# - DBSCAN can identify the two curved shapes without requiring K=2.



# Step 9: Evaluate using Silhouette Score
# Silhouette Score measures how well-separated the clusters are.

unique_labels = set(labels) - {-1}

if len(unique_labels) >= 2:
    mask = labels != -1

    score = silhouette_score(
        X_scaled[mask],
        labels[mask]
    )
    print("Silhouette Score:", score)
else:
    print("Silhouette Score cannot be calculated.")
    
    
# 8. How to Select Epsilon (eps)?
# Selecting the correct epsilon is one of the most important steps in DBSCAN.

# A common technique is the K-Distance Graph.
# What is a K-Distance Graph?
# 1. Select a value for MinPts.
# 2. Calculate the distance to each point's k-th nearest neighbor.
# 3. Sort those distances.
# 4. Plot the sorted distances.
# 5. Look for the point where the curve starts increasing sharply (the elbow).
# 6. Use that distance as a starting estimate for epsilon.


# 9. Important DBSCAN Parameters in Scikit-learn

# Parameter	            Meaning
# eps	                Maximum neighborhood distance
# min_samples	        Minimum points needed for a core point
# metric	            Distance calculation method
# metric="euclidean"	Euclidean distance
# metric="manhattan"	Manhattan distance
# metric="cosine"	    Cosine distance

