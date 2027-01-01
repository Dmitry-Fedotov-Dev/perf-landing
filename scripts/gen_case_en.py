"""Case study /en/case-study-streaming-cpu/. Argument: path to site/.

All figures come from LOAD_REPORT.md in github.com/Dmitry-Fedotov-Dev/kontakt, section of 7 October 2026."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, build_article

TITLE = "Case Study: 3.5x Less CPU Under Load | Dmitry Fedotov"
DESC = ("How load testing found the limit of a streaming service on 2 vCPUs: 2.4% audio loss at 2,000 listeners. "
        "After two changes the loss is gone and CPU at 950 listeners is 3.5x lower.")
H1 = "Case study: 3.5x less CPU on a streaming service"
LEAD = ("An internet radio service written in Go streams audio over WebSocket from a 2 vCPU server. A load test showed "
        "where it starts losing audio and where the CPU time goes. It is my own project, so the numbers, the method and the code are all public.")
REPORT = f"{GH}/kontakt/blob/main/LOAD_REPORT.md"

SECTIONS = [
    ("result", "Result", """      <div class="tbl"><table>
        <thead><tr><th>Metric</th><th>Before</th><th>After</th></tr></thead>
        <tbody>
          <tr><th>Service CPU, 950 listeners</th><td>1.31 cores</td><td>0.37 cores</td></tr>
          <tr><th>Service CPU, 2,000 listeners</th><td>1.48 cores</td><td>0.64 cores</td></tr>
          <tr><th>Audio loss, 2,000 listeners</th><td>2.4%</td><td>0%</td></tr>
        </tbody>
      </table></div>
      <p>The server stayed the same: 2 vCPUs and 4 GB of memory. No new hardware was needed.</p>"""),
    ("problem", "The problem", """      <p>At 2,000 listeners audio started dropping out, although the server's dropped-frame counter stayed at zero. Frames were sent but arrived late: the CPU was fully loaded and the listener's buffer ran empty.</p>
      <p>The server-side loss counter gave no warning. The problem showed up only when measured from the listener's side: the load generator checked every frame and calculated how much silence a person would have heard.</p>"""),
    ("cause", "What the measurements showed", """      <ul>
        <li>At 950 listeners the Caddy reverse proxy used more CPU than the radio service itself: 0.75 cores versus 0.56.</li>
        <li>Every audio frame was sent as a separate WebSocket message, and each one had to be forwarded and encrypted.</li>
      </ul>"""),
    ("fix", "What I changed", """      <ol>
        <li>Frames are sent in batches of five, one message per 100 ms of audio. CPU at 950 listeners fell from 1.31 to 0.79 cores.</li>
        <li>The radio service encrypts audio connections itself, bypassing the proxy. CPU fell to 0.37 cores.</li>
      </ol>
      <p>I tested each change separately, with the same test on the same server, so the effect of each one is visible.</p>"""),
    ("limits", "Limits of the test", f"""      <p>The load generator ran on the same server, so service CPU was counted separately, per process. The test did not measure network throughput. The new version's limit was not reached: at 2,000 listeners the server was 57% busy, including the generator.</p>
      <p>The full report with the method and the other measurements: <a href="{REPORT}">LOAD_REPORT.md on GitHub</a> (in Russian). Clients get a report of the same kind: the system's limit, the cause, a plan of changes and a repeat measurement.</p>"""),
]

FAQ = [
    ("Can we expect the same result?",
     "I can't promise a figure in advance: it depends on what hits its limit first. That is why measurement comes first, "
     "then a plan of changes with the expected effect, and only then a decision on what to do."),
    ("Why is this your own project and not a client's?",
     "Because it can be shown in full, with the code and the raw measurements. I don't publish client data "
     "without permission."),
]

build_article(sys.argv[1], lang="en", key="case", crumb="Case study", title=TITLE, desc=DESC, h1=H1, lead=LEAD,
              sections=SECTIONS, faq=FAQ, published="2027-01-01", modified="2027-01-01",
              about=["Load testing", "Performance optimization", "WebSocket", "Go", "Caddy"],
              parent="audit", parent_crumb="Performance audit",
              footer_note="If your system is running out of CPU or dropping requests under load, email me and we'll discuss it.")
