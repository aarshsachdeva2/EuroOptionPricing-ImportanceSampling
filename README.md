# Importance Sampling for Deep Out-of-the-Money Option Pricing

## 1. Project Overview

This project investigates the effectiveness of **Importance Sampling (IS)** as a variance reduction technique for pricing Deep Out-of-the-Money (DOTM) European call options.

Deep OTM options present a computational challenge for conventional Monte Carlo simulations because most simulated paths generate zero payoffs. Consequently, a relatively small number of paths contribute to the estimated option price.

Importance Sampling addresses this problem by shifting the simulation distribution towards regions where positive payoffs are more likely, while applying likelihood ratio adjustments to preserve the original risk-neutral pricing measure.

The project compares Vanilla Monte Carlo (VMC) and Importance Sampling in terms of:

- Pricing accuracy
- Standard errors and confidence intervals
- Variance reduction
- Computational runtime

Black–Scholes analytical prices are used as a benchmark for validating the simulation results.

## 2. Motivation

Consider a European call option with terminal payoff:

\[
(S_T-K)^+=\max(S_T-K,0)
\]

where:
- \(S_T\) is the underlying asset price at maturity.
- \(K\) is the strike price.

For deep OTM calls, the probability of the underlying finishing above the strike is relatively small. Most simulated paths therefore produce zero payoffs.

This creates an estimation challenge: a large number of simulations may be required to obtain a sufficiently precise estimate.

Importance Sampling attempts to improve simulation efficiency by generating more observations in the region that contributes to the option payoff.

## 3. Mathematical Framework

### Geometric Brownian Motion

The underlying asset is modelled using risk-neutral Geometric Brownian Motion:

\[
S_T=S_0\exp\left[
(r-q-\frac{\sigma^2}{2})T+\sigma\sqrt{T}Z
\right]
\]

where:

- \(S_0\): Initial underlying price
- \(r\): Risk-free interest rate
- \(q\): Dividend yield
- \(\sigma\): Annualised volatility
- \(T\): Time to maturity
- \(Z\sim N(0,1)\)

### Vanilla Monte Carlo

The discounted Monte Carlo estimator is:

\[
\hat C_{VMC}=
e^{-rT}\frac{1}{M}
\sum_{i=1}^{M}(S_T^{(i)}-K)^+
\]

### Importance Sampling

Importance Sampling shifts the normal random variables towards higher underlying prices:

\[
Z'=Z+\mu
\]

where \(\mu\) is the shift applied to the terminal standard normal variable.

The likelihood ratio corrects for the change in probability distribution:

\[
LR=\exp\left(-\mu Z'+\frac{\mu^2}{2}\right)
\]

For the implementation using 252 time steps, the shift is applied incrementally, with the corresponding likelihood ratios accumulated across the simulation horizon.

The IS estimator is:

\[
\hat C_{IS}=
e^{-rT}\frac{1}{M}
\sum_{i=1}^{M}
(S_T^{(i)}-K)^+LR_i
\]

This correction ensures that the estimator targets the original risk-neutral option price.

## 4. Moneyness

The project uses the following definition:

\[
\text{Moneyness}=\frac{K}{S_0}
\]

The simulations investigate five moneyness levels:

\[
[1.0,\ 1.2,\ 1.4,\ 1.6,\ 1.8]
\]

For call options, increasing moneyness represents increasingly out-of-the-money contracts.

## 5. Implementation

The project is implemented in Python using:

| Library | Purpose |
|---|---|
| NumPy | Numerical computations and simulation arrays |
| Pandas | Data manipulation and preparation |
| Numba | JIT compilation to accelerate simulations |
| SciPy | Statistical distributions and Black–Scholes calculations |
| Matplotlib | Visualisation of results |

Numba's `@njit` decorator is used to accelerate computationally intensive simulation functions.

### Simulation setup

The current implementation uses:

- 252 simulation time steps
- 25 independent experiments
- 250,000 simulations per experiment for VMC
- 100,000 simulations per experiment for IS
- A fixed importance-sampling shift of \(25/\sqrt{252}\) per simulation increment

The simulation parameters can be modified in `MC.py`.

## 6. Data Source

The project uses historical SPX and SPXW options data obtained from:

**HistoricalData.net**

Dataset: Options Sample 2022 H2

Source: https://historicaldata.net/file/options_sample_2022H2.zip

The original dataset is not included in this repository. Users must obtain the data directly from the provider and comply with its applicable data-use terms.

Historical US Treasury interest rates are retrieved from the Federal Reserve Economic Data (FRED) service.

The data preparation process filters for:
- SPXW underlying contracts
- Call options
- European-style options
- Observations satisfying the specified implied volatility filter

A rolling 30-day historical volatility estimate is used as the volatility input.

## 7. Repository Structure

```text
Importance_Sampling/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── MC.py
│   ├── data.py
│   ├── files.py
│   ├── interest_rates.py
│   └── Figure_code.py
│
├── data/
│   └── README.md
│
├── results/
│   └── [Final result visualisations]
```

## 8. Running the Project

### Install dependencies

```bash
pip install -r requirements.txt
```

### Prepare the options dataset

Run:

```bash
python src/files.py
```

This downloads and extracts the options dataset and creates the processed options data locally.

### Retrieve interest rates

Run:

```bash
python src/interest_rates.py
```

### Prepare the simulation inputs

Run:

```bash
python src/data.py
```

### Run Monte Carlo simulations

Run:

```bash
python src/MC.py
```

### Generate visualisations

Run:

```bash
python src/Figure_code.py
```

The simulation and plotting scripts generate intermediate files locally. These files are not included in the public repository.

## 9. Results and Evaluation

The two approaches are evaluated using:

**Pricing accuracy:** Comparison of Monte Carlo estimates against Black–Scholes prices.

**Confidence intervals:** Approximate 95% confidence intervals are constructed using:

\[
\hat C\pm1.96(SE)
\]

**Variance reduction:** Comparison of the variance of the independent simulation estimates.

\[
VRF=\frac{\operatorname{Var}(\hat C_{VMC})}
{\operatorname{Var}(\hat C_{IS})}
\]

**Computational runtime:** Comparison of the execution time required by each simulation method.

Final visualisations are provided in the `results/` directory.

## 10. Limitations and Future Improvements

The current implementation focuses on European options under a Geometric Brownian Motion framework with constant volatility.

Potential extensions include:

- Optimising the importance-sampling shift parameter separately for each strike.
- Independent validation experiments to assess the selected shift.
- Systematic variance reduction and computational efficiency analysis.
- Exploring stochastic volatility models.
- Extending the framework to American options using Least Squares Monte Carlo (LSM).

American options introduce an early-exercise decision, making their valuation more challenging and generally requiring numerical methods rather than the simple Black–Scholes closed-form solution.

## 11. Conclusion

This project explores how changing the simulation probability distribution can improve the efficiency of Monte Carlo option pricing.

By combining Importance Sampling, likelihood ratio weighting and Numba-accelerated simulations, the objective is to achieve comparable pricing accuracy with fewer simulated paths.

The broader motivation is to demonstrate how variance reduction techniques can make rare-event estimation more computationally efficient in quantitative finance.