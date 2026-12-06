# inspect_pickle.py: list what a pickle would IMPORT, without running it.
# Same idea as the Hugging Face Hub pickle import scan (pickletools.genops).
# A scanner is a helper, not proof: attackers look for tricks it misses.
import pickletools, sys

SAFE = {("collections", "OrderedDict"),            # plain weights need
        ("torch._utils", "_rebuild_tensor_v2"),    # only a few imports
        ("torch", "FloatStorage")}

def imports(data):
    """Yield every (module, name) the pickle asks Python to import."""
    strings, memo = [], []
    for op, arg, _ in pickletools.genops(data):    # reads, never runs
        if "UNICODE" in op.name:
            strings.append(arg)
        elif op.name == "MEMOIZE":
            memo.append(strings[-1] if strings else None)
        elif op.name in ("BINGET", "LONG_BINGET") and arg < len(memo):
            strings.append(memo[arg])
        elif op.name == "STACK_GLOBAL":
            yield tuple(strings[-2:])
        elif op.name in ("GLOBAL", "INST"):
            yield tuple(arg.split(" ", 1))

def risky_imports(path):
    """Imports outside SAFE. A broken pickle counts as risky too."""
    try:
        found = set(imports(open(path, "rb").read()))
    except Exception as err:                       # broken-pickle trick
        return [f"unreadable pickle ({type(err).__name__})"]
    return sorted(f"{m}.{n}" for m, n in found - SAFE)

if __name__ == "__main__":
    bad = risky_imports(sys.argv[1])
    for item in bad:
        print("  RISKY import:", item)
    print("VERDICT:", "BLOCK" if bad else "no risky imports found")
    sys.exit(1 if bad else 0)
