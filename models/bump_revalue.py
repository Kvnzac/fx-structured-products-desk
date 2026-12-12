from models.garman_kohlhagen import garman_kohlhagen

def bump_and_value(S, K, T, rd, rf, sigma, option_type="call"):

    # Bump sizes

    h_spot = S * 0.0001
    h_vol = min(0.0001, sigma / 2)
    h_rate = 0.0001
    h_time = min(1 / 365, T / 2)

    # Initial price

    V = garman_kohlhagen(S, K, T, rd, rf, sigma, option_type)

    # Spot sensitivities

    V_up = garman_kohlhagen(
        S + h_spot, K, T, rd, rf, sigma, option_type
    )

    V_down = garman_kohlhagen(
        S - h_spot, K, T, rd, rf, sigma, option_type
    )

    delta = (V_up - V_down) / (2 * h_spot)

    gamma = (V_up - 2 * V + V_down) / (h_spot ** 2)

    # Vega

    vol_up = garman_kohlhagen(
        S, K, T, rd, rf, sigma + h_vol, option_type
    )

    vol_down = garman_kohlhagen(
        S, K, T, rd, rf, sigma - h_vol, option_type
    )

    vega = (vol_up - vol_down) / (2 * h_vol)

    # Theta

    time_up = garman_kohlhagen(
        S, K, T + h_time, rd, rf, sigma, option_type
    )

    time_down = garman_kohlhagen(
        S, K, T - h_time, rd, rf, sigma, option_type
    )

    theta = (time_down - time_up) / (2 * h_time)

    # Domestic Rho

    rd_up = garman_kohlhagen(
        S, K, T, rd + h_rate, rf, sigma, option_type
    )

    rd_down = garman_kohlhagen(
        S, K, T, rd - h_rate, rf, sigma, option_type
    )

    rho_d = (rd_up - rd_down) / (2 * h_rate)

    # Foreign Rho

    rf_up = garman_kohlhagen(
        S, K, T, rd, rf + h_rate, sigma, option_type
    )

    rf_down = garman_kohlhagen(
        S, K, T, rd, rf - h_rate, sigma, option_type
    )

    rho_f = (rf_up - rf_down) / (2 * h_rate)

    return {
        "delta": delta,
        "gamma": gamma,
        "vega": vega,
        "theta": theta,
        "rho_d": rho_d,
        "rho_f": rho_f
    }
