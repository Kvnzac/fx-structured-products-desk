import numpy as np

def fx_forward(spot, rd, rf, T):

    forward = spot * np.exp((rd-rf) * T)

    return forward

def forward_points(spot, forward, pair):

    pip_size = 0.01 if pair.endswith("JPY") else 0.0001

    points = (forward - spot) / pip_size

    return points