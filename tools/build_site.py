import html, json, datetime, os, re, sys, urllib.request
E = html.escape
OUT = os.environ.get('OUT', '_site')
os.makedirs(OUT, exist_ok=True)
USER = 'HannaBeshoy'
SKIP = {'hannabeshoy.github.io', 'hannabeshoy'}
GH = 'https://github.com/HannaBeshoy/'
LI = 'https://www.linkedin.com/in/hannabeshoy'
SITE = 'https://hannabeshoy.github.io/'
TODAY = datetime.date.today().isoformat()

TRACKS = [
    ('fpga', 'FPGA, digital design and chips', 'Verilog designs taken from simulation to the board, then proved and pushed down to transistor level.', [
        ('tablet-bottling-fpga', 'Tablet-bottling controller', 'Verilog controller on a Nexys 4 DDR (Artix-7): keypad preset, counters, a Moore FSM and an 8-digit display. Self-checking testbenches.', 'Tested on the board', ['Verilog', 'Artix-7', 'FSM']),
        ('tablet-bottling-formal', 'Formal proof of the controller', 'Bounded model checking and k-induction with yosys-smtbmc and Z3, plus SAT equivalence checking with a hand-written DPLL solver. Found and fixed a real design bug.', 'Proved', ['Formal verification', 'Z3', 'SAT']),
        ('tablet-bottling-verification', 'Coverage and fault injection', 'Random verification with functional coverage and a fault-injection safety analysis (FMEA) of the same controller.', 'Simulated', ['Verification', 'Functional safety']),
        ('fpga-mac-neuron', 'MAC neuron accelerator', 'Multiply-accumulate neuron in Verilog: ASM-chart controller, constant-time shift-and-add multiplier (timing side channel removed), weight ROM, Clocking Wizard.', 'Tested on the board', ['Verilog', 'Vivado', 'Hardware security']),
        ('mac-neuron-sky130', 'From transistor to chip (SKY130)', 'Standard cells simulated in ngspice and the MAC neuron taken through an open chip flow on the SkyWater 130 nm process.', 'Simulated', ['ASIC', 'OpenLane', 'ngspice']),
    ]),
    ('lidar', 'LiDAR, sensors and embedded systems', 'The building blocks of my thesis car: power, filtering, sensing and real-time firmware.', [
        ('lidar-power-board', 'LiDAR power and interface board', '12 V to 5 V buck with type III compensation, UART level shifter, PWM motor driver and current sense for a 2D LiDAR and an FPGA. 32 self-checking SPICE checks.', 'Simulated', ['Analog', 'LTspice', 'ngspice']),
        ('lidar-scan-filtering', 'LiDAR scan filtering', 'Noise model and 7 filters compared on 200 scans in MATLAB/Octave; a fixed-point median filter ready for an FPGA.', 'Simulated', ['DSP', 'MATLAB', 'Fixed point']),
        ('ultrasonic-vs-lidar', 'Ultrasonic vs LiDAR distance', 'Temperature-compensated HC-SR04 meter (Arduino + MATLAB), error budget and where ultrasonic covers LiDAR blind spots.', 'Simulated', ['Arduino', 'Sensors', 'Physics']),
        ('uart-ring-buffer', 'Lock-free UART ring buffer', 'Single-producer single-consumer ring buffer in C for AVR, 2,323 unit checks and a self-test in the simavr simulator.', 'CI tested', ['C', 'AVR', 'Interrupts']),
        ('esp32-network-node', 'ESP32 SNMP sensor node', 'Own SNMP agent (v1/v2c) with a private MIB, a host simulator with 76 tests including fuzzing, packet captures.', 'CI tested', ['ESP32', 'C++', 'SNMP']),
        ('java-serial-monitor', 'Java serial sensor monitor', 'Java 21 desktop monitor for an Arduino node: checksummed protocol, threads, statistics, alarms, sessions, streams, Swing live view.', 'CI tested', ['Java', 'JUnit', 'Serial']),
        ('bearing-anomaly-detection', 'Edge-AI bearing fault detection', 'Envelope analysis and an autoencoder trained on healthy bearings only, quantised to int8 with C inference for microcontrollers.', 'Simulated', ['TinyML', 'Python', 'Vibration']),
    ]),
    ('systems', 'Linux, networks and security', 'The Raspberry Pi side of the car and the network around it.', [
        ('pi-serial-logger', 'Raspberry Pi serial logger in C', 'termios, fork and pipe, signals with a self-pipe, a select-based TCP/UDP server, daily CSV logs and a systemd unit.', 'Simulated', ['C', 'POSIX', 'Linux']),
        ('pi-gateway-hardening', 'Pi gateway hardening', 'Key-only SSH, a minimal sudoers rule, nftables default-drop firewall, LUKS-encrypted logs and signed log export; CI hardens a real Ubuntu VM.', 'CI tested', ['Security', 'nftables', 'Bash']),
        ('pi-aws-pipeline', 'Raspberry Pi to AWS pipeline', 'Offline-tolerant S3 uploader, Lambda with exactly-once summaries in DynamoDB, CloudFormation and least-privilege IAM.', 'Tested with moto', ['AWS', 'Python', 'IoT']),
        ('ccna-campus-network', 'Cisco campus network', 'VLANs, Rapid PVST+, LACP, HSRP, DHCP, IPv6 and switch security from one YAML file; Python generates and checks the IOS configs.', 'Packet Tracer', ['CCNA', 'Cisco IOS', 'Automation']),
        ('wpf-sensor-chat', 'C# sensor chat', '.NET 8 TCP client-server chat with PBKDF2 logins, checked file transfer and an ESP32 client posting sensor readings.', 'CI tested', ['C#', '.NET', 'TCP']),
    ]),
    ('data', 'Data, AI and industry software', 'Tools for the production line: statistics, databases, planning and generative AI.', [
        ('production-test-spc', 'Production-test SPC', 'Hypothesis tests, regression, control charts with run rules and EWMA, and process capability with confidence intervals.', 'Done', ['Statistics', 'Python', 'Quality']),
        ('production-test-db', 'Production-test database', '3NF Oracle schema for test stations and measurements, 24 lab-test queries including yield and Cpk, verified on Oracle 23ai and PostgreSQL.', 'CI tested', ['SQL', 'Oracle', 'PostgreSQL']),
        ('GenAI-engineering-assistant', 'GenAI engineering assistant', 'Datasheet PDF to a checked register map and C header; factory failure notes to root causes and a shift report. LangChain and Streamlit.', 'Done', ['LLM', 'LangChain', 'Streamlit']),
        ('astar-path-planning', 'A* on a LiDAR occupancy map', 'BFS, DFS, uniform-cost, greedy, A* and weighted A* compared on a LiDAR grid, with obstacle inflation and path smoothing.', 'Done', ['AI search', 'Python', 'Robotics']),
        ('bezier-path-planning', 'Bézier path planning', 'Smooth robot paths with Hermite and Bézier curves, curvature checks and an Arduino OLED sketch that draws the path.', 'CI tested', ['Geometry', 'MATLAB', 'Arduino']),
        ('labview-daq-monitor', 'LabVIEW DAQ monitor', 'Producer-consumer data-acquisition design for an Arduino node, with a Python reference model and test vectors.', 'Design', ['LabVIEW', 'DAQ']),
        ('abap-production-orders', 'SAP ABAP production orders', 'Z tables, a rule class with 11 ABAP Unit tests and an ALV grid with traffic lights and drill-down.', 'Tested offline', ['SAP', 'ABAP']),
    ]),
]


