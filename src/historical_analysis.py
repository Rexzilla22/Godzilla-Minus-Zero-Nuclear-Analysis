
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def load_historical_data():
    """Load validated historical nuclear event data."""

    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "data" / "raw" / "historical_nuclear_events.csv"

    return pd.read_csv(file_path)


def calculate_energy(dataset):
    """Convert explosive yield from kilotons TNT to joules."""

    dataset["energy_joules"] = (
        dataset["explosive_yield_kt"] * 4.184e12
    )

    return dataset


def display_analysis(dataset):
    """Display basic statistical analysis."""

    print("\nHISTORICAL NUCLEAR EVENT ANALYSIS")
    print("=" * 40)

    print("\nExplosive yield (kilotons TNT):")
    print(dataset[["event", "explosive_yield_kt"]])

    print("\nStatistical summary:")
    print(dataset["explosive_yield_kt"].describe())

    print("\nEstimated energy (joules):")
    print(dataset[["event", "energy_joules"]])


def create_yield_chart(dataset, output_path):
    """Create a comparison chart of historical explosive yields."""

    plt.figure(figsize=(8, 5))

    plt.bar(
        dataset["event"],
        dataset["explosive_yield_kt"]
    )

    plt.title("Estimated Explosive Yield: Hiroshima and Nagasaki")
    plt.xlabel("Historical event")
    plt.ylabel("Explosive yield (kilotons TNT)")

    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.show()


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parent.parent

    historical_data = load_historical_data()

    historical_data = calculate_energy(historical_data)

    display_analysis(historical_data)

    figure_path = project_root / "results" / "figures" / "historical_yield_comparison.png"

    create_yield_chart(historical_data, figure_path)

    print("\nAnalysis completed successfully!")
