"""Generate dashboard.html - Part 2: HTML sections"""
import os
path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'dashboard.html')

BODY = """
<!-- OVERVIEW -->
<div id="overview" class="section active">
<h1>Dashboard Overview</h1>
<p class="sub">Real-time energy consumption &amp; outage intelligence</p>
<div class="grid" id="kpi-grid">
 <div class="kpi"><div class="lb">Peak Demand</div><div class="vl blue" id="kpi-peak">--</div><div class="sm" id="kpi-peak-sub">Loading...</div></div>
 <div class="kpi"><div class="lb">Total Records</div><div class="vl green" id="kpi-records">--</div><div class="sm" id="kpi-records-sub">energy records</div></div>
 <div class="kpi"><div class="lb">Total Outages</div><div class="vl amber" id="kpi-outages">--</div><div class="sm" id="kpi-outages-sub">across regions</div></div>
 <div class="kpi"><div class="lb">Active Alerts</div><div class="vl red" id="kpi-alerts">--</div><div class="sm">unresolved</div></div>
</div>
<div class="g2">
 <div class="crd"><h3>&#9889; Energy by Region</h3><div class="cht"><canvas id="ov-chart1"></canvas></div></div>
 <div class="crd"><h3>&#128308; Outage Duration</h3><div class="cht"><canvas id="ov-chart2"></canvas></div></div>
</div>
</div>

<!-- ENERGY -->
<div id="energy" class="section">
<h1>Energy Data</h1>
<p class="sub">Upload, browse, and analyze energy consumption records</p>
<div class="crd">
<h3>&#128228; Upload Energy CSV</h3>
<div class="upload-zone" id="energy-drop" onclick="document.getElementById('energy-file').click()">
<div style="font-size:28px">&#128196;</div>
<p>Drag &amp; drop CSV or click to browse</p>
<input type="file" id="energy-file" accept=".csv">
</div>
<div id="energy-upload-status" style="margin-top:10px"></div>
</div>
<div class="crd"><h3>&#128202; Energy Statistics</h3><div id="energy-stats-box">Loading...</div></div>
<div class="crd">
<h3>&#128203; Records</h3>
<div class="row"><select id="energy-region-filter" onchange="loadEnergyRecords()"><option value="">All Regions</option></select><button class="btn sec" onclick="loadEnergyRecords()">Refresh</button></div>
<div id="energy-table-box"><div class="empty">Loading...</div></div>
<div class="row" style="margin-top:10px"><button class="btn sec" id="energy-prev" onclick="energyPage(-1)">&#8592; Prev</button><span id="energy-page-info" style="font-size:12px;color:var(--muted)"></span><button class="btn sec" id="energy-next" onclick="energyPage(1)">Next &#8594;</button></div>
</div>
</div>

<!-- OUTAGES -->
<div id="outages" class="section">
<h1>Outage Data</h1>
<p class="sub">Upload and explore outage records across regions</p>
<div class="crd">
<h3>&#128228; Upload Outage JSON</h3>
<div class="upload-zone" id="outage-drop" onclick="document.getElementById('outage-file').click()">
<div style="font-size:28px">&#128196;</div>
<p>Drag &amp; drop JSON or click to browse</p>
<input type="file" id="outage-file" accept=".json">
</div>
<div id="outage-upload-status" style="margin-top:10px"></div>
</div>
<div class="crd"><h3>&#128202; Outage Statistics</h3><div id="outage-stats-box">Loading...</div></div>
<div class="crd"><h3>&#128203; Records</h3><div id="outage-table-box"><div class="empty">Loading...</div></div></div>
</div>

<!-- ANALYSIS -->
<div id="analysis" class="section">
<h1>AI Analysis</h1>
<p class="sub">Run the multi-agent analysis pipeline</p>
<div class="crd">
<h3>&#9881; Run Analysis</h3>
<div class="row">
<label style="font-size:12px"><input type="checkbox" id="an-pred" checked> Include Predictions</label>
<label style="font-size:12px"><input type="checkbox" id="an-alerts" checked> Include Alerts</label>
<label style="font-size:12px">Forecast Days: <input type="number" id="an-days" value="7" min="1" max="30" style="width:55px"></label>
</div>
<button class="btn grn" id="run-analysis-btn" onclick="runAnalysis()">&#9654; Run Comprehensive Analysis</button>
<div id="analysis-result" style="margin-top:14px"></div>
</div>
<div class="crd"><h3>&#128203; Analysis History</h3><div id="analysis-history-box"><div class="empty">Loading...</div></div></div>
</div>

<!-- PREDICTIONS -->
<div id="predictions" class="section">
<h1>Predictions</h1>
<p class="sub">Demand forecasting and anomaly detection</p>
<div class="g2">
<div class="crd">
<h3>&#128200; Generate Forecast</h3>
<div class="row"><input type="text" id="fc-region" placeholder="Region (blank=all)"><input type="number" id="fc-days" value="7" min="1" max="30" style="width:55px"><button class="btn" onclick="genForecast()">Generate</button></div>
<div id="forecast-result"></div>
</div>
<div class="crd">
<h3>&#128269; Detect Anomalies</h3>
<div class="row"><input type="number" id="anom-cont" value="0.1" min="0.01" max="0.5" step="0.01" style="width:70px" placeholder="Contamination"><button class="btn" onclick="detectAnomalies()">Detect</button></div>
<div id="anomaly-result"></div>
</div>
</div>
<div class="crd"><h3>&#128203; Latest Predictions</h3><div id="pred-table-box"><div class="empty">Loading...</div></div></div>
</div>

<!-- ALERTS -->
<div id="alerts" class="section">
<h1>Alerts</h1>
<p class="sub">Monitor and manage system alerts</p>
<div class="g2">
<div class="crd"><h3>&#128680; Active Alerts</h3><div id="active-alerts-box"><div class="empty">Loading...</div></div></div>
<div class="crd"><h3>&#128202; Alert Distribution</h3><div class="cht"><canvas id="alert-chart"></canvas></div></div>
</div>
<div class="crd"><h3>&#128203; Alert History</h3><div id="alert-history-box"><div class="empty">Loading...</div></div></div>
</div>

<!-- HEALTH -->
<div id="health" class="section">
<h1>System Health</h1>
<p class="sub">Live status and diagnostics</p>
<div class="grid" style="max-width:600px">
<div class="kpi"><div class="lb">API Status</div><div class="vl green" id="h-status">--</div></div>
<div class="kpi"><div class="lb">Version</div><div class="vl blue" id="h-version">--</div></div>
<div class="kpi"><div class="lb">Database</div><div class="vl" id="h-db">--</div></div>
<div class="kpi"><div class="lb">Last Check</div><div class="vl" id="h-time" style="font-size:14px">--</div></div>
</div>
<button class="btn" onclick="loadHealth()" style="margin-top:8px">&#128260; Refresh</button>
</div>
</div><!-- end main -->
<div class="toast" id="toast"></div>
"""

with open(path, 'a', encoding='utf-8') as f:
    f.write(BODY)

print("Part2 written OK")
