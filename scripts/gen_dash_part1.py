"""Generate dashboard.html - Part 1: HTML head + CSS + nav"""
import os
os.makedirs(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static'), exist_ok=True)
path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'dashboard.html')

CSS = """
:root{--bg:#0a0e1a;--card:#111827;--border:#1f2937;--blue:#00d4ff;--green:#00ff88;--amber:#ffb800;--red:#ff4757;--text:#e2e8f0;--muted:#6b7280;--card2:#0d1117}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Inter",sans-serif;background:var(--bg);color:var(--text);display:flex;min-height:100vh;overflow-x:hidden}
nav{width:230px;min-height:100vh;background:var(--card);border-right:1px solid var(--border);display:flex;flex-direction:column;padding:24px 0;position:fixed;top:0;left:0;z-index:100}
nav .logo{padding:0 20px 20px;font-family:"Space Grotesk",sans-serif;font-size:17px;font-weight:700;color:var(--blue);border-bottom:1px solid var(--border)}
nav .logo em{color:var(--green);font-style:normal}
nav ul{list-style:none;margin-top:12px;flex:1}
nav ul li a{display:flex;align-items:center;gap:10px;padding:11px 20px;font-size:13px;font-weight:500;color:var(--muted);transition:.2s;cursor:pointer}
nav ul li a:hover,nav ul li a.active{color:var(--text);background:rgba(0,212,255,.08);border-right:3px solid var(--blue)}
.main{margin-left:230px;flex:1;padding:28px 32px;min-width:0}
h1{font-family:"Space Grotesk",sans-serif;font-size:26px;font-weight:700;margin-bottom:6px}
h3{font-size:15px;font-weight:600;margin-bottom:14px}
.sub{color:var(--muted);font-size:13px;margin-bottom:24px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin-bottom:24px}
.kpi{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:18px;transition:.25s}
.kpi:hover{border-color:var(--blue);box-shadow:0 0 24px rgba(0,212,255,.08)}
.kpi .lb{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.6px;margin-bottom:6px}
.kpi .vl{font-size:26px;font-weight:700;font-family:"Space Grotesk",sans-serif}
.kpi .sm{font-size:11px;color:var(--muted);margin-top:3px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}
.blue{color:var(--blue)}.green{color:var(--green)}.amber{color:var(--amber)}.red{color:var(--red)}
.section{display:none}.section.active{display:block}
.crd{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:22px;margin-bottom:18px}
table{width:100%;border-collapse:collapse;font-size:12px}
thead th{text-align:left;padding:9px 10px;color:var(--muted);font-weight:600;border-bottom:1px solid var(--border);font-size:11px;text-transform:uppercase;letter-spacing:.4px}
tbody tr{border-bottom:1px solid var(--border);transition:.12s}
tbody tr:hover{background:rgba(255,255,255,.02)}
tbody td{padding:9px 10px}
.badge{display:inline-block;padding:2px 8px;border-radius:20px;font-size:10px;font-weight:700;text-transform:uppercase}
.badge.critical{background:rgba(255,71,87,.15);color:var(--red)}
.badge.high{background:rgba(255,184,0,.15);color:var(--amber)}
.badge.medium{background:rgba(0,212,255,.15);color:var(--blue)}
.badge.low{background:rgba(0,255,136,.15);color:var(--green)}
.badge.healthy{background:rgba(0,255,136,.15);color:var(--green)}
.badge.unhealthy{background:rgba(255,71,87,.15);color:var(--red)}
.badge.completed{background:rgba(0,255,136,.15);color:var(--green)}
.badge.started{background:rgba(255,184,0,.15);color:var(--amber)}
.badge.failed{background:rgba(255,71,87,.15);color:var(--red)}
.btn{display:inline-flex;align-items:center;gap:6px;background:linear-gradient(135deg,#00d4ff,#0080ff);color:#000;border:none;padding:9px 18px;border-radius:8px;font-size:12px;font-weight:700;cursor:pointer;transition:.2s;font-family:inherit}
.btn:hover{opacity:.85;transform:translateY(-1px)}.btn:active{transform:translateY(0)}
.btn.sec{background:var(--card);color:var(--text);border:1px solid var(--border)}
.btn.grn{background:linear-gradient(135deg,#00ff88,#00cc66);color:#000}
.btn.rd{background:linear-gradient(135deg,#ff4757,#ff2233);color:#fff}
.row{display:flex;gap:10px;align-items:center;margin-bottom:14px;flex-wrap:wrap}
.upload-zone{border:2px dashed var(--border);border-radius:12px;padding:36px;text-align:center;cursor:pointer;transition:.2s}
.upload-zone:hover,.upload-zone.drag{border-color:var(--blue);background:rgba(0,212,255,.04)}
.upload-zone p{color:var(--muted);margin-top:6px;font-size:12px}
.toast{position:fixed;bottom:20px;right:20px;background:var(--card);border:1px solid var(--border);padding:12px 18px;border-radius:10px;font-size:12px;z-index:999;opacity:0;transform:translateY(10px);transition:.3s;max-width:300px}
.toast.show{opacity:1;transform:translateY(0)}
.toast.ok{border-color:var(--green);color:var(--green)}
.toast.err{border-color:var(--red);color:var(--red)}
.spin{border:2px solid var(--border);border-top-color:var(--blue);border-radius:50%;width:16px;height:16px;animation:sp .6s linear infinite;display:inline-block;vertical-align:middle}
@keyframes sp{to{transform:rotate(360deg)}}
.empty{text-align:center;padding:36px;color:var(--muted);font-size:13px}
select,input[type=text],input[type=number]{background:var(--bg);border:1px solid var(--border);color:var(--text);padding:7px 10px;border-radius:7px;font-size:12px;outline:none;font-family:inherit}
select:focus,input:focus{border-color:var(--blue)}
.cht{position:relative;height:260px}
pre{background:var(--card2);border:1px solid var(--border);border-radius:8px;padding:14px;font-size:11px;overflow-x:auto;white-space:pre-wrap;color:var(--green);max-height:300px;overflow-y:auto}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:900px){.g2{grid-template-columns:1fr}}
@media(max-width:768px){nav{width:56px;overflow:hidden}.main{margin-left:56px}.nav-text{display:none}}
"""

