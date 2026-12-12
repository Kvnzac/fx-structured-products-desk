import numpy as np

from models.garman_kohlhagen import garman_kohlhagen
from models.fx_forward import fx_forward


def check_put_call_parity(S, K, T, rd, rf, sigma):

    call = garman_kohlhagen(
        S, K, T, rd, rf, sigma, "call"
    )

    put = garman_kohlhagen(
        S, K, T, rd, rf, sigma, "put"
    )

    forward = fx_forward(S, rd, rf, T)

    lhs = call - put

    rhs = np.exp(-rd * T) * (forward - K)

    error = abs(lhs - rhs)

    is_valid = np.isclose(
        lhs,
        rhs,
        atol=1e-10,
        rtol=0
    )

    return {
        "call": call,
        "put": put,
        "forward": forward,
        "lhs": lhs,
        "rhs": rhs,
        "error": error,
        "is_valid": is_valid
    }
