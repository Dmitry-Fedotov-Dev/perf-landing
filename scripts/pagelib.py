"""Общий шаблон страниц сайта на двух языках (ru, en).

Главная: build_home(), страницы услуг: build(). Тексты лежат в scripts/gen_*.py.
FAQ и услуги в JSON-LD строятся из тех же списков, что и видимый текст. Домен и контакты пишутся
плейсхолдерами (__SITE_URL__ и т.д.), после сборки запускайте scripts/configure.sh.

Каждая страница знает свою пару на другом языке (PAGES), отсюда hreflang и переключатель языка.
"""
import html
import json
import os
from urllib.parse import quote

U = "__SITE_URL__"
TG = "https://t.me/__TELEGRAM__"
HABR = "https://habr.com/ru/users/__HABR__/"
GH = "https://github.com/Dmitry-Fedotov-Dev"
LINKEDIN = "https://www.linkedin.com/in/dmitry-fedotov-2688371b2/"
GRAFANA_PROFILE = "https://community.grafana.com/u/dmitryfedotovdev"
EMAIL = "dmitry.fedotov.dev@gmail.com"
GRAFANA_POST = ("https://community.grafana.com/t/xk6-sip-a-k6-extension-for-sip-voip-load-and-functional-"
                "testing-with-a-grafana-dashboard-for-pbx-tests/164585")
e = html.escape

# Пары страниц: ключ → адрес на каждом языке и короткое название для ссылок «Другие направления».
PAGES = {
    "home":  {"ru": ("/", "Главная"), "en": ("/en/", "Home")},
    "audit": {"ru": ("/audit-proizvoditelnosti/", "Аудит производительности"),
              "en": ("/en/performance-audit/", "Performance audit")},
    "k6":    {"ru": ("/nagruzochnoe-testirovanie-k6/", "Нагрузочное тестирование сайтов и API"),
              "en": ("/en/load-testing-k6/", "Load testing for websites and APIs")},
    "sip":   {"ru": ("/sip-voip/", "Нагрузочное тестирование SIP/VoIP и АТС"),
              "en": ("/en/sip-voip-load-testing/", "SIP/VoIP and PBX load testing")},
    "mon":   {"ru": ("/monitoring-prometheus-grafana/", "Мониторинг на Prometheus и Grafana"),
              "en": ("/en/monitoring-prometheus-grafana/", "Monitoring with Prometheus and Grafana")},
    "scale": {"ru": ("/podgotovka-k-masshtabirovaniyu/", "Подготовка к масштабированию"),
              "en": ("/en/scalability-testing/", "Scalability testing")},
    "sipp":  {"ru": ("/sipp-vs-xk6-sip/", "SIPp или xk6-sip"),
              "en": ("/en/sipp-vs-xk6-sip/", "SIPp vs xk6-sip")},
    "pbx":   {"ru": ("/nagruzochnoe-testirovanie-asterisk-freeswitch/", "Нагрузочное тестирование Asterisk и FreeSWITCH"),
              "en": ("/en/asterisk-freeswitch-load-testing/", "Asterisk and FreeSWITCH load testing")},
    "case":  {"ru": ("/keys-optimizaciya-pod-nagruzkoj/", "Кейс: в 3,5 раза меньше CPU на потоковом сервисе"),
              "en": ("/en/case-study-streaming-cpu/", "Case study: 3.5x less CPU on a streaming service")},
}
SERVICE_KEYS = ["audit", "k6", "sip", "mon", "scale"]
# Статьи о телефонии: ссылки между собой и со страницы SIP/VoIP.
SIP_ARTICLE_KEYS = ["sipp", "pbx"]

