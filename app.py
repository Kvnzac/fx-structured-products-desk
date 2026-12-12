import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from market_data.fx_rates import get_fx_history
from market_data.analytics import compute_fx_analytics
from models.bump_revalue import bump_and_value
from models.fx_forward import fx_forward, forward_points
from models.garman_kohlhagen import garman_kohlhagen
from models.payoffs import option_payoff, option_pnl
from models.validation import check_put_call_parity
from models.greeks import compute_greeks

# 1. Page configuration

st.set_page_config(
    page_title="FX & Structured Products Desk",
    layout="wide"
)

# 2. Dashboard header

st.title("FX & Structured Products Desk")

st.caption("G10 FX | Trading | Structuring | Risk Management")

# 3. Available currency pairs

currency_pairs = [
    "EUR/USD",
    "USD/JPY",
    "GBP/USD",
    "USD/CHF"
]

# 4. Sidebar

with st.sidebar:

    st.header("Desk Controls")

    pair = st.selectbox(
        "Currency Pair",
        currency_pairs
    )

    st.subheader("Market Shocks")

    spot_shock = st.slider(
        "Spot Shock (%)",
        -5.0, 5.0, 0.0, 0.25
    )

    vol_shock = st.slider(
        "Volatility Shock (pts)",
        -3.0, 3.0, 0.0, 0.1
    )

    # Interest Rates

    st.subheader("Interest Rates")

    foreign_ccy, domestic_ccy = pair.split("/")

    rd = st.number_input(
        f"Domestic Rate — {domestic_ccy} (%)",
        value=4.0,
        step=0.25
    ) / 100

    rf = st.number_input(
        f"Foreign Rate — {foreign_ccy} (%)",
        value=2.0,
        step=0.25
    ) / 100

    st.divider()

    st.caption("FX Spot: Yahoo Finance")
    st.caption("Implied Volatility: Simulated")
    st.caption("Interest Rates: Manual Inputs")

# 5. Calculations

spot_history = get_fx_history(pair, period="1mo")

if spot_history.empty or spot_history["Close"].dropna().empty:
    st.error("Unable to retrieve FX market data.")
    st.stop()

base_spot = float(spot_history["Close"].dropna().iloc[-1])

spot = base_spot * (1 + spot_shock / 100)

atm_vol = 7.8 + vol_shock

# 6. Market indicators

col1, col2, col3, col4 = st.columns(4)

col1.metric("Currency Pair", pair)

col2.metric(
    "FX Spot",
    f"{spot:.4f}",
    f"{spot_shock:+.2f}%"
)

col3.metric(
    "3M ATM Vol",
    f"{atm_vol:.2f}%",
    f"{vol_shock:+.2f} pts"
)

col4.metric("25D Risk Reversal", "-0.65%")

st.divider()

# 7. Dashboard navigation

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Market Overview",
    "FX Volatility",
    "Structured Pricer",
    "Risk & Greeks",
    "Portfolio & Blotter",
    "Reporting"
])

