# Kinetics model

Starting from 1 mol/L of a single reactant across three 500-second runs, the numerical solver uses up between half and about 99.3% of the reactant, leaving 0.00676 mol/L in the first-order case (rounded from `outputs/summary.csv`). All three cases use a fixed rate coefficient and synthetic inputs. Back to [README](../README.md).

## Physical setup

A single chemical reactant sits inside a closed batch vessel and reacts over time with no material entering or leaving. The concentration drops according to the rate equation `dC/dt = -kCⁿ`, where `k` is the rate coefficient (a constant that sets how fast the reaction runs) and `n` is the reaction order (0, 1, or 2 here).

Reaction order sets how strongly the speed depends on how much reactant remains:

- Zero order (`n = 0`): the rate stays constant at `-k` until the reactant runs out.
- First order (`n = 1`): the rate falls in proportion to concentration, so halving the concentration halves the rate.
- Second order (`n = 2`): the rate falls in proportion to concentration squared, so halving the concentration leaves a quarter of the rate.

## Method

I implemented the numerical solver in [reactor.py](../reactor.py). For each row read from `inputs/cases.csv` or `inputs/cases.xlsx` by [io_utils.py](../io_utils.py), `run_reactor` builds `steps` evenly spaced time points from 0 to `final_time` using `np.linspace` and integrates `dC/dt = -kCⁿ` with SciPy's differential-equation solver (`solve_ivp`).

If `solve_ivp` reports a failure (`not solution.success`), the code raises a `RuntimeError` so it stops instead of writing a bad history. Inside the rate function and on the returned array, the code clips any negative concentration values to zero, then calculates conversion (the fraction of starting reactant used up) as `(c0 - concentration) / c0`.

## Saved case inputs and outputs

Each of the three supplied runs starts at 1.0 mol/L and runs for 500 seconds across 100 saved time points. The table below copies the exact input values from `inputs/cases.csv`.

| `case_id` | `initial_concentration_mol_L` | `rate_constant` | `reaction_order` | `final_time_s` | `steps` |
|---|---:|---:|---:|---:|---:|
| `first_order` | 1.0 | 0.01 | 1 | 500 | 100 |
| `second_order` | 1.0 | 0.01 | 2 | 500 | 100 |
| `zero_order` | 1.0 | 0.001 | 0 | 500 | 100 |

The table below lists the exact unrounded final concentrations and conversions saved in `outputs/summary.csv`.

| `case_id` | `reaction_order` | `final_concentration_mol_L` | `final_conversion` |
|---|---:|---:|---:|
| `first_order` | 1 | 0.006755606216310445 | 0.9932443937836896 |
| `second_order` | 2 | 0.16700910904470215 | 0.8329908909552979 |
| `zero_order` | 0 | 0.5 | 0.5 |

In the first-order case, leaving 0.00676 mol/L corresponds to about 99.3% conversion. The zero-order case uses a rate coefficient of 0.001 instead of 0.01, so its final value does not compare directly with the other two. Full 100-step histories for all three cases sit in `outputs/reactor_results.csv` and the `results` sheet of `outputs/reactor_results.xlsx`.

## What this does not show

Each case tracks one reactant with a fixed rate coefficient. A real reaction that releases or absorbs heat and changes its own rate would need an energy balance and a temperature-dependent rate coefficient.

Clipping negative numerical concentrations to zero keeps the output nonnegative, so behavior right near complete depletion needs a separate check before extending the code. None of the cases compare against measured reactor concentrations.

Sources: reactor.py, main.py, io_utils.py, inputs/cases.csv, outputs/summary.csv, outputs/reactor_results.csv
