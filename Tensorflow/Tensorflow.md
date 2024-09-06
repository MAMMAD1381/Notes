# Machine Learning
# Table of Contents
- [Machine Learning](#machine-learning)
- [Table of Contents](#table-of-contents)
- [ANN](#ann)
  - [Steps For Creating ANN model in Tensorflow](#steps-for-creating-ann-model-in-tensorflow)
  - [Why We Can't Use Sigmoid as Activation Function in hidden Layers?](#why-we-cant-use-sigmoid-as-activation-function-in-hidden-layers)
- [CNN](#cnn)
  - [Steps For Creating CNN model in Tensorflow](#steps-for-creating-cnn-model-in-tensorflow)
  - [Why we Feature maps should get bigger layer after layer?](#why-we-feature-maps-should-get-bigger-layer-after-layer)
  - [Padding Types](#padding-types)
  - [Types of Pooling](#types-of-pooling)
  - [why to use pooling](#why-to-use-pooling)
- [RNN](#rnn)
  - [Some RNN Applications](#some-rnn-applications)
  - [Shape of Sequence Data(N, T, D)](#shape-of-sequence-datan-t-d)
  - [Time Series Prediction Types](#time-series-prediction-types)
  - [Types of Models Used for Times Series Prediction](#types-of-models-used-for-times-series-prediction)
  - [Comparison of Time Series Prediction Models](#comparison-of-time-series-prediction-models)
  - [Why an AR Model can perfectly Predict the sin wave?](#why-an-ar-model-can-perfectly-predict-the-sin-wave)
  - [RNN Structure](#rnn-structure)
  - [Why using RNN is useful?](#why-using-rnn-is-useful)
  - [GRU](#gru)
  - [LSTM](#lstm)
  - [How much These models are Capable of finding Long term patterns](#how-much-these-models-are-capable-of-finding-long-term-patterns)
  - [How RNN can be used as a CNN](#how-rnn-can-be-used-as-a-cnn)
- [NLP](#nlp)
  - [How to Use RNN for NLP works?](#how-to-use-rnn-for-nlp-works)
  - [Is it Possible To Use CNN instead of RNN in NLP Tasks? Why?](#is-it-possible-to-use-cnn-instead-of-rnn-in-nlp-tasks-why)
- [Recommender Systems](#recommender-systems)
- [Transfer Learning for Computer Vision](#transfer-learning-for-computer-vision)
  - [Popular Pre trained Models](#popular-pre-trained-models)
  - [ImageDataGenerator](#imagedatagenerator)
  - [Dataset Structure Compatible with ImageDataGenerator module](#dataset-structure-compatible-with-imagedatagenerator-module)
  - [Two Major Parts in Models](#two-major-parts-in-models)
  - [Approaches for Using pre trained models](#approaches-for-using-pre-trained-models)
- [GANs](#gans)
  - [GANs Include Two Major Parts](#gans-include-two-major-parts)
  - [GANs Training Process:](#gans-training-process)
  - [Additional Notes on GANs Training Process:](#additional-notes-on-gans-training-process)
  - [What is the input of Generator part?](#what-is-the-input-of-generator-part)
  - [Why the loss of Discriminator or Generator doesn't decrease?](#why-the-loss-of-discriminator-or-generator-doesnt-decrease)
- [Reinforcement Learning](#reinforcement-learning)
  - [Definition](#definition)
  - [Main Elements of Reinforcement Learning](#main-elements-of-reinforcement-learning)
  - [Example For Elements](#example-for-elements)
  - [Two Types of States](#two-types-of-states)
  - [Exploration in Reinforcement Learning](#exploration-in-reinforcement-learning)
  - [The Markov Assumption](#the-markov-assumption)
  - [Markov Decision Process](#markov-decision-process)
  - [Two Types of Problems in Reinforcement Learning](#two-types-of-problems-in-reinforcement-learning)
  - [Monte Carlo](#monte-carlo)
- [Stock Trading Project](#stock-trading-project)
- [In Depth Loss Functions](#in-depth-loss-functions)
- [In Depth Gradient Descent](#in-depth-gradient-descent)



# ANN

## Steps For Creating ANN model in Tensorflow
1. **initializing a Sequential model**
2. **adding model Layers:**
   - **Input layer:** it can be a Flatten layer or Dense layer, but the input shape must be specified
   - **Hidden layers:** it includes combination of Dense layers with ReLU activation function and Dropout Layers to help Regularization
   - **Output Layer:** it includes a Dense layer with Softmax activation function and n outputs for multiclass classification or sigmoid activation function and 1 output for binary classification
3. **Compile the model with passing Optimizer and loss function and metrics**
4. **Train the model**
5. **Evaluate the model**

    **Code Sample:**
    ```py
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense, Dropout, Flatten

    # Step 1: Initialize a Sequential model
    model = Sequential()

    # Step 2: Add layers to the model

    # input layer
    model.add(Flatten(input_shape=(32, 32, 3)))  # Input layer for 32x32 RGB images

    # hidden layers
    model.add(Dense(128, activation='relu'))  # First hidden layer
    model.add(Dropout(0.2))  # Dropout layer for regularization
    model.add(Dense(64, activation='relu'))  # Second hidden layer
    model.add(Dropout(0.2))  # Another Dropout layer
    # more hidden layers if needed

    # output layer
    model.add(Dense(10, activation='softmax'))  # Output layer for 10 classes

    # Step 3: Compile the model
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    # Load and preprocess CIFAR-10 data
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.cifar10.load_data()
    x_train = x_train.astype('float32') / 255.0
    x_test = x_test.astype('float32') / 255.0

    # Step 4: Train the model
    model.fit(x_train, y_train, 
              epochs=20, 
              batch_size=64, 
              validation_data=(x_test, y_test))

    # Step 5: Evaluate the model
    test_loss, test_acc = model.evaluate(x_test, y_test)
    print(f'Test accuracy: {test_acc:.4f}')

    ```
## Why We Can't Use Sigmoid as Activation Function in hidden Layers?
- the values of out of sigmoid function are between 0 and 1 and centered around 0 which is not standardized

- we know that output of each layer is input of other layers

- these make the flow of gradient decent algorithm slow, because values keep getting smaller and smaller(because of values range between 0 and 1)
- solution is to use activation functions that outputs are not limited like ReLU or leaky ReLU
  ![vanishing gradient decent](./images/gradient%20decent%20vanish.png)
# CNN

Here's the guide for creating a CNN model in TensorFlow in markdown format:

## Steps For Creating CNN model in Tensorflow
1. **Initializing a Sequential model**
2. **Adding Model Layers:**
   - **Input Layer:** The first layer is typically a `Conv2D` layer where the `input_shape` must be specified.
   - **Convolutional Layers:** Add one or more `Conv2D` layers with ReLU activation. These layers learn spatial hierarchies of features from input images.
   - **Pooling Layers:** Follow each `Conv2D` layer with a `MaxPooling2D` layer to downsample the spatial dimensions.
   - **Flatten Layer:** After the convolutional and pooling layers, add a `Flatten` layer to convert the 2D matrices into a vector that can be input into fully connected layers.
   - **Fully Connected Layers (Dense Layers):** Add one or more `Dense` layers with ReLU activation to learn high-level features.
   - **Dropout Layers:** Include `Dropout` layers to help with regularization and prevent overfitting.
   - **Output Layer:** A `Dense` layer with `Softmax` activation function and `n` outputs for multiclass classification or `Sigmoid` activation function and `1` output for binary classification.
3. **Compile the Model:** Pass the optimizer, loss function, and metrics.
4. **Train the Model:** Train the model using the `fit()` function, specifying the training and validation data, batch size, and the number of epochs.
5. **Evaluate the Model:** Use the `evaluate()` function to assess the model’s performance on the test data.

    **Code Sample:**

    ```python
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

    # Step 1: Initialize a Sequential model
    model = Sequential()

    # Step 2: Add layers to the model

    # Input and first convolutional layer
    model.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(32, 32, 3)))

    # Second convolutional layer followed by pooling
    model.add(Conv2D(64, kernel_size=(3, 3), activation='relu'))
    model.add(MaxPooling2D(pool_size=(2, 2)))

    # Third convolutional layer followed by pooling
    model.add(Conv2D(128, kernel_size=(3, 3), activation='relu'))
    model.add(MaxPooling2D(pool_size=(2, 2)))

    # Flatten layer to convert 2D data to 1D
    model.add(Flatten())

    # Fully connected layers
    model.add(Dense(128, activation='relu'))  # First dense layer
    model.add(Dropout(0.5))  # Dropout layer for regularization

    model.add(Dense(64, activation='relu'))  # Second dense layer
    model.add(Dropout(0.5))  # Dropout layer for regularization

    # Output layer
    model.add(Dense(10, activation='softmax'))  # Output layer for 10 classes

    # Step 3: Compile the model
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    # Load and preprocess CIFAR-10 data
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.cifar10.load_data()
    x_train = x_train.astype('float32') / 255.0
    x_test = x_test.astype('float32') / 255.0

    # Step 4: Train the model
    model.fit(x_train, y_train, 
              epochs=20, 
              batch_size=64, 
              validation_data=(x_test, y_test))

    # Step 5: Evaluate the model
    test_loss, test_acc = model.evaluate(x_test, y_test)
    print(f'Test accuracy: {test_acc:.4f}')
    ```
    ![cnn](./images/cnn.png)

## Why we Feature maps should get bigger layer after layer?
the reason is that buy adding layers further the layers the more sophisticated features the collect, so the feature map should increase to be able to collect complex features
![feature map increase](./images/feature%20map%20increase.png)
## Padding Types
1. Valid
2. Same
3. Full

    ![paddings](./images/paddings.png)

## Types of Pooling
1. Max pooling
2. average pooling

## why to use pooling
![pooling](./images/pooling.png)

# RNN
## Some RNN Applications

1. **Natural Language Processing (NLP)**
   - **Text Generation:** RNNs can be used to generate text by predicting the next word or character in a sequence, based on the previous words or characters.
   - **Language Translation:** RNNs are the backbone of many machine translation systems, converting text from one language to another (e.g., English to French).
   - **Sentiment Analysis:** RNNs can analyze sequences of text (such as reviews) to determine the sentiment behind them, whether positive, negative, or neutral.
   - **Speech Recognition:** RNNs can be used to transcribe spoken language into text by processing sequences of audio frames.

2. **Time Series Forecasting**
   - **Financial Forecasting:** RNNs are widely used to predict stock prices, sales, and other financial data by analyzing historical sequences of these data points.
   - **Weather Prediction:** RNNs can model and predict weather conditions by analyzing historical weather data and recognizing patterns in the time series.

3. **Sequence-to-Sequence Tasks**
   - **Machine Translation:** In addition to simple language translation, RNNs can be used in more complex sequence-to-sequence tasks where the input and output are both sequences (e.g., converting spoken language into written text, or converting code in one programming language to another).
   - **Summarization:** RNNs can be used to summarize long documents by identifying and generating the most important information from the text.

4. **Multimedia Applications**
   - **Audio Processing:** Tasks like music generation, speech synthesis, and audio classification.
   - **Image and Video Analysis:** Includes video captioning, action recognition, and generating textual descriptions from multimedia content.

5. **Audio Processing Tasks**
   - **Music Generation:** RNNs can be used to generate sequences of musical notes, creating new melodies, harmonies, or even entire compositions by learning patterns in existing music.
   - **Voice Generation:** RNNs can be used to generate human-like speech from text, often used in text-to-speech systems.

6. **other**...
   
   ![rnn](./images/rnn.png)

## Shape of Sequence Data(N, T, D)
- **`N`:** The number of sequences or the number of samples.
- **`T`:** The number of time steps in each sequence.
- **`D`:** The number of features per time step or simply Features.

**Some Examples:**

1. **Text Data:** 
   <br>
   For a batch of sentences where each word is represented by a word embedding:
   - **`N`:** The number of sentences.
   - **`T`:** The number of words in each sentence.
   - **`D`:** Dimensionality of the word embeddings.

2. **Time Series Data:** 
   <br>
   For a batch of multivariate time series:
   - **`N`:** The number of time series sequences.
   - **`T`:** The number of time steps.
   - **`D`:** The number of features recorded at each time step.

3. **Video Data:**
   <br>
   For a batch of video clips where each frame is represented by some feature vector:
   - **`N`:** The number of video clips.
   - **`T`:** The number of frames in each clip.
   - **`D`:** The dimensionality of the feature vector representing each frame.

## Time Series Prediction Types
1. **one step Prediction:**
   
   this Prediction involves predicting the next immediate value of Series, Relatively easier than Multi step Prediction
2. **Multi-Step Prediction:**
   
   in this Prediction we predict the future values with predicted values, in other word we use newly predicted values as a valid value for our next prediction

## Types of Models Used for Times Series Prediction
1. **Auto Regressive Model:**

   A linear model that predicts current values based on a combination of past values in the time series.
   
2. **Simple RNN Model:**
   
   A type of neural network designed to handle sequences by maintaining a short-term memory of past inputs.

3. **GRU Model:**

   A neural network that improves upon RNNs by using gating mechanisms to retain important information over time.

4. **LSTM Model:**

   A neural network architecture that effectively captures long-term dependencies in sequential data using a system of gates.

## Comparison of Time Series Prediction Models

| **Model**                | **Type**        | **Memory**                       | **Complexity**          | **Handling Long-Term Dependencies** | **Training Speed**  | **Typical Use Cases**                                         |
|--------------------------|-----------------|----------------------------------|-------------------------|--------------------------------------|---------------------|---------------------------------------------------------------|
| **Auto Regressive (AR)**  | Statistical     | No memory (Relies on past values)| Low                     | Not suitable                         | Fast                | Stationary time series, financial data, sales forecasting     |
| **Simple RNN**            | Neural Network  | Short-term memory                | Medium                  | Struggles due to vanishing gradient  | Medium               | Short sequences, simple text generation, speech recognition   |
| **GRU (Gated Recurrent Unit)** | Neural Network  | Short-term and some long-term memory | Medium-High             | Better than RNN                      | Faster than LSTM     | Financial forecasting, anomaly detection, language modeling   |
| **LSTM (Long Short-Term Memory)** | Neural Network  | Short-term and long-term memory | High                    | Excellent                            | Slower than GRU      | Weather forecasting, stock price prediction, text summarization |

## Why an AR Model can perfectly Predict the sin wave?
actually proofing this is possible, but it is unnecessary, so we skip the proof and directly express the reason.
it has been proven that weights of the equation responsible for the sin waves are always -1 and 2cos(t).
so the linear model should only find the proximate value of 2cos(t). (this what i found out, might be wrong.)

## RNN Structure
![rnn structure](./images/rnn-structure.png)

## Why using RNN is useful?
- They can handle Sequential Data
- Order of Contexts matter
- They can maintain information about previous inputs in both Long and short term


**Some Examples:**
1. **Natural Language Processing (NLP):**
   - **Language Modeling:** Predicting the next word in a sentence based on previous words.
   - **Machine Translation:** Translating text from one language to another by considering the context of previous words.
   - **Sentiment Analysis:** Understanding the sentiment of a sentence by analyzing the sequence of words.

2. **Time Series Forecasting:**
   - **Stock Price Prediction:** Predicting future stock prices based on historical data.
   - **Weather Forecasting:** Predicting future weather conditions by analyzing past weather patterns.

3. **Speech Recognition:**
   - **Voice Command Systems:** Recognizing spoken commands by processing the sequential audio signal.
   - **Speech-to-Text Conversion:** Transcribing spoken language into text, considering the flow and context of speech.

4. **Video Analysis:**
   - **Action Recognition:** Identifying actions in a video sequence, such as detecting whether someone is running, walking, or jumping.
   - **Video Captioning:** Generating textual descriptions for video content by understanding the sequence of frames.

5. **Music Generation:**
   - **Composition:** Creating new music by predicting the sequence of notes or chords based on a learned model of existing music.

6. **Anomaly Detection:**
   - **Fault Detection in Manufacturing:** Identifying unusual patterns in sensor data over time that might indicate equipment failure.
   - **Fraud Detection:** Detecting fraudulent transactions by analyzing sequences of financial activities.

## GRU
![gru](./images/gru.png)
- **z(t):** Update Gate Vector
  
   - `z(t)` indicates the importance of previous inputs to current input, it uses the both current input and last inputs in a way that sum of them equals to one (`1-z` + `z` = 1).
   - so it takes weighted sum of current and last inputs which it helps it to tackle vanishing gradient problem.
   - note that the `z(t)` it self is just a `neuron` which `sigmoid` is applied to it fix the range between 0 and 1.
   - ![zt](./images/zt.png)

- **r(t):** Reset Gate Vector
  - `r(t)` is neuron too. also the sigmoid function is applied to it to corrects the range between 0 and 1.
  - r(t) is multiplied in h-1(t) element wise, so it decides that what values to remember and what to forget.

![gru2](./images/gru2.png)

## LSTM
![lstm](./images/lstm.png)
![lstm2](./images/lstm2.png)

## How much These models are Capable of finding Long term patterns
**Simple RNN** < **GRU** < **LSTM** <  **LSTM + Global Max pooling**

## How RNN can be used as a CNN
it makes sense, Because RNN's are capable of Remembering Long term patterns, for example the model can remember that it has already seen two ears in image,  
so it can classify the image as a human. However they are not that capable like CNN's in images.
# NLP

## How to Use RNN for NLP works?
1. We prepare texts in form of an array
   ```py
   texts = [
      'The old oak tree in the park swayed gently in the evening breeze, its leaves whispering secrets of the past.',
      # ...
      'A curious cat perched on the windowsill, watching the world outside with keen, green eyes.'
   ]
   ```
2. Lowercasing texts  
   `The` -> `the`
3. Removing stop words  
   **example:** `the`, `a`, `is`, ...
4. Punctuation removal  
   **example:** `!`, `?`, ...
5. Stemming or Lemmatization  
   **stemming example:** `running`, `runner`, and `ran` become `run`. it removes suffixes to get to root.  
   **lemmatization example:** `am`, `are`, and `is` become `be`. converts words into their base or dictionary form.
6. Removing unnecessary things:  
   **example:** numbers, white spaces,...
7. Splitting into text into words and assign number to each unique word  
   we can use Tokenizer module from tensorflow
8. Perform padding to make inputs len even
8. create an RNN model with Embedding layer and LSTM, GRU, ... layers
9. model is ready to train

## Is it Possible To Use CNN instead of RNN in NLP Tasks? Why?
- The CNN layers is like a feature extractor
- CNN uses the correlation between nearby data points to reduce them and capture the best features in an image
- if you imagine a document it has these characteristics too. the words beside each other are correlated and related.
- for example it can detect if an email it starts with words: `free` or `off`, ... it may be spam.
- while CNNs can handle texts but RNNs are more suitable.
# Recommender Systems
# Transfer Learning for Computer Vision

## Popular Pre trained Models
each pre trained model has an special form of input, so preprocessing based on the model is necessary

1. VGG
   ![vgg](./images/vgg.png)
2. ResNet
   ![resnet](./images/resnet.png)
3. Inception
   ![inception](./images/inception.png)
4. MobileNet
   ![mobile](./images/mobilenet.png)

## ImageDataGenerator
   module that helps with `Data Augmentation`, `Preprocessing`, `Loading images in Baches from Disk`. and it is totally compatible with tensorflow
## Dataset Structure Compatible with ImageDataGenerator module
```
dataset/
├── train/
│   ├── class_1/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   ├── class_2/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   └── ...
├── validation/
│   ├── class_1/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   ├── class_2/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   └── ...
├── test/
│   ├── class_1/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   ├── class_2/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   │   └── ...
│   └── ...
```

## Two Major Parts in Models
![pretrained](./images/pretrained.png)
1. **Body:**
   - includes CNN and pooling layers.
   - it's a feature extractor only.
   - in pre trained models parameters of body are tuned. so training on them is useless.
2. **Head:**
   - includes the ANN part of model and it's just fully connected layers.
   - Pre trained models don't include this section because it should be trained specifically.
   - when using Pre trained models we freeze the body(because it's parameters are tuned).
   - then we append ANN layers and we start the train.

## Approaches for Using pre trained models

1. **Not using Data Augmentation:**
   - when not using Data Augmentation we can calculate the output of Body section for images.
   - then we can use these values and not doing it in all epochs.
   - the reason is that these the Body section is freezed and tuned already and the output of images im every epoch is the same.
   - after calculating the outputs of Body section, not train an ANN with those outputs.
2. **Using Data Augmentation:**
   - when using Data Augmentation, the Augmentation operations is random.
   - so the output of Body section in each epoch is different.
   - so you should include the body section in model too.

# GANs
**Definition:** Generative Adversarial Networks are tools to build human like data. it can be anything from face or simple images.
## GANs Include Two Major Parts
1. **Generators:**
   - it should generate images that look real.
   - Generators create images, and Discriminators should try to detect that generated images are fake or not.
2. **Discriminators:**
   - it should detect an image is fake or good.
   - this process continues until the Discriminator can't distinct generated-fake images from real images.

![gan](./images/gan.png)

## GANs Training Process:
- at first the Generator starts to create random pictures which are easy for Discriminator to detect them as fake.
- the training process goes on and Generator keeps getting better at creating images that look real.
- and the Discriminator keeps getting better at detecting real vs fake images.
- the process goes on until Discriminator can't reliably distinguish generated images as fake.
  
## Additional Notes on GANs Training Process:
-  the process of training these two are done almost separately.
-  first Discriminator is trained separately.
-  then it's layers are freezed and combined with Generative network.
-  then the combined network is trained.
-  Note that when training combined network the labels should be switched.
-  that's because the generated images to be real so the labels should be real too.

## What is the input of Generator part?
the input is Random Noise, through training the model, model learns to map the noise to image.

## Why the loss of Discriminator or Generator doesn't decrease?
![gan loss](./images/gans%20loss.png)
because the Discriminator and Generator both keep getting better, which means the inputs of them gets harder and harder.  
and it seems the model is not being trained good.

# Reinforcement Learning
## Definition
Reinforcement Learning is a machine learning or optimization technique,  
where an agent learns to make decisions by interacting with an environment to maximize cumulative rewards.
![rl](./images/rl.png)

## Main Elements of Reinforcement Learning

1. **Agent:**
   - The learner or decision-maker in the environment. The agent takes actions to achieve a specific goal.

2. **Environment:**
   - The external system the agent interacts with. It presents the agent with states and rewards based on the actions taken.

3. **State (s):**
   - A representation of the current situation or configuration of the environment. The state gives the agent the necessary context to make decisions.

4. **Action (a):**
   - The set of all possible moves or decisions the agent can make in a given state. The agent selects actions to transition between states.

5. **Reward (r):**
   - A scalar feedback signal received by the agent after taking an action in a particular state. The reward indicates how good or bad the action was concerning achieving the goal.

6. **Policy (π):**
   - A strategy or mapping from states to actions that the agent uses to decide which action to take in a given state. The policy can be deterministic or stochastic.

7. **Episode:**
   - Represents the full session for the situation, having episodes is not necessary.

8. **Value Function (V):**
   - A function that estimates the expected cumulative reward (or return) starting from a state and following a particular policy thereafter. It reflects the long-term desirability of states.

9.  **Action-Value Function (Q):**
   - Also known as the Q-function, it estimates the expected cumulative reward of taking a specific action in a particular state and following a specific policy thereafter. 

10. **Return (G):**
   - The total accumulated reward from a particular state or time step, often discounted over time to account for the fact that future rewards are typically less certain or valuable.

11. **Discount Factor (γ):**
   - A factor (0 ≤ γ ≤ 1) that represents the importance of future rewards. A discount factor close to 1 values future rewards almost as much as immediate rewards, while a lower value puts more emphasis on immediate rewards.

## Example For Elements

**Scenario: Grid World**

Imagine a simple grid-based environment where an agent (e.g., a robot) needs to navigate from a **start position** to a **goal position** while avoiding obstacles. The grid has rows and columns, and the agent can move **up**, **down**, **left**, or **right**.

![grid](./images/gridworld.png)

**1. Agent**
- **Example:** The person navigating the grid to reach the goal.

**2. Environment**
- **Example:** The Grid World itself, and all it includes.

**3. State (s)**
- **Example:** A representation of the current situation. current state is row 2, column 3.

**4. Action (a)**
- **Example:**  up, down, left, right

**5. Reward (r)**
  - **+10** for reaching the goal.
  - **-1** for each move to encourage shorter paths.
  - **-5** for hitting an obstacle.
  - or anything else ...

**6. Policy (π)**
- **Example:** A set of rules the robot follows, such as "always move towards the goal unless an obstacle blocks the path."  
  which are coded or built like a dictionary.

**7. Episode:**
- **Example:**a game session until player has reached to goal.

**8. Value Function (V)**
- **Example:** The estimated total rewards the person can accumulate starting from position `(a, b)` following the current policy.

**9. Action-Value Function (Q)**
- **Example:** The expected rewards for the person taking a single action from a state.

**10. Return (G)**
- **Example:** The sum of all rewards from start to to end of episode.

**11. Discount Factor (γ)**
- **Example:** A discount factor of `0.9` means the person values current rewards a bit higher than future rewards.

## Two Types of States
1. Discrete
   - Finite or countable state space.
   - **Example:** positions in grid world.
2. Continuous
   - Infinite or uncountable state space.
   - **Example:** weather which is measured by sensors, all continuous values can turn into discrete values.

## Exploration in Reinforcement Learning
- Policies are for states are fixed.
- no matter what happens and how many episodes plays,
- visiting the same state in same situation will result to same action.
- we issue this by adding a bit randomness to policies.
- now the actions in each state are not deterministic.
- this allows exploration for `Agent`.

## The Markov Assumption
It states that the future state depends only on the current state and action.  
In other words, the system's behavior is **memoryless** regarding past states.
![markov](./images/markov.png)

## Markov Decision Process
![st transition](./images/state%20transition.png)

- **π(a|s):** `Policy of state`, given the state `s` what action `a` should be done.
- **p(s',r|s,a)**: `State Transition Probability`, give state `s`, the action `a` is done, the `s'` is the next action and reward is `r`' 

## Two Types of Problems in Reinforcement Learning
1. **Prediction:** this problem involves predicting the value function for given state.
2. **Control:** this problem involves finding optimal policy based on current situation of environment.

## Monte Carlo
- this algorithm relies on random sampling to estimate the value of states.
- it's main applications are in episodic tasks.

# Stock Trading Project
# In Depth Loss Functions
# In Depth Gradient Descent

