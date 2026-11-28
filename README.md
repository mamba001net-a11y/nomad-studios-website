# NOMAD STUDIOS — Official Website V1.0

Публичный сайт-портфолио независимой студии. HTML/CSS/JavaScript, статическая сборка на Node.js, без runtime-зависимостей и платных сервисов.

- Сайт: https://mamba001net-a11y.github.io/nomad-studios-website/
- Репозиторий: https://github.com/mamba001net-a11y/nomad-studios-website
- Локальный проект: `D:\NOMAD_WEBSITE`

## Запуск

Нужны Node.js 22+ и любой статический HTTP-сервер. Для команды dev используется Python 3.

```powershell
npm run build
npm run dev
```

Откройте http://localhost:4173. Файлы `dist/` генерируются автоматически; редактировать нужно исходники. Для локальной сборки с production SEO:

```powershell
$env:SITE_URL='https://mamba001net-a11y.github.io/nomad-studios-website/'
npm run build
```

## Структура

- `build.mjs` — сборка семантических HTML-страниц, sitemap, robots и SEO.
- `data/projects.json` — проекты и двуязычные описания.
- `data/socials.json` — официальные социальные ссылки.
- `data/site.json` — название, описания и резервный URL.
- `data/news.json` — новости; пустой массив скрывает раздел целиком.
- `public/assets/` — стили, JavaScript, локальные шрифты, favicon, обложки.
- `.github/workflows/pages.yml` — автоматическая сборка и публикация main на GitHub Pages.
- `artwork.py` — необязательный исходник процедурных концептуальных изображений (Pillow). Для обычной сборки не требуется.

Подробная инструкция: [ADDING_CONTENT.md](ADDING_CONTENT.md). Отчёт: [WEBSITE_REPORT.md](WEBSITE_REPORT.md).

## Обновление

Измените исходники, проверьте локальную сборку и отправьте коммит в `main`. GitHub Actions соберёт и опубликует сайт. В настройках Pages должен быть выбран источник GitHub Actions. Никакие токены в репозиторий добавлять не нужно.

## Дизайн и приватность

Оригинальный геометрический знак NOMAD, процедурные концептуальные изображения и CSS-композиция. Обложки не являются скриншотами продуктов. Manrope и Unbounded размещаются локально; лицензии OFL лежат рядом со шрифтами. Нет форм, аналитики, встроенных трекеров или Telegram API. LocalStorage хранит только язык.

Контент на русском по умолчанию, English переключается в шапке и сохраняется локально. HTML содержит начальное русское содержимое без зависимости от JavaScript. Внешние площадки открываются только по действию пользователя.
