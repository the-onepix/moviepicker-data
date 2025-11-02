WhatToWatch — Быстрая инструкция

1) Вставь свой Kinopoisk API ключ
- Открой auto_updater.py и поставь API_KEY = "PUT_YOUR_KEY_HERE"

2) Сгенерируй базу и запушь в GitHub
- Убедись, что локальный репозиторий имеет origin -> https://github.com/the-onepix/moviepicker-data
- Запусти: python3 auto_updater.py --out movies.json --count 5000 --push

3) Проверь raw URL:
- https://raw.githubusercontent.com/the-onepix/moviepicker-data/main/movies.json

4) Импорт в Kodular:
- Создай новый проект (Что посмотреть)
- Добавь Web компонент: URL = raw URL
- Следуй kodular_blocks.txt для блоков
- Добавь Banner/Interstitial (Yandex) компоненты and впиши IDs из ads_config.json
- Добавь billing (RuStore) и настрой sku remove_ads

5) Тестирование:
- Запускай проект в Companion или экспортируй apk
- Проверяй рекламу и покупку remove_ads

6) Публикация:
- Подпиши AAB, подготовь иконки (экспортируй logo_what_to_watch.svg -> PNG 512x512)
- Загрузите в RuStore, укажите privacy_policy.html URL
