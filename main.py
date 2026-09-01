import pandas as pd

from io_utils import read_cases, save_results
from reactor import run_reactor
from validation import analytical_solution, validation_error


# Change .csv to .xlsx here when you want to use the Excel input.
INPUT_FILE = "inputs/cases.csv"

# Read every input row.
cases = read_cases(INPUT_FILE)

# Detailed results get one row per time. Summary results get one row per case.
all_results = []
summary_results = []

# Each input row is one separate reactor case.
for _, row in cases.iterrows():

    # Reaction order must be a whole number: 0, 1, or 2.
    order = int(row["reaction_order"])

    # Run the numerical reactor model for this case.
    time, concentration, conversion = run_reactor(
        row["initial_concentration_mol_L"],
        row["rate_constant"],
        order,
        row["final_time_s"],
        int(row["steps"]),
    )

    # Calculate the exact answer at the same times and compare the two answers.
    analytical = analytical_solution(
        row["initial_concentration_mol_L"],
        row["rate_constant"],
        order,
        time,
    )
    error = validation_error(concentration, analytical)

    # Save one detailed result row for every reported time.
    for index in range(len(time)):
        all_results.append(
            {
                "case_id": row["case_id"],
                "time_s": time[index],
                "concentration_mol_L": concentration[index],
                "conversion": conversion[index],
                "analytical_concentration_mol_L": analytical[index],
            }
        )

    # Save one short summary row for this case. [-1] means the final value.
    summary_results.append(
        {
            "case_id": row["case_id"],
            "reaction_order": order,
            "final_concentration_mol_L": concentration[-1],
            "final_conversion": conversion[-1],
            "max_validation_error_mol_L": error,
        }
    )

# Turn both lists into tables and save all CSV and Excel output files.
save_results(
    pd.DataFrame(all_results),
    pd.DataFrame(summary_results),
)

# Confirm that the program reached the end without an error.
print("simulation complete")
print("results saved in outputs/")
