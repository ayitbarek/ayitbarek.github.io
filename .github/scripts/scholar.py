import json
import os
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

def normalize(data):
    cited = data["cited_by"]
    metrics = {key: values for row in cited["table"] for key, values in row.items()}
    names = ["citations", "h_index", "i10_index"]
    since, = [key for key in metrics["citations"] if re.fullmatch(r"since_\d{4}", key)]
    def number(value):
        return int(str(value).replace(",", ""))
    rows = [[number(metrics[name][k]) for k in ("all", since)] for name in names]
    years = sorted((int(g["year"]), number(g["citations"])) for g in cited["graph"])[-8:]
    if not years or any(n < 0 for row in rows for n in row) or any(n < 0 for _, n in years):
        raise ValueError("Incomplete Scholar response")
    return {"updated": date.today().isoformat(), "since": since[-4:], "rows": rows, "years": years}

if __name__ == "__main__":
    query = urlencode(dict(engine="google_scholar_author", author_id="AcRho1QAAAAJ",
                           hl="en", api_key=os.environ["SERPAPI_KEY"]))
    with urlopen("https://serpapi.com/search.json?" + query, timeout=60) as response:
        stats = normalize(json.load(response))
    Path("assets/scholar/metrics.json").write_text(json.dumps(stats, indent=2) + "\n")
