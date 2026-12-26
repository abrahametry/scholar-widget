import json
import os
import re
import urllib.request

USER_ID = os.environ.get("SCHOLAR_USER_ID", "cQN3hTYAAAAJ")
URL = f"https://scholar.google.com/citations?user={USER_ID}&hl=en"

req = urllib.request.Request(
    URL,
    headers={"User-Agent": "Mozilla/5.0 (compatible; ScholarWidgetBot/1.0)"},
)
with urllib.request.urlopen(req, timeout=20) as resp:
    html = resp.read().decode("utf-8", errors="ignore")

# Extract summary table values (Citations, h-index, i10-index)
table_vals = re.findall(r'class="gsc_rsb_std">(\d+)</td>', html)
total_citations = int(table_vals[0]) if len(table_vals) > 0 else 0
h_index = int(table_vals[2]) if len(table_vals) > 2 else 0
i10_index = int(table_vals[4]) if len(table_vals) > 4 else 0

# Extract per-year bars and counts
years = [int(y) for y in re.findall(r'class="gsc_g_t">(\d{4})</span>', html)]
counts = [int(c) for c in re.findall(r'class="gsc_g_al">(\d+)</span>', html)]

series = [
    {"year": y, "citations": c}
    for y, c in zip(years, counts)
]

payload = {
    "totalCitations": total_citations,
    "hIndex": h_index,
    "i10Index": i10_index,
    "years": series,
}

with open("scholar.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=2)
