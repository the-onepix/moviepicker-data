import os, requests, json, subprocess
from datetime import datetime

API_KEY = os.getenv("KINOPOISK_API_KEY", "0BGZWKS-F2X4XTZ-NM8J31Z-HHEKVKN")
OUTPUT_FILE = "movies.json"
MOVIE_COUNT = 5000
API_URL = "https://api.kinopoisk.dev/v1.4/movie"
HEADERS = {"X-API-KEY": API_KEY}

def fetch_movies(count=1000):
    movies, page, per_page = [], 1, 100
    while len(movies) < count:
        params = {
            "limit": per_page, "page": page,
            "selectFields": "id,name,year,description,poster,rating,genres,countries",
            "sortField": "rating.kp", "sortType": -1, "type": "movie", "rating.kp": "5-10"
        }
        r = requests.get(API_URL, headers=HEADERS, params=params)
        if r.status_code != 200: break
        data = r.json().get("docs", [])
        if not data: break
        for m in data:
            if not m.get("name") or not m.get("poster"): continue
            movies.append({
                "title": m["name"], "year": m.get("year"),
                "rating": m.get("rating", {}).get("kp"),
                "genres": [g["name"] for g in m.get("genres", [])],
                "countries": [c["name"] for c in m.get("countries", [])],
                "description": m.get("description", ""), "poster": m.get("poster", {}).get("url", "")
            })
        page += 1
        if len(data) < per_page: break
    return movies[:count]

def save_and_push(data):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    subprocess.run(["git", "add", OUTPUT_FILE])
    subprocess.run(["git", "commit", "-m", f"update {datetime.now().isoformat()}"])
    subprocess.run(["git", "push", "origin", "main"])

if __name__ == "__main__":
    data = fetch_movies(MOVIE_COUNT)
    save_and_push(data)
