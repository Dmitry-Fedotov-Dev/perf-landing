"""Собирает site/sip-voip/index.html. CSS берётся из site/index.html, чтобы страницы не расходились.
Аргумент: путь к папке site/."""
import html, json, os, re, sys

SITE = sys.argv[1]
U = "__SITE_URL__"
PAGE = f"{U}/sip-voip/"
TG = "https://t.me/__TELEGRAM__"
HABR = "https://habr.com/ru/users/__HABR__/"
GH = "https://github.com/Dmitry-Fedotov-Dev"
e = html.escape

main_html = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
CSS = re.search(r"<style>(.*?)</style>", main_html, re.S).group(1)
CSS += ".crumbs{font-size:15px;color:var(--muted);margin:0 0 20px}.crumbs a{color:var(--muted)}\n"

TITLE = "Нагрузочное тестирование SIP/VoIP и АТС | Дмитрий Федотов"
DESC = ("Нагрузочное и функциональное тестирование АТС, SIP-серверов и контакт-центров на Grafana k6 "
        "и xk6-sip: ёмкость, качество звука, односторонняя слышимость, CI/CD.")
H1 = "Нагрузочное тестирование SIP/VoIP и АТС"
LEAD = ("Проверяю, сколько звонков выдержит ваша АТС, SIP-сервер или контакт-центр и слышат ли "
        "абоненты друг друга под нагрузкой. Работаю на xk6-sip, расширении Grafana k6 для телефонии, "
        "которое я написал и поддерживаю.")

CHECKS = [
    ("Ёмкость",
     "Одновременные звонки, частота вызовов (CPS) и регистраций: на какой нагрузке растёт время "
     "установления соединения и начинаются отказы, что упирается первым."),
    ("Звук под нагрузкой",
     "Есть ли звук на обеих сторонах, нет ли односторонней слышимости и перепутанных медиапотоков. "
     "Оценка качества по эталонной фразе, потери RTP и джиттер по каждому плечу звонка."),
    ("Сценарии абонентов",
     "Регистрация с digest-аутентификацией, вызов, отмена, удержание, слепой и консультативный "
     "перевод, DTMF, проверка голосовых меню (IVR) и объявлений по записанному эталону."),
    ("Регрессии после обновлений",
     "Тесты в GitLab CI или GitHub Actions: пайплайн падает, если выросла доля неудачных звонков "
     "или упало качество звука. Сохраняются записи только неудачных звонков, для разбора."),
]

RESULTS = [
    "Отчёт: предел системы, узкое место, метрики сигнализации и качества звука, план исправлений.",
    "Репозиторий со сценариями, данными абонентов и инструкцией запуска.",
    "Дашборд Grafana: звонки, качество звука и нагрузка генератора рядом с метриками АТС.",
    "Тесты в CI, которые ловят регрессии телефонии до выкладки.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1086816/", "xk6-sip: SIP-телефония как код"),
    ("https://habr.com/ru/articles/1086950/", "Как проверить, что после обновления АТС люди слышат друг друга"),
    ("https://habr.com/ru/articles/1088230/", "xk6-sip: проверка качества звука в нагрузочных и функциональных тестах VoIP/SIP"),
    ("https://habr.com/ru/articles/1087006/", "xk6-sip: мониторинг нагрузочного тестирования VoIP/SIP-звонков"),
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: нагрузочное тестирование в CI, автоматизация с нуля до отчёта"),
]

FAQ = [
    ("Чем это отличается от SIPp?",
     "SIPp проверяет сигнализацию: звонок с ответом 200 OK считается успешным, даже если в нём "
     "тишина. В xk6-sip абоненты действительно разговаривают, и тест проверяет, что звук дошёл "
     "и он нормального качества. Сценарии пишутся на JavaScript, хранятся в Git, а метрики уходят "
     "в Prometheus и Grafana."),
    ("С какими АТС это работает?",
     "С системами, которые принимают SIP и звук в G.711 (PCMU или PCMA): Asterisk, FreeSWITCH, "
     "Kamailio, OpenSIPS и коммерческие АТС. Перед стартом проверяем совместимость на нескольких "
     "тестовых звонках."),
    ("Нужен ли отдельный стенд?",
     "Лучше тестовый стенд или отдельный тенант. Если его нет, нагрузку подаём в окна низкой "
     "активности, с ограниченной интенсивностью и тестовыми номерами, а внешних операторов "
     "заменяем заглушками, чтобы не платить за трафик."),
    ("Сможем ли мы запускать тесты сами?",
     "Да. xk6-sip открыт под лицензией Apache-2.0. Я передаю репозиторий со сценариями и "
     "документацией, дальше тесты запускает ваша команда или CI."),
    ("Сколько это стоит?",
     "Первичная консультация стоит 100 $. На ней разбираем вашу телефонию и задачу, после неё "
     "я называю стоимость и сроки. Цена фиксируется в договоре до старта."),
]

ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebPage", "@id": f"{PAGE}#webpage", "url": PAGE, "name": TITLE,
         "description": DESC, "inLanguage": "ru",
         "isPartOf": {"@id": f"{U}/#website"}, "about": {"@id": f"{PAGE}#service"},
         "breadcrumb": {"@id": f"{PAGE}#breadcrumbs"}},
        {"@type": "BreadcrumbList", "@id": f"{PAGE}#breadcrumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": f"{U}/"},
            {"@type": "ListItem", "position": 2, "name": "Нагрузочное тестирование SIP/VoIP", "item": PAGE}]},
        {"@type": "Service", "@id": f"{PAGE}#service",
         "name": "Нагрузочное тестирование SIP/VoIP и АТС",
         "serviceType": "Нагрузочное и функциональное тестирование телефонии",
         "description": LEAD,
         "provider": {"@id": f"{U}/#person"},
         "areaServed": [{"@type": "Country", "name": n} for n in
                        ["Россия", "Кыргызстан", "Казахстан", "Беларусь", "Узбекистан", "Армения"]],
         "offers": {"@type": "Offer", "name": "Первичная консультация", "price": "100", "priceCurrency": "USD"}},
        {"@type": "FAQPage", "@id": f"{PAGE}#faq",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ],
}

