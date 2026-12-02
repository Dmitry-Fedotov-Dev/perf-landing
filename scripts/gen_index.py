"""Собирает site/index.html: FAQ берётся из одного списка и для видимого текста, и для JSON-LD."""
import html, json, sys

OUT = sys.argv[1]
U = "__SITE_URL__"
TG = "https://t.me/__TELEGRAM__"
HABR = "https://habr.com/ru/users/__HABR__/"
GH = "https://github.com/Dmitry-Fedotov-Dev"

TITLE = "Нагрузочное тестирование и аудит производительности | Дмитрий Федотов"
DESC = ("Нагрузочное тестирование на Grafana k6 в CI/CD, включая SIP/VoIP, аудит производительности "
        "бэкенда и БД, мониторинг на Prometheus и Grafana. По договору с ИП.")
LEAD = ("Помогаю инженерным командам находить узкие места в архитектуре и базах данных, "
        "выстраивать мониторинг и внедрять нагрузочные тесты на Grafana k6 в CI/CD. "
        "Работаю напрямую с бизнесом по договору: как самозанятый в России или через ИП, "
        "с закрывающими документами.")

SERVICE_LINKS = ["/audit-proizvoditelnosti/", "/nagruzochnoe-testirovanie-k6/", "/monitoring-prometheus-grafana/"]

SERVICES = [
    ("Аудит производительности и поиск узких мест",
     "Профилирование бэкенда, баз данных и очередей (PostgreSQL, ClickHouse, Kafka), "
     "анализ деградации под нагрузкой.",
     "технический отчёт с конкретными причинами и планом исправлений по приоритету."),
    ("Нагрузочное тестирование и интеграция в CI/CD",
     "Проектирование профилей нагрузки, тесты на Grafana k6 для HTTP, gRPC, Kafka и нестандартных "
     "протоколов, включая телефонию SIP/VoIP, встраивание в GitLab CI или GitHub Actions.",
     "репозиторий с тестами, генераторами данных и документацией для команды."),
    ("Observability на Prometheus и Grafana",
     "Сбор метрик, понятные дашборды и алерты под реальные SLO, без информационного шума.",
     "настроенный стек мониторинга и регламент разбора инцидентов."),
]

STEPS = [
    "Первичная консультация (100 $): разбираем архитектуру и проблему, я предлагаю план работ.",
    "Фиксируем задачи и метрики успеха, подписываем договор.",
    "Провожу замеры, пишу тесты или настраиваю мониторинг.",
    "Передаю отчёт и код, провожу передачу дел вашей команде.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1086816/", "xk6-sip: SIP-телефония как код"),
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: нагрузочное тестирование в CI, автоматизация с нуля до отчёта"),
    ("https://habr.com/ru/articles/1087006/", "xk6-sip: мониторинг нагрузочного тестирования VoIP/SIP-звонков"),
    ("https://habr.com/ru/articles/1113818/", "Вайб-кодинг и нагрузочное тестирование: как не терять производительность кода"),
]

