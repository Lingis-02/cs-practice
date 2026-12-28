import csv
import numpy as np

def load_arrays(path):
    ratings, runtimes, years = [], [], []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["average_rating"] and row["runtime_minutes"]:
                ratings.append(float(row["average_rating"]))
                runtimes.append(float(row["runtime_minutes"]))
                years.append(int(row["year"]))
    return np.array(ratings), np.array(runtimes), np.array(years)

ratings, runtimes, years = load_arrays("data/source.csv")
print("shape:", ratings.shape)
print("mean, max:", ratings.mean(), ratings.max())
above = ratings[ratings > ratings.mean()]
print("выше среднего:", len(above))

table = np.column_stack((ratings, runtimes))
print("table shape:", table.shape)
print("первые 3 строки, 2 столбца:\n", table[:3, :2])
