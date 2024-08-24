# Machine Learning
# Table of Contents
- [Machine Learning](#machine-learning)
- [Table of Contents](#table-of-contents)
- [Probability](#probability)
  - [Definition](#definition)
  - [Basic Rules](#basic-rules)
  - [Permutations](#permutations)
  - [Variations](#variations)
  - [Combinations](#combinations)
  - [Example to Understand difference between combination and variation:](#example-to-understand-difference-between-combination-and-variation)
  - [Symmetry of Combinations](#symmetry-of-combinations)
  - [Conditional Probability P(A|B)](#conditional-probability-pab)
  - [Bayes Rule](#bayes-rule)
  - [Main Characteristics of Distributions:](#main-characteristics-of-distributions)
  - [Types of Distributions](#types-of-distributions)
- [Statics](#statics)



# Probability
## Definition
- The likelihood of and event occurring is called Probability.
## Basic Rules
    P(AB) = P(A)*P(B)
## Permutations
- The number of different possible ways to arrange a set of elements.
- `Permutations(n) = n!`

## Variations
- **Variations with Repetition:**
  ![variation](./images/variations.png)

<br>

- **Variations without Repetition:**
  ![variations](./images/variation%20without%20repeat.png)

## Combinations
- The number of different ways to pick certain elements of set.
- ![comb](./images/combination.png)

## Example to Understand difference between combination and variation:
- ![comb vs var](./images/comb%20vs%20var.png)
<br>

- When picking three people out of 10:

  ![comb vs var](./images/comb%20vs%20var2.png)

## Symmetry of Combinations
- Picking `x` out of `n` is the same as picking `n-x` out of `n`, because picking `x` items out of `n` is the same is picking `n-x` items to don't pick.

## Conditional Probability P(A|B)
-  The likelihood of an event occurring, assuming another one has already happened.  
  `P(A|B)` = `P(A ∩ B)`/`P(B)`, `P(B|A)` = `P(A ∩ B)`/`P(A)` ⇔ `p(A)` * `P(B)` != `P(A ∩ B)`

## Bayes Rule
- `P(A ∩ B)` = `P(A|B)` * `P(B)` = `P(B|A)` * `P(A)`

## Main Characteristics of Distributions:
- **Mean:** average of data points.
- **Variance or Standard deviation:** Variance and Standard deviation represent the spread of data points. also `sd^2 = variance`

## Types of Distributions

1. **Normal Distribution**
# Statics


