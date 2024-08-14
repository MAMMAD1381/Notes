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
  - [Text Cleaning Steps for NLP](#text-cleaning-steps-for-nlp)
  - [Types of NLP Approaches](#types-of-nlp-approaches)
    - [Summary](#summary)
- [Deep Learning](#deep-learning)
  - [Types of Activation Functions](#types-of-activation-functions)
  - [What Types of Activation Functions is used for different Layers](#what-types-of-activation-functions-is-used-for-different-layers)
  - [Comparison of Activation functions](#comparison-of-activation-functions)
  - [Example Order of Layers in CNN](#example-order-of-layers-in-cnn)
  - [Some Types of Kernels for CNN](#some-types-of-kernels-for-cnn)
- [Dimensionality Reduction](#dimensionality-reduction)
  - [Dimensionality Reduction Methods](#dimensionality-reduction-methods)
  - [Dimension Reductions Categories](#dimension-reductions-categories)
- [Model Selection \& Boosting](#model-selection--boosting)
  - [Model Selection Methods](#model-selection-methods)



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

## Text Cleaning Steps for NLP

1. **Lowercasing**
   - **Purpose**: Converts all characters in the text to lowercase to ensure consistency. This prevents "Word" and "word" from being treated as different tokens.
   - **Example**: `Text` → `text`

2. **Removing Punctuation**
   - **Purpose**: Punctuation marks are often irrelevant for NLP tasks (except in specific cases like sentiment analysis or parsing). Removing them simplifies the text.
   - **Example**: `Hello, World!` → `Hello World`

3. **Removing Numbers**
   - **Purpose**: In some contexts, numbers may not be meaningful, and removing them can reduce noise in the data. However, in certain applications like financial analysis, numbers may be relevant and should be retained.
   - **Example**: `I have 2 apples` → `I have apples`

4. **Removing Stop Words**
   - **Purpose**: Stop words (e.g., "the," "is," "and") are common words that usually do not carry significant meaning. Removing them can help focus on more meaningful words.
   - **Example**: `This is a sample sentence` → `sample sentence`

5. **Tokenization**
   - **Purpose**: Tokenization is the process of splitting text into individual words or tokens. This is a fundamental step in NLP, as most models work on tokens rather than raw text.
   - **Example**: `This is a sample sentence` → `['This', 'is', 'a', 'sample', 'sentence']`

6. **Removing Special Characters**
   - **Purpose**: Special characters (e.g., `@`, `#`, `$`, `%`, `&`, etc.) often don't contribute to the meaning and can be removed to clean the text.
   - **Example**: `Hello @world!` → `Hello world`

7. **Removing Extra Whitespace**
   - **Purpose**: Reducing multiple spaces to a single space helps in maintaining uniformity.
   - **Example**: `Hello    world` → `Hello world`

8. **Stemming or Lemmatization**
   - **Stemming**: Reduces words to their root form by stripping suffixes, which may not always be a real word.
     - **Example**: `running`, `runner` → `run`
   - **Lemmatization**: Reduces words to their base form using a dictionary approach, resulting in a valid word.
     - **Example**: `running` → `run`, `better` → `good`

9. **Handling Contractions**
   - **Purpose**: Expanding contractions to their full form can help in standardizing the text.
   - **Example**: `don't` → `do not`, `isn't` → `is not`

10. **Removing URLs, Email Addresses, and HTML Tags**
    - **Purpose**: These elements are often not useful for NLP tasks and can be removed to clean the text.
    - **Example**: `Visit https://example.com` → `Visit`

11. **Removing Non-ASCII Characters**
    - **Purpose**: For English text, removing non-ASCII characters ensures that the text contains only standard English characters, which is especially useful when dealing with noisy data.
    - **Example**: `Café` → `Cafe`

12. **Text Normalization**
    - **Purpose**: Normalization may involve converting accented characters to their unaccented counterparts or normalizing variations of the same word.
    - **Example**: `café` → `cafe`, `colour` → `color`

13. **Spelling Correction**
    - **Purpose**: Correcting spelling mistakes can improve the accuracy of tokenization and other downstream tasks.
    - **Example**: `hte` → `the`

14. **Removing Short Words**
    - **Purpose**: Words with very few characters (e.g., one or two letters) may not contribute meaningful information, so they can be removed.
    - **Example**: `It is a sample` → `sample`

15. **Handling Repeated Characters**
    - **Purpose**: Reducing elongated words to their base form can help in normalizing the text.
    - **Example**: `looooove` → `love`

## Types of NLP Approaches
![types of nlp](./types%20of%20NLP.png)
1. **Rule-Based Approaches**
   - **Description**: Use handcrafted rules and heuristics to process and analyze text. These methods rely on linguistic knowledge and manually created rules.
   - **Examples**:
     - **Pattern Matching**: Using regex patterns to identify and extract specific information.
     - **Grammar-Based Parsing**: Using predefined grammar rules to parse sentences.
   - **Advantages**: Transparent and interpretable.
   - **Disadvantages**: Hard to scale and adapt to new data.

2. **Statistical Methods**
   - **Description**: Use statistical techniques to model language patterns based on the frequency of word occurrences and co-occurrences.
   - **Examples**:
     - **n-Grams**: Modeling text based on the frequency of contiguous sequences of `n` words.
     - **Hidden Markov Models (HMMs)**: Used for tasks like part-of-speech tagging and named entity recognition.
   - **Advantages**: Effective for certain tasks with limited data.
   - **Disadvantages**: Limited ability to capture long-range dependencies and semantic meaning.

3. **Bag-of-Words (BoW) Model**
   - **Description**: Represents text data by converting it into a bag of words, where each word's occurrence is counted, ignoring the order and grammar.
   - **Examples**:
     - **Term Frequency-Inverse Document Frequency (TF-IDF)**: Weighs word occurrences based on their frequency in the document and across the corpus.
   - **Advantages**: Simple and easy to implement.
   - **Disadvantages**: Ignores word order and context.

4. **Word Embeddings**
   - **Description**: Converts words into dense vector representations that capture semantic relationships and contexts.
   - **Examples**:
     - **Word2Vec**: Uses neural networks to learn word vectors based on their context.
     - **GloVe (Global Vectors for Word Representation)**: Learns word vectors by factorizing word co-occurrence matrices.
   - **Advantages**: Captures semantic meaning and relationships between words.
   - **Disadvantages**: Fixed embeddings that do not adapt to new contexts.

5. **Deep Learning Approaches**
   - **Description**: Utilizes deep neural networks to model complex patterns in text data.
   - **Examples**:
     - **Recurrent Neural Networks (RNNs)**: Handles sequential data and captures dependencies over time.
     - **Long Short-Term Memory Networks (LSTMs)**: An extension of RNNs designed to handle long-range dependencies.
     - **Transformers**: Advanced architecture that uses self-attention mechanisms for better handling of context and dependencies. (e.g., BERT, GPT)
   - **Advantages**: Powerful for capturing complex patterns and context.
   - **Disadvantages**: Requires large amounts of data and computational resources.

6. **Pretrained Language Models**
   - **Description**: Models that have been pretrained on large corpora and can be fine-tuned for specific tasks.
   - **Examples**:
     - **BERT (Bidirectional Encoder Representations from Transformers)**: Provides deep contextualized embeddings by considering both left and right context.
     - **GPT (Generative Pretrained Transformer)**: Generates coherent text and performs various NLP tasks with a single model.
   - **Advantages**: Provides state-of-the-art performance for many tasks with minimal task-specific training.
   - **Disadvantages**: Computationally expensive and large in size.

7. **Hybrid Approaches**
   - **Description**: Combines various techniques to leverage their strengths.
   - **Examples**:
     - **Hybrid Embeddings**: Combines traditional word embeddings with domain-specific embeddings.
     - **Rule-Based and Machine Learning Models**: Uses rule-based preprocessing in conjunction with machine learning models for improved performance.
   - **Advantages**: Can provide better performance by leveraging multiple methodologies.
   - **Disadvantages**: Complexity in implementation and integration.

### Summary

- **Rule-Based Approaches**: Manual rules and patterns.
- **Statistical Methods**: Frequency-based models.
- **Bag-of-Words Model**: Simple text representation without context.
- **Word Embeddings**: Dense representations capturing semantics.
- **Deep Learning Approaches**: Advanced neural networks for complex patterns.
- **Pretrained Language Models**: Models pretrained on large datasets and fine-tuned for specific tasks.
- **Hybrid Approaches**: Combination of various techniques for enhanced performance.

# Deep Learning

## Types of Activation Functions

1. **Linear Activation Function**
   
  ![linear activation](./linear%20activation.png)
   - **Range**: (-∞, ∞) 
   - **Purpose**: Often used in the output layer for regression tasks.
   - **Advantages**: Directly maps inputs to outputs; simple.
   - **Disadvantages**: Cannot introduce non-linearity, limiting its use in hidden layers.

2. **Sigmoid Activation Function**
  ![sigmoid activation](./sigmoid%20activation.png)
   - **Range**: (0, 1)
   - **Purpose**: Used in binary classification problems and as an activation function for the output layer.
   - **Advantages**: Smooth gradient and output is bounded between 0 and 1.
   - **Disadvantages**: Can cause vanishing gradients; not suitable for hidden layers in deep networks.

3. **Softmax Activation Function**
  ![softmax activation](./softmax%20activation.png)
   - **Range**: (0, 1) and sums to 1
   - **Purpose**: Used in the output layer for multi-class classification problems to produce probability distributions.
   - **Advantages**: Converts logits into probabilities, useful for classification.
   - **Disadvantages**: Not suitable for hidden layers; outputs can be unstable with high values.

4. **Tanh Activation Function**
  ![tanh activation](./tanh%20activation.png)
   - **Range**: (-1, 1)
   - **Purpose**: Often used in hidden layers.
   - **Advantages**: Output is centered around zero, which can help in faster convergence.
   - **Disadvantages**: Can suffer from vanishing gradients.

5. **ReLU Activation Function**
  ![relu activation](./relu%20activation.png)
   - **Range**: [0, ∞)
   - **Purpose**: Commonly used in hidden layers of deep neural networks.
   - **Advantages**: Helps mitigate vanishing gradient problem and is computationally efficient.
   - **Disadvantages**: Can cause dying ReLUs where neurons become inactive and stop learning.

## What Types of Activation Functions is used for different Layers
- ReLU => hidden layers(fully connected), convolution layers. it is used to introduce non-linearity into layers.
- softmax => output layer (multi class Classification)
- sigmoid => output layer (Binary Classification)
- Tanh => RNN

## Comparison of Activation functions
![activation comparison](./comparison%20avtivation.png)

## Example Order of Layers in CNN
1. input layer (it can be any layer, but the input shape must specified in it)
2. Convolution Layer
3. pooling layer
   
   **repeat  2, 3 as much as needed**
4. Flatten Layer (turns input into 1-D array, ready for Dense layers)
5. Dense Layer 
6. Dropout Layer
   
   **repeat 5, 6 as much as needed**
7. output layer

## Some Types of Kernels for CNN
![kernels](./kernels.png)
# Dimensionality Reduction

## Dimensionality Reduction Methods
1. **t-SNE**: 
    
    uses Manifold Learning technique, very useful when dealing with high dimensional data

2. **PCA**: 
   
   uses Principal Component Analysis, it detects patterns and correlation and it reduces the dimensionality also it can use different kernels like `rbf`
3. **LDA**:
   
    uses Linear Discriminant Analysis, it needs labels
## Dimension Reductions Categories
![dimension reduction](./dimension%20reduction.png)
# Model Selection & Boosting

## Model Selection Methods
1. **Kfold cross validation:** it creates random test and train sample to reduce lucky accuracies
    ```
    kf =  KFold(10)
    accuracies = []

    for train_indexes, test_indexes in kf.split(x):
        x_train, y_train = x[train_indexes], y[train_indexes]
        x_test, y_test = x[test_indexes], y[test_indexes]

        sc = StandardScaler()
        x_train = sc.fit_transform(x_train)
        x_test = sc.transform(x_test)

        model = LogisticRegression()
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)
        
        print(accuracy_score(y_test, predictions))
        print(confusion_matrix(y_test, predictions))
        print('------------------------------------')

    ```

2. **grid-search:** it can test different hyper-parameters to find the best model
    ```
    model = RandomForestClassifier()
    param_grid = {
        'n_estimators': [50, 100, 200],
        'max_depth': [None, 10, 20, 30],
        'min_samples_split': [2, 5, 10]
    }
    grid_search = GridSearchCV(estimator=model, param_grid=param_grid, 
                              scoring='accuracy', cv=5, n_jobs=-1)
    grid_search.fit(x_train, y_train)
    best_params = grid_search.best_params_
    best_model = grid_search.best_estimator_

    print(f'Best Parameters: {best_params}')
    y_pred = best_model.predict(x_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f'Accuracy of the Best Model: {accuracy}')
    print(grid_search.cv_results_['mean_test_score'])
    ```