FAQ = [
    ("Сколько стоит работа?",
     "Первичная консультация стоит 100 $. На ней разбираем систему и задачу, после неё я называю "
     "стоимость и сроки работ. Цена зависит от объёма и фиксируется в договоре до старта."),
    ("Как оформляется работа и оплата для компаний из России и СНГ?",
     "Есть два варианта. Для российских компаний и ИП я работаю как самозанятый в России (НПД): "
     "договор оказания услуг, оплата в рублях, чек из приложения «Мой налог». Для компаний из России, "
     "Казахстана, Беларуси и других стран СНГ также доступен договор с моим ИП в Кыргызстане (страна "
     "ЕАЭС): оплата безналичная по счёту, по каждому этапу подписываем акт. Валюту, график оплаты и NDA "
     "согласуем до старта. Налоговый и валютный учёт уточняйте у своей бухгалтерии, нужные документы "
     "я предоставлю."),
    ("Что делать, если нет стенда, похожего на продакшен?",
     "Есть несколько рабочих вариантов: уменьшенный стенд с аккуратной экстраполяцией и указанной "
     "погрешностью; контролируемые тесты на продакшене в окна низкой нагрузки с ограниченной "
     "интенсивностью, тестовыми аккаунтами и аварийной остановкой; заглушки внешних систем вместо "
     "платёжных шлюзов, SMS-провайдеров и сторонних API; развёртывание стенда в Docker как часть "
     "проекта. Выбор зависит от рисков и бюджета, ограничения подхода фиксируются в отчёте."),
    ("Почему Grafana k6, а не JMeter?",
     "В k6 тесты пишутся кодом на JavaScript или TypeScript: они живут в Git, проходят ревью и "
     "переиспользуются. Генератор на Go экономно расходует ресурсы, пороги (thresholds) становятся кодом "
     "возврата, и пайплайн падает при регрессии производительности. Метрики уходят в Prometheus и Grafana "
     "рядом с метриками системы. Если у вас уже много сценариев на JMeter, могу работать с ними или "
     "постепенно перенести их без потери покрытия."),
    ("Когда нужен аудит, а не новые серверы?",
     "Когда новые ресурсы перестают давать пропорциональный рост: p95 и p99 растут при загрузке CPU "
     "30–40%, удвоение подов не удваивает RPS, система деградирует на пиках, а счёт за инфраструктуру "
     "растёт быстрее трафика. Чаще всего предел задают блокировки и планы запросов в БД, пулы соединений, "
     "отставание консьюмеров Kafka или настройки GC. Аудит показывает, что упирается первым и сколько "
     "стоит каждое улучшение."),
]

e = html.escape

ld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Person", "@id": f"{U}/#person",
            "name": "Дмитрий Федотов", "alternateName": "Dmitry Fedotov",
            "jobTitle": "Performance Engineer / SRE",
            "description": "Аудит производительности, нагрузочное тестирование на Grafana k6 в CI/CD и observability. "
                           "Автор расширения xk6-sip для Grafana k6 и утилиты деплоя cd.",
            "url": f"{U}/", "image": f"{U}/og-image.png",
            "email": "mailto:dmitry.fedotov.dev@gmail.com",
            "knowsLanguage": ["ru", "en"],
            "knowsAbout": ["Аудит производительности", "Нагрузочное тестирование", "Observability",
                           "Grafana k6", "Go", "Python", "PostgreSQL", "ClickHouse", "Apache Kafka",
                           "Prometheus", "Grafana", "Linux", "SIP", "VoIP"],
            "sameAs": [GH, HABR, TG],
        },
        {
            "@type": "ProfessionalService", "@id": f"{U}/#service",
            "name": "Дмитрий Федотов: аудит производительности и нагрузочное тестирование",
            "url": f"{U}/", "image": f"{U}/og-image.png",
            "description": LEAD,
            "founder": {"@id": f"{U}/#person"},
            "address": {"@type": "PostalAddress", "addressCountry": "KG"},
            "areaServed": [{"@type": "Country", "name": n} for n in
                           ["Россия", "Кыргызстан", "Казахстан", "Беларусь", "Узбекистан", "Армения"]],
            "availableLanguage": ["ru", "en"],
            "hasOfferCatalog": {
                "@type": "OfferCatalog", "name": "Услуги",
                "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "serviceType": t, "provider": {"@id": f"{U}/#person"},
                                                       "description": f"{d} Результат: {r}"}}
                    for t, d, r in SERVICES] + [
                    {"@type": "Offer", "price": "100", "priceCurrency": "USD",
                     "itemOffered": {"@type": "Service", "name": "Первичная консультация",
                                     "description": "Разбор архитектуры и задачи, план работ, оценка стоимости и сроков."}}],
            },
        },
        {
            "@type": "WebSite", "@id": f"{U}/#website", "url": f"{U}/",
            "name": "Дмитрий Федотов, Performance Engineer", "inLanguage": "ru",
            "publisher": {"@id": f"{U}/#person"},
        },
        {
            "@type": "FAQPage", "@id": f"{U}/#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
        },
    ],
}

