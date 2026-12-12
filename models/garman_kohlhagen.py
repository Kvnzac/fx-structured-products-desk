import numpy as np
from scipy.stats import norm

def compute_d1_d2(S, K, T, rd, rf, sigma):

    if min(S, K, T, sigma) <= 0:
        raise ValueError("S, K, T and sigma must be positive.")
    
    d1 = (
        np.log(S / K)
        + (rd - rf + 0.5 * sigma ** 2) * T
    ) / (sigma * np.sqrt(T))

    d2 = d1 - sigma * np.sqrt(T)

    return d1, d2

def garman_kohlhagen(S, K, T, rd, rf, sigma, option_type="call"):

    d1, d2 = compute_d1_d2(S, K, T, rd, rf, sigma)

    if option_type == "call":

        price = (
        S * np.exp(-rf * T) * norm.cdf(d1)
        - K * np.exp(-rd * T) * norm.cdf(d2)
        )

    elif option_type == "put":

        price = (
        K * np.exp(-rd * T) * norm.cdf(-d2)
        - S * np.exp(-rf * T) * norm.cdf(-d1)
        )

    else: 

        raise ValueError("Invalid option type. Must be 'call' or 'put'.")
    
    return price