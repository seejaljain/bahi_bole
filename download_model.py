"""Run ONCE while online. Downloads the Shruti Hindi offline speech model (about 32 MB) into models/hi/onnx/.
After this, Bahi Bole's mic works with NO internet. Model: Shruti by Udgam Labs (Apache-2.0)."""
import os, sys, urllib.request
BASE = "https://huggingface.co/udgamlabs/Shruti-ONNX/resolve/main/hi/onnx/"
FILES = ["frontend.onnx", "encoder.onnx", "decoder.onnx", "shruti.json"]
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "models", "hi", "onnx"); os.makedirs(out, exist_ok=True)
def get(name):
    dst = os.path.join(out, name)
    if os.path.exists(dst) and os.path.getsize(dst) > 0: print("already have", name); return
    print("downloading", name, "...", flush=True)
    with urllib.request.urlopen(BASE + name, timeout=60) as r, open(dst + ".part", "wb") as f:
        while True:
            b = r.read(1 << 20)
            if not b: break
            f.write(b)
    os.replace(dst + ".part", dst)
def have_all(): return all(os.path.exists(os.path.join(out, n)) and os.path.getsize(os.path.join(out, n)) > 0 for n in FILES)
if __name__ == "__main__":
    try:
        for n in FILES: get(n)
        print("Model ready. Mic will now work offline.")
    except Exception as e:
        print("Download failed:", e); sys.exit(1)
