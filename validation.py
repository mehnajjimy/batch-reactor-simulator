import numpy as np


def analytical_solution(c0, k, order, time):
    """Return the exact solution for zero-, first-, or second-order kinetics."""

    # Select the exact concentration equation for the requested reaction order.
    if order == 0:
        return np.maximum(c0 - k * time, 0)
    if order == 1:
        return c0 * np.exp(-k * time)
    if order == 2:
        return c0 / (1 + k * c0 * time)

    # The model intentionally supports only these three simple reaction orders.
    raise ValueError("reaction order must be 0, 1, or 2")


def validation_error(numerical, analytical):
    """Return the largest absolute concentration difference."""

    # Subtract the answers, make differences positive, then choose the largest.
    return np.max(np.abs(numerical - analytical))
