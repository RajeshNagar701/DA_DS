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


"""