# ---- Live data from GitHub (the curated list above gives titles, texts and tracks) ----
def api(path):
    req = urllib.request.Request('https://api.github.com' + path, headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'portfolio-build'})
    tok = os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', 'Bearer ' + tok)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


LIVE = {}
try:
    for r in api(f'/users/{USER}/repos?per_page=100&type=owner'):
        if r['fork'] or r['archived'] or r['private'] or r['name'].lower() in SKIP:
            continue
        ci = None
        try:
            runs = api(f"/repos/{USER}/{r['name']}/actions/runs?branch={r['default_branch']}&status=completed&per_page=1")['workflow_runs']
            ci = runs[0]['conclusion'] if runs else None
        except Exception:
            pass
        LIVE[r['name'].lower()] = dict(name=r['name'], desc=r.get('description') or '', topics=r.get('topics') or [],
                                       pushed=r['pushed_at'][:10], ci=ci)
    print('live repos:', len(LIVE))
except Exception as e:
    print('GitHub API not reachable, using the curated list only:', e, file=sys.stderr)


def status_from_topics(topics, default):
    """A repo topic such as status-tested-on-the-board overrides the status label."""
    for t in topics:
        if t.startswith('status-'):
            return t[7:].replace('-', ' ').capitalize()
    return default


curated = set()
for t in TRACKS:
    keep = []
    for repo, title, text, status, tags in t[3]:
        curated.add(repo.lower())
        info = LIVE.get(repo.lower())
        if LIVE and not info:
            continue  # repo made private or deleted: drop it from the site
        if info:
            status = status_from_topics(info['topics'], status)
        keep.append((repo, title, text, status, tags))
    t[3][:] = keep