UI = {
    "ru": {
        "skip": "К содержанию", "nav": "Навигация", "person": "Дмитрий Федотов",
        "header_link": ("Написать в Telegram", TG), "cta": ("Обсудить задачу в Telegram", TG),
        "switch": ("English", "en"), "og_locale": "ru_RU", "og_alt_locale": "en_US",
        "site_name": "Дмитрий Федотов, Performance Engineer",
        "og_image": "/og-image.png",
        "og_alt": "Дмитрий Федотов: аудит производительности и нагрузочное тестирование",
        "results": "Что вы получаете",
        "process_note": ('Работа строится так же, как и по другим задачам: консультация, договор с метриками '
                         'успеха, замеры и тесты, передача отчёта и кода. Подробнее <a href="/#process">на главной</a>.'),
        "articles_intro": "Разборы на Хабре:",
        "faq": "Частые вопросы", "related": "Другие направления", "all": "все услуги",
        "contacts": "Контакты", "consult": "Первичная консультация",
        "links": [("Telegram", TG), ("GitHub", GH), ("Хабр", HABR), ("LinkedIn", LINKEDIN), (EMAIL, f"mailto:{EMAIL}")],
        "copyright": "© 2026–2027 Дмитрий Федотов",
        "case_link": "Пример работы с цифрами",
        "hello": "Здравствуйте! Пишу с сайта, страница «{}». Задача: ",
        "brief_title": "Что прислать для оценки",
        "brief_intro": "Хватит короткого сообщения. Если чего-то не знаете, так и напишите, разберёмся на консультации.",
        "brief": ["Что за система и на чём она написана.",
                  "Что беспокоит: тормозит, падает на пиках, ждёте роста или нужен контроль перед релизом.",
                  "Нагрузка сейчас и та, к которой готовитесь: пользователи, запросы в секунду или звонки.",
                  "Есть ли тестовый стенд и мониторинг.",
                  "К какому сроку нужен результат."],
        "ld_comment": "Schema.org. Ответы FAQPage совпадают с видимым текстом в секции #faq.",
        "area": [{"@type": "Country", "name": n} for n in
                 ["Россия", "Кыргызстан", "Казахстан", "Беларусь", "Узбекистан", "Армения"]],
    },
    "en": {
        "skip": "Skip to content", "nav": "Breadcrumbs", "person": "Dmitry Fedotov",
        "header_link": ("Contact", f"mailto:{EMAIL}"), "cta": ("Discuss your project", f"mailto:{EMAIL}"),
        "switch": ("Русский", "ru"), "og_locale": "en_US", "og_alt_locale": "ru_RU",
        "site_name": "Dmitry Fedotov, Performance Engineer",
        "og_image": "/og-image-en.png",
        "og_alt": "Dmitry Fedotov: performance audits and load testing",
        "results": "What you get",
        "process_note": ('The engagement follows the same steps as other projects: consultation, agreement on '
                         'success criteria, measurements and tests, and delivery of the report and code. '
                         'See <a href="/en/#process">how I work</a>.'),
        "articles_intro": "Write-ups (in Russian, on Habr):",
        "faq": "FAQ", "related": "Other services", "all": "all services",
        "contacts": "Contact", "consult": "Initial consultation",
        "links": [(EMAIL, f"mailto:{EMAIL}"), ("Telegram", TG), ("GitHub", GH), ("LinkedIn", LINKEDIN)],
        "copyright": "© 2026–2027 Dmitry Fedotov",
        "case_link": "See a case study with numbers",
        "hello": "Website inquiry: {}",
        "brief_title": "What to send for an estimate",
        "brief_intro": "A short message is enough. If you don't know something, just say so and we'll work it out in the consultation.",
        "brief": ["What the system does and what it is built with.",
                  "What worries you: slow responses, failures at peak, expected growth or release checks.",
                  "Current load and the load you are preparing for: users, requests per second or calls.",
                  "Whether you have a test environment and monitoring.",
                  "When you need the result."],
        "ld_comment": "Schema.org. FAQPage answers match the visible text in #faq.",
        "area": {"@type": "Place", "name": "Worldwide"},
    },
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
.hnav{display:flex;align-items:center;gap:20px;font-size:15px;white-space:nowrap}
.hnav .lang{color:var(--muted)}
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
.oss h3{margin:0 0 14px}
.oss p{margin:0 0 10px}.oss p:last-child{margin:0}
code{font:15px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--soft);border:1px solid var(--line);border-radius:4px;padding:2px 5px}
.articles{margin:16px 0 0;padding-left:1.2em}
.articles li{padding:4px 0}
.tbl{overflow-x:auto;margin:8px 0 24px}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.5}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
thead th{border-bottom:2px solid var(--line);font-weight:600}
tbody th{font-weight:600;width:24%}
@media (max-width:560px){table{font-size:14px}th,td{padding:8px 6px}}
pre{background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:14px 16px;overflow-x:auto;margin:0 0 20px}
pre code{background:none;border:0;padding:0;font-size:14px;line-height:1.55}
.article h3{margin:28px 0 10px}
.article ul{padding-left:1.2em;margin:0 0 16px}.article li{padding:3px 0}
.crumbs{font-size:15px;color:var(--muted);margin:0 0 20px}.crumbs a{color:var(--muted)}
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
@media (max-width:560px){body{font-size:16px}.wrap{padding:0 16px}main section{padding:72px 0}.lead{font-size:17px}header .name span{display:none}.hnav{gap:14px}}
"""


def url(key, lang):
    return PAGES[key][lang][0]


def other(lang):
    return "en" if lang == "ru" else "ru"


def switch_href(key, lang):
    """Ссылка переключателя языка. На русскую главную ведём с ?lang=ru: так сервер запомнит выбор
    и не перенаправит браузер без русского языка обратно на /en/."""
    target = other(lang)
    href = url(key, target)
    return href + "?lang=ru" if (key == "home" and target == "ru") else href


def cta_href(lang, key):
    """Ссылка «написать» с готовым началом сообщения: по нему видно, с какой страницы пришёл клиент."""
    text = quote(UI[lang]["hello"].format(PAGES[key][lang][1]))
    return f"{TG}?text={text}" if lang == "ru" else f"mailto:{EMAIL}?subject={text}"


def brief_html(lang, key):
    t = UI[lang]
    items = "\n".join(f"        <li>{e(x)}</li>" for x in t["brief"])
    return f"""    <section id="brief" aria-labelledby="brief-title">
      <h2 id="brief-title">{e(t['brief_title'])}</h2>
      <p>{e(t['brief_intro'])}</p>
      <ul class="steps">
{items}
      </ul>
      <p style="margin-top:28px"><a class="btn" href="{cta_href(lang, key)}">{e(t['cta'][0])}</a></p>
    </section>
