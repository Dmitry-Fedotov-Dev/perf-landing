"""/en/sip-voip-load-testing/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, GRAFANA_POST, build

TITLE = "SIP/VoIP Load Testing Services | Dmitry Fedotov"
DESC = ("Load testing for PBXs, SIP servers and contact centers on Asterisk, FreeSWITCH and other platforms: how many calls the system can handle and whether audio holds up.")
H1 = "SIP/VoIP and PBX load testing"
LEAD = ("Load testing for PBXs, SIP servers and contact centers on Asterisk, FreeSWITCH and other platforms. You learn how many concurrent calls the system can handle and whether audio drops out under load. I use xk6-sip, a Grafana k6 extension for telephony that I built and maintain.")

CHECKS = [
    ("Capacity",
     "Concurrent calls, calls per second (CPS) and registration rate: at what load call setup time begins "
     "to increase and calls start failing, and which component hits the limit first."),
    ("Audio under load",
     "Check that audio flows both ways and detect one-way audio and crossed media. Score voice quality "
     "against a reference phrase, and measure RTP packet loss and jitter on every call leg."),
    ("Subscriber scenarios",
     "Registration with digest authentication, call initiation and cancellation, hold and resume, blind and attended "
     "transfer, DTMF, and IVR prompt and announcement checks against a recorded reference."),
    ("Regressions after upgrades",
     "Tests in GitLab CI or GitHub Actions: the pipeline fails when the share of failed calls grows or "
     "voice quality drops. Only failed calls are recorded, for later analysis."),
]

RESULTS = [
    "A report covering the system's capacity limit, bottleneck, signaling and voice quality metrics, and a remediation plan.",
    "A repository with scenarios, subscriber data and run instructions.",
    "A Grafana dashboard: calls, voice quality and load generator health next to your PBX metrics.",
    "CI tests that catch telephony regressions before a release.",
]

ARTICLES = [
    ("https://habr.com/ru/articles/1086816/", "xk6-sip: SIP telephony as code"),
    ("https://habr.com/ru/articles/1086950/", "How to check that callers hear each other after a PBX upgrade"),
    ("https://habr.com/ru/articles/1088230/", "xk6-sip: voice quality checks in VoIP/SIP load and functional testing"),
    ("https://habr.com/ru/articles/1087006/", "xk6-sip: monitoring SIP/VoIP load tests"),
    ("https://habr.com/ru/articles/1088254/", "xk6-sip: load testing in CI, from scratch to a report"),
]

FAQ = [
    ("How is this different from SIPp?",
     "SIPp checks signaling: a call answered with 200 OK counts as successful even if there is only "
     "silence. With xk6-sip the subscribers actually talk, and the test checks that the audio arrived and "
     "that its quality is acceptable. Scenarios are written in JavaScript and kept in Git, and metrics go "
     "to Prometheus and Grafana."),
    ("Which PBXs does it work with?",
     "With systems that accept SIP and G.711 audio (PCMU or PCMA): Asterisk, FreeSWITCH, Kamailio, "
     "OpenSIPS and commercial PBXs. Compatibility is checked with a few test calls before the project "
     "starts."),
    ("Do we need a separate test environment?",
     "A staging environment or a separate tenant is best. Without one, load is applied during off-peak "
     "hours with limited intensity and test numbers, and external carriers are replaced with mocks so you "
     "don't pay for test traffic."),
    ("Can we run the tests ourselves?",
     "Yes. xk6-sip is open source under the Apache-2.0 license. I hand over a repository with scenarios "
     "and documentation, and from then on your team or your CI runs the tests."),
    ("How much does it cost?",
     "The initial consultation is $100. We go through your telephony setup and the task, and afterwards I "
     "quote the cost and timeline. The price is fixed in the contract before work starts."),
]

build(sys.argv[1], lang="en", key="sip", crumb="SIP/VoIP",
      title=TITLE, desc=DESC, h1=H1, lead=LEAD,
      secondary=("xk6-sip on GitHub", f"{GH}/xk6-sip"),
      checks_title="What gets tested", checks=CHECKS, results=RESULTS,
      tool_title="The tool",
      tool_html=(f'      <p><a href="{GH}/xk6-sip"><code>xk6-sip</code></a> is listed in the official Grafana k6 '
                 "extension registry. Each k6 virtual user drives real SIP subscribers: they register, call each "
                 "other through the system under test and check what arrives on the other side. More in the "
                 f'<a href="{GRAFANA_POST}">announcement on Grafana Community</a>.</p>\n'
                 '      <p>More: <a href="/en/sipp-vs-xk6-sip/">SIPp vs xk6-sip</a> and '
                 '<a href="/en/asterisk-freeswitch-load-testing/">Asterisk and FreeSWITCH load testing</a>.</p>'),
      articles=ARTICLES, faq=FAQ,
      service_name="SIP/VoIP and PBX load testing",
      service_type="Telephony load and functional testing",
      footer_note="If you need to load test a PBX or SIP server, email me and we'll discuss your project.")
