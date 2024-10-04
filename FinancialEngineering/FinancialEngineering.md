# Financial Engineering
# Table of Contents
- [Financial Engineering](#Financial-Engineering)
- [Table of Contents](#table-of-contents)
- [Financial Basics](#financial-basics)
- [Time Series Analysis](#time-series-analysis)
- [Portfolio Optimization](#portfolio-optimization)
- [Algorithmic Trading](#algorithmic-trading)
- [Reinforcement Learning (Basics)](#reinforcement-learning-basics)
- [Reinforcement Learning For Algorithmic Trading](#reinforcement-learning-for-algorithmic-trading)
- [Statistical Factor Models & Unsupervised Machine Learning](#statistical-factor-models--unsupervised-machine-learning)
- [Regime Detection and Sequence Modeling With Hidden Markov Models](#regime-detection-and-sequence-modeling-with-hidden-markov-models)




# Financial Basics

## Why Missing Data Exists in Financial Data?

**this can happen because of following reasons:**

- End of a Company, or Buying the company by rivals
- The company didn't exists till that day
- Low Liquidity, The company's shares won't be bought that often
- Bad Source for gathering data

## Methods To Use For Filling Missing Values in Financial Data:
- Linear Interpolation (bad idea: because it uses future prices to fill previous prices)
- Forward-fill
- Backward-fill

## Return Types
- **Net Return:** R = (P(final) - P(init)) / P(init)
- **Simple Gross Return:** Net Return + 1
- **Log Return:** suitable for training process, because it values fall in small ranges, Log(simple Gross Return)

## Adjusted close
**it's the close price after applying stock splits and Dividends**
![adjusted close](./images/adjusted%20close.png)

## Stock Splits
- when the stock prices go up, it becomes less possible for people to buy it's shares
- stock splits are done buy companies to make shares more affordable for investors
- note that when this happens the price of each share split's, but the total value that investors hold won't change
- ![stock split](./images/stock%20split.png)

## Dividends
the money company gives you for owning their stock

# Time Series Analysis

# Portfolio Optimization

# Algorithmic Trading

# Reinforcement Learning (Basics)

# Reinforcement Learning For Algorithmic Trading

# Statistical Factor Models & Unsupervised Machine Learning

# Regime Detection and Sequence Modeling With Hidden Markov Models