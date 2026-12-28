"""Article /en/sipp-vs-xk6-sip/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, GRAFANA_POST, build_article

TITLE = "SIPp vs xk6-sip: Which to Use for PBX Load Testing | Dmitry Fedotov"
DESC = ("SIPp and xk6-sip compared for SIP/VoIP load testing: signaling, audio and voice quality, "
        "scenarios, metrics and CI. When each tool fits and how to use them together.")
H1 = "SIPp vs xk6-sip: which to use for PBX load testing"
LEAD = ("SIPp has long been the standard tool for SIP load. xk6-sip is a Grafana k6 extension for telephony "
        "that I built and maintain. They solve different problems: SIPp is good at loading signaling, "
        "xk6-sip checks that subscribers can still hear each other under load. Here is how they differ and "
        "when to pick which.")

TABLE = """      <div class="tbl">
      <table>
        <thead><tr><th scope="col"></th><th scope="col">SIPp</th><th scope="col">xk6-sip</th></tr></thead>
        <tbody>
          <tr><th scope="row">What it checks</th><td>Signaling: response codes, timings, retransmissions</td><td>Signaling and audio in the same call</td></tr>
          <tr><th scope="row">Scenarios</th><td>XML, a separate scenario and process for each side (UAC, UAS)</td><td>JavaScript, both sides of a call in one script</td></tr>
          <tr><th scope="row">Audio</th><td>Can send RTP (pcap, rtpstream) but does not check what arrives on the other side</td><td>Audio presence, one-way audio, voice quality score against a reference phrase, DTMF</td></tr>
          <tr><th scope="row">Subscriber features</th><td>Anything, if you write the messages by hand</td><td>Registration, hold, blind and attended transfer (REFER, Replaces), PRACK and session timers as ready-made methods</td></tr>
          <tr><th scope="row">Transport</th><td>UDP, TCP, TLS, SCTP</td><td>UDP</td></tr>
          <tr><th scope="row">Codecs</th><td>Any, when RTP is replayed from a capture</td><td>G.711 (PCMU, PCMA)</td></tr>
          <tr><th scope="row">Metrics</th><td>Statistics on screen and in CSV</td><td>k6 metrics, Prometheus and a ready Grafana dashboard (ASR, SEER, setup time, voice quality)</td></tr>
          <tr><th scope="row">CI</th><td>Exit code based on failed calls</td><td>k6 thresholds and a JUnit report per step of functional tests</td></tr>
          <tr><th scope="row">License</th><td>GPL-2.0</td><td>Apache-2.0</td></tr>
        </tbody>
      </table>
      </div>"""

SECTIONS = [
    ("short", "At a glance", TABLE),
    ("sipp", "Where SIPp is stronger", """      <ul>
        <li>Signaling capacity of proxies, SBCs and registrars (Kamailio, OpenSIPS) where there is no media or it bypasses them.</li>
        <li>SIP over TCP, TLS or SCTP.</li>
        <li>Non-standard and malformed messages: how the system handles errors and unexpected headers.</li>
        <li>Very high call rates from one machine: SIPp is written in C++ and does little beyond sending messages.</li>
      </ul>"""),
    ("xk6", "Where xk6-sip is stronger", """      <ul>
        <li>A call answered with 200 OK but carrying silence. SIPp counts it as successful; xk6-sip checks the signal level on every call leg.</li>
        <li>One-way audio after a PBX upgrade, a NAT change or running out of RTP ports: the <code>rtp_audio_heard</code> metric shows the share of legs that heard the other side.</li>
        <li>Voice quality under load: <code>compareAudio()</code> compares what was heard with a reference phrase and scores it from 0 to 1, flagging drop-outs and a clipped first word.</li>
        <li>Subscriber scenarios: hold, transfers, DTMF, IVR prompt and announcement checks against a recording.</li>
        <li>Tests as code: a JavaScript script lives in Git and goes through code review, and thresholds turn a regression into a failed pipeline.</li>
        <li>Call and audio metrics in Grafana next to PBX and load generator metrics. Only failed calls are recorded.</li>
      </ul>"""),
    ("example", "What a scenario looks like", """      <p>One k6 virtual user drives both sides of a call: A calls B through the PBX under test, B answers and checks that it hears A.</p>
<pre><code>import sip from 'k6/x/sip';
import { check } from 'k6';

const a = new sip.Device({ device: 'a', registrar: 'sip:pbx:5060', user: '701@pbx', pass: '...', ext: '701' });
const b = new sip.Device({ device: 'b', registrar: 'sip:pbx:5060', user: '702@pbx', pass: '...', ext: '702' });

export default function () {
  const out = a.call({ callee: b, aon: 'ext' });
  const inc = b.expectCall({ caller: a, aon: 'ext', timeout: '5s' });
  inc.accept();
  check(out, { 'connected': (c) =&gt; c.expectConnected() });
  check(inc, { 'B hears A': (c) =&gt; c.isHeard('3s') });
  inc.hangup();
}

export function teardown() { sip.shutdown(); }</code></pre>
      <p>The same call in SIPp takes two XML scenarios, two processes and a separate audio check, which SIPp does not have.</p>"""),
    ("choose", "How to choose", """      <ul>
        <li>You need to load a proxy or SBC with signaling, test TLS or see how it reacts to malformed messages: SIPp.</li>
        <li>You need to know how many calls a PBX can handle and whether audio holds up: xk6-sip.</li>
        <li>You need telephony regression tests in CI after every upgrade: xk6-sip, which ships functional scenarios and a JUnit report.</li>
      </ul>
      <p>The two work together: SIPp measures the proxy's signaling capacity while xk6-sip checks calls with audio through the PBX behind it.</p>"""),
    ("limits", "xk6-sip limitations", f"""      <p>What xk6-sip does not do yet: SIP over UDP only, audio in G.711 only, no SRTP or WebRTC.
      Recording calls for quality scoring costs 32 KB of memory per second of each leg, so under heavy load
      quality is scored on a sample of calls. Sending RTP is cheap: about 1,000 concurrent media streams take
      roughly 0.6 CPU core on Linux. Details and source: <a href="{GH}/xk6-sip">xk6-sip on GitHub</a>
      and the <a href="{GRAFANA_POST}">announcement on Grafana Community</a>.</p>"""),
]

FAQ = [
    ("Can SIPp scenarios be ported to xk6-sip?",
     "There is no automatic converter; scenarios are rewritten in JavaScript. They usually get shorter: "
     "both sides of a call fit in one script, and registration, authentication, hold and transfers are "
     "ready-made methods."),
    ("How many calls can one xk6-sip load generator handle?",
     "It depends on the scenario and the machine. Media is cheap: about 1,000 concurrent RTP streams "
     "on 0.6 CPU core on Linux. If one generator is not enough, run several; the dashboard separates "
     "their metrics by the generator tag."),
    ("Do I still need SIPp if I have xk6-sip?",
     "For a PBX where audio matters, usually not. SIPp stays useful for proxies without media, SIP over "
     "TCP or TLS, and testing how a system reacts to non-standard messages."),
]

build_article(sys.argv[1], lang="en", key="sipp", crumb="SIPp vs xk6-sip", title=TITLE, desc=DESC,
              h1=H1, lead=LEAD, sections=SECTIONS, faq=FAQ, published="2026-12-29", modified="2026-12-29",
              about=["SIPp", "xk6-sip", "Load testing", "SIP", "VoIP"],
              footer_note="If you need to load test a PBX or SIP server, email me and we'll discuss your project.")
