#!/usr/bin/env python3

import pandas as pd
from tqdm import tqdm
import glob
import os
import re


def main():
    files = [
        f
        for f in glob.glob("./Keystrokes/files/*.txt")
        if re.match(r"^\d+_keystrokes\.txt$", os.path.basename(f))
    ]

    print(f"Znaleziono {len(files):,} plików")

    all_dfs = []
    failed = []
    for path in tqdm(files):
        try:
            df = pd.read_csv(
                path,
                sep="\t",
                encoding="latin-1",
                on_bad_lines="skip",
                quoting=3,
                low_memory=False,
                dtype=str,
            )
            all_dfs.append(df)
        except Exception as e:
            failed.append((str(path), str(e)))
            tqdm.write(f"error: {path}\n  {e}")

    print(f"Wczytano: {len(all_dfs)}, błędów: {len(failed)}")

    if failed:
        print("Problematyczne pliki:")
        for path, err in failed:
            print(f"{path}: {err}")

    if all_dfs:
        print("Łączę dataframes...")
        combined = pd.concat(all_dfs, ignore_index=True)
        print(f"Łącznie wierszy: {len(combined):,}")
        print(f"Kolumny: {list(combined.columns)}")
        combined.to_parquet(
            "output.parquet", engine="pyarrow", compression="snappy", index=False
        )


if __name__ == "__main__":
    main()
