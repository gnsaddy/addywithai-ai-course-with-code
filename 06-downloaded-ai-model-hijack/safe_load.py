# safe_load.py: unpickle, but ONLY allow classes on a short allow-list.
# Same idea as torch.load(weights_only=True), the default since PyTorch 2.6.
import pickle, sys

ALLOWED = {("collections", "OrderedDict")}

class WeightsOnly(pickle.Unpickler):
    def find_class(self, module, name):            # every import asks here
        if (module, name) in ALLOWED:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"blocked {module}.{name}")

def safe_load(path):
    with open(path, "rb") as f:
        return WeightsOnly(f).load()

if __name__ == "__main__":
    try:
        model = safe_load(sys.argv[1])
        print("Loaded weights:", list(model["weights"]))
    except pickle.UnpicklingError as err:
        print("REFUSED:", err, "(nothing ran)")
