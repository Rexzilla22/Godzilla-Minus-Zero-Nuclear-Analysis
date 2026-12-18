
import pandas as pd
from pathlib import Path


def load_film_data():
    """Load film observation data."""

    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "raw" / "film_observations.csv"

    return pd.read_csv(file_path)


def validate_film_data(dataset):
    """Validate the structure and contents of film observations."""

    required_columns = [
        "scene_id",
        "film",
        "timestamp_start",
        "timestamp_end",
        "beam_duration_sec",
        "beam_width_px",
        "beam_length_px",
        "beam_area_px",
        "mean_red",
        "mean_green",
        "mean_blue",
        "mean_brightness",
        "affected_screen_area_pct",
        "destruction_type",
        "measurement_confidence",
        "notes"
    ]

    if list(dataset.columns) != required_columns:
        print("ERROR: Incorrect CSV columns.")
        return False

    if dataset.empty:
        print("ERROR: Film dataset contains no observations yet.")
        return False

    if dataset["scene_id"].duplicated().any():
        print("ERROR: Duplicate scene IDs detected.")
        return False

    numeric_columns = [
        "timestamp_start",
        "timestamp_end",
        "beam_duration_sec",
        "beam_width_px",
        "beam_length_px",
        "beam_area_px",
        "mean_red",
        "mean_green",
        "mean_blue",
        "mean_brightness",
        "affected_screen_area_pct"
    ]

    for column in numeric_columns:
        dataset[column] = pd.to_numeric(dataset[column], errors="coerce")

    if dataset[numeric_columns].isnull().any().any():
        print("ERROR: Missing or invalid numerical measurements.")
        return False

    if (dataset["timestamp_end"] < dataset["timestamp_start"]).any():
        print("ERROR: End timestamp precedes start timestamp.")
        return False

    if (dataset["beam_duration_sec"] < 0).any():
        print("ERROR: Negative beam duration detected.")
        return False

    if not dataset["measurement_confidence"].isin(
        ["high", "medium", "low"]
    ).all():
        print("ERROR: Invalid measurement confidence.")
        return False

    print("Film dataset validation successful!")
    print(f"Total observations: {len(dataset)}")

    return True


if __name__ == "__main__":
    film_data = load_film_data()
    validate_film_data(film_data)
