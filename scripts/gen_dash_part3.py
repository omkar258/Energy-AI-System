"""Generate dashboard.html - Part 3: JavaScript"""
import os
path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'dashboard.html')

JS = r"""<script>
const B='';
let ePage=1,ePages=1;
const $=s=>document.getElementById(s);

function go(id){
 document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
 document.querySelectorAll('nav a').forEach(a=>a.classList.remove('active'));
 $(id).classList.add('active');
 const links=document.querySelectorAll('nav a');
 links.forEach(a=>{if(a.textContent.trim().toLowerCase().includes(id)||a.getAttribute('onclick')?.includes(id))a.classList.add('active')});
 if(id==='overview')loadOverview();
 if(id==='energy'){loadEnergyStats();loadEnergyRecords();}
 if(id==='outages'){loadOutageStats();loadOutageRecords();}
 if(id==='analysis')loadAnalysisHistory();
 if(id==='predictions')loadPredictions();
 if(id==='alerts'){loadActiveAlerts();loadAlertHistory();loadAlertChart();}
 if(id==='health')loadHealth();
}

function toast(msg,ok){
 const t=$('toast');t.textContent=msg;t.className='toast show '+(ok?'ok':'err');
 setTimeout(()=>t.className='toast',3000);
}

async function api(url,opt){
 try{const r=await fetch(url,opt);const d=await r.json();if(!r.ok)throw new Error(d.detail||d.message||r.statusText);return d;}
 catch(e){toast(e.message,false);throw e;}
}

// OVERVIEW
async function loadOverview(){
 try{const s=await api('/api/v1/energy/stats');
  $('kpi-peak').textContent=s.peak_demand.value_mw.toFixed(1)+' MW';
  $('kpi-peak-sub').textContent=s.peak_demand.region;
  $('kpi-records').textContent=s.total_records;
  $('kpi-records-sub').textContent=s.regions.length+' regions';
  const topR=s.regions.slice(0,6);buildBarChart('ov-chart1',topR,topR.map(()=>Math.round(s.average_demand)),'Avg Demand (MW)','#00d4ff');
 }catch(e){$('kpi-peak').textContent='N/A';}
 try{const o=await api('/api/v1/outages/stats');
  $('kpi-outages').textContent=o.total_outages;
  $('kpi-outages-sub').textContent=o.regions_affected+' regions affected';
  buildBarChart('ov-chart2',[o.most_affected_region.region,'Others'],[o.most_affected_region.duration_hours,o.total_duration_hours-o.most_affected_region.duration_hours],'Duration (hrs)','#ffb800');
 }catch(e){$('kpi-outages').textContent='N/A';}
 try{const a=await api('/api/v1/alerts/active');$('kpi-alerts').textContent=a.length;}catch(e){$('kpi-alerts').textContent='0';}
}

function buildBarChart(id,labels,data,label,color){
 const c=$(id);if(!c)return;
 if(c._chart)c._chart.destroy();
 c._chart=new Chart(c,{type:'bar',data:{labels,datasets:[{label,data,backgroundColor:color+'99',borderColor:color,borderWidth:1,borderRadius:6}]},
  options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},scales:{x:{ticks:{color:'#6b7280',font:{size:11}},grid:{display:false}},y:{ticks:{color:'#6b7280',font:{size:11}},grid:{color:'#1f293744'}}}}});
}

// ENERGY
async function loadEnergyStats(){
 try{const s=await api('/api/v1/energy/stats');
  const rg=$('energy-region-filter');if(rg.options.length<=1)s.regions.forEach(r=>{const o=document.createElement('option');o.value=r;o.textContent=r;rg.appendChild(o);});
  $('energy-stats-box').innerHTML=`<div class="grid"><div class="kpi"><div class="lb">Total Records</div><div class="vl blue">${s.total_records}</div></div><div class="kpi"><div class="lb">Peak Demand</div><div class="vl amber">${s.peak_demand.value_mw.toFixed(1)} MW</div><div class="sm">${s.peak_demand.region}</div></div><div class="kpi"><div class="lb">Avg Demand</div><div class="vl green">${s.average_demand.toFixed(1)} MW</div></div><div class="kpi"><div class="lb">Total Demand</div><div class="vl">${s.total_demand.toFixed(0)} MW</div></div></div>`;
 }catch(e){$('energy-stats-box').innerHTML='<div class="empty">No data. Upload a CSV first.</div>';}
}

async function loadEnergyRecords(){
 const rg=$('energy-region-filter')?.value||'';
 try{const d=await api(`/api/v1/energy/records?page=${ePage}&page_size=15${rg?'&region='+rg:''}`);
  ePages=d.pages||1;
  $('energy-page-info').textContent=`Page ${d.page} of ${ePages} (${d.total} records)`;
  if(!d.items.length){$('energy-table-box').innerHTML='<div class="empty">No records found</div>';return;}
  let h='<table><thead><tr><th>ID</th><th>Date</th><th>Region</th><th>Demand (MW)</th></tr></thead><tbody>';
  d.items.forEach(r=>{h+=`<tr><td>${r.id}</td><td>${new Date(r.date).toLocaleDateString()}</td><td>${r.region}</td><td>${r.demand_mw.toFixed(1)}</td></tr>`;});
  h+='</tbody></table>';$('energy-table-box').innerHTML=h;
 }catch(e){$('energy-table-box').innerHTML='<div class="empty">Error loading records</div>';}
}
function energyPage(d){ePage=Math.max(1,Math.min(ePages,ePage+d));loadEnergyRecords();}

// OUTAGES
async function loadOutageStats(){
 try{const s=await api('/api/v1/outages/stats');
  $('outage-stats-box').innerHTML=`<div class="grid"><div class="kpi"><div class="lb">Total Outages</div><div class="vl red">${s.total_outages}</div></div><div class="kpi"><div class="lb">Regions Affected</div><div class="vl amber">${s.regions_affected}</div></div><div class="kpi"><div class="lb">Total Duration</div><div class="vl blue">${s.total_duration_hours.toFixed(1)} hrs</div></div><div class="kpi"><div class="lb">Most Affected</div><div class="vl">${s.most_affected_region.region}</div><div class="sm">${s.most_affected_region.duration_hours}h, ${s.most_affected_region.count} outages</div></div></div>`;
 }catch(e){$('outage-stats-box').innerHTML='<div class="empty">No data</div>';}
}

async function loadOutageRecords(){
 try{const d=await api('/api/v1/outages/records');
  if(!d.length){$('outage-table-box').innerHTML='<div class="empty">No records</div>';return;}
  let h='<table><thead><tr><th>ID</th><th>Region</th><th>Count</th><th>Duration (hrs)</th><th>Cause</th></tr></thead><tbody>';
  d.forEach(r=>{h+=`<tr><td>${r.id}</td><td>${r.region}</td><td>${r.outage_count}</td><td>${r.total_duration_hours.toFixed(1)}</td><td>${r.cause||'-'}</td></tr>`;});
  h+='</tbody></table>';$('outage-table-box').innerHTML=h;
 }catch(e){$('outage-table-box').innerHTML='<div class="empty">Error</div>';}
}

// ANALYSIS
async function runAnalysis(){
 const btn=$('run-analysis-btn');btn.disabled=true;btn.innerHTML='<span class="spin"></span> Running...';$('analysis-result').innerHTML='';
 try{const d=await api('/api/v1/analysis/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({include_predictions:$('an-pred').checked,include_alerts:$('an-alerts').checked,forecast_days:parseInt($('an-days').value)||7})});
  $('analysis-result').innerHTML=`<pre>${JSON.stringify(d,null,2)}</pre>`;toast('Analysis complete!',true);loadAnalysisHistory();
 }catch(e){$('analysis-result').innerHTML=`<div class="empty red">Failed: ${e.message}</div>`;}
 btn.disabled=false;btn.innerHTML='&#9654; Run Comprehensive Analysis';
}

async function loadAnalysisHistory(){
 try{const d=await api('/api/v1/analysis/history?limit=10');
  if(!d.length){$('analysis-history-box').innerHTML='<div class="empty">No history yet</div>';return;}
  let h='<table><thead><tr><th>ID</th><th>Type</th><th>Status</th><th>Time (s)</th><th>Started</th></tr></thead><tbody>';
  d.forEach(r=>{h+=`<tr><td>${r.run_id}</td><td>${r.run_type}</td><td><span class="badge ${r.status}">${r.status}</span></td><td>${r.execution_time_seconds?r.execution_time_seconds.toFixed(2):'-'}</td><td>${r.started_at?new Date(r.started_at).toLocaleString():'-'}</td></tr>`;});
  h+='</tbody></table>';$('analysis-history-box').innerHTML=h;
 }catch(e){$('analysis-history-box').innerHTML='<div class="empty">Error</div>';}
}

// PREDICTIONS
async function genForecast(){
 const region=$('fc-region').value;const days=parseInt($('fc-days').value)||7;
 $('forecast-result').innerHTML='<span class="spin"></span>';
 try{const d=await api('/api/v1/predictions/forecast',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({region:region||null,forecast_days:days})});
  $('forecast-result').innerHTML=`<pre>${JSON.stringify(d,null,2)}</pre>`;toast(`${d.count} forecasts generated`,true);
 }catch(e){$('forecast-result').innerHTML=`<div class="empty red">${e.message}</div>`;}
}

async function detectAnomalies(){
 const c=parseFloat($('anom-cont').value)||0.1;
 $('anomaly-result').innerHTML='<span class="spin"></span>';
 try{const d=await api('/api/v1/predictions/anomalies',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({contamination:c,min_severity:'medium'})});
  $('anomaly-result').innerHTML=`<pre>${JSON.stringify(d,null,2)}</pre>`;toast(`${d.count} anomalies found`,true);
 }catch(e){$('anomaly-result').innerHTML=`<div class="empty red">${e.message}</div>`;}
}

async function loadPredictions(){
 try{const d=await api('/api/v1/predictions/latest?limit=20');
  if(!d.length){$('pred-table-box').innerHTML='<div class="empty">No predictions yet. Run analysis first.</div>';return;}
  let h='<table><thead><tr><th>Type</th><th>Region</th><th>Date</th><th>Value</th><th>Confidence</th></tr></thead><tbody>';
  d.forEach(r=>{h+=`<tr><td><span class="badge medium">${r.prediction_type}</span></td><td>${r.region}</td><td>${new Date(r.predicted_date).toLocaleDateString()}</td><td>${r.predicted_value.toFixed(1)}</td><td>${r.confidence_lower?.toFixed(1)||'-'} ~ ${r.confidence_upper?.toFixed(1)||'-'}</td></tr>`;});
  h+='</tbody></table>';$('pred-table-box').innerHTML=h;
 }catch(e){}
}

// ALERTS
async function loadActiveAlerts(){
 try{const d=await api('/api/v1/alerts/active');
  if(!d.length){$('active-alerts-box').innerHTML='<div class="empty">No active alerts &#10003;</div>';return;}
  let h='';d.forEach(a=>{h+=`<div class="kpi" style="margin-bottom:10px"><div class="row"><span class="badge ${a.severity}">${a.severity}</span><span style="font-size:12px;font-weight:600">${a.title}</span></div><div style="font-size:11px;color:var(--muted)">${a.message}</div><button class="btn sec" style="margin-top:8px;padding:5px 12px;font-size:11px" onclick="resolveAlert(${a.id})">Resolve</button></div>`;});
  $('active-alerts-box').innerHTML=h;
 }catch(e){}
}

async function resolveAlert(id){
 try{await api(`/api/v1/alerts/${id}/resolve`,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({resolution_note:'Resolved via dashboard'})});
  toast('Alert resolved',true);loadActiveAlerts();loadAlertHistory();loadAlertChart();
 }catch(e){}
}

async function loadAlertHistory(){
 try{const d=await api('/api/v1/alerts/history?limit=20');
  if(!d.length){$('alert-history-box').innerHTML='<div class="empty">No alerts</div>';return;}
  let h='<table><thead><tr><th>ID</th><th>Type</th><th>Severity</th><th>Region</th><th>Title</th><th>Resolved</th></tr></thead><tbody>';
  d.forEach(a=>{h+=`<tr><td>${a.id}</td><td>${a.alert_type}</td><td><span class="badge ${a.severity}">${a.severity}</span></td><td>${a.region||'-'}</td><td>${a.title}</td><td>${a.is_resolved?'&#10003;':'&#10007;'}</td></tr>`;});
  h+='</tbody></table>';$('alert-history-box').innerHTML=h;
 }catch(e){}
}

async function loadAlertChart(){
 try{const d=await api('/api/v1/alerts/stats');
  const c=$('alert-chart');if(!c)return;if(c._chart)c._chart.destroy();
  const labels=Object.keys(d.by_severity);const vals=Object.values(d.by_severity);
  const colors={'critical':'#ff4757','high':'#ffb800','medium':'#00d4ff','low':'#00ff88'};
  c._chart=new Chart(c,{type:'doughnut',data:{labels,datasets:[{data:vals,backgroundColor:labels.map(l=>colors[l]||'#6b7280')}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{position:'right',labels:{color:'#e2e8f0',font:{size:11}}}}}});
 }catch(e){}
}

// HEALTH
async function loadHealth(){
 try{const d=await api('/health');
  $('h-status').innerHTML=`<span class="badge healthy">${d.status}</span>`;
  $('h-version').textContent=d.version;
  $('h-db').innerHTML=`<span class="badge ${d.database}">${d.database}</span>`;
  $('h-time').textContent=new Date(d.timestamp).toLocaleString();
 }catch(e){$('h-status').innerHTML='<span class="badge unhealthy">error</span>';}
}

// FILE UPLOADS
function setupUpload(dropId,fileId,url,cb){
 const drop=$(dropId),inp=$(fileId);
 if(!drop||!inp)return;
 ['dragenter','dragover'].forEach(e=>drop.addEventListener(e,ev=>{ev.preventDefault();drop.classList.add('drag')}));
 ['dragleave','drop'].forEach(e=>drop.addEventListener(e,ev=>{ev.preventDefault();drop.classList.remove('drag')}));
 drop.addEventListener('drop',ev=>{const f=ev.dataTransfer.files[0];if(f)upload(f,url,dropId,cb);});
 inp.addEventListener('change',()=>{if(inp.files[0])upload(inp.files[0],url,dropId,cb);});
}

async function upload(file,url,dropId,cb){
 const box=$(dropId.replace('-drop','-upload-status'));
 box.innerHTML='<span class="spin"></span> Uploading '+file.name+'...';
 const fd=new FormData();fd.append('file',file);
 try{const d=await api(url,{method:'POST',body:fd});
  box.innerHTML=`<span style="color:var(--green)">&#10003; ${d.records_saved} records saved (${d.processing_time_seconds.toFixed(2)}s)</span>`;
  toast(d.records_saved+' records uploaded!',true);if(cb)cb();
 }catch(e){box.innerHTML=`<span style="color:var(--red)">&#10007; ${e.message}</span>`;}
}

// INIT
window.addEventListener('DOMContentLoaded',()=>{
 setupUpload('energy-drop','energy-file','/api/v1/energy/upload',()=>{loadEnergyStats();loadEnergyRecords();});
 setupUpload('outage-drop','outage-file','/api/v1/outages/upload',()=>{loadOutageStats();loadOutageRecords();});
 loadOverview();
 setInterval(()=>{loadHealth();},60000);
});
</script>
</body></html>"""

with open(path, 'a', encoding='utf-8') as f:
    f.write(JS)

print("Part3 written OK - Dashboard complete!")