CSS = """
:root{--bg:#fff;--soft:#FAFAFA;--text:#111827;--muted:#4B5563;--line:#E5E7EB;--accent:#1D4ED8;--accent-hover:#1E40AF}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--accent-hover)}
a:focus-visible,summary:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:2px}
.wrap{max-width:760px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:16px;background:var(--bg);padding:8px 12px;z-index:1}
header{border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:72px}
.name{font-weight:600;color:var(--text);text-decoration:none;line-height:1.3}
.name span{display:block;font-weight:400;font-size:14px;color:var(--muted)}
header a.tg{font-size:15px;white-space:nowrap}
main section{padding:96px 0;border-bottom:1px solid var(--line)}
main section:last-child{border-bottom:0}
h1,h2,h3{line-height:1.25;letter-spacing:-.01em;margin:0}
h1{font-size:clamp(30px,5vw,42px);font-weight:650}
h2{font-size:26px;font-weight:600;margin-bottom:32px}
h3{font-size:18px;font-weight:600}
p{margin:0 0 16px}
.lead{font-size:19px;color:var(--muted);margin:24px 0 36px;max-width:60ch}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:20px 28px}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:600;padding:13px 22px;border-radius:6px}
.btn:hover{background:var(--accent-hover);color:#fff}
.list{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.list>li{padding:28px 0;border-bottom:1px solid var(--line)}
.list h3{margin-bottom:8px}
.list h3 a.plain{color:var(--text);text-decoration:none}.list h3 a.plain:hover{color:var(--accent);text-decoration:underline}
.list p{color:var(--muted);margin:0}
.list p.result{color:var(--text);margin-top:10px}
.num{color:var(--muted);font-variant-numeric:tabular-nums;margin-right:10px;font-weight:400}
.steps{margin:0;padding-left:1.4em}
.steps li{padding:6px 0 6px 6px}
.steps li::marker{color:var(--muted);font-variant-numeric:tabular-nums}
.muted{color:var(--muted)}
.oss{margin:32px 0;padding:24px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.oss p{margin:0 0 10px}.oss p:last-child{margin:0}
code{font:15px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--soft);border:1px solid var(--line);border-radius:4px;padding:2px 5px}
.articles{margin:16px 0 0;padding-left:1.2em}
.articles li{padding:4px 0}
details{border-bottom:1px solid var(--line)}
details:first-of-type{border-top:1px solid var(--line)}
summary{cursor:pointer;list-style:none;padding:22px 32px 22px 0;font-weight:600;position:relative}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:20px;color:var(--muted);font-weight:400;font-size:20px}
details[open] summary::after{content:"−"}
details p{color:var(--muted);margin:0 0 24px}
footer{background:var(--soft);border-top:1px solid var(--line)}
footer .wrap{padding-top:80px;padding-bottom:80px}
footer h2{margin-bottom:16px}
footer .links{display:flex;flex-wrap:wrap;gap:12px 28px;margin:28px 0 0;padding:0;list-style:none}
footer small{display:block;margin-top:48px;color:var(--muted);font-size:14px}
@media (max-width:560px){body{font-size:16px}.wrap{padding:0 16px}main section{padding:72px 0}.lead{font-size:17px}header .name span{display:none}}
"""

faq_html = "\n".join(
    f'        <details>\n          <summary>{e(q)}</summary>\n          <p>{e(a)}</p>\n        </details>'
    for q, a in FAQ)
services_html = "\n".join(
    f'        <li>\n          <h3><span class="num">{i}.</span><a class="plain" href="{SERVICE_LINKS[i-1]}">{e(t)}</a></h3>\n          <p>{e(d)}</p>\n'
    f'          <p class="result"><em>На выходе:</em> {e(r)}</p>\n        </li>'
    for i, (t, d, r) in enumerate(SERVICES, 1))
steps_html = "\n".join(f"        <li>{e(s)}</li>" for s in STEPS)
articles_html = "\n".join(f'          <li><a href="{h}">{e(t)}</a></li>' for h, t in ARTICLES)

page = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="author" content="Дмитрий Федотов">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="google-site-verification" content="jEXwwnhyPc_SqDADVGDO_ipc22sdVChmoRXTx8jBv4c">
<meta name="yandex-verification" content="f1ac743a595434ac">
<link rel="canonical" href="{U}/">
<link rel="alternate" hreflang="ru" href="{U}/">
<link rel="alternate" hreflang="x-default" href="{U}/">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="Дмитрий Федотов, Performance Engineer">
<meta property="og:url" content="{U}/">
<meta property="og:title" content="Аудит производительности, observability и нагрузочное тестирование">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="{U}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Дмитрий Федотов: аудит производительности и нагрузочное тестирование">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Аудит производительности, observability и нагрузочное тестирование">
<meta name="twitter:description" content="{e(DESC)}">
<meta name="twitter:image" content="{U}/og-image.png">
<meta name="twitter:image:alt" content="Дмитрий Федотов: аудит производительности и нагрузочное тестирование">
<!-- Schema.org. Ответы FAQPage совпадают с видимым текстом в секции #faq. -->
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">К содержанию</a>
<header>
  <div class="wrap">
    <a class="name" href="/">Дмитрий Федотов<span>Performance Engineer / SRE</span></a>
    <a class="tg" href="{TG}">Написать в Telegram</a>
  </div>
</header>

<main id="main">
  <div class="wrap">
    <section aria-labelledby="hero-title">
      <h1 id="hero-title">Аудит производительности, observability и автоматизация нагрузочного тестирования</h1>
      <p class="lead">{e(LEAD)}</p>
      <div class="actions">
        <a class="btn" href="{TG}">Обсудить задачу в Telegram</a>
        <a href="{HABR}">Статьи на Хабре</a>
      </div>
    </section>

    <section id="services" aria-labelledby="services-title">
      <h2 id="services-title">Чем я могу помочь</h2>
      <ol class="list">
{services_html}
      </ol>
      <p class="muted" style="margin-top:28px">Отдельно о телефонии: <a href="/sip-voip/">нагрузочное тестирование SIP/VoIP и АТС</a>.</p>
    </section>

    <section id="process" aria-labelledby="process-title">
      <h2 id="process-title">Как строится работа</h2>
      <ol class="steps">
{steps_html}
      </ol>
    </section>

    <section id="about" aria-labelledby="about-title">
      <h2 id="about-title">Бэкграунд и открытый код</h2>
      <p>Работаю с высоконагруженными системами: телеком (SIP/VoIP), банковский сектор, MLOps-платформы.
        Основной стек: Grafana k6, Go, Python, ClickHouse, Apache Kafka, Prometheus, Grafana, Linux.</p>
      <div class="oss">
        <p><a href="{GH}/xk6-sip"><code>xk6-sip</code></a>: расширение Grafana k6 для нагрузочного тестирования SIP/VoIP, опубликовано в официальном реестре расширений Grafana k6. <a href="/sip-voip/">Тестирование телефонии как услуга</a>.</p>
        <p><a href="{GH}/cd"><code>cd</code></a>: деплой из CI на свой сервер по OIDC, без SSH-ключей в репозитории.</p>
      </div>
      <p>Публикую разборы по нагрузочному тестированию, VoIP и observability <a href="{HABR}">на Хабре</a>:</p>
      <ul class="articles">
{articles_html}
      </ul>
    </section>

    <section id="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">Частые вопросы</h2>
{faq_html}
    </section>
  </div>
</main>

<footer>
  <div class="wrap">
    <h2>Контакты</h2>
    <p class="muted">Если нужно разобраться с производительностью или выстроить нагрузочное тестирование, напишите в Telegram, обсудим задачу.</p>
    <ul class="links">
      <li><a href="{TG}">Telegram</a></li>
      <li><a href="{GH}">GitHub</a></li>
      <li><a href="{HABR}">Хабр</a></li>
      <li><a href="mailto:dmitry.fedotov.dev@gmail.com">dmitry.fedotov.dev@gmail.com</a></li>
    </ul>
    <small>© 2026 Дмитрий Федотов</small>
  </div>
</footer>
</body>
</html>
"""
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(page)
print("written", len(page.encode()), "bytes")
