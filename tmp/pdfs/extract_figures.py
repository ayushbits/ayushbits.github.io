from pathlib import Path
import sys, json, re
sys.path.insert(0, str(Path(__file__).parent / 'lib'))
import fitz
from PIL import Image, ImageDraw, ImageChops

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
# Page numbers are one-based; crop coordinates use PDF points.
FIGURES = {
 'aggregate-lf-acl': (2, 1, [304, 68, 528, 226], 'WISDOM workflow for inducing and aggregating labeling functions'),
 'dyngan': (2, 1, [95, 392, 510, 525], 'DynGAN and DynGAN-LSTM architectures for dynamic graph embeddings'),
 'eigen-ml4health': (2, 1, [72, 88, 540, 389], 'Expert-defined labeling functions for receipts and medical reports'),
 'elec-pune': (11, 1, [72, 319, 552, 589], 'Seasonal electricity demand and apparent temperature in four Pune divisions'),
 'emnlp-dictdis': (4, 3, [70, 68, 526, 303], 'DictDis decoder with a gating mechanism for dictionary constraints'),
 'fair_lfs_induction': (2, 1, [70, 68, 527, 240], 'FAIR pipeline from candidate rule generation to semi-supervised aggregation'),
 'indicparam': (2, 1, [70, 68, 526, 307], 'Average model accuracy across the languages in IndicParam'),
 'joint_learning_hyperbolic': (13, 5, [72, 68, 526, 146], 'Hidden label hierarchy used in the synthetic experiment'),
 'lexgen-acl': (3, 1, [70, 68, 526, 380], 'LexGen encoder-decoder architecture with domain routing layers'),
 'naacl-arise': (1, 1, [306, 300, 526, 539], 'ARISE loop combining synthetic data generation and rule induction'),
 'ocr-icdar': (1, 1, [312, 203, 563, 369], 'License plate recognition examples in road scenes with varied scales and orientations'),
 'ocr-sanskrit-emnlp': (1, 1, [306, 206, 526, 377], 'Scanned Sanskrit text samples from the post-OCR correction dataset'),
 'parambench': (2, 1, [70, 68, 526, 337], 'Average model accuracy on ParamBench grouped by model size'),
 'parsetree-ijcnn': (1, 1, [307, 207, 575, 341], 'Comparison of sentence parse trees produced by two models'),
 'rep_learning': (2, 1, [300, 68, 545, 240], 'Adversarial framework combining graph structure and content representations'),
 'reweighing-loss-aaai23': (10, 5, [80, 80, 525, 241], 'AMAL flowchart alternating model training and adaptive loss mixing'),
 'rules-short-acl': (2, 1, [72, 68, 292, 209], 'Rule-augmented parsing diagram for the sentence The cat sat'),
 'spear-demo-emnlp': (2, 1, [70, 68, 526, 244], 'SPEAR library flow from labeling functions to label aggregation'),
 't-clip': (9, 4, [72, 68, 541, 291], 'T-CLIP training pipeline with separate global and fine-grained thermal LoRA branches'),
 'tail-starai': (3, 1, [68, 60, 530, 183], 'Rule-based Marathi event extraction using positive and negative dictionaries'),
 'temples-demo': (5, 4, [72, 68, 526, 286], 'Temple search interface with clustered snippets and location disambiguation'),
 'thermal-semantics-wacv': (1, 1, [58, 247, 554, 349], 'RGB scene, segmentation map, and generated thermal image comparisons'),
}

records=[]
for slug, (page_number, figure, crop, description) in FIGURES.items():
    entry = ROOT / 'content/publication' / slug
    pdf = OUT / (slug+'.pdf')
    if not pdf.exists():
        pdf = next(p for p in entry.glob('*.pdf') if 'poster' not in p.name.lower())
    doc = fitz.open(pdf)
    pix = doc[page_number-1].get_pixmap(matrix=fitz.Matrix(3,3), clip=fitz.Rect(crop), alpha=False)
    im = Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
    bounds=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda x: 255 if x>25 else 0).getbbox()
    if bounds:
        im=im.crop(bounds)
    im.thumbnail((1500,1100),Image.Resampling.LANCZOS)
    padded=Image.new('RGB',(im.width+24,im.height+24),'white')
    padded.paste(im,(12,12))
    padded.save(OUT/(slug+'-figure.png'), optimize=True)
    records.append({'slug':slug,'page':page_number,'figure':figure,'crop':crop,'alt':description})

(OUT/'selected.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
for start in range(0,len(records),12):
    sheet=Image.new('RGB',(1200,1000),'#ddd')
    draw=ImageDraw.Draw(sheet)
    for j,record in enumerate(records[start:start+12]):
        im=Image.open(OUT/(record['slug']+'-figure.png'))
        im.thumbnail((385,215))
        x=j%3*400; y=j//3*250
        sheet.paste(im,(x+(400-im.width)//2,y+28+(215-im.height)//2))
        draw.text((x+5,y+6),record['slug'],fill='black')
    sheet.save(OUT/f'crops-{start//12}.jpg')
