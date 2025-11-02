# WhatToWatch (Что посмотреть) — RuStore-ready package

This package contains everything to run the mobile app locally and publish to RuStore.

Files:
- auto_updater.py  -> insert your Kinopoisk API key and run to generate movies.json
- movies.json      -> sample stub (10 movies)
- logo_what_to_watch.svg, splash_logo.svg -> SVG assets
- kodular_blocks.txt -> human-readable Kodular blocks guide
- instruction.md    -> step-by-step
- ads_config.json, billing_config.json
- privacy_policy.html

Quick start:
1. Insert your Kinopoisk API key into auto_updater.py
2. Ensure your local repo points to https://github.com/the-onepix/moviepicker-data
3. Run: python3 auto_updater.py --out movies.json --count 5000 --push
4. Import project into Kodular and set Web URL to raw GitHub movies.json
