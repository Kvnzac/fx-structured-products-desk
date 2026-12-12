import yfinance as yf
import pandas as pd
import streamlit as st

FX_TICKERS = {
    "EUR/USD": "EURUSD=X",
    "USD/JPY": "USDJPY=X",
    "GBP/USD": "GBPUSD=X",
    "USD/CHF": "USDCHF=X"
}

@st.cache_data(ttl=60)
def get_fx_history(pair, period="1y"):

    ticker = FX_TICKERS[pair]

    data = yf.Ticker(ticker).history(
        period=period,
        interval="1D"
    )

    return data
