# Batch Reactor Simulator

<p align="center"><a href="#status">Status</a> · <a href="#overview">Overview</a> · <a href="#method">Method</a> · <a href="#results">Results</a> · <a href="#limits">Limits</a> · <a href="#usage">Usage</a> · <a href="#terms">Terms</a> · <a href="#references">References</a></p>

This Python program tracks how fast a single chemical reactant is used up inside a closed batch vessel over time. I solved the concentration curve numerically across three synthetic 500-second cases and compared every saved time point against each case's exact formula.

## Status

- Synthetic examples only: all outputs come from three 500-second rows in `inputs/cases.csv` checked against exact equations, with no measured reactor concentrations.
- Largest solver difference: with SciPy's default tolerances (relative 10⁻³, absolute 10⁻⁶), the biggest gap from an exact concentration was 0.000830 mol/L (`8.30 × 10⁻⁴` mol/L), in the second-order case. That size reflects the tolerance setting, which I left at its default.
- First-order run: starting at 1 mol/L, the solver leaves 0.00676 mol/L after 500 seconds, about 99.3% consumed.
- Zero-order run: starting at 1 mol/L, the solver ends at 0.500 mol/L. Its largest difference from the exact formula, 1.11 × 10⁻¹⁶ mol/L, is at the rounding level of double-precision arithmetic.

## Overview

> [!NOTE]
> <sub>reaction order: how strongly the rate depends on concentration (0, 1 or 2 here) · rate coefficient k: constant that sets how fast the reaction runs</sub>

The program integrates the single-reactant rate equation `dC/dt = -kCⁿ` for zero-, first-, or second-order kinetics, using a constant rate coefficient `k`. Reaction order `n` sets how the rate changes as reactant is used up: constant until depletion for zero order, halved when concentration halves for first order, and cut to a quarter when concentration halves for second order. Because all three orders have exact formulas, they give a direct way to check a general-purpose differential-equation solver.

> [!IMPORTANT]
> Agreement with the exact solution checks how the program solves the chosen equation only. Choosing a rate law for a real reaction requires measured reactor concentrations, which are not part of these examples.

Sources: reactor.py, validation.py, inputs/cases.csv

## Method

> [!NOTE]
> <sub>solve_ivp: SciPy's solver for differential equations · analytical solution: exact formula for the concentration over time</sub>

1. Read initial concentration, rate coefficient, reaction order, time span, and step count from CSV or Excel ([io_utils.py](io_utils.py), called by [main.py](main.py)).
2. Integrate `dC/dt = -kCⁿ` across evenly spaced saved times with SciPy's `solve_ivp`, stopping with an error if the solver fails ([reactor.py](reactor.py)).
3. Clip negative numerical concentrations to zero and compute the fraction of reactant used up (conversion) ([reactor.py](reactor.py)).
4. Evaluate the analytical solution at the same saved times and record the largest absolute difference across the curve ([validation.py](validation.py)).
5. Save the full time-step table and one-row-per-case summary to CSV and a two-sheet Excel workbook ([io_utils.py](io_utils.py)).

Sources: main.py, reactor.py, validation.py, io_utils.py

## Results

![Left: solver concentrations for the three synthetic cases sit on the exact curves. Right: the difference from the exact formula at each saved time, on a log scale.](figures/concentration_curves.png)

On the left, the markers are the solver's saved concentrations and the lines are the exact formulas. On the right, the difference between them is plotted at each saved time on a log scale. The zero-order case sits near 10⁻¹⁶ mol/L, and saved times where the two values match exactly leave gaps because zero cannot be drawn on a log axis. All three cases are synthetic inputs.

Sources: scripts/make_figure.py, outputs/reactor_results.csv, inputs/cases.csv

### Reaction orders

Starting from 1 mol/L over 500 seconds, the first-order case uses up about 99.3% of the reactant, leaving 0.00676 mol/L. The second-order case, with the same rate coefficient of 0.01, leaves 0.167 mol/L. The zero-order case uses a smaller rate coefficient of 0.001 and leaves 0.500 mol/L, so its final value does not compare directly with the other two.

Each run saves 100 evenly spaced time points to `outputs/reactor_results.csv` and the `results` sheet of `outputs/reactor_results.xlsx`.

