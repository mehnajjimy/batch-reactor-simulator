# Batch Reactor Simulator

This program reads reactor cases, calculates concentration and conversion over
time, checks the numerical answer, and saves the results.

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
