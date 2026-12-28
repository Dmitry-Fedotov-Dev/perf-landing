"""Article /en/asterisk-freeswitch-load-testing/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, build_article

TITLE = "Asterisk and FreeSWITCH Load Testing | Dmitry Fedotov"
DESC = ("How to prepare Asterisk or FreeSWITCH for a load test, which limits are hit first and what to "
        "watch during a run. Calls with audio through Grafana k6 and xk6-sip.")
H1 = "Asterisk and FreeSWITCH load testing"
LEAD = ("How to prepare Asterisk or FreeSWITCH for a load test, which limits are hit first and what to watch "
        "on the PBX side during a run. I drive calls with xk6-sip: subscribers register, call each other "
        "through the PBX and check that they hear the other party.")

SECTIONS = [
    ("prepare", "Preparing the test environment", """      <ul>
        <li>Test subscribers: PJSIP endpoints in Asterisk or users in the FreeSWITCH directory. For xk6-sip, their list with passwords and numbers goes into a CSV file.</li>
        <li>A separate dialplan context with test numbers and no route to carriers, so you don't pay for test traffic.</li>
        <li>G.711 (PCMU or PCMA) on both sides. If production calls are transcoded to G.729 or Opus, that load is assessed separately: transcoding takes a noticeable share of CPU.</li>
        <li>PBX and server metrics (CPU per core, memory, network, channel count) go to the same Prometheus as the test metrics, so both are on one timeline.</li>
      </ul>"""),
    ("asterisk", "Asterisk: what hits the limit first", """      <ul>
        <li>The RTP port range in <code>rtp.conf</code> (<code>rtpstart</code>, <code>rtpend</code>). Every call leg needs a port, and when they run out the call connects with no audio. In the test this shows as a drop in <code>rtp_audio_heard</code> while the call success rate stays normal.</li>
        <li><code>maxcalls</code> and <code>maxload</code> in <code>asterisk.conf</code>: when set, Asterisk rejects calls above them.</li>
        <li>The process open file limit (<code>LimitNOFILE</code> in systemd or <code>ulimit -n</code>).</li>
        <li>Taskprocessor queues: overflow warnings in the log and <code>core show taskprocessors</code> show that PJSIP or the dialplan can't keep up with events.</li>
        <li>Heavy dialplan operations: database lookups, AGI, and call recording to a slow disk.</li>
      </ul>
      <p>During a run: <code>core show channels count</code> for active channels and calls, and the log for warnings and errors.</p>"""),
    ("freeswitch", "FreeSWITCH: what hits the limit first", """      <ul>
        <li><code>max-sessions</code> and <code>sessions-per-second</code> in <code>switch.conf.xml</code>. Tests often hit the stock values (1,000 sessions and 30 per second) before they hit the hardware.</li>
        <li>The RTP port range (<code>rtp-start-port</code>, <code>rtp-end-port</code>), with the same symptom as in Asterisk: the call is up, the audio isn't.</li>
        <li>The process open file limit and thread count.</li>
        <li>Lua scripts or ESL applications that handle every call: under load their latency turns into longer call setup times.</li>
      </ul>
      <p>During a run: <code>fs_cli -x "show calls count"</code> and <code>fs_cli -x status</code>, which shows current and peak sessions and the session rate.</p>"""),
    ("load", "How to apply load", """      <p>Raise the load in steps and hold each step for a few minutes to see where call setup time grows and failures begin. In an xk6-sip scenario one virtual user drives one call at a time, so the VU count roughly equals the number of concurrent calls.</p>
<pre><code>export const options = {
  scenarios: {
    calls: {
      executor: 'ramping-vus',
      stages: [
        { target: 100, duration: '5m' },
        { target: 100, duration: '10m' },
        { target: 300, duration: '5m' },
        { target: 300, duration: '10m' },
      ],
    },
  },
  thresholds: {
    sip_call_success: ['rate&gt;0.99'],
    sip_call_setup_time: ['p(95)&lt;500'],
    rtp_audio_heard: ['rate&gt;0.99'], // no one-way audio
  },
};</code></pre>
      <p>If the call rate matters more than the number of concurrent calls in production, step by CPS instead: shorter hold time, more calls per second.</p>"""),
    ("watch", "What to look at in the results", f"""      <ul>
        <li>Call success rate (ASR) and failure codes: 503 and 486 under load point to different problems.</li>
        <li>Call setup time and post-dial delay (PDD) as percentiles, not averages.</li>
        <li>Audio presence (<code>rtp_audio_heard</code>), RTP loss and jitter per call leg.</li>
        <li>Voice quality against a reference phrase on a sample of calls: drop-outs and a clipped first word often appear before call failures.</li>
        <li>The load generator itself: if it is saturated, the result says nothing about the PBX. The xk6-sip dashboard shows generator CPU, memory and traffic next to call metrics.</li>
      </ul>
      <p>Tool: <a href="{GH}/xk6-sip">xk6-sip on GitHub</a>. Comparison with SIPp: <a href="/en/sipp-vs-xk6-sip/">SIPp vs xk6-sip</a>.</p>"""),
]

FAQ = [
    ("Does this work for FreePBX and other Asterisk-based PBXs?",
     "Yes. FreePBX and similar systems run on top of Asterisk: test subscribers and the dialplan are set "
     "up through their interface, and the limits are the same as in Asterisk."),
    ("What about Kamailio and OpenSIPS?",
     "Yes, as SIP proxies in front of a PBX. If media doesn't pass through the proxy and only signaling "
     "capacity matters, SIPp is sometimes enough. If you need to know that calls behind the proxy carry "
     "audio, use xk6-sip."),
    ("Which codecs are supported?",
     "xk6-sip sends and receives audio in G.711 (PCMU and PCMA) over UDP. Transcoding load to other "
     "codecs is assessed separately."),
    ("Can we test a production PBX?",
     "A staging environment or a separate tenant is best. Without one, load is applied during off-peak "
     "hours with limited intensity and test numbers, and external carriers are replaced with mocks."),
]

build_article(sys.argv[1], lang="en", key="pbx", crumb="Asterisk and FreeSWITCH", title=TITLE, desc=DESC,
              h1=H1, lead=LEAD, sections=SECTIONS, faq=FAQ, published="2026-12-29", modified="2026-12-29",
              about=["Asterisk", "FreeSWITCH", "Load testing", "SIP", "VoIP", "xk6-sip"],
              footer_note="If you need to load test Asterisk or FreeSWITCH, email me and we'll discuss your project.")