new = []
for key, info in sorted(LIVE.items(), key=lambda kv: kv[1]['pushed'], reverse=True):
    if key in curated:
        continue
    title = re.sub(r'[-_]+', ' ', info['name']).strip().capitalize()
    tags = [x for x in info['topics'] if not x.startswith('status-')][:3]
    new.append((info['name'], title, info['desc'] or 'New project, details coming soon.',
                status_from_topics(info['topics'], 'In progress'), tags))
if new:
    TRACKS.insert(0, ('new', 'Latest projects', 'Recently started projects, listed automatically from my GitHub.', new))


def month(d):
    return datetime.date.fromisoformat(d).strftime('%b %Y')


n_proj = sum(len(t[3]) for t in TRACKS)


def card(repo, title, text, status, tags):
    board = ' on' if 'board' in status.lower() or 'proved' in status.lower() else ''
    tg = ''.join(f'<li>{E(x)}</li>' for x in tags)
    info = LIVE.get(repo.lower())
    meta = ''
    if info:
        ci = ' · <span class="ci">✓ CI passing</span>' if info['ci'] == 'success' else ''
        meta = f'<span class="meta">Updated {month(info["pushed"])}{ci}</span>'
    return f'''<article class="card">
  <div class="card-top"><span class="status{board}">{E(status)}</span>{meta}</div>
  <h3><a href="{GH}{repo}">{E(title)}</a></h3>
  <p>{E(text)}</p>
  <ul class="tags">{tg}</ul>
  <a class="repo" href="{GH}{repo}">github.com/HannaBeshoy/{E(repo)} →</a>
</article>'''


sections = ''.join(f'''
<section class="track" id="{tid}">
  <div class="track-head"><h2>{E(name)}</h2><p>{E(lead)}</p></div>
  <div class="grid">{''.join(card(*p) for p in projects)}</div>
</section>''' for tid, name, lead, projects in TRACKS)

person = {
    "@context": "https://schema.org", "@type": "Person", "name": "Beshoy Hanna",
    "url": SITE, "jobTitle": "Computer Science Engineering student",
    "affiliation": {"@type": "CollegeOrUniversity", "name": "University of Debrecen"},
    "address": {"@type": "PostalAddress", "addressLocality": "Debrecen", "addressCountry": "HU"},
    "sameAs": [GH.rstrip('/'), LI],
    "knowsAbout": ["FPGA", "Verilog", "Digital design", "Embedded systems", "LiDAR", "Formal verification", "Semiconductors"],
}

DESC = ('Beshoy Hanna, Computer Science Engineering student at the University of Debrecen: FPGA and Verilog designs tested on '
        'the board, formal verification, embedded C, LiDAR sensing and a SkyWater 130 nm chip flow. '
        f'{n_proj} projects on GitHub.')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Beshoy Hanna – Computer Science Engineering Portfolio (FPGA, Embedded, LiDAR)</title>
