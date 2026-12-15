"""Run from the image lab with 'python scan-check.py page.png reference.txt'."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from PIL import Image

ROOT = Path(__file__).resolve().parent
SHA = "341a6f0a61557662b02734a9b6e56ec33a915b2c41886b97509dedf2a43b47a3"
REF = "28d5f67bacc1c190a5891d5f6285fd0f880dcb03e2313f96763b49802a95af09"
ENG = "7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2"

def clean(text):
    return re.sub("[^a-z0-9]", "", text.lower())

def distance(a, b):
    last = list(range(len(b)+1))
    for i, x in enumerate(a):
        row = [i+1]
        for j, y in enumerate(b):
            row.append(min(row[-1]+1, last[j+1]+1, last[j]+(x != y)))
        last = row
    return last[-1]

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, transcript = map(Path, sys.argv[1:])
    ref = clean(transcript.read_text(encoding="utf-8"))
    if hashlib.sha256(ref.encode()).hexdigest() != REF:
        sys.exit("Transcribe only the five body lines. Check spelling and reading order.")
    for path, wanted in [(source,SHA),(ROOT/"eng.traineddata",ENG)]:
        if hashlib.sha256(path.read_bytes()).hexdigest() != wanted:
            sys.exit(f"Unexpected file digest for {path.name}")
    with Image.open(source) as page:
        raw = page.convert("L").tobytes()
    exe = ROOT / ("qac-lab.exe" if sys.platform == "win32" else "qac-lab")
    with tempfile.TemporaryDirectory() as tmp:
        print("edge_loss,original,flatten,ocr_clean")
        for amount in [0,30,60,-30,-60]:
            pixels = bytes(round(v*(1-abs(amount)/100*(x/383 if amount<0 else 1-x/383)))
                           for i,v in enumerate(raw) for x in [i%384])
            counts = []
            for mode in ("original","flatten","ocr"):
                out = pixels
                if mode != "original":
                    out = subprocess.run([exe,mode,"384","191"],input=pixels,
                                         stdout=subprocess.PIPE,check=True,timeout=30).stdout
                if len(out) != len(raw):
                    raise ValueError("Bad frame size")
                crop = Image.frombytes("L",(384,191),out).crop((0,43,384,140))
                png = Path(tmp)/"strip.png"
                crop.save(png)
                result = subprocess.run(["node",ROOT/"recognize.cjs",png],check=True,
                                        capture_output=True,timeout=60)
                counts.append(distance(ref, clean(json.loads(result.stdout))))
            print(amount,*counts,sep=",",flush=True)

if __name__ == "__main__":
    main()
