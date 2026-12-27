"""/en/scalability-testing/. Argument: path to site/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagelib import GH, build

TITLE = "Scalability Testing and Capacity Planning | Dmitry Fedotov"
DESC = ("Prepare your system for growth: load testing before you scale, capacity planning, autoscaling "
        "checks and a plan of architecture and database changes.")
H1 = "Scalability testing and capacity planning"
LEAD = ("I help build systems that grow with their users. Before a campaign, a new region or a major "
        "customer, you will know how much load the system can take and what to change in advance.")

CHECKS = [
    ("Load forecast",
     "Using your metrics and growth plans, we estimate the requests and data the system will receive "
     "and turn that into a load profile."),
    ("Testing before growth",
     "We apply the future load to a test environment and check the headroom in response time, errors "
     "and resources."),
    ("Horizontal scaling",
     "We check whether throughput grows with the number of instances and whether autoscaling keeps up."),
    ("Database and queues",
     "We look at what adding instances does not scale: connections, locks, partitions and consumer lag."),
]
RESULTS = [
    "Capacity plan: the resources needed for current and future load.",
    "Change plan: what to do before growth and what can wait.",
    "Load tests you can repeat before each stage of growth.",
    "Metrics and thresholds that show when headroom is running out.",
]
ARTICLES = []
FAQ = [
    ("The system works fine now. Why test it?",
     "To find the limit before your users do. If there is enough headroom, you get measurements that "
     "confirm it and avoid paying for servers you don't need."),
    ("Can't we just add servers?",
     "You can if the system scales horizontally. Often the limit is a shared database, locks or a "
     "connection pool, and new servers don't move it. A test shows this in advance."),
    ("When should we start?",
     "Before the launch or campaign date is set, so there is time for changes and a repeat measurement."),
    ("How much does it cost?",
     "The initial consultation costs $100. We go through your system and growth plans, and then I give "
     "you the price and timeline. The price is fixed in the contract before work starts."),
]

build(sys.argv[1], lang="en", key="scale", crumb="Scalability testing",
      title=TITLE, desc=DESC, h1=H1, lead=LEAD,
      secondary=("Open source on GitHub", GH),
      checks_title="What I do", checks=CHECKS, results=RESULTS,
      tool_title="Approach",
      tool_html=("      <p>Scalability is proven by measurement: we add resources, repeat the test and check "
                 "whether throughput grew in proportion. If it didn't, we look for the shared resource that "
                 "limits it.</p>"),
      articles=ARTICLES, faq=FAQ,
      service_name="Scalability testing and capacity planning",
      service_type="Scalability testing",
      footer_note="If you are planning for growth and want to test the system first, email me and we'll discuss it.")
