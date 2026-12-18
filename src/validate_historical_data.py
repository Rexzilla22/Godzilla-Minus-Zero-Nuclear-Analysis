
import pandas as pd
from pathlib import Path


def load_historical_data():
    """Load historical nuclear event data."""

    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "raw" / "historical_nuclear_events.csv"

    return pd.read_csv(file_path, sep=",", quotechar='"')

def validate_historical_data(dataset):
    """Check the structure and contents of the dataset."""

    required_columns = [
        "event",
        "location",
        "year",
        "explosive_yield_kt",
        "thermal_effects",
        "blast_effects",
        "radiation_effects",
        "source_author",
        "source_publication",
        "source_year",
        "uncertainty"
    ]

    if list(dataset.columns) != required_columns:
        print("ERROR: Incorrect CSV columns.")
        return False

    if dataset.empty:
        print("ERROR: Dataset is empty.")
        return False

    if dataset.isnull().any().any():
        print("ERROR: Missing values detected.")
        return False

    if dataset["event"].duplicated().any():
        print("ERROR: Duplicate events detected.")
        return False

    if not pd.to_numeric(
        dataset["explosive_yield_kt"], errors="coerce"
    ).notna().all():
        print("ERROR: Invalid explosive yield.")
        return False

    print("Historical dataset validation successful!")
    return True


if __name__ == "__main__":
    historical_data = load_historical_data()


    if validate_historical_data(historical_data):
        print("\nDataset preview:")
        print(historical_data[["event", "year", "explosive_yield_kt"]])
        print(f"\nTotal events: {len(historical_data)}")
