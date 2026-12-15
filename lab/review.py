"""Build an offline, self-contained review from your local image and the ZX-QAC C client."""
import argparse
import base64
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageOps

root = Path(__file__).resolve().parent
exe = root / ("qac-lab.exe" if sys.platform == "win32" else "qac-lab")

def load(path, mask=False):
    with Image.open(path) as im:
        w,h = im.size
        if min(w,h)<33 or max(w,h)>8192 or w*h>16_777_216:
            raise ValueError("Expected a single image, 33–8192 pixels per side and up to 16 Mi pixels.")
        if getattr(im, "n_frames", 1) != 1 or "A" in im.getbands() or "transparency" in im.info:
            raise ValueError("Supply a single image without a transparency channel.")
        if mask and im.mode not in ("L","1"):
            raise ValueError("Labels must be a grayscale or 1-bit image.")
        img = ImageOps.exif_transpose(im).convert("L")
        img.info.clear()
        return img

def scores(label, result):
    if label.size != result.size:
        raise ValueError("The label mask must match the oriented input dimensions.")
    if any(label.histogram()[1:255]) or any(result.histogram()[1:255]):
        raise ValueError("The mask must contain only 0 and 255.")
    from PIL import ImageChops
    tp = ImageChops.darker(label,result).histogram()[255]
    fp = result.histogram()[255]-tp
    fn = label.histogram()[255]-tp
    return dict(tp=tp,fp=fp,fn=fn,iou=(tp/(tp+fp+fn) if tp+fp+fn else None))

def png(im):
    f = BytesIO()
    im.save(f,format="PNG")
    return "data:image/png;base64," + base64.b64encode(f.getvalue()).decode("ascii")

def build(source, labels=None):
    img = load(source)
    raw = img.tobytes()
    doc = dict(size=list(img.size), source=png(img),digest=sha256(raw).hexdigest(),results={})
    for mode in ["flatten","ocr","aoi"]:
        p = subprocess.run([exe,mode,str(img.width),str(img.height)],input=raw,
                           capture_output=True,timeout=60)
        if p.returncode or len(p.stdout)!=len(raw):
            raise RuntimeError("C client failed for "+mode+" (exit "+str(p.returncode)+"). Check the SDK path and ABI.")
        out=Image.frombytes("L",img.size,p.stdout)
        row=dict(url=png(out),digest=sha256(p.stdout).hexdigest())
        if mode=="aoi":
            row["count"]=out.histogram()[255]
            if labels:
                row["score"]=scores(load(labels,True),out)
        doc["results"][mode]=row
    return doc

def render(docs, target):
    text=(root/"review-template.html").read_text(encoding="utf-8")
    marker="/*QAC_DATA*/[]"
    if text.count(marker)!=1:
        raise ValueError("Missing review template marker")
    encoded=json.dumps(docs,separators=(",",":"),allow_nan=False).replace("<","\\u003c")
    with target.open("x",encoding="utf-8") as f:
        f.write(text.replace(marker,encoded))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("image",type=Path,nargs="?")
    p.add_argument("output",type=Path,nargs="?")
    p.add_argument("--labels",type=Path,help="Optional binary inspection reference, white marks on black")
    p.add_argument("--samples",action="store_true",help="Process both supplied synthetic inputs")
    args=p.parse_args()
    if args.samples:
        if args.labels or args.output or not args.image:
            p.error("Use --samples review.html")
        output=args.image
        sources=[root/"sheet.png",root/"surface.png"]
    else:
        if not args.image or not args.output:
            p.error("Supply input and new output.html")
        sources=[args.image]
        output=args.output
    if output.suffix.lower()!=".html" or output.exists():
        p.error("Choose a new .html file. Existing files are never replaced.")
    if not exe.is_file():
        p.error("Build qac-lab in the sample directory first. See README.md.")
    docs=[build(x,root/"surface-labels.png" if args.samples and x.name=="surface.png" else args.labels) for x in sources]
    render(dict(samples=args.samples,images=docs),output)
    print("Saved local review. The file contains the image and outputs. Keep it private.")

if __name__=="__main__":
    main()