[Full analysis](docs/kinetics-model.md)

Sources: reactor.py, inputs/cases.csv, outputs/summary.csv, outputs/reactor_results.csv

### Solver accuracy

Across all three 500-second runs, the largest difference between `solve_ivp` and the analytical solution at any of the 100 saved times was 8.30 × 10⁻⁴ mol/L, in the second-order case. The solver ran at SciPy's default tolerances (relative 10⁻³, absolute 10⁻⁶), so this size reflects that setting rather than a limit of the method. I did not test tighter tolerances.

I check every saved time because the largest error can come earlier in the run, not only at 500 seconds. In the zero-order run, the 1.11 × 10⁻¹⁶ mol/L error equals the spacing between adjacent double-precision numbers between 0.5 and 1, so it sits at the rounding level of the computer's arithmetic.

| Reaction order | Final concentration (mol/L) | Maximum absolute error (mol/L) |
|---|---:|---:|
| Zero | 0.500 | 1.11 × 10⁻¹⁶ |
| First | 0.00676 | 3.57 × 10⁻⁴ |
| Second | 0.167 | 8.30 × 10⁻⁴ |

> [!IMPORTANT]
> The code reports the maximum absolute error without applying a pass or fail threshold. Whether 8.30 × 10⁻⁴ mol/L is small enough depends on the intended use and is left to the user.

> [!WARNING]
> The solver clips negative numerical concentrations to zero inside the rate function and in the output array. Behavior near complete depletion needs a separate check before extending the model.

[Full analysis](docs/solver-checks.md)

Sources: validation.py, outputs/summary.csv, outputs/reactor_results.csv

## Limits

- Single reactant and fixed rate coefficient: each case has one reactant and a constant `k`. A reaction that heats the vessel and changes its own rate would need a temperature balance and temperature-dependent kinetics.
- No measured reactor data: all comparisons use exact equations as references, with no experimental concentration measurements.
- Negative concentration clipping: negative numerical concentrations are clipped to zero, so behavior near depletion needs a separate check before extending the model.
- No built-in pass threshold: the code reports the maximum absolute error and leaves the choice of an acceptable tolerance to the user.
- Supported orders only: the analytical check supports reaction orders 0, 1, or 2 and raises an error for any other value.

## Usage

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

To redraw the figure from the saved results, run `python3 scripts/make_figure.py`.

The output files are:

```text
outputs/reactor_results.csv
outputs/summary.csv
outputs/reactor_results.xlsx
```

The Excel file has a `results` sheet and a `summary` sheet.

CSV is the default input. To use Excel, change `INPUT_FILE` in `main.py` to:

```python
INPUT_FILE = "inputs/cases.xlsx"
```

Code layout:

- [main.py](main.py): loads the input table, loops over cases, and writes CSV and Excel outputs.
- [reactor.py](reactor.py): numerical integration with SciPy's `solve_ivp` and conversion calculation.
- [validation.py](validation.py): exact analytical formulas for orders 0, 1, and 2 and maximum error check.
- [io_utils.py](io_utils.py): CSV and Excel reading and formatted output writing.
- [inputs/cases.csv](inputs/cases.csv) and `inputs/cases.xlsx`: three sample input cases.
- [outputs/summary.csv](outputs/summary.csv), [outputs/reactor_results.csv](outputs/reactor_results.csv), and `outputs/reactor_results.xlsx`: saved outputs for the sample cases.

## Terms

- Analytical solution: exact formula for the concentration over time.
- Conversion: fraction of starting reactant used up.
- Rate coefficient k: constant that sets how fast the reaction runs.
- Reaction order: how strongly the rate depends on concentration (0, 1 or 2 here).
- solve_ivp: SciPy's solver for differential equations.

## References

- [Engineering case study](https://mehnajjimy.com/projects/batch-reactor-simulator/)
- [Sample cases](inputs/cases.csv)
- [Validation summary](outputs/summary.csv)
- [Concentration and conversion histories](outputs/reactor_results.csv)
- Detail pages: [kinetics model](docs/kinetics-model.md), [solver checks](docs/solver-checks.md)
