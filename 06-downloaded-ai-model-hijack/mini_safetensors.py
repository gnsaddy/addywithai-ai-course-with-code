# mini_safetensors.py: the safetensors layout, written by hand (stdlib).
# [8-byte header size][JSON header][raw numbers]. Only DATA, no code path.
# Teaching copy: use the real `safetensors` package in your projects.
import array, json, struct, sys

def save(tensors):
    """dict of name -> list of floats  ->  bytes in safetensors layout."""
    header, blob = {}, b""
    for name, values in tensors.items():
        raw = array.array("f", values).tobytes()       # float32 numbers
        header[name] = {"dtype": "F32", "shape": [len(values)],
                        "data_offsets": [len(blob), len(blob) + len(raw)]}
        blob += raw
    head = json.dumps(header).encode()
    return struct.pack("<Q", len(head)) + head + blob

def load(data):
    """bytes -> dict. Parsing JSON and copying numbers: nothing to run."""
    (size,) = struct.unpack("<Q", data[:8])
    header = json.loads(data[8:8 + size])
    body, out = data[8 + size:], {}
    for name, info in header.items():
        if name == "__metadata__":
            continue
        start, end = info["data_offsets"]
        out[name] = array.array("f", body[start:end]).tolist()
    return out

if __name__ == "__main__":
    data = open(sys.argv[1], "rb").read()
    (size,) = struct.unpack("<Q", data[:8])
    print("header size:", size, "bytes")
    for name, info in json.loads(data[8:8 + size]).items():
        print("  header:", name, info)
    for name, values in load(data).items():
        print(" ", name, "=", [round(v, 2) for v in values])