with tab1:
    st.subheader("FX Market Overview")

    period = st.selectbox(
        "Historical Period",
        ["3mo", "6mo", "1y", "5y"],
        index=2
    )

    df_fx = get_fx_history(pair, period)

    if not df_fx.empty:

        df_fx = compute_fx_analytics(df_fx)

        # 1. Market statistics

        last_close = df_fx["Close"].iloc[-1]
        daily_return = df_fx["Daily_Return"].iloc[-1]
        hist_vol = df_fx["Historical_Vol"].iloc[-1]
        period_high = df_fx["High"].max()

        m1, m2, m3, m4 = st.columns(4)

        m1.metric("Last Close", f"{last_close:.4f}")
        m2.metric("Daily Change", f"{daily_return:+.2%}")
        m3.metric("30D Historical Vol", f"{hist_vol:.2%}")
        m4.metric("Period High", f"{period_high:.4f}")

        # 2. Candlestick chart

        fig_spot = go.Figure()

        fig_spot.add_trace(
            go.Candlestick(
                x=df_fx.index,
                open=df_fx["Open"],
                high=df_fx["High"],
                low=df_fx["Low"],
                close=df_fx["Close"],
                increasing_line_color="#00CC96",
                decreasing_line_color="#EF5350"
            )
        )

        fig_spot.update_layout(
            title=f"{pair} — Historical Spot Price",
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="FX Rate",
            xaxis_rangeslider_visible=False,
            height=450
        )

        fig_spot.update_xaxes(
            rangebreaks=[dict(bounds=["sat", "mon"])]
        )

        st.plotly_chart(fig_spot, width="stretch")

        # 3. Historical volatility chart

        fig_vol = go.Figure()

        fig_vol.add_trace(
            go.Scatter(
                x=df_fx.index,
                y=df_fx["Historical_Vol"] * 100,
                mode="lines",
                line=dict(color="#00CC96"),
                fill="tozeroy"
            )
        )

        fig_vol.update_layout(
            title="30-Day Rolling Annualized Volatility",
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="Volatility (%)",
            height=300
        )

        st.plotly_chart(fig_vol, width="stretch")

        # 4. Historical data table

        with st.expander("Historical Market Data"):
            st.dataframe(df_fx.tail(20))

    else:
        st.warning("No market data available.")

    st.divider()

    st.subheader("FX Forward Curve")

    tenors = {
        "1W": 7 / 365,
        "1M": 1 / 12,
        "3M": 3 / 12,
        "6M": 6 / 12,
        "9M": 9 / 12,
        "1Y": 1,
        "2Y": 2
    }

    forward_data = []

    for tenor, T in tenors.items():

        F = fx_forward(spot, rd, rf, T)

        points = forward_points(spot, F, pair)

        forward_data.append({
            "Tenor": tenor,
            "Maturity": T,
            "Spot": spot,
            "Forward": F,
            "Forward Points": points
        })

    df_forward = pd.DataFrame(forward_data)

    fig_forward = go.Figure()

    fig_forward.add_trace(
        go.Scatter(
            x=df_forward["Tenor"],
            y=df_forward["Forward"],
            mode="lines+markers",
            name="FX Forward",
            line=dict(color="#00CC96", width=2)
        )
    )

    fig_forward.add_hline(
        y=spot,
        line_dash="dash",
        line_color="gray",
        annotation_text="Spot Rate"
    )

    fig_forward.update_layout(
        title=f"{pair} — FX Forward Curve",
        template="plotly_dark",
        xaxis_title="Tenor",
        yaxis_title="Forward Rate",
        height=400
    )

    st.plotly_chart(fig_forward, width="stretch")

    st.dataframe(
        df_forward.style.format({
            "Maturity": "{:.4f}",
            "Spot": "{:.4f}",
            "Forward": "{:.4f}",
            "Forward Points": "{:+.2f}"
        }),
        hide_index=True
    )

with tab2:
    st.subheader("FX Volatility Smile & Surface")

