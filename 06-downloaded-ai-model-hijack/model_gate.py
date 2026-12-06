# model_gate.py: check every downloaded model folder BEFORE anything loads it.
# 1 pinned hashes  2 no pickle  3 no custom code  4 load safetensors only.
import hashlib, json, pathlib, sys
from inspect_pickle import risky_imports
from mini_safetensors import load

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "demo_models")
LOCK = json.loads((ROOT / "models.lock.json").read_text())
PICKLE = {".bin", ".pt", ".pth", ".pkl", ".ckpt"}

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(folder):
    """Return (verdict, reason). Only reads bytes: nothing is run."""
    pins, files = LOCK.get(folder.name, {}), sorted(folder.iterdir())
    for p in files:                                   # 1 integrity
        if p.name not in pins:
            return "BLOCK", f"{p.name}: no pinned hash"
        if sha256(p) != pins[p.name]:
            return "BLOCK", f"{p.name}: hash does not match the pin"
    for p in files:                                   # 2 format
        if p.suffix in PICKLE:
            bad = risky_imports(p)
            why = "imports " + ", ".join(bad) if bad else "convert it"
            return "BLOCK", f"{p.name} is pickle: {why}"
    cfg = json.loads((folder / "config.json").read_text())
    code = [p.name for p in files if p.suffix == ".py"]
    if code or "auto_map" in cfg:                     # 3 custom code
        return "REVIEW", f"custom code {code} needs trust_remote_code"
    tensors = load((folder / "model.safetensors").read_bytes())  # 4
    return "ALLOW", f"pinned + safetensors: {len(tensors)} tensors loaded"

if __name__ == "__main__":
    print(f"{'MODEL':<19}{'VERDICT':<8} WHY")
    results = [(f.name, *check(f)) for f in sorted(ROOT.iterdir())
               if f.is_dir()]
    for name, verdict, why in results:
        print(f"{name:<19}{verdict:<8} {why}")
    blocked = sum(v != "ALLOW" for _, v, _ in results)
    print(f"{len(results) - blocked} allowed, {blocked} stopped before load")
    sys.exit(1 if blocked else 0)
