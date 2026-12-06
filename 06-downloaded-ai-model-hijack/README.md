# How a Downloaded AI Model Hijacks Your Machine (defensive demo)

Code for the video **"Learn AI Model Supply-Chain Security: How a Downloaded Model Hijacks Your Machine"** by @addywithai.

Python 3.10+ standard library only. No GPU, no API key, no internet.

**Defensive only.** The "malicious" pickle in this demo is harmless: its payload only prints a `TEST-PAYLOAD` line. Run it only on your own machine, on the toy files it makes. Never load model files you did not make or verify.

## Files

| File | What it does |
|---|---|
| `make_demo_models.py` | Builds 4 toy model downloads in `demo_models/` (good, pickled, remote-code, tampered) and pins their SHA-256 hashes in `models.lock.json` |
| `naive_load.py` | The UNSAFE way: `pickle.load` runs the file's payload during load (prints a TEST- line) |
| `inspect_pickle.py` | Lists what a pickle would import, using `pickletools.genops`, without running it (like the Hugging Face Hub pickle import scan) |
| `safe_load.py` | An allow-list unpickler (`find_class`), the same idea as `torch.load(weights_only=True)` |
| `mini_safetensors.py` | The safetensors layout written by hand: 8-byte size, JSON header, raw numbers. Data only |
| `model_gate.py` | The demo: checks every model folder BEFORE loading (pinned hash, no pickle, no custom code, then load safetensors) |

## Run

```
python make_demo_models.py
python naive_load.py
python inspect_pickle.py demo_models/pickled-model/pytorch_model.bin
python safe_load.py demo_models/pickled-model/pytorch_model.bin
python mini_safetensors.py demo_models/good-model/model.safetensors
python model_gate.py
```

`model_gate.py` exits with code 1 when any model is stopped, so it can block a CI job.

## In real projects

* Prefer `.safetensors` (use the real `safetensors` package; `mini_safetensors.py` is a teaching copy).
* Keep PyTorch at 2.6 or newer (`weights_only=True` is the default there; CVE-2025-32434 affected `weights_only=True` in 2.5.1 and older).
* Keep `trust_remote_code=False`. If you must enable it, read the code and pin `revision=<commit hash>`.
* Pin model files by hash or commit, download from publishers you trust, scan files (scanners help but can be fooled), and load new models in a sandbox or container with no secrets and no outbound network.
* Toy `.bin` here is a plain pickle. Real PyTorch `.bin`/`.pt` files are a zip with a pickle inside; the risk is the same.