"""


def faq_ld(page_url, faq):
    return {"@type": "FAQPage", "@id": f"{page_url}#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    return "\n".join(
        f'        <details>\n          <summary>{e(q)}</summary>\n          <p>{e(a)}</p>\n        </details>'
        for q, a in faq)


def head(lang, key, title, desc, og_title, ld, extra_meta=""):
    t = UI[lang]
    page_url = f"{U}{url(key, lang)}"
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{U}{url(key, l)}">' for l in ("ru", "en"))
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(t['person'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
{extra_meta}<link rel="canonical" href="{page_url}">
{alt}
<link rel="alternate" hreflang="x-default" href="{U}{url(key, 'en')}">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="icon" href="/favicon-96.png?v=2" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:locale:alternate" content="{t['og_alt_locale']}">
<meta property="og:site_name" content="{e(t['site_name'])}">
<meta property="og:url" content="{page_url}">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{U}{t['og_image']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['og_alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{U}{t['og_image']}">
<meta name="twitter:image:alt" content="{e(t['og_alt'])}">
<!-- {t['ld_comment']} -->
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header>
  <div class="wrap">
    <a class="name" href="{url('home', lang)}">{e(t['person'])}<span>Performance Engineer / SRE</span></a>
    <nav class="hnav" aria-label="{'Language' if lang == 'en' else 'Язык'}">
      <a class="lang" href="{switch_href(key, lang)}" hreflang="{t['switch'][1]}" lang="{t['switch'][1]}">{e(t['switch'][0])}</a>
      <a href="{cta_href(lang, key)}">{e(t['header_link'][0])}</a>
    </nav>
  </div>
</header>
"""


def footer(lang, note, with_home_link=True):
    t = UI[lang]
    links = "\n".join(f'      <li><a href="{h}">{e(n)}</a></li>' for n, h in t["links"])
    home = f' · <a href="{url("home", lang)}">{e(PAGES["home"][lang][1])}</a>' if with_home_link else ""
    return f"""
<footer>
  <div class="wrap">
    <h2>{e(t['contacts'])}</h2>
    <p class="muted">{e(note)}</p>
    <ul class="links">
{links}
    </ul>
    <small>{e(t['copyright'])}{home}</small>
  </div>
</footer>
</body>
</html>
"""


def write(site, key, lang, page):
    out_dir = os.path.join(site, url(key, lang).strip("/"))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("written", url(key, lang), len(page.encode()), "bytes")


