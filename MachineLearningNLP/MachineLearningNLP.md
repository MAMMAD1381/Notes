# MachineLearningNLP
# Table Of Contents

- [Vector Models and Text Preprocessing](#vector-models-and-text-preprocessing)  
  - [Corpus](#corpus)  
  - [Bag of Words](#bag-of-words)  
  - [Count Vectorizer](#count-vectorizer)  
  - [Tokenization Methods](#tokenization-methods)  
  - [StopWords](#stopwords)  
  - [Stemming](#stemming)  
  - [Lemmatization](#lemmatization)  
  - [Vector Similarity](#vector-similarity)  
  - [Applications of Vector Similarity](#applications-of-vector-similarity)  
  - [Vector Similarity Methods](#vector-similarity-methods)  
  - [TF-IDF Vectorizer](#tf-idf-term-frequency---inverse-document-frequency-vectorizer)  
  - [TF-IDF Formula](#tf-idf-formula)  
  - [Variations of TF in TF-IDF](#variations-of-tf-in-tf-idf)  
  - [Variations of IDF in TF-IDF](#variations-of-idf-in-tf-idf)  
  - [Word Embedding](#word-embedding)  
  - [Word Embedding Methods](#word-embedding-methods)  
  - [Word Analogies](#word-analogies)  

- [Probabilistic Models](#probabilistic-models)  
  - [Markov Models](#markov-models)  
  - [Markov Model Applications](#markov-models-applications)  
  - [Epsilon Smoothing](#epsilon-smoothing)  
  - [Log Probabilities](#log-probabilities)  
  - [Supervised Learning Categories](#two-categories-of-supervised-learning)  
  - [Article Spinner](#article-spinner)  
  - [Cipher Decryption](#cipher-decryption)  

- [Machine Learning Models](#machine-learning-models)  
  - [Spam Detection](#spam-detection)  
  - [Sentiment Analysis](#sentiment-analysis)  
  - [Text Summarization](#text-summarization)  
    - [Extractive Summarization](#extractive)  
    - [Abstractive Summarization](#abstractive)  
  - [Topic Modeling](#topic-modeling)  
    - [LDA (Latent Dirichlet Allocation)](#lda-latent-dirichlet-allocation)  
    - [NMF (Non-Negative Matrix Factorization)](#nmf-non-negative-matrix-factorization)  
    - [LDA as a Clustering Method](#lda-as-clustering-method)  

- [Latent Semantic Analysis (LSA)](#latent-semantic-analysis)  
  - [Main Usages of LSA](#main-usages-of-lsa)  
  - [Singular Value Decomposition (SVD)](#singular-value-decomposition-svd)  
  - [How SVD Reduces Dimensions](#how-svd-reduces-dimensions)  

- [Deep Learning](#deep-learning)  
  - [Feedforward Artificial Neural Networks](#feedforward-artificial-neural-networks)  
    - [Workflow of ANN for Text](#workflow-of-anns-for-text)  
    - [Why Normal WordToIdx is a Bad Approach](#why-normal-wordtoidx-is-a-bad-approach-for-vectorization)  
    - [How Embedding is Trained](#how-embedding-is-trained)  
  - [Convolutional Neural Networks](#convolutional-neural-networks)  
  - [Recurrent Neural Networks](#recurrent-neural-networks)  
    - [Applications of RNN](#two-important-applications-of-rnns)  

---  

# Vector Models and Text Preprocessing
## Corpus
- a large collection of texts related to a subject, used to train models

## Bag Of Words
- when we don't consider the order of words in a sequence
- the models that don't consider order for words

## Count Vectorizer
- one of the simplest methods for creating vector out of text
- it is a bag of words model
- it just counts the occurrence of words in a sequence

## Tokenization Methods
- Word Based Tokenization
- Character Based Tokenization
- Sub word Based Tokenization

## StopWords
- words like: the, is, it, ...
- these words are unnecessary for models
- they won't give us thing to distinct two documents, because they happen to be on all documents generally speaking
- not using them decreases dimensionality which is great

## Stemming
- it's method to reduce the dimensionality of out vector
- it removes the unnecessary parts of word
- so the output of words with same meaning, but totally different writings are different
- **example:** 
  - `better` ==> `bett`
  - `good` ==> `good`
- the output word is not necessarily a real word
- but the output is the same for related words like: `run`, `running`
- **example:** 
  - `happiness` ==> `happi` (not meaningful)
  - `fishing` ==> `fish`
- **POS tags:** 
  - the position of word affects the root of word
  - **example:**
    - `running` is a great way to stay healthy. (`noun`)  
    here the running will output to running and it's doesn't changes.
    - She is `running` in the marathon. (`verb`)  
    in this example the running will output to run.
  


## Lemmatization
- it's method to reduce the dimensionality of out vector
- like stemming it removes the unnecessary parts of word
- but the method of removing is different
- it uses real world grammar rules to reduce the word
- and it also counts for words with the same meanings but totally different writings
- **example:**
  - `better` ==> `good`
- and the output is meaningful and real
- **example:**
  - `running` ==> `run`
  - `better` ==> `good` 
  - `geese` ==> `goose`

## Vector Similarity
- **Example:**
  - `car`, `vehicle` are similar
  - `car`, `donkey` are not similar
- intuitively this is like a function that will accept two vectors as input, and outputs the score to similarity

## Applications of Vector Similarity
- **Article Spinning**
- **Recommender Systems**
- **Document Retrieval**

## Vector Similarity Methods
- **Euclidean Similarity:** calculated based on Euclidean Distance.
  ![euclidean distance](./images/euclidean%20distance.png)
- **Cosine Similarity:** calculated based on Cosine between two vectors (the angle between two vectors).
  ![cosine distance](./images/cosine%20distance.png)
- when we dealing with vectors of different sizes, the cosine similarity is better.

## TF-IDF (Term Frequency - Inverse Document Frequency) Vectorizer
- it penalizes the words that appear in too many documents
- these are the words doesn't affect the similarity of documents and just happen to be everywhere
- we don't totally discard these words
- we just scale down the importance of that word

## TF-IDF Formula
- ![tf idf](./images/tf%20idf.png)
- the formula consists of two parts
- the first part (`TF`) is about current document, token and frequency in current document
- the second part (`IDF`) is about all documents and frequency of token in them

## Variations of TF in TF-IDF
![tf](./images/tf%20variations.png)

## Variations of IDF in TF-IDF
![idf](./images/idf%20variations.png)

## Word Embedding
- instead of vectorizing a sentence, we vectorize single words, 
- so sentence becomes sequence of vectors
- note that sequence of vectors can give us much more information comparing to a single vector for a sentence

## Word Embedding methods
1. **Word2Vec:**
- uses ANN's
- goal is to predict, given a word, what are the most probable words around it
  ![word2vec](./images/word2vec.png)

2. **Glove:**
- it doesn't uses Neural Networks
- it works like a recommender system
- for a given word, finds ratings for other words, which are words that are most probable to given words location

## Word Analogies
- the word analogies is a outcome of Word Embedding vectors
- it means that relations between words that are understandable by us, make sense in their vectors too
  ![analogies](./images/word%20analogies.png)
  ![analogies](./images/word%20analogies%201.png)

---
# Probabilistic Models

## Markov Models

### Markov Models Applications
![markov app](./images/markov%20applications.png)

### Markov Model
- it models sequence of states
- it consists of **two main Distributions**:
  - state transition matrix
  - initial state distribution
- this model outputs a probability for give sequence

### Epsilon Smoothing
- when calculating probability of sequences if a sequence hasn't appeared before, the probability of that sequence and whole sequence will become zero
- to tackle this issue on test sets, we add an epsilon to all probabilities
  ![epsilon smoothing](./images/epsilon%20smooting.png)

### Log Probabilities
- when calculating probability of sequences, the output probably will be very small
- in fact very small that the computer will round it down to 0
- to handle this issue we use log probabilities instead of normal probabilities

### Two Categories of Supervised Learning
1. **Discriminative Models:**  
  focuses on decision boundaries mostly, because it's task is to separate two classes
  ![discriminative](./images/discriminative.png)
2. **Generative Models:**  
  it mostly focuses data distribution, because it should know how the generated data should be
  ![genrative](./images/generative.png)
## Article Spinner

### What is Article Spinning
- the action of changing a given text in a way that concept is saved, but the text isn't the original text

### How it's done With Markov Model
- we want to guess what are the probable words between other words
- simplest order for this problem is second order markov model
- instead of using the third token as transition token, we use middle word as transition token
- ![article spinning](./images/article%20spinning.png)
- it's like predicting the word based on surrounding words
- as you guessed this methods is not that practical, but it's a really simple way to build one
- in fact building such a system for article spinning should be more complex to not be detectable as fake text

## Cipher Decryption

### What is Cipher Encryption & Decryption
- the action of encrypting or decrypting a text using mapping
- **example:**
  ![cipther decryption](./images/cipher%20decryption.png)

### How Cipher Decryption Works with Markov Models
- the Goal is to use a mapping that converts the decrypted word to a sentence that makes sense.
- in case of which sentence makes sense more we use joint probability
- we train a markov model on corpus to learn the probabilities letters
- the probabilities can be unigrams or bigrams. **Example:**
  - unigrams: P(Xt | Xt-1, Xt-2, ...) = P(Xt-1)
    ![unigram prob](./images/unigram%20prob.png)
  - bigrams: P(Xt | Xt-1, Xt-2, ...) = P(Xt-1, Xt-2)

### Practical issues
- joint Probabilities tend to zero: use log probability instead normal probability
- occurring new values in test set makes the join probability 0: use add one smoothing

---
# Machine Learning Models

## Spam Detection

## Sentiment Analysis

## Text Summarization
### Two Types of Text Summarization Methods
1. **Extractive:**
   - uses important parts of original text to create summarization.
   - it is easier
   - text rank is one of best ways to summarize text in extractive form

2. **Abstractive:**
   - it doesn't comes from original text necessarily 
   - but it can be built from concept of original text.
   - it is harder.

![text summarization](./images/text%20summarization.png)

## Topic Modeling
### Two Main Approaches for Topic Modeling and Recommender Systems
1. **LDA (Latent Dirichlet Allocation):**
   - Based on Bayesn net
   - very complex

2. **NMF (non-Negative Matrix Factorization):**
   - Originally used for recommender systems

### LDA as Clustering Method
- lda is a high level clustering method, more complex than (knn, kmeans, ...)
- **Three levels of Clustering:**
    ![three levels of clustering](./images/three%20levels%20of%20clustering.png)
    ![three levels of clustering](./images/three%20levels%20of%20clustering2.png)
  1. One Cluster
  2. more than One cluster
  3. LDA (it's like a Two level Clustering) Doc contains Topics, Topic Contains Words

### LDA API
- **Input:** Count Vectorized of Docs
- **Output:**
  - Topics * Words
    ![topic vs words](./images/Topics%20vs%20words.png)
  - Docs * Topics
    ![docs vs topics](./images/doc%20vs%20topics.png)

# Latent Semantic Analysis

## Main Usages of LSA
1. **synonymy:** it occurs when some words have the same meaning
2. **polysemy:** it occurs when a word has several meanings

## SVD (Singular Value Decomposition)
- it is the basic concept for LSA
- it is used to reduce dimensionality and visualizing

## How SVD Reduces Dimensions
- it works by rotation
- the basic idea is that we think out data has small number of dimensions
- but it has been embedded in higher number of dimensions
- **Example:**
    - image embedding this happy face in 3d dimensions:
    ![face](./images/face.png)
    - the embedded face in 3d dimensions look like face in only some orientations
    - bad orientation: ![line face](./images/line%20face%203d.png)
    - good orientation: ![face 3d](./images/face%203d.png)
    - so by rotating data in right direction and deleting the bad dimension (dimension with mostly noise) the dimensionality has reduced

# Deep Learning
1. **The General Parts of this section is covered in previous courses**
2. **When doing deeplearning with tensorflow it is relevant to use keras preprocessing tool**

## The Neuron

## Feedforward Artificial Neural Networks
### Workflow Of ANN's for Text
1. Preprocess Text using Tokenizer object of keras module
2. use padding module to make all texts the same length
3. create the Model as Follow:
   1. create input layer with shape of texts which you declared in Padding section
   2. create Dense layers
   3. create Final Dense layer with desired activation function for binary or multiclass classification
4. the rest is the same as other deep learnings

### Why Normal WordToIdx is a bad approach for Vectorization
- because when model is trained it may thinks that these words have some ordinal relations and this messes up the algorithm to converge
- the Alternative: using embeddings or traditional approaches like tf-idf

### How Embedding is trained
- first we need a large corpus of texts
- The embeddings are trained based on sequences of words
- for example given a 11 token sentence, it should guess the middle word based on other 10 tokens

## Convolutional Neural Networks

## Recurrent Neural Networks

### Two Important Applications of RNNs
- POS (Part of Speech Tagging)
- NER (Named Entity Recognition) the same as POS but, the parts are names and companies and ...