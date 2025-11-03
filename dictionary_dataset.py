import pandas as pd
import numpy as np

def load_dataset_to_dict(path="dataset7_fixed.csv"):
    df = pd.read_csv(path)
    # ubah dict: {nama_kolom: list_of_values}
    data_dict = {col: df[col].tolist() for col in df.columns}
    return data_dict

def mean_from_dict(data_dict, key):
    vals = np.array(data_dict[key], dtype=float)
    return float(np.nanmean(vals))

def median_from_dict(data_dict, key):
    vals = np.array(data_dict[key], dtype=float)
    return float(np.nanmedian(vals))

def max_from_dict(data_dict, key):
    vals = np.array(data_dict[key], dtype=float)
    return float(np.nanmax(vals))

def min_from_dict(data_dict, key):
    vals = np.array(data_dict[key], dtype=float)
    return float(np.nanmin(vals))

def stats_report(data_dict):
    report = {}
    for key in data_dict:
        if key == "NIM":
            continue
        report[key] = {
            "mean": mean_from_dict(data_dict, key),
            "median": median_from_dict(data_dict, key),
            "min": min_from_dict(data_dict, key),
            "max": max_from_dict(data_dict, key),
            "count": len(data_dict[key]),
        }
    return report

if __name__ == "__main__":
    data_dict = load_dataset_to_dict()
    report = stats_report(data_dict)
    for col, stat in report.items():
        print(f"--- {col} ---")
        for k, v in stat.items():
            print(f"{k:6s}: {v}")




