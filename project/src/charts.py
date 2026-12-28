import csv
from collections import defaultdict
import matplotlib.pyplot as plt

def load_movies(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

movies = load_movies("data/source.csv")

year_ratings = defaultdict(list)
for m in movies:
    if m["year"] and m["average_rating"]:
        year_ratings[int(m["year"])].append(float(m["average_rating"]))
years = sorted(year_ratings)
avg_by_year = [sum(year_ratings[y])/len(year_ratings[y]) for y in years]

fig, ax = plt.subplots()
ax.plot(years, avg_by_year)
ax.set_title("Средний рейтинг IMDb по годам")
ax.set_xlabel("Год")
ax.set_ylabel("Средний рейтинг")
fig.savefig("charts/line_by_year.png", dpi=160, bbox_inches="tight")
plt.close(fig)

genre_ratings = defaultdict(list)
for m in movies:
    if m["genres"] and m["average_rating"]:
        for g in m["genres"].split(","):
            g = g.strip()
            if g:
                genre_ratings[g].append(float(m["average_rating"]))
genre_avg = {g: sum(v)/len(v) for g, v in genre_ratings.items()}
top10 = sorted(genre_avg.items(), key=lambda x: x[1], reverse=True)[:10]
cats = [x[0] for x in top10]
vals = [x[1] for x in top10]

fig, ax = plt.subplots()
ax.bar(cats, vals)
ax.set_title("Топ-10 жанров по среднему рейтингу")
ax.set_xlabel("Жанр")
ax.set_ylabel("Средний рейтинг")
ax.set_ylim(0, max(vals) * 1.1)
plt.xticks(rotation=45, ha="right")
fig.savefig("charts/bar_by_genre.png", dpi=160, bbox_inches="tight")
plt.close(fig)

ratings = [float(m["average_rating"]) for m in movies if m["average_rating"]]
fig, ax = plt.subplots()
ax.hist(ratings, bins=30, edgecolor="black")
ax.set_title("Распределение рейтингов IMDb")
ax.set_xlabel("Рейтинг")
ax.set_ylabel("Количество фильмов")
fig.savefig("charts/hist_ratings.png", dpi=160, bbox_inches="tight")
plt.close(fig)

pts = [(float(m["runtime_minutes"]), float(m["average_rating"]))
       for m in movies if m["runtime_minutes"] and m["average_rating"]]
xs = [p[0] for p in pts]
ys = [p[1] for p in pts]
fig, ax = plt.subplots()
ax.scatter(xs, ys, alpha=0.3, s=5)
ax.set_title("Длительность и рейтинг фильмов")
ax.set_xlabel("Длительность, мин")
ax.set_ylabel("Рейтинг")
fig.savefig("charts/scatter_runtime_rating.png", dpi=160, bbox_inches="tight")
plt.close(fig)