NAV = """
<nav>
 <div class="logo">&#9889; Energy<em>AI</em></div>
 <ul>
  <li><a class="active" onclick="go('overview')">&#127968; <span class="nav-text">Overview</span></a></li>
  <li><a onclick="go('energy')">&#9889; <span class="nav-text">Energy Data</span></a></li>
  <li><a onclick="go('outages')">&#128308; <span class="nav-text">Outages</span></a></li>
  <li><a onclick="go('analysis')">&#129504; <span class="nav-text">Analysis</span></a></li>
  <li><a onclick="go('predictions')">&#128200; <span class="nav-text">Predictions</span></a></li>
  <li><a onclick="go('alerts')">&#128680; <span class="nav-text">Alerts</span></a></li>
  <li><a onclick="go('health')">&#128154; <span class="nav-text">Health</span></a></li>
 </ul>
 <div style="padding:12px 16px;border-top:1px solid var(--border);font-size:10px;color:var(--muted)">v2.5.0 &middot; <a href="/docs" style="color:var(--blue)">API Docs</a></div>
</nav>
"""

with open(path, 'w', encoding='utf-8') as f:
    f.write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Energy AI System &mdash; Dashboard</title>
<meta name="description" content="AI-powered energy consumption and outage analysis dashboard">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;family=Space+Grotesk:wght@500;700&amp;display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>{CSS}</style>
</head>
<body>
{NAV}
<div class="main">
''')

print(f"Part1 written to {path}")
