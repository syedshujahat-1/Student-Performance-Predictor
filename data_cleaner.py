import numpy as np
import pandas as pd

from student import Student

# Column name -> maximum possible value
MAXIMUM = {"Classes_Attended": 32, "Quiz": 20, "Assignment": 20, "Midterm": 30}
# Raw column -> percentage column
PERCENT = {"Classes_Attended": "Attendance_%", "Quiz": "Quiz_%",
           "Assignment": "Assignment_%", "Midterm": "Midterm_%"}


class DataCleaner:
    """Checks the data, fills missing marks and calculates percentages."""

    def clean(self, data):
        df = data.copy()
        df.columns = df.columns.str.strip()

        missing = [c for c in ["Student_ID", "Name", *MAXIMUM] if c not in df.columns]
        if missing:
            raise ValueError("Missing columns: " + ", ".join(missing))

        df = df.drop_duplicates().reset_index(drop=True)  # remove repeated rows
        reason = pd.Series("", index=df.index)            # why a row is rejected
        note = pd.Series("", index=df.index)              # what was filled

        ids = pd.to_numeric(df["Student_ID"], errors="coerce")
        reason[ids.isna() | (ids <= 0) | (ids % 1 != 0)] += "bad Student_ID; "
        reason[ids.notna() & ids.duplicated(keep=False)] += "same ID, different data; "

        for col, top in MAXIMUM.items():
            number = pd.to_numeric(df[col], errors="coerce")
            wrong = df[col].notna() & (number.isna() | (number < 0) | (number > top))
            reason[wrong] += f"invalid {col}; "
            df[col] = number

        for col in MAXIMUM:
            empty = df[col].isna() & (reason == "")
            median = df.loc[reason == "", col].median()
            if pd.isna(median):
                reason[empty] += f"no {col} value; "
            else:
                df.loc[empty, col] = median
                note[empty] += f"{col} filled with median; "

        rejected = data.drop_duplicates().reset_index(drop=True)[reason != ""].copy()
        rejected["Problem"] = reason[reason != ""]

        good = df[reason == ""].copy()
        good["Student_ID"] = ids[reason == ""].astype(int)
        good["Name"] = good["Name"].fillna("Unknown")
        for col, new in PERCENT.items():
            good[new] = np.round(good[col].to_numpy(dtype=float) / MAXIMUM[col] * 100, 1)
        good["Note"] = note[reason == ""]
        return good.reset_index(drop=True), rejected

    def to_student(self, row):
        return Student(row["Student_ID"], row["Name"], row["Attendance_%"],
                       row["Quiz_%"], row["Assignment_%"], row["Midterm_%"])
