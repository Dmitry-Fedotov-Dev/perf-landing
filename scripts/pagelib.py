"""Общий шаблон страниц услуг (/sip-voip/, /nagruzochnoe-testirovanie-k6/ ...).

CSS берётся из site/index.html, чтобы страницы не расходились с главной. FAQ и услуга в JSON-LD
строятся из тех же списков, что и видимый текст. Ссылки и домен пишутся плейсхолдерами
(__SITE_URL__ и т.д.), после сборки запускайте scripts/configure.sh.
"""
import html
import json
import os
import re

U = "__SITE_URL__"
TG = "https://t.me/__TELEGRAM__"
HABR = "https://habr.com/ru/users/__HABR__/"
GH = "https://github.com/Dmitry-Fedotov-Dev"
EMAIL = "dmitry.fedotov.dev@gmail.com"
e = html.escape

# Все страницы услуг: блок «Другие направления» и ссылки с главной строятся отсюда.
SERVICE_PAGES = [
    ("/audit-proizvoditelnosti/", "Аудит производительности"),
    ("/nagruzochnoe-testirovanie-k6/", "Нагрузочное тестирование на k6 и внедрение в CI/CD"),
    ("/sip-voip/", "Нагрузочное тестирование SIP/VoIP и АТС"),
    ("/monitoring-prometheus-grafana/", "Мониторинг на Prometheus и Grafana"),
]

AREA = ["Россия", "Кыргызстан", "Казахстан", "Беларусь", "Узбекистан", "Армения"]


def _css(site):
    main_html = open(os.path.join(site, "index.html"), encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", main_html, re.S).group(1)
    return css + ".crumbs{font-size:15px;color:var(--muted);margin:0 0 20px}.crumbs a{color:var(--muted)}\n"


def build(site, *, slug, crumb, title, desc, h1, lead, secondary, checks_title, checks,
          results, tool_title, tool_html, articles, faq, service_name, service_type, footer_note):
    page_url = f"{U}{slug}"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": f"{page_url}#webpage", "url": page_url, "name": title,
             "description": desc, "inLanguage": "ru",
             "isPartOf": {"@id": f"{U}/#website"}, "about": {"@id": f"{page_url}#service"},
             "breadcrumb": {"@id": f"{page_url}#breadcrumbs"}},
            {"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumbs", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Главная", "item": f"{U}/"},
                {"@type": "ListItem", "position": 2, "name": h1, "item": page_url}]},
            {"@type": "Service", "@id": f"{page_url}#service", "name": service_name,
             "serviceType": service_type, "description": lead,
             "provider": {"@id": f"{U}/#person"},
             "areaServed": [{"@type": "Country", "name": n} for n in AREA],
             "offers": {"@type": "Offer", "name": "Первичная консультация",
                        "price": "100", "priceCurrency": "USD"}},
            {"@type": "FAQPage", "@id": f"{page_url}#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }
    checks_html = "\n".join(
        f'        <li>\n          <h3><span class="num">{i}.</span>{e(t)}</h3>\n          <p>{e(d)}</p>\n        </li>'
        for i, (t, d) in enumerate(checks, 1))
    results_html = "\n".join(f"        <li>{e(r)}</li>" for r in results)
    articles_html = "\n".join(f'          <li><a href="{h}">{e(t)}</a></li>' for h, t in articles)
    faq_html = "\n".join(
        f'        <details>\n          <summary>{e(q)}</summary>\n          <p>{e(a)}</p>\n        </details>'
        for q, a in faq)
    related = " · ".join(f'<a href="{s}">{e(n)}</a>' for s, n in SERVICE_PAGES if s != slug)
    sec_label, sec_href = secondary

    page = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Дмитрий Федотов">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{page_url}">
<link rel="alternate" hreflang="ru" href="{page_url}">
<link rel="alternate" hreflang="x-default" href="{page_url}">
<meta name="theme-color" content="#ffffff">
<meta name="color-scheme" content="light">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="Дмитрий Федотов, Performance Engineer">
<meta property="og:url" content="{page_url}">
<meta property="og:title" content="{e(h1)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{U}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Дмитрий Федотов: аудит производительности и нагрузочное тестирование">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(h1)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{U}/og-image.png">
<!-- Schema.org. Ответы FAQPage совпадают с видимым текстом в секции #faq. -->
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>{_css(site)}</style>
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
      <nav class="crumbs" aria-label="Навигация"><a href="/">Главная</a> / {e(crumb)}</nav>
      <h1 id="hero-title">{e(h1)}</h1>
      <p class="lead">{e(lead)}</p>
      <div class="actions">
        <a class="btn" href="{TG}">Обсудить задачу в Telegram</a>
        <a href="{sec_href}">{e(sec_label)}</a>
      </div>
    </section>

    <section id="checks" aria-labelledby="checks-title">
      <h2 id="checks-title">{e(checks_title)}</h2>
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
      <h2 id="tool-title">{e(tool_title)}</h2>
{tool_html}
      <p>Разборы на Хабре:</p>
      <ul class="articles">
{articles_html}
      </ul>
    </section>

    <section id="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">Частые вопросы</h2>
{faq_html}
      <p class="muted" style="margin-top:32px">Другие направления: {related} · <a href="/#services">все услуги</a>.</p>
    </section>
  </div>
</main>

<footer>
  <div class="wrap">
    <h2>Контакты</h2>
    <p class="muted">{e(footer_note)}</p>
    <ul class="links">
      <li><a href="{TG}">Telegram</a></li>
      <li><a href="{GH}">GitHub</a></li>
      <li><a href="{HABR}">Хабр</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
    <small>© 2026 Дмитрий Федотов · <a href="/">Главная</a></small>
  </div>
</footer>
</body>
</html>
"""
    out_dir = os.path.join(site, slug.strip("/"))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("written", slug, len(page.encode()), "bytes")
