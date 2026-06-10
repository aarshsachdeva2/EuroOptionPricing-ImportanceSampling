# European Option Pricing Using Monte Carlo Simulation and Variance Reduction Techniques

## Overview

This project investigates Monte Carlo methods for pricing European options, with a particular focus on improving estimation efficiency for deep out-of-the-money (OTM) options.

The work is inspired by the research paper:

**"Out-of-the-Money Monte Carlo Simulation Option Pricing: The Joint Use of Importance Sampling and Descriptive Sampling"** by Eduardo Saliby, Jaqueline T. M. Marins, and Josete F. dos Santos.

The project evaluates how Variance Reduction Techniques (VRTs) can improve pricing accuracy while reducing computational cost compared to standard Monte Carlo simulation.

---

## Objective

Estimate European option premiums accurately while minimizing:

* Estimation variance
* Standard error
* Computational cost

Special attention is given to deep out-of-the-money options, where traditional Monte Carlo methods often become inefficient.

---

## Financial Background

An option is a financial derivative that gives the holder the right, but not the obligation, to buy or sell an underlying asset at a predetermined strike price on a specified maturity date.

### European Call Option

```text
Payoff = max(ST − K, 0)
```

### European Put Option

```text
Payoff = max(K − ST, 0)
```

The option premium is calculated as the discounted expected payoff under the risk-neutral measure.

---

## Methodology

### 1. Stock Price Simulation

Future stock prices are generated using the Geometric Brownian Motion (GBM) framework:

```text
dSt = rSt dt + σSt dWt
```

where:

* S₀ = Initial stock price
* r = Risk-free interest rate
* σ = Volatility
* Wₜ = Brownian Motion

---

### 2. Standard Monte Carlo Simulation

The baseline approach estimates option value by:

1. Simulating multiple stock price paths
2. Computing option payoff at maturity
3. Averaging discounted payoffs

For deep OTM options, most simulations generate zero payoff, resulting in:

* High variance
* Large confidence intervals
* Slow convergence

---

### 3. Importance Sampling

Importance Sampling shifts simulations toward regions that contribute most to the expected payoff.

Instead of sampling directly from the original distribution:

```text
f(x)
```

samples are drawn from an alternative distribution:

```text
q(x)
```

and appropriately weighted to preserve unbiasedness.

Benefits:

* More frequent sampling of rare payoff events
* Lower estimator variance
* Faster convergence

---

### 4. Descriptive Sampling

Descriptive Sampling improves coverage of the target distribution by ensuring more uniform sample allocation.

Advantages:

* Reduces clustering of simulations
* Improves representation of the probability space
* Further lowers variance when combined with Importance Sampling

---

### 5. Black-Scholes Benchmark

Monte Carlo estimates are validated against the analytical Black-Scholes solution for European options.

This benchmark enables:

* Pricing accuracy assessment
* Bias evaluation
* Variance reduction comparison

---

## Experimental Setup

| Parameter                | Value  |
| ------------------------ | ------ |
| Initial Stock Price (S₀) | 100    |
| Risk-Free Rate (r)       | 5%     |
| Volatility (σ)           | 20%    |
| Time to Maturity (T)     | 1 Year |

Multiple strike prices and importance sampling parameters were tested to evaluate performance across varying option moneyness levels.

---

## Results

### Standard Monte Carlo

Observed:

* Increasing variance for deep OTM options
* Large standard errors
* Slow convergence

### Importance Sampling

Observed:

* Significant reduction in variance
* Improved estimation stability
* Better sampling of rare payoff regions

### Importance Sampling + Descriptive Sampling

Observed:

* Additional variance reduction
* More consistent estimates
* Improved convergence behavior

### Validation

Monte Carlo estimates were compared against Black-Scholes prices and demonstrated strong agreement while benefiting from reduced estimation error.

---

## Diagnostics and Visualization

The project includes:

### Variance Analysis

* Standard Error comparisons
* Variance reduction measurements

### Sensitivity Analysis

* Strike price impact
* Mean-shifting parameter impact
* Dimensionality effects

### Performance Visualization

* Premium estimates
* Variance trends
* Convergence behavior
* Importance Sampling parameter studies

---

## Project Structure

```text
EuroOptionProject.ipynb      # Monte Carlo pricing implementation
MC_presentation.pptx         # Research presentation and analysis
```

---

## How to Run

1. Clone the repository
2. Open `EuroOptionProject.ipynb`
3. Install required Python libraries
4. Run all notebook cells sequentially
5. Compare Monte Carlo estimates with Black-Scholes benchmarks

---

## Key Learnings

* Standard Monte Carlo struggles with rare-event estimation
* Variance reduction is essential for pricing deep OTM options
* Importance Sampling can significantly improve estimator efficiency
* Descriptive Sampling complements Importance Sampling by improving sample coverage
* Lower variance leads to more reliable option prices with fewer simulations
* Analytical benchmarks remain valuable for validating simulation models

---

## Future Work

* Implement Antithetic Variates
* Implement Control Variates
* Explore Stratified Sampling techniques
* Extend framework to Asian and Barrier options
* Incorporate Sobol and Quasi-Monte Carlo methods
* Build a FastAPI-based pricing API
* Deploy the pricing engine as an interactive web application

---

## Key Takeaway

Monte Carlo simulation is a powerful option pricing framework, but its effectiveness depends heavily on variance control. For rare-event problems such as deep out-of-the-money options, variance reduction techniques like Importance Sampling and Descriptive Sampling can achieve substantial improvements in accuracy and computational efficiency while maintaining unbiased estimates.
