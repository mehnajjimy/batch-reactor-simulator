import numpy as np
from scipy.integrate import solve_ivp


def run_reactor(c0, k, order, final_time, steps):
    """Solve dC/dt = -kC^n and calculate reactant conversion."""

    # solve_ivp calls this function repeatedly while solving dC/dt = -kC^n.
    def reaction_rate(time, concentration):

        # Do not let the rate equation use a negative concentration.
        current_concentration = max(concentration[0], 0)
        return [-k * current_concentration**order]

    # Choose the evenly spaced times that will appear in the output.
    times = np.linspace(0, final_time, steps)

    # Numerically solve from time zero and concentration c0 to final_time.
    solution = solve_ivp(
        reaction_rate,
        [0, final_time],
        [c0],
        t_eval=times,
    )

    # Stop instead of saving bad results if the solver reports a failure.
    if not solution.success:
        raise RuntimeError("reactor solver failed")

    # Read the solution, prevent negative output, and calculate conversion.
    concentration = np.maximum(solution.y[0], 0)
    conversion = (c0 - concentration) / c0

    # Send the three matching arrays back to main.py.
    return times, concentration, conversion
