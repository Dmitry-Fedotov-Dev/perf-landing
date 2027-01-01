"""English home page (site/en/index.html). Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, GRAFANA_POST, HABR, TG, U, UI, build_home, LINKEDIN, GRAFANA_PROFILE

TITLE = "Load Testing and Performance Audit Services | Dmitry Fedotov"
DESC = ("Performance audits, load testing with Grafana k6 in CI/CD (including SIP/VoIP) and "
        "observability with Prometheus and Grafana. Remote, under contract.")
LEAD = ("I help teams build scalable systems, find bottlenecks, set up monitoring with Grafana and add load tests to their CI/CD pipelines. I work remotely with companies under a services contract.")

SERVICES = [
    ("audit", "Performance audit and bottleneck analysis",
     "Profiling of backends, databases and message queues (PostgreSQL, ClickHouse, Kafka), "
     "plus analysis of how the system degrades under load.",
     "a technical report with root causes and a prioritized remediation plan."),
    ("k6", "Load testing and CI/CD integration",
     "Workload modeling and Grafana k6 tests for HTTP, gRPC, Kafka and custom protocols, including "
     "SIP/VoIP, integrated into GitLab CI or GitHub Actions.",
     "a repository with tests, test data generators and documentation for your team."),
    ("mon", "Observability with Prometheus and Grafana",
     "Metrics collection, clear dashboards and SLO-based alerting without the noise.",
     "a working monitoring stack and an incident response runbook."),
]

STEPS = [
    "Initial consultation: we go through your architecture and the problem, and I propose a plan.",
    "We agree on scope and success criteria and sign a contract.",
    "I run measurements, write tests or set up monitoring.",
    "I deliver the report and code and walk your team through them.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1086816/", "xk6-sip: SIP telephony as code"),
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: load testing in CI, from scratch to a report"),
    ("https://habr.com/ru/articles/1087006/", "xk6-sip: monitoring SIP/VoIP load tests"),
    ("https://habr.com/ru/articles/1113818/", "Vibe coding and load testing: keeping code fast in the age of AI agents"),
]

FAQ = [
    ("How much does it cost?",
     "The initial consultation is $100. We go through your system and the problem, and afterwards I "
     "quote the cost and timeline. The price depends on scope and is fixed in the contract before work "
     "starts."),
    ("How are contracts and payments handled?",
     "I work under a services contract as a registered sole proprietor in Kyrgyzstan. Payment is by "
     "bank transfer against an invoice, with a signed acceptance certificate for each milestone. "
     "Currency, payment schedule and NDA are agreed before work starts."),
    ("What if we don't have a production-like environment?",
     "There are several workable options: a scaled-down environment with careful extrapolation and a "
     "stated margin of error; controlled tests in production during off-peak hours, with limited load, "
     "dedicated test accounts and a kill switch; mocks in place of payment gateways, SMS providers and "
     "third-party APIs; or a test environment built in Docker as part of the project. The choice depends "
     "on risk and budget, and the limitations of the chosen approach are documented in the report."),
    ("Why Grafana k6 and not JMeter?",
     "k6 tests are written as code in JavaScript or TypeScript: they live in Git, go through code review "
     "and can be reused. The load generator is written in Go and is resource-efficient, thresholds turn "
     "into an exit code, and the pipeline fails on a performance regression. Metrics go to Prometheus "
     "and Grafana next to your system metrics. If you already have a large set of JMeter scenarios, I can "
     "work with them or migrate them gradually without losing coverage."),
    ("When do you need a performance audit rather than more servers?",
     "When adding resources stops giving a proportional gain: p95 and p99 latency grow at 30–40% CPU, "
     "doubling the pods does not double the throughput, the system degrades at peak load, and the "
     "infrastructure bill grows faster than traffic. The limit is usually set by locks and query plans in "
     "the database, connection pools, Kafka consumer lag or GC settings. An audit shows what hits the "
     "limit first and what each improvement is worth."),
]

person_ld = {
    "@type": "Person", "@id": f"{U}/en/#person",
    "name": "Dmitry Fedotov", "alternateName": "Дмитрий Федотов",
    "jobTitle": "Performance Engineer / SRE",
    "description": "Performance audits, load testing with Grafana k6 in CI/CD, and observability. "
                   "Author of the xk6-sip extension for Grafana k6 and the cd deployment tool.",
    "url": f"{U}/en/", "image": f"{U}/og-image-en.png",
    "email": "mailto:dmitry.fedotov.dev@gmail.com",
    "knowsLanguage": ["en", "ru"],
    "knowsAbout": ["Performance testing", "Load testing", "Performance engineering", "Observability",
                   "Grafana k6", "Go", "Python", "PostgreSQL", "ClickHouse", "Apache Kafka",
                   "Prometheus", "Grafana", "Linux", "SIP", "VoIP"],
    "sameAs": [GH, HABR, LINKEDIN, GRAFANA_PROFILE, TG],
}
service_ld = {
    "@type": "ProfessionalService", "@id": f"{U}/en/#service",
    "name": "Dmitry Fedotov: performance audits and load testing",
    "url": f"{U}/en/", "image": f"{U}/og-image-en.png",
    "description": LEAD,
    "founder": {"@id": f"{U}/en/#person"},
    "address": {"@type": "PostalAddress", "addressCountry": "KG"},
    "areaServed": UI["en"]["area"],
    "availableLanguage": ["en", "ru"],
    "hasOfferCatalog": {
        "@type": "OfferCatalog", "name": "Services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "serviceType": n,
                                               "provider": {"@id": f"{U}/en/#person"},
                                               "description": f"{d} Deliverable: {r}"}}
            for _, n, d, r in SERVICES] + [
            {"@type": "Offer", "price": "100", "priceCurrency": "USD",
             "itemOffered": {"@type": "Service", "name": "Initial consultation",
                             "description": "Review of your architecture and problem, a work plan, a cost and timeline estimate."}}],
    },
}

build_home(
    sys.argv[1], lang="en", title=TITLE, desc=DESC,
    og_title="Performance audits, monitoring setup and load testing",
    h1="Performance audits, monitoring setup and load testing automation",
    lead=LEAD, secondary=("Open source on GitHub", GH),
    services_title="How I can help",
    services=SERVICES,
    result_label="Deliverable:",
    telephony_html=('Before you grow: <a href="/en/scalability-testing/">scalability testing and capacity planning</a>.<br>\n'
                    '      Telephony: <a href="/en/sip-voip-load-testing/">SIP/VoIP and PBX load testing</a>, '
                    '<a href="/en/asterisk-freeswitch-load-testing/">Asterisk and FreeSWITCH under load</a>, '
                    '<a href="/en/sipp-vs-xk6-sip/">SIPp vs xk6-sip</a>.'),
    process_title="How I work", steps=STEPS,
    about_title="Background and open source",
    about_html=("I work on high-load systems in telecom (SIP/VoIP), banking and MLOps platforms.\n"
                "        Main stack: Grafana k6, Go, Python, ClickHouse, Apache Kafka, Prometheus, Grafana, Linux."),
    oss_html=('        <h3>My projects</h3>\n'
              f'        <p><a href="{GH}/xk6-sip"><code>xk6-sip</code></a>: a Grafana k6 extension for SIP/VoIP '
              'load testing, listed in the official Grafana k6 extension registry. '
              '<a href="/en/sip-voip-load-testing/">Telephony testing as a service</a>.</p>\n'
              f'        <p><a href="{GH}/cd"><code>cd</code></a>: push-to-deploy from CI to your own server over '
              'OIDC, with no SSH keys stored in the repository.</p>'),
    articles_html_intro=(f'I write about load testing, VoIP and observability. In English: the '
                         f'<a href="{GRAFANA_POST}">xk6-sip announcement on Grafana Community</a>. '
                         f'In Russian, <a href="{HABR}">on Habr</a>:'),
    articles=ARTICLES, faq=FAQ,
    footer_note="If you need to get to the bottom of a performance problem or set up load testing, email me and we'll discuss your project.",
    person_ld=person_ld, service_ld=service_ld,
)
