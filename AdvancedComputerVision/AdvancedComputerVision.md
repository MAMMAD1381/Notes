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

## Problem of Scale
- objects in image have different aspect ratio (their bounding box)
- we can reduce the bounding box of all objects to just 4, because the vast majority of objects in world fit to these
![bounding boxes](./images/bounding%20boxes.png)
- then we check in what bounding box the object fits better

# Neural Style Transfer
**The Application of applying style of one image to content of another image**
![style transger](./images/style%20transfer.png)

## Steps To Do Style Transfer
1. Optimizing the Content of new Image to Content image
2. Optimizing the Style of new Image to Style image
3. Optimizing the Content & Style of new image

## Optimizing Content
- as you know CNNs can capture features of images
- the features of image are the content of image
- what we should do is that we have the output of a CNN layer over an image (we use pretrained networks, no training)
- we can call it original outputs
- then we should create an image (creating input) that yields a close output to original one
- meaning that we are optimizing new input (new generated image) with two inputs
- we will use mse for optimization

## Gram Matrix
- we multiply the output by it's transpose and divide over number of elements
![gram](./images/gram.png)

## Optimizing Style
- it's the same as Content Optimization with a twist
- the original output here should be different
- we use gram matrix as output
- we should use gram matrix at different CNN layers to capture Style in different scales
- the rest is same as Content Optimization

## Optimizing Content & Style
![optimize whole](./images/optimize%20whole.png)

# Class Activation Maps
- it just like the bounding box that we used for objects in images
- this one will highlight the key parts of an image, that helped a model to select it's label
![class activation map](./images/class%20activation%20map.png)
- the idea behind this technique is that, after training a network like VGG
- we know that features in the last layers were responsible for predicting the output
- we sort of map the place that feature was found into the input image

# GANs
**I have Written about this topic in my tensorflow course notes**

# ObjectLocalizationProject