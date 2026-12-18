# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 5
# Question No : 5.2
# Title       : Multi-Chart Student Performance Report
# ===============================================================
"""Builds a 24-student DataFrame over 5 subjects, computes subject averages,
totals, percentages and grades, and saves 3 high-DPI charts:
bar_chart.png, grade_pie.png and percentage_histogram.png."""

import os

import matplotlib
matplotlib.use("Agg")          # save charts without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Programming"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
GRADE_COLORS = {"A": "#2e8b57", "B": "#4682b4", "C": "#f0ad4e", "D": "#ff8c00", "F": "#d9534f"}
DPI = 300


def letter_grade(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def build_dataframe():
    rng = np.random.default_rng(11)
    names = ["Aarav", "Diya", "Rohan", "Sneha", "Karan", "Ishita", "Vivek", "Meera", "Arjun", "Pooja",
             "Manish", "Tanvi", "Rahul", "Priya", "Amit", "Neha", "Sourav", "Ankit", "Sana", "Kabir",
             "Riya", "Yash", "Nisha", "Dev"]
    ability = rng.normal(66, 20, size=(len(names), 1))          # per-student ability
    noise = rng.normal(0, 7, size=(len(names), len(SUBJECTS)))
    marks = np.clip(ability + noise, 15, 100).round().astype(int)
    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Name", names)
    df.insert(0, "Roll", range(1, len(names) + 1))
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (100 * len(SUBJECTS)) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(letter_grade)
    return df


def bar_chart(df):
    avg = df[SUBJECTS].mean()
    high = df[SUBJECTS].max()
    low = df[SUBJECTS].min()
    x = np.arange(len(SUBJECTS))
    width = 0.26
    fig, ax = plt.subplots(figsize=(11, 6))
    groups = [("Average", avg, "#4682b4"), ("Highest", high, "#2e8b57"), ("Lowest", low, "#d9534f")]
    for k, (label, series, color) in enumerate(groups):
        bars = ax.bar(x + (k - 1) * width, series, width, label=label, color=color, edgecolor="black")
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1, f"{bar.get_height():.1f}",
                    ha="center", fontsize=8)
    ax.set_xticks(x)
    ax.set_xticklabels(SUBJECTS)
    ax.set_ylim(0, 115)
    ax.set_xlabel("Subject")
    ax.set_ylabel("Marks")
    ax.set_title("Subject-wise Average, Highest and Lowest Marks", fontsize=15, fontweight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    path = os.path.join(BASE_DIR, "bar_chart.png")
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    return path


def pie_chart(df):
    counts = df["Grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)
    counts = counts[counts > 0]
    explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]     # explode the largest slice
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(counts, labels=[f"Grade {g}" for g in counts.index], explode=explode,
           colors=[GRADE_COLORS[g] for g in counts.index], autopct=lambda p: f"{p:.1f}%\n({round(p * counts.sum() / 100)})",
           startangle=90, shadow=True, wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    ax.set_title("Grade Distribution", fontsize=15, fontweight="bold")
    ax.legend(title="Grades", loc="upper left", bbox_to_anchor=(0.92, 1.0), labels=[f"{g}: {c} students" for g, c in counts.items()])
    fig.tight_layout()
    path = os.path.join(BASE_DIR, "grade_pie.png")
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    return path


def histogram(df):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(df["Percentage"], bins=8, color="#4682b4", edgecolor="white", label="Students")
    mean = df["Percentage"].mean()
    ax.axvline(mean, color="#d9534f", linestyle="--", linewidth=2, label=f"Mean = {mean:.2f}%")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    path = os.path.join(BASE_DIR, "percentage_histogram.png")
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    return path


def main():
    pd.set_option("display.width", 130)
    pd.set_option("display.max_columns", 20)
    df = build_dataframe()
    print("=== STUDENT DATA ===")
    print(df.to_string(index=False))
    print("\n=== SUBJECT AVERAGES ===")
    print(df[SUBJECTS].mean().round(2).to_string())
    print("\n=== GRADE COUNTS ===")
    print(df["Grade"].value_counts().reindex(GRADE_ORDER, fill_value=0).to_string())
    top = df.loc[df["Total"].idxmax()]
    print(f"\nTopper: {top['Name']} with {top['Total']} marks ({top['Percentage']}%)")

    csv_path = os.path.join(BASE_DIR, "student_performance.csv")
    df.to_csv(csv_path, index=False)
    print(f"\nSaved: {csv_path}")
    for path in (bar_chart(df), pie_chart(df), histogram(df)):
        print(f"Saved: {path}")


if __name__ == "__main__":
    main()
