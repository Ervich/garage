# Автосервис «Мотор-Центр» — демонстрационный сайт

Статический сайт без сборки и зависимостей. Стили и скрипты встроены в `index.html`, поэтому сайт не зависит от путей к CSS/JS.
Рядом с `index.html` должна лежать папка `assets/images/` — в ней все фотографии.

## Структура репозитория (index.html — в корне!)
```
index.html
assets/images/*.jpg
assets/textures/*  (рифлёный и шлифованный алюминий)
tools/            (исходники: build.py, make_textures.py, style.css, main.js, template.html)
```

## Как менять данные
Телефон, адрес, график, услуги, цены, мастера и подписи к фото — в блоке DATA в `tools/build.py`.
После правки: `python3 tools/build.py` (нужен Pillow) — файл `index.html` пересоберётся.
Фото заменяются файлами с теми же именами в `assets/images/`.

## Публикация
GitHub → Settings → Pages → Deploy from a branch → `main` / `(root)`.
