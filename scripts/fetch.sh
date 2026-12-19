#!/bin/sh
# Download national monthly violent (V) and property (P) crime from the FBI Crime Data Explorer API into archive/.
set -e
cd "$(dirname "$0")/.."
python3 - <<'PY'
import datetime, json, time, urllib.request
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
end = datetime.date.today().year
for code in ("V", "P"):
    for start in range(1985, end + 1, 20):  # the API serves at most about 20 years per call
        stop = min(start + 19, end)
        url = f"https://cde.ucr.cjis.gov/LATEST/summarized/national/{code}?from=01-{start}&to=12-{stop}&type=counts"
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read()
        json.loads(data)
        open(f"archive/cde-{code}-{start}-{stop}.json", "wb").write(data)
        print(code, start, stop, len(data))
        time.sleep(1)
PY