def build(site, *, lang, key, crumb, title, desc, h1, lead, checks_title, checks,
          results, tool_title, tool_html, articles, faq, service_name, service_type, footer_note):
    """Страница услуги."""
    t = UI[lang]
    home = f"{U}{url('home', lang)}"
    page_url = f"{U}{url(key, lang)}"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": f"{page_url}#webpage", "url": page_url, "name": title,
             "description": desc, "inLanguage": lang,
             "isPartOf": {"@id": f"{home}#website"}, "about": {"@id": f"{page_url}#service"},
             "breadcrumb": {"@id": f"{page_url}#breadcrumbs"}},
            {"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumbs", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": PAGES["home"][lang][1], "item": home},
                {"@type": "ListItem", "position": 2, "name": h1, "item": page_url}]},
            {"@type": "Service", "@id": f"{page_url}#service", "name": service_name,
             "serviceType": service_type, "description": lead,
             "provider": {"@id": f"{home}#person"}, "areaServed": t["area"],
             "offers": {"@type": "Offer", "name": t["consult"], "price": "100", "priceCurrency": "USD"}},
            faq_ld(page_url, faq),
        ],
    }
    checks_html = "\n".join(
        f'        <li>\n          <h3><span class="num">{i}.</span>{e(a)}</h3>\n          <p>{e(b)}</p>\n        </li>'
        for i, (a, b) in enumerate(checks, 1))
    results_html = "\n".join(f"        <li>{e(r)}</li>" for r in results)
    articles_html = "\n".join(f'          <li><a href="{h}">{e(n)}</a></li>' for h, n in articles)
    related = " · ".join(f'<a href="{url(k, lang)}">{e(PAGES[k][lang][1])}</a>'
                         for k in SERVICE_KEYS if k != key)
    cta_label = t["cta"][0]
    articles_block = (f'      <p>{e(t["articles_intro"])}</p>\n      <ul class="articles">\n{articles_html}\n      </ul>\n'
                      if articles else "")

    page = head(lang, key, title, desc, h1, ld) + f"""
<main id="main">
  <div class="wrap">
    <section aria-labelledby="hero-title">
      <nav class="crumbs" aria-label="{e(t['nav'])}"><a href="{url('home', lang)}">{e(PAGES['home'][lang][1])}</a> / {e(crumb)}</nav>
      <h1 id="hero-title">{e(h1)}</h1>
      <p class="lead">{e(lead)}</p>
      <div class="actions">
        <a class="btn" href="{cta_href(lang, key)}">{e(cta_label)}</a>
        <a href="{url('case', lang)}">{e(t['case_link'])}</a>
      </div>
    </section>

    <section id="checks" aria-labelledby="checks-title">
      <h2 id="checks-title">{e(checks_title)}</h2>
      <ol class="list">
{checks_html}
      </ol>
    </section>

    <section id="results" aria-labelledby="results-title">
      <h2 id="results-title">{e(t['results'])}</h2>
      <ul class="steps">
{results_html}
      </ul>
      <p class="muted" style="margin-top:28px">{t['process_note']}</p>
    </section>

{brief_html(lang, key)}
    <section id="tool" aria-labelledby="tool-title">
      <h2 id="tool-title">{e(tool_title)}</h2>
{tool_html}
{articles_block}    </section>

    <section id="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">{e(t['faq'])}</h2>
{faq_html(faq)}
      <p class="muted" style="margin-top:32px">{e(t['related'])}: {related} · <a href="{url('home', lang)}#services">{e(t['all'])}</a>.</p>
    </section>
  </div>
</main>
""" + footer(lang, footer_note)
    write(site, key, lang, page)


def build_home(site, *, lang, title, desc, og_title, h1, lead, services_title, services,
               result_label, telephony_html, process_title, steps, about_title, about_html, oss_html,
               articles_html_intro, articles, faq, footer_note, person_ld, service_ld, extra_meta=""):
    """Главная. services: [(key, название, описание, результат)]."""
    t = UI[lang]
    home = f"{U}{url('home', lang)}"
    ld = {"@context": "https://schema.org", "@graph": [
        person_ld, service_ld,
        {"@type": "WebSite", "@id": f"{home}#website", "url": home, "name": t["site_name"],
         "inLanguage": lang, "publisher": {"@id": f"{home}#person"}},
        faq_ld(home, faq)]}
    services_html = "\n".join(
        f'        <li>\n          <h3><span class="num">{i}.</span><a class="plain" href="{url(k, lang)}">{e(n)}</a></h3>\n'
        f'          <p>{e(d)}</p>\n          <p class="result"><em>{e(result_label)}</em> {e(r)}</p>\n        </li>'
        for i, (k, n, d, r) in enumerate(services, 1))
    steps_html = "\n".join(f"        <li>{e(s)}</li>" for s in steps)
    articles_html = "\n".join(f'          <li><a href="{h}">{e(n)}</a></li>' for h, n in articles)
    cta_label = t["cta"][0]

    page = head(lang, "home", title, desc, og_title, ld, extra_meta) + f"""
<main id="main">
  <div class="wrap">
    <section aria-labelledby="hero-title">
      <h1 id="hero-title">{e(h1)}</h1>
      <p class="lead">{e(lead)}</p>
      <div class="actions">
        <a class="btn" href="{cta_href(lang, 'home')}">{e(cta_label)}</a>
        <a href="{url('case', lang)}">{e(t['case_link'])}</a>
      </div>
    </section>

    <section id="services" aria-labelledby="services-title">
      <h2 id="services-title">{e(services_title)}</h2>
      <ol class="list">
{services_html}
      </ol>
      <p class="muted" style="margin-top:28px">{telephony_html}</p>
    </section>

    <section id="process" aria-labelledby="process-title">
      <h2 id="process-title">{e(process_title)}</h2>
      <ol class="steps">
{steps_html}
      </ol>
    </section>

{brief_html(lang, 'home')}
    <section id="about" aria-labelledby="about-title">
      <h2 id="about-title">{e(about_title)}</h2>
      <p>{about_html}</p>
      <div class="oss">
{oss_html}
      </div>
      <p>{articles_html_intro}</p>
      <ul class="articles">
{articles_html}
      </ul>
    </section>

    <section id="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">{e(t['faq'])}</h2>
{faq_html(faq)}
    </section>
  </div>
</main>
""" + footer(lang, footer_note, with_home_link=False)
    write(site, "home", lang, page)


