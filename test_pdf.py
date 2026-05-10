import urllib.request
r = urllib.request.urlopen('http://localhost:8000/api/v1/report/download')
data = r.read()
ct = r.headers.get('content-type', 'unknown')
print(f"Status: {r.status}, Size: {len(data)} bytes, Type: {ct}")
with open('test_report.pdf', 'wb') as f:
    f.write(data)
print("Saved to test_report.pdf - open it to verify!")