<meta name="description" content="{E(DESC)}">
<meta name="author" content="Beshoy Hanna">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="Beshoy Hanna – Computer Science Engineering Portfolio">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:url" content="{SITE}">
<meta property="profile:first_name" content="Beshoy">
<meta property="profile:last_name" content="Hanna">
<meta property="og:image" content="{SITE}og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Beshoy Hanna, Computer Science Engineering portfolio">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}og-image.png">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23155e4f'/%3E%3Ctext x='16' y='22' font-family='monospace' font-size='15' font-weight='700' fill='%23fff' text-anchor='middle'%3EBH%3C/text%3E%3C/svg%3E">
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
<style>
:root{{--bg:#f6f5f1;--card:#fff;--fg:#17201d;--muted:#5d6763;--line:#e0ddd5;--accent:#155e4f;--accent-soft:#e3efe9;--on:#1b6b3a;--on-soft:#dff1e4;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root{{--bg:#111614;--card:#18201d;--fg:#e8ece9;--muted:#9aa6a1;--line:#2a3430;--accent:#6cc4ad;--accent-soft:#1d2d28;--on:#7fd59b;--on-soft:#1b2e22;color-scheme:dark}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
a{{color:var(--accent)}}
.wrap{{max-width:1080px;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left));padding-right:max(20px,env(safe-area-inset-right))}}
header.hero{{padding-block:64px 40px;border-bottom:1px solid var(--line)}}
.eyebrow{{font:600 12px/1 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}}
h1{{font-size:clamp(34px,6vw,56px);line-height:1.05;margin:0 0 16px;letter-spacing:-.02em;text-wrap:balance}}
.lead{{font-size:clamp(17px,2.2vw,20px);color:var(--muted);max-width:62ch;margin:0 0 24px}}
.links{{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0;list-style:none}}
.links a{{display:inline-block;padding:9px 16px;border:1px solid var(--line);border-radius:999px;background:var(--card);text-decoration:none;color:var(--fg);font-weight:600;font-size:15px}}
.links a.primary{{background:var(--accent);border-color:var(--accent);color:#fff}}
@media (prefers-color-scheme:dark){{.links a.primary{{color:#0d1412}}}}
.facts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:32px 0 0;padding:0;list-style:none}}
.facts li{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}}
.facts b{{display:block;font-size:22px}} .facts span{{color:var(--muted);font-size:14px}}
nav.toc{{display:flex;flex-wrap:wrap;gap:8px 18px;padding-block:20px;border-bottom:1px solid var(--line);font-size:15px}}
.track{{padding-block:40px 8px}}
.track-head h2{{margin:0 0 4px;font-size:26px;letter-spacing:-.01em}} .track-head p{{margin:0 0 20px;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:8px;min-width:0}}
.card h3{{margin:0;font-size:18px}} .card h3 a{{color:var(--fg);text-decoration:none}} .card h3 a:hover{{color:var(--accent)}}
.card p{{margin:0;color:var(--muted);font-size:15px}}
.status{{font:600 11px/1 ui-monospace,Menlo,Consolas,monospace;text-transform:uppercase;letter-spacing:.06em;padding:5px 8px;border-radius:6px;background:var(--accent-soft);color:var(--accent)}}
.status.on{{background:var(--on-soft);color:var(--on)}}
.card-top{{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}}
.meta{{font-size:12px;color:var(--muted)}} .ci{{color:var(--on)}}
.tags{{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:4px 0 0}}
.tags li{{font-size:12px;border:1px solid var(--line);border-radius:999px;padding:2px 9px;color:var(--muted)}}
.repo{{margin-top:auto;font-size:13px;word-break:break-all;text-decoration:none}}
.about{{padding-block:40px;border-top:1px solid var(--line);margin-top:40px}}
.about h2{{margin:0 0 12px;font-size:26px}} .about p{{max-width:68ch;color:var(--muted)}}
footer{{padding-block:28px 48px;color:var(--muted);font-size:14px;border-top:1px solid var(--line)}}
</style>
</head>
<body>
<header class="hero"><div class="wrap">
  <p class="eyebrow">Computer Science Engineering · University of Debrecen</p>
  <h1>Beshoy Hanna</h1>
  <p class="lead">I design digital hardware and embedded systems: Verilog on FPGAs tested on the board, formal proofs, a chip flow on SkyWater 130 nm, and LiDAR sensing for my thesis car. Looking for FPGA, embedded and hardware internships in 2027.</p>
  <ul class="links">
    <li><a class="primary" href="{GH.rstrip('/')}">GitHub</a></li>
    <li><a href="{LI}">LinkedIn</a></li>
    <li><a href="#about">About and thesis</a></li>
  </ul>
  <ul class="facts">
    <li><b>{n_proj}</b><span>projects on GitHub</span></li>
    <li><b>2</b><span>FPGA designs tested on a Nexys 4 DDR</span></li>
    <li><b>Thesis</b><span>LiDAR distance-keeping controller</span></li>
    <li><b>Debrecen</b><span>Hungary · available now</span></li>
  </ul>
</div></header>
<main class="wrap">
  <nav class="toc" aria-label="Project areas">{''.join(f'<a href="#{t[0]}">{E(t[1])}</a>' for t in TRACKS)}</nav>
  {sections}
  <section class="about" id="about">
    <h2>About and thesis</h2>
    <p>I study Computer Science Engineering (BSc) at the University of Debrecen and work as a student at Schaeffler. For every course I take I build a project at the level of the course, verify it in simulation or with tests in CI, and test it on hardware when the lab or the parts are available; each README says honestly which of these it has.</p>
    <p>My thesis, supervised by Dr. József Sütő, is a <b>LiDAR-based distance-keeping controller for an autonomous model car</b>: a car that keeps a set gap to a leading vehicle, including stop and restart, built on a Raspberry Pi with a LiDAR and GPS. The LiDAR, filtering, power-board and logging projects above are its building blocks.</p>
    <p>Main interests: FPGA and digital design, semiconductors, embedded systems and automotive. Languages: English, Arabic (native), basic Hungarian.</p>
  </section>
</main>
<footer><div class="wrap">© {datetime.date.today().year} Beshoy Hanna · Project list updated {TODAY} from GitHub · <a href="{GH.rstrip('/')}">github.com/HannaBeshoy</a> · <a href="{LI}">LinkedIn</a></div></footer>
</body>
</html>
'''
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>\n')
print('ok', n_proj)
