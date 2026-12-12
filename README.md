# FX & Structured Products Desk

**FX Derivatives Pricing | Volatility Modelling & Risk Management**

## Overview

An interactive financial dashboard developed as a personal
project to strengthen my Python and quantitative finance skills
through practical applications in FX derivatives pricing,
volatility modelling and risk management.

The project aims to explore analytical workflows used across
FX trading, structuring and quantitative research desks,
combining mathematical models, market data and interactive
financial visualisation.

The dashboard is currently under active development.

## Dashboard Preview

### Market Overview

![Market Overview](screenshots/market_overview.png)

### Structured Products Pricing

![Structured Pricer](screenshots/structured_pricer.png)

### Risk Management

![Risk and Greeks](screenshots/risk_greeks.png)

### Greek Sensitivity Profiles

![Greeks Profiles](screenshots/greeks_profiles.png)

## Current Features

### Market Overview

- Historical FX market data
- Interactive candlestick charts
- Daily returns and rolling annualised volatility
- FX forward pricing and forward curve construction
- Spot and volatility shock scenarios

### Structured Products Pricing

- European FX option pricing using the Garman-Kohlhagen model
- Call and put premium calculation
- Payoff and P&L analysis
- Break-even and maximum loss calculations
- Put-call parity validation

### Risk Management

- Analytical Greeks: Delta, Gamma, Vega, Theta,
  Domestic Rho and Foreign Rho
- Numerical Greeks using finite differences
- Bump-and-revalue methodology
- Analytical versus numerical Greeks comparison
- Position-level monetary risk sensitivities
- Interactive Greek sensitivity profiles

## Technical Stack

- Python
- Streamlit
- Pandas
- NumPy
- SciPy
- Plotly
- yfinance

## Project Structure

    fx-structured-products-desk/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    ├── .streamlit/
    │   └── config.toml
    ├── screenshots/
    ├── market_data/
    │   ├── __init__.py
    │   ├── fx_rates.py
    │   └── analytics.py
    ├── models/
    │   ├── __init__.py
    │   ├── fx_forward.py
    │   ├── garman_kohlhagen.py
    │   ├── payoffs.py
    │   ├── validation.py
    │   ├── greeks.py
    │   └── bump_revalue.py
    └── tests/
        └── test_garman_kohlhagen.py

## Data Sources

- **FX market data:** Historical exchange rates retrieved
  through Yahoo Finance using yfinance.
- **Implied volatility:** Simulated market inputs.
- **Interest rates:** Manually specified domestic and
  foreign interest rates.

## Installation & Usage

Developed with Python 3.14.7.

Clone the repository:

    git clone https://github.com/Kvnzac/fx-structured-products-desk.git
    cd fx-structured-products-desk

Install the dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    streamlit run app.py

## Methodological Limitations

FX analysis relies on historical market data rather than
real-time quotations.

European FX options are priced using the Garman-Kohlhagen
model under constant volatility and interest rate assumptions.

Forward curves are constructed using manually specified
interest rates rather than market-implied yield curves.

Numerical risk sensitivities depend on the choice of
finite-difference bump sizes.

This dashboard is intended for educational and research
purposes rather than production trading.

## Learning Outcomes

- Implementing mathematical models for FX derivatives pricing
- Understanding FX forward pricing and interest rate parity
- Computing analytical and numerical option Greeks
- Implementing finite-difference and bump-and-revalue methods
- Analysing option payoffs and market risk sensitivities
- Building interactive financial visualisations
- Organizing Python applications into separate modules

## Development Roadmap

- [x] FX market data integration
- [x] Historical volatility analysis
- [x] FX forward pricing
- [x] European FX option pricing
- [x] Payoff and P&L analysis
- [x] Put-call parity validation
- [x] Analytical and numerical Greeks
- [ ] FX volatility smile and delta-to-strike conversion
- [ ] Implied volatility surface
- [ ] SABR model and calibration
- [ ] Vanna and Volga sensitivities
- [ ] Monte Carlo simulation
- [ ] Barrier options and structured products
- [ ] Portfolio and trade blotter
- [ ] Portfolio risk aggregation
- [ ] Scenario and stress testing
- [ ] Reporting and data export
