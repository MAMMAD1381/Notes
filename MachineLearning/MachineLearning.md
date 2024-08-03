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
- [Clustering](#clustering)
- [Association Rule Learning](#association-rule-learning)
- [Reinforcement Learning](#reinforcement-learning)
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
# Clustering
# Association Rule Learning
# Reinforcement Learning
# Natural Language Processing
# Deep Learning
# Dimensionality Reduction
# Model Selection & Boosting