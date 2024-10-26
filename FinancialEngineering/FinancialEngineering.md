# Financial Engineering

---

# Table of Contents

- [Financial Basics](#financial-basics)
  - [Reasons for Missing Data](#why-missing-data-exists-in-financial-data)
  - [Methods for Handling Missing Values](#methods-to-use-for-filling-missing-values-in-financial-data)
  - [Return Types](#return-types)
  - [Adjusted Close, Stock Splits, and Dividends](#adjusted-close)
  - [Q-Q Plots](#q-q-plots)
  - [T-Distribution](#t-distribution)
  - [Distribution Statistics](#statistics-of-distributions)
  - [Confidence Intervals](#confidence-intervals)
  - [Statistical Testing](#statistical-testing)
  - [Covariance and Correlation](#covariance-and-correlation)
  - [Alpha and Beta](#alpha--betha)
  - [Gaussian Mixture Model](#gaussian-mixture-model)
  - [Volatility Clustering](#volatility-clustering)

- [Time Series Analysis](#time-series-analysis)
  - [Efficient Market Hypothesis (EMH)](#efficient-market-hypothesis-emh)
  - [EMH Forms](#emh-forms)
  - [Random Walk Hypothesis](#random-walk-hypothesis)
  - [Naive Forecast](#naive-forcast)
  - [Simple Moving Average](#simple-moving-average)
  - [Exponential Weighted Moving Average](#exponential-weighted-moving-average)
  - [Simple Exponential Smoothing Model](#simple-exponential-smoothing-model)
  - [Holt's Linear Trend Model](#holts-linear-trend-model)
  - [Holt's Winter Model](#holts-winter-model)
  - [ARIMA](#arima)
  - [Stationarity](#stationarity)
  - [Augmented Dickey-Fuller Test (ADF)](#augmented-dickey-fuller-test-adf)
  - [Hyperparameter Selection for ARIMA](#hyper-parameters-selection-for-arima)

- [Portfolio Optimization](#portfolio-optimization)
  - [Key Portfolio Statistics](#two-main-statics-of-portfolio)
  - [Market Capitalization](#market-cap)
  - [Risk](#risk)
  - [Portfolio Composition](#portfolio)
  - [Risk-Return Plot](#risk-return-plot)
  - [Efficient Frontier](#efficient-frontier)
  - [Global Minimum Variance (GMV)](#global-minimum-variance-gmv)
  - [Sharpe Ratio](#sharo-ratio)
  - [Capital Asset Pricing Model (CAPM)](#capm)

- [Algorithmic Trading](#algorithmic-trading)
  - [Trend Following Strategy](#trend-following-strategy)
  - [Machine Learning Approaches for Trading](#machine-learning-approaches)

- [Reinforcement Learning (Basics)](#reinforcement-learning-basics)
  
- [Reinforcement Learning for Algorithmic Trading](#reinforcement-learning-for-algorithmic-trading)

- [Statistical Factor Models & Unsupervised Machine Learning](#statistical-factor-models--unsupervised-machine-learning)

- [Regime Detection and Sequence Modeling with Hidden Markov Models](#regime-detection-and-sequence-modeling-with-hidden-markov-models)

---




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

## Q-Q plots

## T-Distribution

## Statistics of Distributions
1. **1st moment of Distribution (mean)**
2. **2nd moment of Distribution (variance)**
3. **3rd moment of Distribution (skewness):** 
   - this variable shows that how much a distribution has extreme positive values or extreme negative values
   - in other ways shows the positive of negative tail
   - for example normal distribution has 0 skewness, because it's both tails are equally distributed
   - in terms of stock returns it is obvious that negative skewness is bad while positive skewness is good,  
     because it means there are extreme positive returns
   - ![skewness](./images/skewness.png)

4. **4th moment of Distribution (kurtosis):**
   - it measures the thickness of tails, or how heavy they are
   - normal distribution has 3 kurtosis
   - int stock returns high kurtosis often bad because it means extreme high and low returns
   - in other word kurtosis determines the risk of distribution
   - ![kurtosis](./images/kurtosis.png)

## Confidence Intervals

## Statistical Testing

## Covariance and Correlation
- Covariance is the variance between two variables(columns, or group)
- correlation is the covariance between two variables but standardized by their standard deviation

## Alpha & Betha
![alpha betha](./images/alpha%20betha.png)
- alpha determines how one variable is higher than other variable in general
- betha shows how one variable changes considering another variable

## Gaussian Mixture Model
- The Gaussian itself is the Normal Distribution
- This model performs clustering on given data
- then predicts a Gaussian for each cluster

## Volatility Clustering

# Time Series Analysis

## Efficient Market Hypothesis (EMH)
- you can't beat the market, because the market always reflects all available information
- you can't access all these informations
- in other hand you can not beat the market regularly

**Assumptions EMH:**
- Stock Market has large amount of investors that want to make money
- These investors(generally big finance companies) Receiving and using informations are rapidly
- So the trade prices will reflect all available information

**Different Type of Information:**
Generally speaking everything in world counts as information
- Technical Data (price and other things of everything)
- Companies Official Reports (is available to all people)
- Exogenous Data (Other data, like tweets, life data, war, ...)
- Insider Information (not available to all people, for example a company is going to bankrupt ...)

## EMH Forms
- **Weak:** future prices can not be predicted by historical data.
- **Semi-Strong:** Stock prices instantly adjust to All available data.
- **Strong:** Even with all public and private data, market is not beatable. (generally speaking)

## Random Walk Hypothesis
- The prediction of market is like predicting a random walk, in other hand suggests that market is unpredictable generally
-  if some stock price follows the random walk model, the best forcast for it is just the previous value, because you can't predict

## Naive Forcast
it is the baseline for comparing models, it is based on the random walk and just copies the last value for prediction

## Simple Moving Average
consider a window length, move this window on your data and calculate the mean

- ![sma](./images/SMA.png)
   as you see in this image with increasing the window size the graph tends to show just the trend

## Exponential Weighted Moving Average
- it is just like mean, but each time that sums a new value, uses a fixed weight(alpha)
- the alpha indicates that how much old values matter and how much new values matter
- the alpha near 0 indicates that old values are more important
- the alpha near 1 indicates that new values are more important
- the formula: EWA = alpha*x(t) + (1-alpha)x(t-1) 
- ![ewma](./images/EWMA.png)

## Simple Exponential Smoothing Model
- it does the job of EWMA, but it's a model that can be to forcast
- ![ses](./images/SES.png)
as you see in this plot this models works good on train data   but when actual forcasting it fails and it just copies the most recent values

## Holt's Linear Trend Model
- just like SES HOLT is a model too
- ![hold](./images/HOLT.png)
   unlike previous model that couldn't forecast future values, this model can forecast a trend line for future

## Holt's Winter Model
- it is a model just like original holt model, but it introduces seasons to calculations
- in fact many of data's related to market has seasons
- for example: company related to radiators selling might have higher prices in winter

## ARIMA
- this model is not like previous models that consisted of seasonality and ...
- this model is more like a machine learning model that you have to train it on dataset
- this is a model consists of three parts:
  - **AR (Auto Regressive):** it's just and multiple linear regression model of past values
  - **I (Integrated):** instead of using prices itself which the distribution range is big, we use the differentiated values
  - **MA (Moving Average):** it's just a multiple linear regression model of past errors

## Stationarity
- it means that the distribution of data doesn't changes overtime.
![stationi](./images/stationarity.png)

- there are two forms of Stationarity:
  - **Strong-sense Stationarity (SSS):** the entire distribution doesn't changes overtime
  - **Weak-sense Stationarity (WSS):** the first and second order statics including mean and co-variance doesn't changes overtime

## Augmented Dickey-Fuller Test (ADF):
- it's a statistical test for examining the stationarity of sequences

## Hyper Parameters Selection for ARIMA:
- **AR (p):** use Partial Auto Correlation Function Test
- **I (d):** use Augmented Dickey-Fuller Test
- **MA (q):** use Auto Correlation Function Test

# Portfolio Optimization

## Two Main Statics of Portfolio
- **Expected Return**
- **Variance of Expected Return**

## Market Cap
- number of shares * share price

## Risk
- we use standard deviation to represent the risk of stock

## Portfolio
- in investing we should consider diversification
- the sum of weights of stocks you want to have should add up to one
- positive weight indicates long position while negative weight indicates short sell
- when we invest in for example to different stocks, with the same weight and the same return, we can say that the rist will be

## Risk-Return Plot
- plot's the Risk(standard deviation) and Return(average Return)
- it can be used for multiple stocks at once
![risk return](./images/risk%20return.png)

## Efficient Frontier
![risk return2](./images/risk%20return2.png)
- Efficient Frontier indicates high best combinations of risk-returns
- higher returns need higher risks.

## Global Minimum Variance (GMV)
![gmv](./images/gmv.png)
- in this subject with don't need to consider expected return
- we should just minimize Variance
- why?  because the expected returns are not that stable

## Sharo Ratio
- it's a way to combine Expected Return and Risk to compare two Stocks
- SR = (Expected Return - risk free rate)/risk
- the stock with higher sharp ratio is better
- maximum sharp ratio:
  ![sharp ratio](./images/max%20sharp%20ratio.png)

## CAPM

# Algorithmic Trading

## Trend Following Strategy
- we consider two simple moving averages
- the window for one of them should be bigger
- we call the small window moving average fast SMA and the other slow SMA
    ![trend](./images/trend%20following.png)
- when fast SMA is crossing slow SMA from below we should buy
- when fast SMA is crossing slow SMA from above we should sell

## Machine Learning Approaches
- although forecasting the positive or negative returns are hard, but for one day forecast we can use machine learning

# Reinforcement Learning (Basics)
## the notes for basic section are in Tensorflow course

# Reinforcement Learning For Algorithmic Trading

# Statistical Factor Models & Unsupervised Machine Learning

# Regime Detection and Sequence Modeling With Hidden Markov Models