with tab3:
    st.subheader("Structured Products Pricing")

    st.markdown("### European FX Options")

    c1, c2, c3 = st.columns(3)

    with c1:

        option_type = st.selectbox(
            "Option Type",
            ["Call", "Put"]
        )

        strike = st.number_input(
            "Strike",
            min_value=0.0001,
            value=float(round(base_spot, 4)),
            format="%.4f",
            step=0.0001,
            key=f"strike_{pair}"
        )

    with c2:

        maturity = st.number_input(
            "Maturity (Years)",
            min_value=0.01,
            value=1.0,
            step=0.25
        )

        notional = st.number_input(
            f"Notional ({foreign_ccy})",
            min_value=1000.0,
            value=1000000.0,
            step=100000.0
        )

    with c3:

        st.metric("Spot", f"{spot:.4f}")

        st.metric("Implied Volatility", f"{atm_vol:.2f}%")

    sigma = atm_vol / 100

    option_price = garman_kohlhagen(
        S=spot,
        K=strike,
        T=maturity,
        rd=rd,
        rf=rf,
        sigma=sigma,
        option_type=option_type.lower()
    )

    premium = option_price * notional

    st.divider()

    p1, p2, p3 = st.columns(3)

    p1.metric(
        "Option Price",
        f"{option_price:.6f}"
    )

    p2.metric(
        f"Total Premium ({domestic_ccy})",
        f"{premium:,.2f}"
    )

    p3.metric(
        "Premium (% Spot Notional)",
        f"{option_price / spot:.2%}"
    )

    st.caption("Garman-Kohlhagen | European Options")

    st.divider()

    st.subheader("Payoff & P&L Analysis")

    ST = np.linspace(
        spot * 0.70,
        spot * 1.30,
        300
    )

    payoff = option_payoff(
        ST,
        strike,
        option_type.lower()
    ) * notional

    pnl = option_pnl(
        ST,
        strike,
        option_price,
        rd,
        maturity,
        option_type.lower()
    ) * notional

    fig_payoff = go.Figure()

    fig_payoff.add_trace(
        go.Scatter(
            x=ST,
            y=payoff,
            mode="lines",
            name="Payoff",
            line=dict(color="#00CC96", width=2)
        )
    )

    fig_payoff.add_trace(
        go.Scatter(
            x=ST,
            y=pnl,
            mode="lines",
            name="P&L",
            line=dict(color="#FFA726", width=2)
        )
    )

    fig_payoff.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray"
    )

    fig_payoff.add_vline(
        x=strike,
        line_dash="dash",
        line_color="gray",
        annotation_text="Strike",
        annotation_position="top left"
    )

    fig_payoff.add_vline(
        x=spot,
        line_dash="dot",
        line_color="white",
        annotation_text="Current Spot",
        annotation_position="top right"
    )

    fig_payoff.update_layout(
        title=f"{pair} — {option_type} Payoff & P&L",
        template="plotly_dark",
        xaxis_title="Spot at Maturity",
        yaxis_title=f"Amount ({domestic_ccy})",
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(fig_payoff, width="stretch")

    premium_at_maturity = option_price * np.exp(rd * maturity)

    if option_type == "Call":
        breakeven = strike + premium_at_maturity
    else:
        breakeven = strike - premium_at_maturity

    max_loss = premium_at_maturity * notional

    r1, r2, r3 = st.columns(3)

    r1.metric(
        "Break-even",
        f"{breakeven:.4f}"
    )

    r2.metric(
        f"Maximum Loss at Maturity ({domestic_ccy})",
        f"{max_loss:,.2f}"
    )

    r3.metric(
        "Moneyness (S/K)",
        f"{spot / strike:.2%}"
    )

    st.divider()

    st.subheader("Model Validation — Put-Call Parity")

    parity = check_put_call_parity(
        spot,
        strike,
        maturity,
        rd,
        rf,
        sigma
    )

    v1, v2, v3 = st.columns(3)

    v1.metric(
        "Call - Put",
        f"{parity['lhs']:.8f}"
    )

    v2.metric(
        "Discounted Forward - Strike",
        f"{parity['rhs']:.8f}"
    )

    v3.metric(
        "Pricing Error",
        f"{parity['error']:.2e}"
    )

    if parity["is_valid"]:

        st.success("Put-Call Parity: PASSED")

    else:

        st.error("Put-Call Parity: FAILED")


with tab4:

    st.subheader("Risk Management & Sensitivities")

    st.caption(
        f"{pair} | {option_type} | "
        f"Strike: {strike:.4f} | "
        f"Maturity: {maturity:.2f}Y"
    )

    greeks = compute_greeks(
        S=spot,
        K=strike,
        T=maturity,
        rd=rd,
        rf=rf,
        sigma=sigma,
        option_type=option_type.lower()
    )

    g1, g2, g3 = st.columns(3)

    g1.metric(
        "Delta",
        f"{greeks['delta']:.4f}"
    )

    g2.metric(
        "Gamma",
        f"{greeks['gamma']:.4f}"
    )

    g3.metric(
        "Vega (1 vol pt)",
        f"{greeks['vega'] / 100:.6f}"
    )

    g4, g5, g6 = st.columns(3)

    g4.metric(
        "Theta (1 day)",
        f"{greeks['theta'] / 365:.6f}"
    )

    g5.metric(
        "Domestic Rho (1 bp)",
        f"{greeks['rho_d'] / 10000:.6f}"
    )

    g6.metric(
        "Foreign Rho (1 bp)",
        f"{greeks['rho_f'] / 10000:.6f}"
    )

    st.divider()

    st.subheader("Position Risk Exposure")

    pip_size = 0.01 if pair.endswith("JPY") else 0.0001

    risk_data = {
        "Risk Measure": [
            "Delta (1 pip)",
            "Gamma (1 pip², second-order P&L)",
            "Vega (1 vol pt)",
            "Theta (1 day)",
            "Domestic Rho (1 bp)",
            "Foreign Rho (1 bp)"
        ],

        "Exposure": [
            greeks["delta"] * notional * pip_size,
            0.5 * greeks["gamma"] * notional * pip_size**2,
            greeks["vega"] * notional / 100,
            greeks["theta"] * notional / 365,
            greeks["rho_d"] * notional / 10000,
            greeks["rho_f"] * notional / 10000
        ]
    }

    df_risk = pd.DataFrame(risk_data)

    st.dataframe(
        df_risk.style.format({
            "Exposure": "{:+,.4f}"
        }),
        hide_index=True,
        width="stretch"
    )

    st.caption(
        f"Estimated P&L sensitivities in {domestic_ccy}"
    )

    st.divider()

    st.subheader("Greeks Validation — Bump & Revalue")

    numerical_greeks = bump_and_value(
        S=spot,
        K=strike,
        T=maturity,
        rd=rd,
        rf=rf,
        sigma=sigma,
        option_type=option_type.lower()
    )

    validation_data = []

    for greek in greeks:

        analytical = greeks[greek]

        numerical = numerical_greeks[greek]

        error = abs(analytical - numerical)

        is_valid = np.isclose(
            analytical,
            numerical,
            atol=1e-5,
            rtol=1e-3
        )

        validation_data.append({
            "Greek": greek.upper(),
            "Analytical": analytical,
            "Numerical": numerical,
            "Absolute Error": error,
            "Status": "PASS" if is_valid else "FAIL"
        })

    df_validation = pd.DataFrame(validation_data)

    st.dataframe(
        df_validation.style.format({
            "Analytical": "{:.8f}",
            "Numerical": "{:.8f}",
            "Absolute Error": "{:.2e}"
        }),
        hide_index=True,
        width="stretch"
    )

    if (df_validation["Status"] == "PASS").all():

        st.success("All Greeks validated successfully.")

    else:

        st.warning("Some Greeks require further investigation.")

    st.divider()

    st.subheader("Greeks Sensitivity Profiles")

    selected_greek = st.selectbox(
        "Select Greek",
        ["Delta", "Gamma", "Vega", "Theta",
         "Domestic Rho", "Foreign Rho"]
    )

    greek_mapping = {
        "Delta": "delta",
        "Gamma": "gamma",
        "Vega": "vega",
        "Theta": "theta",
        "Domestic Rho": "rho_d",
        "Foreign Rho": "rho_f"
    }

    spot_range = np.linspace(
        spot * 0.80,
        spot * 1.20,
        200
    )

    call_values = []
    put_values = []

    greek_key = greek_mapping[selected_greek]

    for S in spot_range:

        call_greeks = compute_greeks(
            S, strike, maturity, rd, rf, sigma, "call"
        )

        put_greeks = compute_greeks(
            S, strike, maturity, rd, rf, sigma, "put"
        )

        call_values.append(call_greeks[greek_key])

        put_values.append(put_greeks[greek_key])

    fig_greeks = go.Figure()

    fig_greeks.add_trace(
        go.Scatter(
            x=spot_range,
            y=call_values,
            mode="lines",
            name="Call",
            line=dict(color="#00CC96", width=2)
        )
    )

    fig_greeks.add_trace(
        go.Scatter(
            x=spot_range,
            y=put_values,
            mode="lines",
            name="Put",
            line=dict(color="#FFA726", width=2, dash="dash")
        )
    )

    fig_greeks.add_vline(
        x=strike,
        line_dash="dash",
        line_color="gray",
        annotation_text="Strike",
        annotation_position="top left"
    )

    fig_greeks.add_vline(
        x=spot,
        line_dash="dot",
        line_color="white",
        annotation_text="Current Spot",
        annotation_position="top right"
    )

    fig_greeks.add_hline(
        y=0,
        line_color="gray"
    )

    fig_greeks.update_layout(
        title=f"{pair} — {selected_greek} Profile",
        template="plotly_dark",
        xaxis_title="FX Spot",
        yaxis_title=f"{selected_greek} (raw)",
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(fig_greeks, width="stretch")

with tab5:
    st.subheader("Portfolio & Position Monitoring")

with tab6:
    st.subheader("Middle Office Reporting")
