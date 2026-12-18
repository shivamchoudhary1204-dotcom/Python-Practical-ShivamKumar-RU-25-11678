# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 4
# Question No : 4.3
# Title       : NumPy Sales Matrix Analyzer
# ===============================================================
"""Simulates 30 days of daily sales for 4 stores as a 1D array of 120 values,
reshapes it to (30, 4) and (3, 10, 4), and demonstrates statistics, slicing,
boolean indexing, broadcasting and masked-median imputation."""

import os

import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STORES = ["Mumbai", "Delhi", "Pune", "Raipur"]


def main():
    rng = np.random.default_rng(2026)
    flat = rng.uniform(20000, 90000, 120).round(2)          # 1D array of 120 random values
    data = flat.reshape(30, 4)                              # days x stores
    weekly = flat.reshape(3, 10, 4)                         # three 10-day periods x days x stores
    print(f"1D array shape : {flat.shape}")
    print(f"Daily matrix   : {data.shape}  (30 days x 4 stores)")
    print(f"Period view    : {weekly.shape}  (3 ten-day periods x 10 days x 4 stores)")

    # ---- statistics ----
    print("\n=== COLUMN-WISE (per store) ===")
    print(f"{'Store':<8}{'Sum':>14}{'Mean':>12}{'Std':>12}{'Best day':>10}")
    for j, store in enumerate(STORES):
        col = data[:, j]
        print(f"{store:<8}{col.sum():>14,.2f}{col.mean():>12,.2f}{col.std():>12,.2f}{col.argmax() + 1:>10}")
    print("\n=== ROW-WISE (per day, first 5 days) ===")
    print(f"{'Day':<5}{'Total':>14}{'Mean':>12}{'Std':>12}{'Best store':>12}")
    for i in range(5):
        row = data[i]
        print(f"{i + 1:<5}{row.sum():>14,.2f}{row.mean():>12,.2f}{row.std():>12,.2f}{STORES[row.argmax()]:>12}")
    print(f"\nBest overall day   : day {data.sum(axis=1).argmax() + 1}")
    print(f"Best overall store : {STORES[data.sum(axis=0).argmax()]}")

    # ---- slicing ----
    print("\n=== SLICES ===")
    print("First 3 days, all stores:\n", data[:3])
    print("Last 2 days, stores 1 and 3:\n", data[-2:, [0, 2]])
    print("Every 7th day, Pune only:", data[6::7, 2])
    print("Period-wise mean per store (weekly view, mean over days):")
    print(weekly.mean(axis=1).round(2))

    # ---- outliers via boolean indexing ----
    p90 = np.percentile(data, 90)
    mask = data > p90
    print(f"\n=== OUTLIERS (> 90th percentile = {p90:,.2f}) ===")
    print(f"Count: {mask.sum()}")
    for day, store in np.argwhere(mask):
        print(f"  Day {day + 1:>2}, {STORES[store]:<7}: {data[day, store]:,.2f}")

    # ---- broadcasting ----
    share_of_day = data / data.sum(axis=1, keepdims=True) * 100       # (30,4) / (30,1)
    share_of_store = data / data.sum(axis=0) * 100                    # (30,4) / (4,)
    tax_rates = np.array([0.18, 0.12, 0.05, 0.08])                    # one rate per store
    after_tax = data * (1 - tax_rates)                                # (30,4) * (4,)
    print("\n=== BROADCASTING ===")
    print("Day-1 percentage share per store :", share_of_day[0].round(2))
    print("Day-1 share of store's 30-day sum:", share_of_store[0].round(3))
    print("Store tax rates                  :", tax_rates)
    print("Day-1 after-tax sales            :", after_tax[0].round(2))

    # ---- invalid values -> masked medians ----
    dirty = data.copy()
    dirty[2, 0] = -1
    dirty[9, 1] = np.nan
    dirty[17, 3] = -500
    dirty[25, 2] = np.nan
    invalid = np.isnan(dirty) | (dirty < 0)
    masked = np.ma.masked_where(invalid, dirty)
    medians = np.asarray(np.ma.median(masked, axis=0))                # per-store median of VALID values
    cleaned = np.where(invalid, medians, dirty)                       # broadcast medians over rows
    print("\n=== INVALID VALUE REPLACEMENT ===")
    print(f"Invalid entries found: {invalid.sum()}")
    print("Per-store masked medians:", medians.round(2))
    for day, store in np.argwhere(invalid):
        print(f"  Day {day + 1:>2}, {STORES[store]:<7}: {dirty[day, store]} -> {cleaned[day, store]:,.2f}")
    print("Any invalid left?", bool((np.isnan(cleaned) | (cleaned < 0)).any()))

    out_file = os.path.join(BASE_DIR, "sales_matrix.csv")
    np.savetxt(out_file, cleaned, delimiter=",", fmt="%.2f", header=",".join(STORES), comments="")
    print(f"\nCleaned matrix saved to {out_file}")


if __name__ == "__main__":
    main()
