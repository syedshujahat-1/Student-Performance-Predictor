"""Creates SYNTHETIC practice data. Final_Result does NOT come from our rules:
it comes from a simulated final exam score."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 200
ability = rng.normal(65, 17, n)


def score(maximum, spread):
    return np.clip(np.round((ability + rng.normal(0, spread, n)) * maximum / 100), 0, maximum).astype(int)


final = ability + rng.normal(0, 8, n)
df = pd.DataFrame({
    "Student_ID": np.arange(1, n + 1),
    "Name": [f"Student {i}" for i in range(1, n + 1)],
    "Classes_Attended": np.clip(score(32, 14) + 3, 0, 32),
    "Quiz": score(20, 10),
    "Assignment": score(20, 10),
    "Midterm": score(30, 9),
    "Final_Result": np.select([final < 45, final < 60], ["Likely Fail", "At Risk"], "Likely Pass"),
})
df.to_csv("data/students.csv", index=False)
