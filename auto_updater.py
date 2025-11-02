#!/usr/bin/env python3
"""auto_updater.py
Fetches movie data (including posters) from kinopoisk.dev and updates local movies.json,
then (optionally) pushes to your GitHub repo 'the-onepix/moviepicker-data'.
IMPORTANT: Insert your Kinopoisk API key into API_KEY variable before running.
"""
import requests, time, json, argparse, os, subprocess, sys

API_KEY = "0BGZWKS-F2X4XTZ-NM8J31Z-HHEKVKN"  # <<< INSERT YOUR KEY HERE
API_BASE = 'https://api.kinopoisk.dev/v1.3/movie'  # endpoint used by kinopoisk.dev wrapper
HEADERS = {'X-API-KEY': API_KEY}

def fetch_movies(page=1, limit=100):
    params = {
        'page': page,
        'limit': limit
    }
    r = requests.get(API_BASE, headers=HEADERS, params=params, timeout=15)
    if r.status_code != 200:
        print('Error fetching page', page, 'status', r.status_code, r.text)
        return []
    data = r.json()
    docs = data.get('docs') or data.get('items') or data.get('data') or data
    return docs

def normalize_item(item):
    title = item.get('nameRu') or item.get('nameOriginal') or item.get('name') or item.get('enName') or item.get('nameEn') or ''
    year = item.get('year') or (item.get('releaseDate') or '')[:4]
    desc = item.get('description') or item.get('shortDescription') or item.get('synopsis') or ''
    rating = ''
    if isinstance(item.get('rating'), dict):
        rating = item['rating'].get('kp') or item['rating'].get('imdb')
    else:
        rating = item.get('rating') or ''
    poster = ''
    if isinstance(item.get('poster'), dict):
        poster = item['poster'].get('previewUrl') or item['poster'].get('url') or ''
    poster = poster or item.get('posterUrl') or item.get('coverUrl') or ''
    genres = ','.join([g.get('name') for g in item.get('genres', [])]) if item.get('genres') else item.get('genre', '') or ''
    return {
        'id': item.get('id',''),
        'title': title,
        'year': year,
        'description': desc,
        'rating': rating,
        'poster_url': poster,
        'genres': genres,
        'tags': '',
        'mood': '',
        'pace': '',
        'language': item.get('language') or '',
        'stream_link': ''
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default='movies.json')
    parser.add_argument('--count', type=int, default=5000)
    parser.add_argument('--push', action='store_true', help='Push to GitHub (requires git remote configured locally)')
    args = parser.parse_args()

    per_page = 100
    total = args.count
    results = []
    page = 1
    while len(results) < total:
        print('Fetching page', page)
        try:
            docs = fetch_movies(page=page, limit=per_page)
        except Exception as e:
            print('Request failed:', e)
            break
        if not docs:
            break
        for d in docs:
            norm = normalize_item(d)
            results.append(norm)
            if len(results) >= total:
                break
        page += 1
        time.sleep(0.35)
    out_path = args.out
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump({'version': 1, 'count': len(results), 'generated_at': time.time(), 'movies': results}, f, ensure_ascii=False, indent=2)
    print('Saved', len(results), 'movies to', out_path)

    if args.push:
        try:
            subprocess.check_call(['git', 'add', out_path])
            subprocess.check_call(['git', 'commit', '-m', 'Auto-update movies.json'])
            subprocess.check_call(['git', 'push', 'origin', 'main'])
            print('Pushed to origin/main')
        except subprocess.CalledProcessError as e:
            print('Git push failed:', e)
            print('You can manually push movies.json to your GitHub repo or use GitHub CLI.')
            sys.exit(1)

if __name__ == '__main__':
    main()
