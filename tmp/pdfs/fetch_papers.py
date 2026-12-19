from pathlib import Path
import concurrent.futures
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

def fetch(entry):
    text = entry.read_text(encoding='utf-8')
    match = re.search(r"^url_pdf: ['\"]([^'\"]+)", text, re.M)
    if not match:
        local = [p for p in entry.parent.glob('*.pdf') if 'poster' not in p.name.lower()]
        return entry.parent.name, 'local', str(local[0]) if local else 'no PDF'
    url = match[1]
    if 'aclanthology.org' in url:
        url = url.rstrip('/') + '.pdf'
    url = url.replace('arxiv.org/abs/', 'arxiv.org/pdf/')
    if 'proceedings.mlr.press' in url:
        url = url.replace('singh23a.html', 'singh23a/singh23a.pdf')
    target = OUT / (entry.parent.name + '.pdf')
    if target.exists():
        return entry.parent.name, 'cached', url
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=40) as response:
            data = response.read()
        if not data.startswith(b'%PDF'):
            raise ValueError('Not a PDF')
        target.write_bytes(data)
        return entry.parent.name, len(data), url
    except Exception as error:
        return entry.parent.name, 'ERROR', str(error)

with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    for result in pool.map(fetch, sorted((ROOT / 'content/publication').glob('*/index.md'))):
        print(*result, flush=True)
