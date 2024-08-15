# Machine Learning
# Table of Contents
- [Machine Learning](#machine-learning)
- [Table of Contents](#table-of-contents)
- [ANN](#ann)
  - [Why We Can't Use Sigmoid as Activation Function in hidden Layers?](#why-we-cant-use-sigmoid-as-activation-function-in-hidden-layers)
- [CNN](#cnn)
- [RNN](#rnn)
- [NLP](#nlp)
- [Recommender Systems](#recommender-systems)
- [Transfer Learning for Computer Vision](#transfer-learning-for-computer-vision)
- [GANs](#gans)
- [Deep Reinforcement Learning](#deep-reinforcement-learning)
- [Stock Trading Project](#stock-trading-project)



# ANN

## Why We Can't Use Sigmoid as Activation Function in hidden Layers?
- the values of out of sigmoid function are between 0 and 1 and centered around 0 which is not standardized

- we know that output of each layer is input of other layers

- these make the flow of gradient decent algorithm slow, because values keep getting smaller and smaller(because of values range between 0 and 1)
- solution is to use activation functions that outputs are not limited like ReLU or leaky ReLU
  ![vanishing gradient decent](./images/gradient%20decent%20vanish.png)
# CNN
# RNN
# NLP
# Recommender Systems
# Transfer Learning for Computer Vision
# GANs
# Deep Reinforcement Learning
# Stock Trading Project

