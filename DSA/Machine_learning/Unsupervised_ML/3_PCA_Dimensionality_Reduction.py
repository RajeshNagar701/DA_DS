"""

What is Dimensionality Reduction?

Dimensionality Reduction is a machine learning technique used to reduce the number of features in a 
dataset while retaining as much useful information as possible.

Simple definition: Converting a dataset with many features into a dataset with fewer features.


In this example, PCA reduces 100 original features to 10 principal components.

Important: PCA does not necessarily select 10 of the original features. 
It creates 10 new features as combinations of the original features.

1. Curse of Dimensionality
As dimensions increase, data becomes sparse and distance measurements can become less informative.

2. Computational Complexity
More features can require more processing time and memory.

3. Redundant Features
Some features may contain similar information.

4. Data Visualization
It is difficult to visualize datasets with 20, 50 or 100 dimensions.

5. Noise Reduction
Removing low-variance directions can sometimes reduce noise, although low variance does not 
always mean a feature is unimportant.

5. Types of Dimensionality Reduction

1) Feature Selection
    Selects a subset of existing features.
    Example: Select Age, Income and Spending Score.
    
2) Feature Extraction
    Creates new features from existing features.
    Example: PCA creates principal components.


Principal Component Analysis (PCA)

    It is a statistical technique used to reduce the number of dimensions while 
    preserving as much variance in the data as possible.

Simple explanation

Imagine a dataset containing:
- Height
- Weight
- Waist Size
These features may be correlated.

PCA identifies directions in the data that capture the greatest amount of variation.

It then creates new features called Principal Components.


7. PCA Workflow
Original Dataset : Multiple numerical features
Data Preprocessing : Handle missing values and encode if needed
Feature Scaling : StandardScaler
Apply PCA : Find principal components
Reduced Dataset : Fewer dimensions, retained variance
Clustering / Visualization / Modeling

"""

# Python Practical – PCA Dimensionality Reduction
# Step 1: Import libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

#Step 2: Load the dataset
data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)
y = pd.Series(data.target)
print("Dataset Shape:", X.shape)
print(X.head())

# Step 3: Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Why scaling?
# Some features have larger numerical values than others. PCA uses variance 
# and can be dominated by large-scale features if they are not standardized.


#Step 4: Apply PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
print("Original Shape:", X_scaled.shape)
print("Reduced Shape:", X_pca.shape)

# Original Shape: (569, 30)
# Reduced Shape: (569, 2)

# Step 5: Check Explained Variance

print("Explained Variance Ratio:")
print(pca.explained_variance_ratio_)
print("Total Explained Variance:")
print(sum(pca.explained_variance_ratio_))

# This displays how much total variance the first two principal components retain.

#Step 6: Visualize explained variance
pca_full = PCA()

pca_full.fit(X_scaled)

explained_variance = (
    pca_full.explained_variance_ratio_
)

cumulative_variance = np.cumsum(
    explained_variance
)

plt.figure(figsize=(9, 5))

plt.plot(
    range(1, len(cumulative_variance) + 1),
    cumulative_variance,
    marker="o"
)

plt.xlabel("Number of Components")
plt.ylabel("Cumulative Explained Variance")

plt.title("PCA - Cumulative Explained Variance")

plt.grid()
plt.show()

# Interpretation: This graph helps determine how many components are needed to 
# retain a chosen percentage of variance, such as 90% or 95%.


#Step 7: Create a DataFrame for PCA results

pca_df = pd.DataFrame(
    X_pca,
    columns=["PC1", "PC2"]
)
pca_df["Target"] = y
print(pca_df.head())

#Step 8: Visualize PCA results

plt.figure(figsize=(9, 6))
sns.scatterplot(
    data=pca_df,
    x="PC1",
    y="PC2",
    hue="Target",
    palette="Set1",
    alpha=0.8
)
plt.title("PCA - 2D Visualization")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.show()

# Interpretation:
# - Each dot represents one observation.
# - PC1 and PC2 represent two new dimensions.
# - Different colors represent the original dataset's target classes.
# - The target is used only to color the visualization, not to fit PCA.

