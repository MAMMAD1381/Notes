# MachineLearningNLP
# Table Of Contents



---  

# VGG and TransferLearning
1. specify initial configs such as:
    - number of classes
    - epochs
    - batch size
    - train and test directory
2. create data generators
    - the train generator can have various augmentation methods
    - the test generator should use original images
    - use the specific preprocess function if you transfer learning
3. Load your Transfer Learning Model
    - specify input shape
    - remove last layer
    - set all layers trainable to false
4. Create Your Model
    - use your transfer learning model's outputs as input to you other layers
    - mainly we use Flatten followed by some Dense layers
    - train and validate model
    - specify steps when training
---

# Resnet & Inception
- there is a basic idea on paper that the more deep layers you network has the better it's accuracy will be
- this has been denied in action
- the solution to this idea that resnet has used is sub branching the network
- sometimes the model doesn't have to be complex and it uses the shortcuts
- this is the main idea behind resnet architecture and it performs better much of the time
![resnet](./images/resnet.png)

# Object Detection

## Some Algorithms on Object Detection
- SSD (SingleShot multibox Detector)
- YOLO (You Look Only Once)

## Object Localization
- the process of locating an object in image regardless of it's label
- in other word, finding the bounding box of object in image
![object localization](./images/object%20localization.png)

## Which parameters an Object Detection Algorithm Should output?
- label or labels of objects
- x, y
- width, height
![object detection parameters](./images/object%20detection%20parameters.png)

## Sliding Window
- this idea will be applied by using CNNs, because CNNs are efficient in deeplearning

## How to tackle Scale Problem in Object Detection?
- again we will use CNNs
- we know that CNN layers get smaller in process of model
- which it sort of means that we have image in different scales
![scale problem](./images/scale%20problem.png)
- as you see in image, different part of CNN section is connected to final layer

# Neural Style Transfer
# Class Activation Maps
# GANs
# ObjectLocalizationProject