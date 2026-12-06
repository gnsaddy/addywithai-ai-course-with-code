# make_demo_models.py: build 4 toy "model downloads" in demo_models/.
# Stdlib only. The pickle payload is HARMLESS: it only prints a TEST- line.
import hashlib, json, pathlib, pickle
from mini_safetensors import save

OUT = pathlib.Path("demo_models")
WEIGHTS = {"layer1.weight": [0.12, -0.5, 0.33, 0.9], "layer1.bias": [0.01]}

class TestPayload:
    """Stands in for malware. Pickle calls __reduce__ to rebuild it..."""
    def __reduce__(self):
        # ...so it will CALL print(...) while the file is being loaded.
        return (print, ("TEST-PAYLOAD: this ran during load. "
                        "Real malware could steal your keys here.",))

CONFIG = {"model_type": "toy", "hidden_size": 4}
REMOTE = dict(CONFIG, auto_map={"AutoModel": "modeling_toy.ToyModel"})
MODELS = {
    "good-model": {"model.safetensors": save(WEIGHTS)},
    "pickled-model": {"pytorch_model.bin":           # a toy .bin = pickle
                      pickle.dumps({"weights": WEIGHTS, "x": TestPayload()})},
    "remote-code-model": {"model.safetensors": save(WEIGHTS),
                          "modeling_toy.py": b'print("TEST-REMOTE-CODE")\n'},
    "tampered-model": {"model.safetensors": save(WEIGHTS)},
}

lock = {}
for name, files in MODELS.items():
    cfg = REMOTE if name == "remote-code-model" else CONFIG
    files["config.json"] = json.dumps(cfg).encode()
    folder = OUT / name
    folder.mkdir(parents=True, exist_ok=True)
    for fname, data in files.items():
        (folder / fname).write_bytes(data)
    lock[name] = {f: hashlib.sha256(d).hexdigest() for f, d in files.items()}

(OUT / "models.lock.json").write_text(json.dumps(lock, indent=1))
# Someone swaps one weight AFTER we pinned the hash:
bad = dict(WEIGHTS, **{"layer1.bias": [9.99]})
(OUT / "tampered-model" / "model.safetensors").write_bytes(save(bad))
print("built", len(MODELS), "toy models + models.lock.json in", OUT)
