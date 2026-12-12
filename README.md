# FX & Structured Products Desk

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

## Overview

An interactive Python-based dashboard designed to explore
FX derivatives pricing, volatility modelling and risk management.

The project aims to reproduce selected analytical workflows
used across FX trading, structuring and quantitative research
desks, combining market data, mathematical models and
interactive financial visualisation.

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

- FX historical market data retrieval
- Interactive candlestick charts
- Daily returns and rolling annualised volatility
- FX forward pricing
- Forward points and forward curve construction
- Spot and volatility shock scenarios

### Structured Products Pricing

- European FX option pricing using the Garman-Kohlhagen model
- Call and put premium calculation
- Payoff and profit-and-loss analysis
- Break-even and maximum loss calculations
- Put-call parity validation

### Risk Management

- Analytical Greeks:
  - Delta
  - Gamma
  - Vega
  - Theta
  - Domestic Rho
  - Foreign Rho
- Position-level monetary risk sensitivities
- Numerical Greeks using finite differences
- Bump-and-revalue methodology
- Analytical versus numerical Greeks comparison
- Interactive Greek sensitivity profiles

## Quantitative Models

| Model | Application |
|---|---|
| Interest Rate Parity | FX forward pricing |
| Garman-Kohlhagen | European FX option pricing |
| Finite Differences | Numerical risk sensitivities |
| SABR | Volatility modelling (planned) |
| Monte Carlo | Exotic option pricing (planned) |

## Supported Currency Pairs

- EUR/USD
- USD/JPY
- GBP/USD
- USD/CHF

## Technology Stack

- Python
- NumPy
- Pandas
- SciPy
- Plotly
- Streamlit
- Yahoo Finance

## Project Structure

    fx-structured-products-desk/
    ├── .streamlit/
    │   └── config.toml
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
    ├── screenshots/
    │   ├── market_overview.png
    │   ├── structured_pricer.png
    │   ├── risk_greeks.png
    │   └── greeks_profiles.png
    ├── tests/
    ├── .gitignore
    ├── app.py
    ├── requirements.txt
    └── README.md


## Installation

Clone the repository:

    git clone https://github.com/Kvnzac/fx-structured-products-desk.git

Navigate to the project directory:

    cd fx-structured-products-desk

Create a virtual environment:

    python3 -m venv .venv

Activate the environment (macOS/Linux):

    source .venv/bin/activate

Install the dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    python -m streamlit run app.py

## Development Roadmap

### Completed

- [x] Streamlit dashboard architecture
- [x] FX market data integration
- [x] Historical volatility analysis
- [x] FX forward curve
- [x] Garman-Kohlhagen pricing
- [x] Payoff and P&L analysis
- [x] Put-call parity validation
- [x] Analytical Greeks
- [x] Bump-and-revalue methodology
- [x] Greek sensitivity profiles

### Upcoming

- [ ] FX volatility smile
- [ ] Delta-to-strike conversion
- [ ] Implied volatility surface
- [ ] SABR model and calibration
- [ ] Vanna and Volga sensitivities
- [ ] Monte Carlo simulation
- [ ] Barrier options
- [ ] Reverse convertible pricing
- [ ] FX structured products
- [ ] Portfolio and trade blotter
- [ ] Portfolio risk aggregation
- [ ] Scenario and stress testing
- [ ] Reporting and data export

## Data Sources and Limitations

Historical FX data is retrieved through Yahoo Finance.

Implied volatility inputs are currently simulated, while
domestic and foreign interest rates are manually specified.

The current implementation relies on simplified market
assumptions and is not intended for production trading.

## Project Status

This project is under active development as a personal
quantitative finance and software engineering project.

New pricing models, risk analytics and structured product
features will be progressively implemented.

## Disclaimer

This project is intended for educational and research
purposes only. It does not constitute investment advice
or a production-ready pricing and risk management system.
