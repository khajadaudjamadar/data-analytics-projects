from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "patients.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_FILE, parse_dates=["admission_date", "discharge_date"])
    df["length_of_stay"] = (df["discharge_date"] - df["admission_date"]).dt.days
    df["month"] = df["admission_date"].dt.to_period("M").astype(str)
    return df


def print_summary(df: pd.DataFrame) -> None:
    print("HEALTHCARE DATA ANALYSIS")
    print("-" * 40)
    print(f"Total Patients           : {len(df)}")
    print(f"Total Billing Amount     : {df['bill_amount'].sum():.2f}")
    print(f"Average Bill Amount      : {df['bill_amount'].mean():.2f}")
    print(f"Average Length of Stay   : {df['length_of_stay'].mean():.2f} days")
    print()
    print("Admissions by Diagnosis")
    print(df["diagnosis"].value_counts())


def plot_diagnosis_counts(df: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    diagnosis_counts = df["diagnosis"].value_counts().reset_index()
    diagnosis_counts.columns = ["diagnosis", "count"]
    sns.barplot(data=diagnosis_counts, x="diagnosis", y="count", hue="diagnosis", palette="crest", legend=False)
    plt.title("Patient Count by Diagnosis")
    plt.xlabel("Diagnosis")
    plt.ylabel("Patients")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "diagnosis_counts.png", dpi=200)
    plt.close()


def plot_monthly_admissions(df: pd.DataFrame) -> None:
    monthly = df.groupby("month", as_index=False).size()
    monthly.columns = ["month", "admissions"]
    plt.figure(figsize=(8, 5))
    sns.lineplot(data=monthly, x="month", y="admissions", marker="o", linewidth=2.5, color="#0f766e")
    plt.title("Monthly Admissions Trend")
    plt.xlabel("Month")
    plt.ylabel("Admissions")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "monthly_admissions.png", dpi=200)
    plt.close()


def plot_doctor_load(df: pd.DataFrame) -> None:
    doctor_load = df["doctor_name"].value_counts().reset_index()
    doctor_load.columns = ["doctor_name", "patient_count"]
    plt.figure(figsize=(8, 5))
    sns.barplot(data=doctor_load, x="doctor_name", y="patient_count", hue="doctor_name", palette="flare", legend=False)
    plt.title("Doctor Workload")
    plt.xlabel("Doctor")
    plt.ylabel("Patients Treated")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "doctor_load.png", dpi=200)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    df = load_data()
    print_summary(df)
    plot_diagnosis_counts(df)
    plot_monthly_admissions(df)
    plot_doctor_load(df)
    print()
    print(f"Charts saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
