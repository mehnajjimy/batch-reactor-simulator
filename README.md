# Batch Reactor Simulator

I built a Python batch reactor simulator for zero-, first-, and second-order kinetics. It integrates concentration over time with SciPy and compares each sampled point with the corresponding closed-form solution.

Across the three supplied 500-second cases, the largest absolute concentration error was 8.3 × 10⁻⁴ mol/L. The outputs include concentration and conversion histories, per-case maximum errors, and a workbook.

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

The files save inside this project's `outputs` folder:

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

Short comments beside the Python code explain what each block does.
