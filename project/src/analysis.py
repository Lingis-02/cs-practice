import csv
from collections import defaultdict

def load_movies(path):
    movies = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            movies.append(row)
    return movies

def count_rows(movies):
    return len(movies)

def average_rating(movies):
    ratings = [float(m["average_rating"]) for m in movies if m["average_rating"]]
    return sum(ratings) / len(ratings)

def top_genre_by_rating(movies):
    genre_ratings = defaultdict(list)
    for m in movies:
        if not m["genres"]:
            continue
        for g in m["genres"].split(","):
            g = g.strip()
            if g:
                genre_ratings[g].append(float(m["average_rating"]))
    genre_avg = {g: sum(v)/len(v) for g, v in genre_ratings.items()}
    return max(genre_avg, key=genre_avg.get), genre_avg

def average_rating_by_year(movies):
    year_ratings = defaultdict(list)
    for m in movies:
        if m["year"] and m["average_rating"]:
            year_ratings[int(m["year"])].append(float(m["average_rating"]))
    return {y: sum(v)/len(v) for y, v in sorted(year_ratings.items())}

def compare_two_genres(movies, genre_a="Drama", genre_b="Comedy"):
    def avg_for(genre):
        vals = [float(m["average_rating"]) for m in movies
                if m["genres"] and genre in [g.strip() for g in m["genres"].split(",")]]
        return sum(vals)/len(vals) if vals else 0
    return genre_a, avg_for(genre_a), genre_b, avg_for(genre_b)

def rating_per_minute(movies):
    values = []
    for m in movies:
        if m["runtime_minutes"] and m["average_rating"]:
            rt = float(m["runtime_minutes"])
            if rt > 0:
                values.append(float(m["average_rating"]) / rt)
    return sum(values)/len(values) if values else 0

def main():
    movies = load_movies("data/source.csv")
    lines = []
    lines.append(f"Строк в файле: {count_rows(movies)}")
    lines.append(f"Средний рейтинг: {average_rating(movies):.2f}")
    top_g, genre_avg = top_genre_by_rating(movies)
    lines.append(f"Жанр с самым высоким средним рейтингом: {top_g} ({genre_avg[top_g]:.2f})")
    by_year = average_rating_by_year(movies)
    lines.append(f"Средний рейтинг в 1990: {by_year.get(1990, 0):.2f}")
    lines.append(f"Средний рейтинг в 2020: {by_year.get(2020, 0):.2f}")
    ga, va, gb, vb = compare_two_genres(movies)
    lines.append(f"{ga}: {va:.2f} vs {gb}: {vb:.2f}")
    lines.append(f"Средний рейтинг на минуту: {rating_per_minute(movies):.4f}")

    text = "\n".join(lines)
    print(text)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()