checks_html = "\n".join(
    f'        <li>\n          <h3><span class="num">{i}.</span>{e(t)}</h3>\n          <p>{e(d)}</p>\n        </li>'
    for i, (t, d) in enumerate(CHECKS, 1))
results_html = "\n".join(f"        <li>{e(r)}</li>" for r in RESULTS)
articles_html = "\n".join(f'          <li><a href="{h}">{e(t)}</a></li>' for h, t in ARTICLES)
faq_html = "\n".join(
    f'        <details>\n          <summary>{e(q)}</summary>\n          <p>{e(a)}</p>\n        </details>'
    for q, a in FAQ)

page = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="author" content="Дмитрий Федотов">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{PAGE}">
<link rel="alternate" hreflang="ru" href="{PAGE}">
<link rel="alternate" hreflang="x-default" href="{PAGE}">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="Дмитрий Федотов, Performance Engineer">
<meta property="og:url" content="{PAGE}">
<meta property="og:title" content="{e(H1)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="{U}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Дмитрий Федотов: аудит производительности и нагрузочное тестирование">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(H1)}">
<meta name="twitter:description" content="{e(DESC)}">
<meta name="twitter:image" content="{U}/og-image.png">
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
      <nav class="crumbs" aria-label="Навигация"><a href="/">Главная</a> / SIP/VoIP</nav>
      <h1 id="hero-title">{e(H1)}</h1>
      <p class="lead">{e(LEAD)}</p>
      <div class="actions">
        <a class="btn" href="{TG}">Обсудить задачу в Telegram</a>
        <a href="{GH}/xk6-sip">xk6-sip на GitHub</a>
      </div>
    </section>

    <section id="checks" aria-labelledby="checks-title">
      <h2 id="checks-title">Что проверяем</h2>
      <ol class="list">
{checks_html}
      </ol>
    </section>

    <section id="results" aria-labelledby="results-title">
      <h2 id="results-title">Что вы получаете</h2>
      <ul class="steps">
{results_html}
      </ul>
      <p class="muted" style="margin-top:28px">Работа строится так же, как и по другим задачам: консультация, договор с метриками успеха, замеры и тесты, передача отчёта и кода. Подробнее <a href="/#process">на главной</a>.</p>
    </section>

    <section id="tool" aria-labelledby="tool-title">
      <h2 id="tool-title">Инструмент</h2>
      <p><a href="{GH}/xk6-sip"><code>xk6-sip</code></a> опубликован в официальном реестре расширений Grafana k6. Каждый виртуальный пользователь k6 управляет настоящими SIP-абонентами: они регистрируются, звонят друг другу через тестируемую систему и проверяют, что пришло на другой стороне.</p>
      <p>Разборы на Хабре:</p>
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
    <p class="muted">Если нужно проверить АТС или SIP-сервер под нагрузкой, напишите в Telegram, обсудим задачу.</p>
    <ul class="links">
      <li><a href="{TG}">Telegram</a></li>
      <li><a href="{GH}">GitHub</a></li>
      <li><a href="{HABR}">Хабр</a></li>
      <li><a href="mailto:dmitry.fedotov.dev@gmail.com">dmitry.fedotov.dev@gmail.com</a></li>
    </ul>
    <small>© 2026 Дмитрий Федотов · <a href="/">Главная</a></small>
  </div>
</footer>
</body>
</html>
"""
os.makedirs(os.path.join(SITE, "sip-voip"), exist_ok=True)
with open(os.path.join(SITE, "sip-voip", "index.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(page)
print("written", len(page.encode()), "bytes")
