import pandas as pd
import numpy as np


df = pd.read_csv("dataset7.csv", sep=";", dtype=str)

expected_cols = ["NIM", "TUGAS1", "TUGAS2", "QUIZ1", "QUIZ2", "UTS", "UAS"]
df.columns = expected_cols[:len(df.columns)]

letter_map = {
    "B": 8, "T": 7, "S": 5, "E": 3
}

def to_number(val, default_if_empty=None):
    """
    Ubah string ke angka.
    - "", None -> default_if_empty
    - huruf -> konversi ke angka terdekat
    - angka tapi ada spasi -> bersihkan
    """
    if pd.isna(val):
        return default_if_empty
    val = str(val).strip()

    if val == "":
        return default_if_empty

    # apbila nim berisi huruf
    if val.isalpha():
        val = val.upper()
        return letter_map.get(val, default_if_empty)

    # apabila nim berisi huruf dan angka
    try:
        return float(val)
    except ValueError:
       
        return default_if_empty


def fix_nim(nim_str, target_len=10):
    """
    - jika NIM kurang digit -> tambahkan nol di belakang
    - jika NIM kelebihan digit -> potong dari kanan
    - jika NIM berisi huruf -> buang hurufnya dulu
    """
    if pd.isna(nim_str):
        return None
    nim_str = str(nim_str).strip()

    # buang non-digit
    nim_str = "".join(ch for ch in nim_str if ch.isdigit())

    if len(nim_str) < target_len:
        nim_str = nim_str + ("0" * (target_len - len(nim_str)))
    elif len(nim_str) > target_len:
        nim_str = nim_str[:target_len]

    return nim_str or None


def is_probably_nim(val):
    """cek apakah val ini harusnya NIM (isinya mostly digit dan panjangnya 8-12)"""
    if pd.isna(val):
        return False
    s = str(val).strip()
    digits = "".join(ch for ch in s if ch.isdigit())
    return (len(digits) >= 8) and (len(digits) <= 12)

clean_rows = []
for _, row in df.iterrows():
    row = row.to_dict()


    current_nim = row.get("NIM")
    if not is_probably_nim(current_nim):
       
        for score_col in ["TUGAS1", "TUGAS2", "QUIZ1", "QUIZ2", "UTS", "UAS"]:
            candidate = row.get(score_col)
            if is_probably_nim(candidate):
                
                tmp = row["NIM"]
                row["NIM"] = candidate
                row[score_col] = tmp
                break

    # untu memperbaiki NIM
    row["NIM"] = fix_nim(row.get("NIM"), target_len=10)

    for col in ["TUGAS1", "TUGAS2", "QUIZ1", "QUIZ2", "UTS", "UAS"]:
        row[col] = to_number(row.get(col), default_if_empty=50)  # kolom kosong diisi aangka 50

        if row[col] is not None:
            if row[col] > 100:
                row[col] = 80
            elif row[col] < 0:
                row[col] = 20

    clean_rows.append(row)

clean_df = pd.DataFrame(clean_rows, columns=expected_cols)

clean_df = clean_df.drop_duplicates(subset=["NIM"]).reset_index(drop=True)

for col in ["TUGAS1", "TUGAS2", "QUIZ1", "QUIZ2", "UTS", "UAS"]:
    clean_df[col] = clean_df[col].astype(int)

#menyimpan file 
import os

base_name = "dataset7_fixed"
ext = ".csv"
filename = base_name + ext
counter = 1

while os.path.exists(filename):
    filename = f"{base_name}{counter}{ext}"
    counter += 1

clean_df.to_csv(filename, index=False)
print(f"Selesai. File disimpan sebagai {filename}") 
