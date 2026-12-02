"""/en/monitoring-prometheus-grafana/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, build

TITLE = "Prometheus and Grafana Monitoring | Dmitry Fedotov"
DESC = ("Monitoring with Prometheus and Grafana: metrics collection, clear dashboards, SLO-based "
        "alerting without the noise, and an incident response runbook.")
H1 = "Monitoring setup with Prometheus and Grafana"
LEAD = ("I build monitoring that tells your team within minutes what broke and where: metrics that answer "
        "real questions, dashboards without clutter, and alerts that page people only when it matters.")

CHECKS = [
    ("Metrics collection",
     "Prometheus or VictoriaMetrics, exporters for servers, databases, Kafka and containers, application "
     "metrics. Storage capacity and retention are sized to your data volume."),
    ("SLOs and alerting",
     "We define what “working” means for your users: availability, latency, error rate. Alerts "
     "are built on these objectives, not on every CPU spike."),
    ("Dashboards",
     "A service overview dashboard and per-component dashboards, so getting from a symptom to the cause "
     "takes a few clicks. Dashboards are kept in Git."),
    ("Incident response",
     "A runbook: who gets the alert, what to check first, how to record the root cause. Links to the "
     "right dashboards right in the alert text."),
]

RESULTS = [
    "A working monitoring stack with its configuration in a repository.",
    "SLO-based alerts, each with a description of what to do when it fires.",
    "Dashboards for on-call engineers and for developers.",
    "An incident response runbook and knowledge transfer to your team.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1087006/", "xk6-sip: monitoring SIP/VoIP load tests"),
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: load testing in CI, from scratch to a report"),
]

FAQ = [
    ("We already have Grafana, but nobody uses it. What now?",
     "Usually the dashboards show everything at once and the alerts fire too often. We start from SLOs: "
     "what matters to users goes on the overview dashboard and into alerts. The rest is removed or moved "
     "to component dashboards."),
    ("Prometheus or VictoriaMetrics?",
     "Prometheus fits most systems. VictoriaMetrics makes sense with a large number of series, long "
     "retention or several clusters. The choice depends on your volume; both work with Grafana and PromQL."),
    ("Can it run without cloud services?",
     "Yes. The whole stack runs on your own servers or in your own Kubernetes cluster, and the data never "
     "leaves your infrastructure."),
    ("How much does it cost?",
     "The initial consultation is $100. We go through your infrastructure and the task, and afterwards I "
     "quote the cost and timeline. The price is fixed in the contract before work starts."),
]

build(sys.argv[1], lang="en", key="mon", crumb="Monitoring",
      title=TITLE, desc=DESC, h1=H1, lead=LEAD,
      secondary=("Open source on GitHub", GH),
      checks_title="What I set up", checks=CHECKS, results=RESULTS,
      tool_title="Approach",
      tool_html=("      <p>Good monitoring answers “what broke and where” instead of showing a hundred "
                 "charts. That is why I start from user-facing objectives and only then choose the metrics. "
                 "I use the same approach in load testing: test metrics and system metrics on one dashboard, "
                 'as in <a href="/en/load-testing-k6/">k6 and CI/CD</a>.</p>'),
      articles=ARTICLES, faq=FAQ,
      service_name="Monitoring setup with Prometheus and Grafana",
      service_type="Observability and monitoring",
      footer_note="If you need monitoring your team will actually use, email me and we'll discuss your project.")
