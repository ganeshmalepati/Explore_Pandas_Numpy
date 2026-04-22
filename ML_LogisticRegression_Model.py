"""
    Supervised vs Unsupervised Learning

    Supervised and Unsupervised learning - GeeksforGeeks
    https://www.geeksforgeeks.org/machine-learning/supervised-unsupervised-learning/

    Chapter 1 A Systematic Review on Supervised and Unsupervised Machi…
    https://link.springer.com/content/pdf/10.1007/978-3-030-22475-2_1.pdf?pdf=inline%20link
    Machine Learning (ML) broadly falls into supervised and unsupervised learning, each serving different purposes based on the availability of labeled data.

    Supervised learning uses labeled datasets where each input has a known output. The model learns the mapping between inputs and outputs, enabling it to make predictions on unseen data. It is commonly divided into:

    Regression – Predicts continuous values (e.g., house prices) using algorithms like Linear Regression, Ridge Regression.

    Classification – Predicts discrete categories (e.g., spam detection) using algorithms like Logistic Regression, Decision Trees, Support Vector Machines, Naïve Bayes.

    Example:

    from sklearn.tree import DecisionTreeClassifier
    X = [[0,0],[1,1],[0,1],[1,0]]
    y = [0,1,1,0]
    clf = DecisionTreeClassifier().fit(X, y)
    print(clf.predict([[0, 1]])) # Output: [1]
    Copy
    Here, the model learns from labeled examples and predicts the class for new data.

    Advantages include high accuracy with sufficient labeled data and applicability to varied tasks. Limitations involve the cost of labeling and risk of overfitting.

    
    Unsupervised learning works with unlabeled data, finding hidden patterns or groupings without predefined outputs. It is mainly categorized into:
    Clustering – Groups similar data points (e.g., K-Means, Hierarchical Clustering).

    Association Rule Learning – Finds relationships between variables (e.g., Apriori Algorithm).

    Example:

    from sklearn.cluster import KMeans
    X = [[1,2],[1,4],[1,0],[10,2],[10,4],[10,0]]
    kmeans = KMeans(n_clusters=2, random_state=0).fit(X)
    print(kmeans.labels_) # Cluster assignments
    Copy
    The algorithm groups data points based on similarity without knowing their categories beforehand.

    Advantages include no need for labeled data and the ability to discover unknown patterns. Limitations are difficulty in evaluating accuracy and sensitivity to noise.

    Key differences:

    Data: Supervised uses labeled, unsupervised uses unlabeled.

    Goal: Supervised predicts outcomes; unsupervised discovers structure.

    Accuracy: Supervised is generally more accurate when labels are reliable; unsupervised is exploratory.

    Both approaches are foundational in ML, often combined in semi-supervised or hybrid models for improved performance in real-world applications.


    How it works — step by step

    1. Linear combo (z = w·x + b)  -->  2. Sigmoid (p = 1/(1+e⁻ᶻ))  -->  3. Probability(p ∈ [0, 1])   -->  4. Decision(class = (p ≥ 0.5)?1:0)



    The sigmoid function is the heart of logistic regression. It takes any number — positive, negative, large, small — and squashes it into (0, 1). 
    That output IS the probability. Everything else is built on top of it.

    Binary cross-entropy loss is what the model minimizes. It punishes confident wrong predictions exponentially 
    — if the model says 99% benign but the tumor is actually malignant, the loss is huge. This forces the model to be calibrated.

    Gradient descent is how the weights learn. After each forward pass we compute how much each weight contributed 
    to the error (the gradient), then nudge each weight in the opposite direction by a small step (the learning rate). 
    Do this thousands of times and the loss converges.


"""


import numpy as np
import pandas as pd
# import matplotlib as mp
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score, classification_report, confusion_matrix, roc_auc_score, roc_curve
)

def load_and_explore_dataset():
    print("\n" +"="*60)
    print("STEP 0: Data Loading")
    print("\n" +"="*60)

    data = load_breast_cancer()
    X = data.data
    y = data.target

    print(f"\n Shape of the data: {X.shape}")
    print(f"\n Number of labels: {len(np.unique(y))}")
    print(f"\n Class names: {data.target_names}")
    print(f"\n Malignant (0): {np.sum(y == 0)} samples")
    print(f"\n Bengin (1): {np.sum(y == 1)} samples")
    print("\n Feature names: ")
    for i, name in enumerate(data.feature_names):
        print(f" [{i:2d}] {name}")
    df = pd.DataFrame(X, columns=data.feature_names)
    df["label"] = y
    print(f"\n First 3 rows: \n {df.head(3).to_string()} \n")

    return X, y, data.feature_names




def pre_process_data(X, y):
    """
    STEP 1: Preprocessing — very important for logistic regression!
 
    WHY SPLIT?
      We train on 80% of data and test on 20% that the model NEVER saw.
      This gives an honest estimate of real-world performance.
 
    WHY SCALE?
      Features have very different ranges:
        - radius_mean ≈ 6–28
        - area_mean   ≈ 143–2501
      Large values dominate the weight updates during training.
      StandardScaler transforms each feature to mean=0, std=1.
      Formula: x_scaled = (x - mean) / std
 
    CRITICAL RULE:
      Fit the scaler ONLY on training data, then transform both train+test.
      Never fit on test data — that would leak future information.

    """

    print("\n" + "="*60)
    print("STEP 1: Pre-Process-Data")
    print("="*60)


     # Split: 80% train, 20% test, stratified (keeps class ratio balanced)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"Train Size: {X_train.shape[0]} samples")
    print(f"Test Size: {X_test.shape[0]} samples")

    # Scale features
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)         # fit + transform on train
    X_test = scaler.transform(X_test)               # only transform to test

    print(f"  After scaling — Train mean ≈ {X_train.mean():.4f}, std ≈ {X_train.std():.4f}")
    print(f"  After scaling — Test  mean ≈ {X_test.mean():.4f},  std ≈ {X_test.std():.4f}")

    return X_train, X_test, 

