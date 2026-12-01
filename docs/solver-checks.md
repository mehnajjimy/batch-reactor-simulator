# Solver checks

Across all three supplied 500-second runs, the largest difference between SciPy's numerical solver and the exact concentration formula was 0.000830 mol/L (`8.30 × 10⁻⁴` mol/L), occurring in the second-order case. That size reflects SciPy's default tolerances (relative 10⁻³, absolute 10⁻⁶), which I left unchanged. Checking all 100 saved times catches errors in the middle of a run that a final-point check would miss. Back to [README](../README.md).

## What is checked

Each of the three supported reaction orders (`0`, `1`, or `2`) has an exact formula for concentration over time (an analytical solution). For every saved time point in a run, [main.py](../main.py) compares the concentration from SciPy's `solve_ivp` solver against that exact formula.

Checking only the end of a run can hide an error earlier along the curve. In the first-order example, concentration falls from 1 mol/L to 0.00676 mol/L (about 99.3% consumed), so an error earlier in the 500-second window can be larger than the error left at 500 seconds.

## Method

I implemented the exact formulas and error check in [validation.py](../validation.py):

- Zero order (`order == 0`): `np.maximum(c0 - k * time, 0)`
- First order (`order == 1`): `c0 * np.exp(-k * time)`
- Second order (`order == 2`): `c0 / (1 + k * c0 * time)`

Any other reaction order raises a `ValueError`. For each case, `validation_error` takes `np.max(np.abs(numerical - analytical))` across all 100 saved time points and writes that single number to `outputs/summary.csv`, while `outputs/reactor_results.csv` saves both concentrations side by side at every time point.

## Saved errors

The table below gives the exact unrounded maximum absolute errors saved in `outputs/summary.csv`, beside the rounded summary figures reported in the README and portfolio page.

| `case_id` | `reaction_order` | Rounded max error (mol/L) | Exact `max_validation_error_mol_L` |
|---|---:|---:|---:|
| `zero_order` | 0 | 1.11 × 10⁻¹⁶ | 1.1102230246251565e-16 |
| `first_order` | 1 | 3.57 × 10⁻⁴ | 0.0003570257140181887 |
| `second_order` | 2 | 8.30 × 10⁻⁴ | 0.000829911841416231 |

The zero-order error, `1.11 × 10⁻¹⁶` mol/L, equals the spacing between adjacent double-precision floating-point numbers between 0.5 and 1. That means the zero-order numerical answer sits at the rounding limit of the computer's arithmetic.

## What this does not show

The code prints and saves `max_validation_error_mol_L` without applying a pass or fail cutoff. Whether `8.30 × 10⁻⁴` mol/L is small enough depends on how the curve will be used, and `solve_ivp` runs with SciPy's default tolerances here (relative 10⁻³, absolute 10⁻⁶). I did not test tighter tolerances.

Matching the exact solution checks how well the numerical solver integrates the chosen equation. Choosing a rate law for a real chemical reaction still requires measured reactor concentrations.

Sources: validation.py, main.py, outputs/summary.csv, outputs/reactor_results.csv
