import csv

def load_movies(path):
    movies = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies.append(row)
    return movies

if __name__ == "__main__":
    data = load_movies("data/source.csv")
    print(f"Строк прочитано: {len(data)}")
    print(f"Ключи: {list(data[0].keys())}")