def build_article(site, *, lang, key, crumb, title, desc, h1, lead, sections, faq, published, modified,
                  footer_note, about, parent="sip", parent_crumb="SIP/VoIP"):
    """Статья: вводный блок, секции [(id, заголовок, html)], FAQ. about: тема для schema.org (строки)."""
    t = UI[lang]
    home = f"{U}{url('home', lang)}"
    page_url = f"{U}{url(key, lang)}"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": f"{page_url}#webpage", "url": page_url, "name": title,
             "description": desc, "inLanguage": lang,
             "isPartOf": {"@id": f"{home}#website"}, "breadcrumb": {"@id": f"{page_url}#breadcrumbs"},
             "mainEntity": {"@id": f"{page_url}#article"}},
            {"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumbs", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": PAGES["home"][lang][1], "item": home},
                {"@type": "ListItem", "position": 2, "name": PAGES[parent][lang][1], "item": f"{U}{url(parent, lang)}"},
                {"@type": "ListItem", "position": 3, "name": h1, "item": page_url}]},
            {"@type": "TechArticle", "@id": f"{page_url}#article", "headline": h1, "description": desc,
             "inLanguage": lang, "url": page_url, "image": f"{U}{t['og_image']}",
             "datePublished": published, "dateModified": modified,
             "author": {"@id": f"{U}/#person"}, "publisher": {"@id": f"{U}/#person"},
             "about": [{"@type": "Thing", "name": a} for a in about]},
            faq_ld(page_url, faq),
        ],
    }
    body = "\n\n".join(
        f'    <section id="{sid}" class="article" aria-labelledby="{sid}-title">\n'
        f'      <h2 id="{sid}-title">{e(h)}</h2>\n{html_}\n    </section>'
        for sid, h, html_ in sections)
    related = " · ".join(f'<a href="{url(k, lang)}">{e(PAGES[k][lang][1])}</a>'
                         for k in (["sip"] + SIP_ARTICLE_KEYS if parent == "sip" else SERVICE_KEYS) if k != key)
    cta_label = t["cta"][0]
    parent_label = PAGES[parent][lang][1]
    page = head(lang, key, title, desc, h1, ld).replace('<meta property="og:type" content="website">',
                                                          '<meta property="og:type" content="article">') + f"""
<main id="main">
  <div class="wrap">
    <section aria-labelledby="hero-title">
      <nav class="crumbs" aria-label="{e(t['nav'])}"><a href="{url('home', lang)}">{e(PAGES['home'][lang][1])}</a> / <a href="{url(parent, lang)}">{e(parent_crumb)}</a> / {e(crumb)}</nav>
      <h1 id="hero-title">{e(h1)}</h1>
      <p class="lead">{e(lead)}</p>
      <div class="actions">
        <a class="btn" href="{cta_href(lang, key)}">{e(cta_label)}</a>
        <a href="{url(parent, lang)}">{e(parent_label)}</a>
      </div>
    </section>

{body}

{brief_html(lang, key)}
    <section id="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">{e(t['faq'])}</h2>
{faq_html(faq)}
      <p class="muted" style="margin-top:32px">{e(t['related'])}: {related} · <a href="{url('home', lang)}#services">{e(t['all'])}</a>.</p>
    </section>
  </div>
</main>
""" + footer(lang, footer_note)
    write(site, key, lang, page)
