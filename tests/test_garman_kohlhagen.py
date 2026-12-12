import numpy as np
import pytest

from models.garman_kohlhagen import garman_kohlhagen
from models.validation import check_put_call_parity
from models.fx_forward import fx_forward


def test_put_call_parity():

    result = check_put_call_parity(
        1.085, 1.10, 1, 0.04, 0.02, 0.078
    )

    assert result["is_valid"]


def test_positive_option_prices():

    call = garman_kohlhagen(
        1.085, 1.10, 1, 0.04, 0.02, 0.078, "call"
    )

    put = garman_kohlhagen(
        1.085, 1.10, 1, 0.04, 0.02, 0.078, "put"
    )

    assert call > 0
    assert put > 0


def test_call_increases_with_spot():

    call_1 = garman_kohlhagen(
        1.085, 1.10, 1, 0.04, 0.02, 0.078, "call"
    )

    call_2 = garman_kohlhagen(
        1.15, 1.10, 1, 0.04, 0.02, 0.078, "call"
    )

    assert call_2 > call_1


def test_put_decreases_with_spot():

    put_1 = garman_kohlhagen(
        1.085, 1.10, 1, 0.04, 0.02, 0.078, "put"
    )

    put_2 = garman_kohlhagen(
        1.15, 1.10, 1, 0.04, 0.02, 0.078, "put"
    )

    assert put_2 < put_1


def test_forward_equal_rates():

    forward = fx_forward(
        1.085, 0.03, 0.03, 1
    )

    assert np.isclose(forward, 1.085)


def test_invalid_volatility():

    with pytest.raises(ValueError):

        garman_kohlhagen(
            1.085, 1.10, 1, 0.04, 0.02, -0.10, "call"
        )
