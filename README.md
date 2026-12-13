# NOMAD STUDIOS — Website 2.0

Статическое технологическое портфолио: 15 проектных URL, Engineering Portfolio, Sources & licenses, главная и 404. Сохранены все прежние URL продуктов и официальные социальные ссылки. Резервная ветка: `backup/pre-rebuild-2026-12-13`.

## Запуск

```powershell
npm run build
python qa.py
npm run dev
```

Открыть http://localhost:4173/. Зависимости сборки: Node.js 22+; Python 3 нужен для проверки/локального HTTP-сервера. Runtime-зависимостей нет. `dist/` генерируется, в Git не хранится. Workflow GitHub Pages сохраняется: push в main собирает и публикует dist.

## Контент

- `website-v2.mjs`, объект `embedded.projects`: реальные статусы, RU/EN, технологии, возможности, ограничения, галереи.
- `website-v2.mjs`, объект `embedded.certificates`: профессиональный список; `pdf` и `verify` принимают только реальные опубликованные ссылки. Пустые значения отображаются как «ссылка ожидается».
- `data/socials.json`: прежние официальные ссылки.
- `public/assets/media`: оптимизированные локальные WebP, большие и малые варианты.
- `build.mjs`: вход в `website-v2.mjs` — HTML, SEO/OG, sitemap, robots, 404.
- `website-v2.mjs`, JS_SOURCE и CSS_SOURCE: язык, меню, фильтры, схема, оформление и reduced motion.

Проектные ссылки имеют вид `nomad-vr.html` и работают при прямом открытии/перезагрузке на GitHub Pages. Язык сохраняется в localStorage; `?lang=ru` и `?lang=en` задают язык явно. Без JavaScript доступен русский HTML.

## Прозрачность

Кадры разработки подписаны. Диагностические/синтетические позы NOMAD VR не выдаются за live tracking. GHOST DRIVER показывает именно прототип вождения NØMAD. ABSOLUTE: DEATH показывает Alpha Babylon.js; историческая Flax-версия отделена. Отсутствующие материалы не заменяются выдуманными игровыми обложками. На сайте нет выдуманных сертификатов или ссылок на загрузку продуктов.

Источники и статус лицензий: `IMAGE_SOURCES.md`, публичная `credits.html`. Наличие скриншотов не означает подтверждённые права на все исходные модели или готовый коммерческий релиз.

## Доставка через редактор GitHub

Активный исходник Website 2.0 — website-v2.mjs: данные embedded, CSS_SOURCE, JS_SOURCE и HTML-шаблоны. Legacy data/projects.json и стили прежней версии сохранены, но активный сборщик использует встроенные данные. Четыре data/media-N.json содержат base64 исходных WebP; сборка декодирует их в public/assets/media перед копированием в dist. Это сделано для публикации через авторизованный веб-редактор без расширения прав Chrome и без извлечения токенов. Runtime посетителей не декодирует base64 и не загружает эти JSON. После сборки редактирование сгенерированных public/assets/style.css и app.js не сохраняется: меняйте CSS_SOURCE / JS_SOURCE в website-v2.mjs.
