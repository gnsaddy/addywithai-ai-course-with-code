# naive_load.py: the UNSAFE way. Never do this with a file you did not make.
# pickle.load runs whatever the file tells it to, BEFORE you see a weight.
import pickle, sys

path = sys.argv[1] if len(sys.argv) > 1 else \
    "demo_models/pickled-model/pytorch_model.bin"
print("Loading", path, "...")
with open(path, "rb") as f:
    model = pickle.load(f)                 # <- the payload runs right here
print("Loaded weights:", list(model["weights"]))
