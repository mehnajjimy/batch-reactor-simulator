from pathlib import Path

import pandas as pd
from openpyxl.utils import get_column_letter


def read_cases(path):
    """Read cases from a CSV or Excel file."""

    # Choose the correct pandas reader from the filename ending.
    if path.endswith(".csv"):
        return pd.read_csv(path)
    if path.endswith(".xlsx"):
        return pd.read_excel(path)

    # Stop with a clear message if an unsupported file is supplied.
    raise ValueError("input file must be .csv or .xlsx")


def format_sheet(worksheet, data):
    """Make the Excel output easy to read."""

    # Keep the header visible while scrolling.
    worksheet.freeze_panes = "A2"

    # Set readable widths, but prevent extremely narrow or wide columns.
    for number, column in enumerate(data.columns, start=1):
        worksheet.column_dimensions[get_column_letter(number)].width = min(
            max(len(column) + 2, 14), 32
        )


def save_results(results, summary):
    """Save detailed and summary results as CSV and Excel."""

    # Create the output folder if this is the first run.
    Path("outputs").mkdir(exist_ok=True)

    # Save one detailed CSV and one short, one-row-per-case CSV.
    results.to_csv("outputs/reactor_results.csv", index=False)
    summary.to_csv("outputs/summary.csv", index=False)

    # Save both tables in one Excel workbook using separate sheets.
    with pd.ExcelWriter("outputs/reactor_results.xlsx", engine="openpyxl") as writer:
        results.to_excel(writer, sheet_name="results", index=False)
        summary.to_excel(writer, sheet_name="summary", index=False)
        format_sheet(writer.sheets["results"], results)
        format_sheet(writer.sheets["summary"], summary)
