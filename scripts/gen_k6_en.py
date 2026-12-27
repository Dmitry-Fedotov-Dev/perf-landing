"""/en/load-testing-k6/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import build

TITLE = "Load Testing Services for Websites, APIs and Web Apps | Dmitry Fedotov"
DESC = ("Load testing for websites, APIs and web services: how many users your system can handle and what fails first. Grafana k6 tests in GitLab CI and GitHub Actions.")
H1 = "Load testing for websites, APIs and web services"
LEAD = ("I test how many users your website, API or service can handle and what fails first. You get a report with the bottlenecks and Grafana k6 tests that run in GitLab CI or GitHub Actions before each release.")

CHECKS = [
    ("Workload modeling",
     "I derive realistic scenarios, request rates and peaks from production logs and metrics. Performance "
     "targets are defined as SLOs: p95 and p99 latency, error rate and throughput."),
    ("Tests as code",
     "Scenarios in JavaScript or TypeScript, test data generators, shared modules. HTTP, gRPC and "
     "WebSocket, plus Kafka and custom protocols through Go extensions."),
    ("CI/CD integration",
     "A short smoke test on every merge request and a full run on a schedule or before a release. "
     "Thresholds turn into an exit code, so the pipeline in GitLab CI or GitHub Actions fails on a "
     "regression."),
    ("Metrics and release comparison",
     "Results go to Prometheus and Grafana next to your system metrics, so you can see which release "
     "slowed the service down and on which endpoint."),
]

RESULTS = [
    "A repository with tests, test data generators and documentation.",
    "Pipeline jobs with thresholds agreed with the team.",
    "A Grafana dashboard for test runs and release comparison.",
    "Knowledge transfer: your team can write new scenarios and analyze the results independently.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: load testing in CI, from scratch to a report"),
    ("https://habr.com/ru/articles/1113818/", "Vibe coding and load testing: keeping code fast in the age of AI agents"),
    ("https://habr.com/ru/articles/1114758/", "White-box or black-box: what load testing costs in tokens"),
]

FAQ = [
    ("Won't load tests slow down the pipeline?",
     "Not if the runs are split. Every merge request gets a short test of a few minutes covering the key "
     "scenarios. Soak and peak load tests run separately, on a schedule or before a release."),
    ("Can we migrate to k6 from JMeter?",
     "Yes, gradually. Scenarios are migrated in order of priority, and the results of the old and new "
     "tests are compared on the same environment. Both suites can run side by side until the migration "
     "is complete."),
    ("Do we need a paid Grafana Cloud plan?",
     "No. k6 is open source, tests run on your own CI runners and metrics go to your own Prometheus. "
     "Grafana Cloud can be added later if you need distributed test runs."),
    ("How long does the implementation take?",
     "It depends on the number of scenarios and how ready the test environment is; the timeline is fixed "
     "in the contract after the consultation. I work iteratively: one key scenario reaches the pipeline "
     "first, then the rest are added."),
    ("How much does it cost?",
     "The initial consultation is $100. We go through your system and the task, and afterwards I quote "
     "the cost and timeline. The price is fixed in the contract before work starts."),
]

build(sys.argv[1], lang="en", key="k6", crumb="Load testing with k6",
      title=TITLE, desc=DESC, h1=H1, lead=LEAD,
      secondary=("k6 documentation", "https://grafana.com/docs/k6/latest/"),
      checks_title="What I do", checks=CHECKS, results=RESULTS,
      tool_title="Why k6",
      tool_html=("      <p>k6 tests are written as code, go through code review and are reused like any other "
                 "code. The load generator is written in Go and is resource-efficient, so a single machine "
                 "can run thousands of virtual users. k6 can be extended with Go modules: that is how I built "
                 '<a href="/en/sip-voip-load-testing/">xk6-sip for telephony testing</a>, which is listed in '
                 "the official Grafana k6 extension registry.</p>"),
      articles=ARTICLES, faq=FAQ,
      service_name="Load testing with Grafana k6 and CI/CD integration",
      service_type="Load testing",
      footer_note="If you need load testing in your CI/CD pipeline, email me and we'll discuss your project.")
