# MachineLearningNLP
# Table Of Contents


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


# Probabilistic Models

## Markov Models

## Article Spinner

## Cipher Decryption

# Machine Learning Models

## Spam Detection

## Sentiment Analysis

## Text Summarization

## Topic Modeling

# Latent Semantic Analysis

# Deep Learning

## The Neuron

## Feedforward Artificial Neural Networks 

## Convolutional Neural Networks

## Recurrent Neural Networks