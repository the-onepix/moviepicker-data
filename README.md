# 🎬 Что посмотреть — Автоматическое обновление базы фильмов

Этот пакет предназначен для репозитория **the-onepix/moviepicker-data** и позволяет автоматически обновлять базу фильмов `movies.json` каждые 48 часов.

## 🚀 Как запустить автообновление

1. Открой GitHub → Settings → Secrets → Actions → **New repository secret**
2. Добавь:
   - Name: `KINOPOISK_API_KEY`
   - Value: `0BGZWKS-F2X4XTZ-NM8J31Z-HHEKVKN`
3. Залей в корень:
   - `auto_updater.py`
   - `.github/workflows/update_movies.yml`
   - `movies.json`
4. Запусти вручную через **Actions → Auto Update Movies → Run workflow**.

Результат будет доступен по ссылке:
`https://raw.githubusercontent.com/the-onepix/moviepicker-data/main/movies.json`

_Собрано 02.11.2025_
