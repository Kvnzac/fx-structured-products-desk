import numpy as np
from scipy.stats import norm

from models.garman_kohlhagen import compute_d1_d2


def compute_greeks(S, K, T, rd, rf, sigma, option_type="call"):

    d1, d2 = compute_d1_d2(S, K, T, rd, rf, sigma)

    domestic_df = np.exp(-rd * T)
    foreign_df = np.exp(-rf * T)

    # Gamma

    gamma = (
        foreign_df * norm.pdf(d1)
        / (S * sigma * np.sqrt(T))
    )

    # Vega

    vega = (
        S * foreign_df * norm.pdf(d1) * np.sqrt(T)
    )

    # Common Theta component

    theta_common = (
        -S * foreign_df * norm.pdf(d1) * sigma
        / (2 * np.sqrt(T))
    )

    if option_type == "call":

        delta = foreign_df * norm.cdf(d1)

        theta = (
            theta_common
            + rf * S * foreign_df * norm.cdf(d1)
            - rd * K * domestic_df * norm.cdf(d2)
        )

        rho_d = K * T * domestic_df * norm.cdf(d2)

        rho_f = -S * T * foreign_df * norm.cdf(d1)

    elif option_type == "put":

        delta = -foreign_df * norm.cdf(-d1)

        theta = (
            theta_common
            - rf * S * foreign_df * norm.cdf(-d1)
            + rd * K * domestic_df * norm.cdf(-d2)
        )

        rho_d = -K * T * domestic_df * norm.cdf(-d2)

        rho_f = S * T * foreign_df * norm.cdf(-d1)

    else:

        raise ValueError("Invalid option type.")

    return {
        "delta": delta,
        "gamma": gamma,
        "vega": vega,
        "theta": theta,
        "rho_d": rho_d,
        "rho_f": rho_f
    }
