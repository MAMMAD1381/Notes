# Machine Learning
# Table of Contents
- [Machine Learning](#machine-learning)
- [Table of Contents](#table-of-contents)
- [Data Preprocessing](#data-preprocessing)
  - [Main Steps of Data Preprocessing](#main-steps-of-data-preprocessing)
- [Regression](#regression)
  - [Assumptions of Linear Regression](#assumptions-of-linear-regression)
  - [Feature Selection Methods](#feature-selection-methods)
  - [Types of Regressions](#types-of-regressions)
  - [Metrics for Evaluation](#metrics-for-evaluation)
  - [different Regression comparison](#different-regression-comparison)
- [Classification](#classification)
  - [Some Types of Classification](#some-types-of-classification)
  - [Selecting Bert Curve in Logistic Regression](#selecting-bert-curve-in-logistic-regression)
  - [KNN algorithm](#knn-algorithm)
  - [kernel functions for SVM](#kernel-functions-for-svm)
  - [Naive bayes Main Steps:](#naive-bayes-main-steps)
  - [Classification methods Comparison](#classification-methods-comparison)
- [Clustering](#clustering)
  - [Types of Clustering algorithm](#types-of-clustering-algorithm)
  - [Finding Optimal k for Kmeans with elbow method](#finding-optimal-k-for-kmeans-with-elbow-method)
  - [Distance comparison in Hierarchial algorithms:](#distance-comparison-in-hierarchial-algorithms)
  - [Finding optimal number of clusters in Hierarchial algorithms](#finding-optimal-number-of-clusters-in-hierarchial-algorithms)
  - [Clustering methods comparison](#clustering-methods-comparison)
- [Association Rule Learning](#association-rule-learning)
  - [Association Rules metrics](#association-rules-metrics)
  - [Apriori algorithm Steps](#apriori-algorithm-steps)
  - [Elcat algorithm Steps](#elcat-algorithm-steps)
- [Reinforcement Learning](#reinforcement-learning)
  - [UCB algorithm](#ucb-algorithm)
  - [Thompson algorithm](#thompson-algorithm)
  - [UCB vs Thompson algorithm](#ucb-vs-thompson-algorithm)
- [Natural Language Processing](#natural-language-processing)
- [Deep Learning](#deep-learning)
- [Dimensionality Reduction](#dimensionality-reduction)
- [Model Selection \& Boosting](#model-selection--boosting)



# Data Preprocessing

## Main Steps of Data Preprocessing
- import dataset
- handle missing values
- encode categorical values: one hat encoding or binary encoding(for label) : always drop the first col after encoding
- split dataset into train, test (, validation)
- feature scaling: standardization, normalization

# Regression

## Assumptions of Linear Regression
- Linearity
- Homoscedasticity
- Multivariate Normality
- Independence
- Lack of Multicollinearity
- Check Outliers

## Feature Selection Methods
- All in : 
  use all features at the same time, the most basic approach
- Backward Elimination :
  use all features at first then each time remove the feature that it's p value is higher than you significance level, repeat until all features all lower than significance level 
- Forward Selection :
  select a significance level, fit simple models with only one feature, select the feature which the lowest p-value
  and repeat the process but now with +1 features
- Bidirectional Elimination :
  combine backward and forward elimination
- Score Comparison :
  use all combination of features and pick the best combination features based on some score

![assumptions images](./assumptions.png)

## Types of Regressions
- Simple Linear Regression
- Multiple Linear Regression
- Polynomial Regression
- Support Vector Regression
- Decision Tree Regression
- Random Forest Regression

## Metrics for Evaluation
- R squared :
  doesn't care about number of predictors(features), if you add a feature with neutral effect it won't change
- adjusted R squared :
  it penalize adding different features if they don't affect the overall quality of model in a good way

## different Regression comparison
![different regressions comparison](./comparison.png)

# Classification

## Some Types of Classification
- Logistic Regression
- KNN Classifier
- SVM Classifier
- SVM (Non linear kernel) Classifier
- Naive bayes classifier
- Decision Tree Classifier
- Random Forest Classifier

## Selecting Bert Curve in Logistic Regression
<p float="left">
  <img src="./maximum likelihood.png" width="550" height="300" />
  <img src="./likelihood comparison.png" width="550" height="300"/>
</p>

## KNN algorithm
![knn algorithm](knn.png)

## kernel functions for SVM
![kernel functions](./kernel%20functions.png)

## Naive bayes Main Steps:
![naive bayes step 1](./naive%20bayes%201.png)
**for this example case follow below steps:**
<p float="left">
  <img src="./naive%20bayes%202.png" width="360" height="230" />
  <img src="./naive%20bayes%203.png" width="360" height="230"/>
  <img src="./naive%20bayes%204.png" width="360" height="230"/>
</p>

## Classification methods Comparison
![classification comparison](./classification%20comparison.png)

# Clustering

## Types of Clustering algorithm
- kMeans, kMeans++
- Hierarchial algorithms

## Finding Optimal k for Kmeans with elbow method
<p float="left">
  <img src="./elbow method 1.png" width="550" height="300" />
  <img src="./elbow method 2.png" width="550" height="300"/>
</p>

## Distance comparison in Hierarchial algorithms:
![type of distance comparison](./hierarchial%201.png)

## Finding optimal number of clusters in Hierarchial algorithms
<p float="left">
  <img src="./dendogram in hc.png" width="550" height="300" />
  <img src="./dendogram in hc 2.png" width="550" height="300"/>
</p>

## Clustering methods comparison
![clustering comparison](./clustering%20comparison.png)

# Association Rule Learning

## Association Rules metrics
- Support:
  frequency with which an itemset appears in the dataset.

  `Support(A) = Number of transactions containing A / Total number of transactions`

- Confidence:
  measure of the reliability of the inference made by a rule. It is the proportion of transactions containing first itemset which contains second itemset too.

  `Confidence(A → B) = Support(A ∪ B) / Support(A)`
- Lift:
  measure of how much more likely first itemset is to appear in transactions that contain second itemset
  compared to its general appearance in all transactions.

  `Lift(A → B) = Support(A ∪ B) / (Support(A) × Support(B))`

## Apriori algorithm Steps
![apriori](./apriori.png)

## Elcat algorithm Steps
![elcat](./elcat.png)

# Reinforcement Learning

## UCB algorithm
![UCB](./UCB_Algorithm_Slide.png)

## Thompson algorithm
![thompson](./Thompson_Sampling_Slide.png)

## UCB vs Thompson algorithm
![ucb vs thompson](./ucb%20vs%20thompson.png)

# Natural Language Processing
# Deep Learning
# Dimensionality Reduction
# Model Selection & Boosting