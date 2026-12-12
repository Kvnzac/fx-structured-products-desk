import numpy as np


def option_payoff(ST, K, option_type="call"):

    if option_type == "call":

        payoff = np.maximum(ST - K, 0)

    elif option_type == "put":

        payoff = np.maximum(K - ST, 0)

    else:

        raise ValueError("Invalid option type.")

    return payoff


def option_pnl(ST, K, premium, rd, T, option_type="call"):

    payoff = option_payoff(ST, K, option_type)

    pnl = payoff - premium * np.exp(rd * T)

    return pnl
