# Лендинг: аудит производительности и нагрузочное тестирование

Одностраничный сайт на чистом HTML/CSS без сборки и без JavaScript. Отдаётся Caddy в Docker.

## Почему без фреймворка

- Ноль JS в рантайме, ноль внешних запросов (системные шрифты, CSS инлайном в `<head>`) — один HTML-ответ ≈ 50 КБ (≈ 12 КБ в gzip/zstd) рендерит первый экран целиком. Это самый короткий путь к Lighthouse 100.
- Астро/Next дали бы удобство, когда страниц станет много (например, блог-зеркало статей). Для одной страницы сборщик — лишняя движущаяся часть.
- FAQ-аккордеон — нативный `<details>`, навигация — якоря, плавный скролл — CSS.

## Структура

```
perf-landing/
├── site/                    # всё, что отдаётся наружу
│   ├── index.html           # страница + инлайн-CSS + JSON-LD (Person, ProfessionalService, WebSite, FAQPage)
│   ├── 404.html
│   ├── robots.txt
│   ├── sitemap.xml
│   ├── site.webmanifest
│   ├── favicon.svg
│   ├── apple-touch-icon.png # 180×180
│   └── og-image.png         # 1200×630 для OpenGraph / Twitter Card
├── scripts/configure.sh     # подстановка домена, Telegram и Хабра
├── Caddyfile                # сжатие, кэш, security-заголовки, CSP, 404
├── Dockerfile               # caddy:2-alpine + проверка плейсхолдеров
├── docker-compose.yml
└── .dockerignore
```

## 1. Заполнить данные

В файлах стоят три плейсхолдера: `__SITE_URL__`, `__TELEGRAM__`, `__HABR__`. Заполнить разом:

```sh
SITE_URL=https://perf.example.com TELEGRAM=your_tg HABR=your_habr_nick ./scripts/configure.sh
```

`docker build` упадёт, если хоть один плейсхолдер остался.

Email (`dmitry.fedotov.dev@gmail.com`), GitHub (`Dmitry-Fedotov-Dev`) и LinkedIn уже вписаны — ищите по строке, если нужно поменять.

## 2. Статьи с Хабра (секция `#articles` в `index.html`)

Пять карточек `<article class="post">`. В каждой поменять:

| Что | Где |
|---|---|
| ссылку | `href` внутри `<h3><a …>` (сейчас ведёт на профиль; у статьи про white-box/black-box уже реальная ссылка) |
| заголовок | текст внутри `<h3><a>` |
| рубрику | `<p class="meta">` |
| саммари | `<p>` под заголовком, 1–2 предложения |
| теги | `<ul class="tags">` |

Карточек можно сделать больше — сетка перестраивается сама. Число «11 статей» встречается в бейдже hero, в подзаголовке секции и на кнопке «Все 11 статей» — обновляйте вместе.

## 3. FAQ

Текст ответов дублируется в двух местах: видимый аккордеон в секции `#faq` и `FAQPage` в JSON-LD в `<head>`. Правьте синхронно — поисковики сверяют разметку с видимым текстом.

Учтите: с 2023 года Google показывает FAQ-сниппеты в выдаче в основном для государственных и медицинских сайтов. Разметка всё равно полезна — она помогает поисковикам и AI-ответам (AI Overview, Яндекс Нейро) извлечь вопрос-ответ, но расширенного сниппета в Google, скорее всего, не будет.

Проверить разметку: https://validator.schema.org и https://search.google.com/test/rich-results

## 4. Деплой

Сайт живёт на https://fedotov.openline.one и деплоится через [cd](https://github.com/Dmitry-Fedotov-Dev/cd):
каждый push в `main` запускает `.github/workflows/deploy.yml`, сервер собирает образ по `Dockerfile`
этого репозитория (проект `fedotov`, тип `dockerfile`) и переключает контейнер с проверкой здоровья
и откатом. TLS, DNS и Caddy-блок `/etc/caddy/cd/fedotov.caddy` ведёт cd.

Контейнер устроен под правила cd: uid 10001, read-only корень, без capabilities, порт 3000.

Обновление: правите `site/`, `git commit`, `git push`.

Статус, логи, откат: Actions → deploy → Run workflow (action `status`, `logs`, `rollback`)
или на сервере `cdctl project show fedotov`.

**Локально или на любом сервере без cd:**

```sh
docker compose up -d --build   # слушает 127.0.0.1:8080
```

и во внешнем прокси: `perf.example.com { reverse_proxy 127.0.0.1:8080 }`.

## 5. После запуска

- Lighthouse: Chrome DevTools → Lighthouse, режим Mobile.
- Добавьте сайт и `sitemap.xml` в Google Search Console и Яндекс Вебмастер.
- Проверьте превью ссылки: отправьте URL себе в Telegram (OG-картинка подтянется).
- При смене контента обновляйте `<lastmod>` в `sitemap.xml`.
- `og-image.png` можно заменить своей картинкой 1200×630 (например, с маскотом) — пути менять не нужно.
