from pathlib import Path
import sys, re, json
sys.path.insert(0, str(Path(__file__).parent / 'lib'))
import fitz
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[2]
out = Path(__file__).resolve().parent
records = []
for entry in sorted((root / 'content/publication').glob('*/index.md')):
    slug = entry.parent.name
    pdf = out / (slug + '.pdf')
    if not pdf.exists():
        local = [p for p in entry.parent.glob('*.pdf') if 'poster' not in p.name.lower()]
        if not local:
            continue
        pdf = local[0]
    doc = fitz.open(pdf)
    found = False
    for i, page in enumerate(doc):
        if i > 7:
            break
        for block in page.get_text('blocks'):
            text = block[4].strip()
            if re.match(r'^(?:Figure|Fig\.?)\s*1[.:\s]', text, re.I):
                print(slug, 'page', i+1, 'size', tuple(page.rect), 'caption', tuple(round(v,1) for v in block[:4]), text[:350].replace('\n',' '), flush=True)
                page.get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(str(out / (slug+'-page.png')))
                records.append({'slug':slug,'pdf':str(pdf),'page':i,'caption':list(block[:4]),'text':text})
                found = True
                break
        if found:
            break
    if not found:
        print(slug, 'NO FIGURE 1', flush=True)
        doc[0].get_pixmap().save(str(out / (slug+'-page.png')))
        records.append({'slug':slug,'pdf':str(pdf),'page':0})
(out / 'figures.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
for start in range(0,len(records),9):
    batch=records[start:start+9]
    sheet = Image.new('RGB',(1080,1530),'#dddddd')
    draw = ImageDraw.Draw(sheet)
    for j, record in enumerate(batch):
        im = Image.open(out/(record['slug']+'-page.png')).convert('RGB')
        im.thumbnail((350,480))
        x=(j%3)*360; y=(j//3)*510
        sheet.paste(im,(x,y+25))
        draw.text((x+3,y+5),record['slug'],fill='black')
    sheet.save(out/f'contact-{start//9}.jpg')
