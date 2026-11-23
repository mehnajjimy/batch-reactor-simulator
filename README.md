# Batch Reactor Simulator

In the first-order example, a batch starts with 1 mol/L of reactant. After 500 seconds the numerical solver leaves 0.00676 mol/L, about 99.3% conversion. This reaction has an exact solution, so the code can check the whole concentration curve, including the steps between the start and finish.

The Python solver integrates the rate equation for a single reactant with zero-, first- or second-order kinetics. Reaction order determines how the rate changes as reactant is used up. For zero order the rate stays constant until depletion. For first order it falls in proportion to the concentration. For second order it falls in proportion to concentration squared.

See the [engineering case study](https://mehnajjimy.com/projects/batch-reactor-simulator/),
[sample cases](inputs/cases.csv), [validation summary](outputs/summary.csv), and
[concentration and conversion histories](outputs/reactor_results.csv).

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Results

For each saved time, the program subtracts the exact concentration from SciPy’s numerical answer. The table reports the largest absolute difference anywhere in the 500-second case.

| Reaction order | Final concentration (mol/L) | Maximum absolute error (mol/L) |
|---|---:|---:|
| Zero | 0.500 | 1.11 × 10⁻¹⁶ |
| First | 0.00676 | 3.57 × 10⁻⁴ |
| Second | 0.167 | 8.30 × 10⁻⁴ |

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

Each case assumes a constant rate coefficient. Agreement with the exact solution tests how the program solves that equation. Choosing a rate law for a real reaction would also require concentration measurements. The code reports the error and leaves the choice of an acceptable tolerance to the user.
