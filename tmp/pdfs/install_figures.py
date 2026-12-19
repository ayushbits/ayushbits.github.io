from pathlib import Path
import json, re, shutil

records = json.loads(Path('tmp/pdfs/selected.json').read_text())
sources = {
    't-clip': 'https://arxiv.org/pdf/2606.00673',
    'reweighing-loss-aaai23': 'https://arxiv.org/pdf/2202.03250',
}
for record in records:
    folder = Path('content/publication') / record['slug']
    entry = folder / 'index.md'
    text = entry.read_text(encoding='utf-8')
    source = sources.get(record['slug'])
    match = re.search(r'''^url_pdf: ['"]([^'"]+)''', text, re.M)
    if not source:
        source = match[1] if match else '/publication/' + record['slug'] + '/' + next(
            p.name for p in folder.glob('*.pdf') if 'poster' not in p.name.lower())
    if 'aclanthology.org' in source:
        source = source.rstrip('/') + '.pdf'
    source = source.replace('arxiv.org/abs/', 'arxiv.org/pdf/')
    source = source.replace('singh23a.html', 'singh23a/singh23a.pdf')
    image = {
        'caption': f"Figure {record['figure']} from the [paper]({source}).",
        'alt_text': record['alt'],
        'source_pdf': source,
        'source_page': record['page'],
        'source_figure': record['figure'],
    }
    block = '\n# Original paper figure; source page and figure recorded for attribution.\nimage:\n'
    block += ''.join('  ' + key + ': ' + json.dumps(value, ensure_ascii=False) + '\n' for key, value in image.items())
    end = text.find('\n---', 4)
    assert end > 0
    if re.search(r'^image:', text, re.M):
        text = re.sub(r'\n# Original paper figure; source page and figure recorded for attribution\.\nimage:\n(?:  [^\n]*\n)+', block.lstrip('\n'), text)
    else:
        text = text[:end] + block + text[end:]
    entry.write_text(text, encoding='utf-8')
    shutil.copyfile(Path('tmp/pdfs') / (record['slug']+'-figure.png'), folder / 'featured.png')
print(f'Installed {len(records)} paper figures with source metadata.')
