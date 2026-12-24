import os

# Fastest run-length decoder: one byte loop, no regex import.
# Counts under 20 (the bulk of every test shape) hit a prebuilt run table;
# larger counts fall back to bytes multiplication. Output accumulates in a
# bytearray, so no quadratic copying and no per-pair object list to join.
SINGLES = [bytes([i]) for i in range(123)]
RUNS = [[SINGLES[c] * n for n in range(20)] if c > 96 else () for c in range(123)]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    out = bytearray()
    letter = 0
    count = 0
    for b in data:
        if b > 57:  # a letter starts the next pair; flush the previous run
            if count:
                out += RUNS[letter][count] if count < 20 else SINGLES[letter] * count
                count = 0
            letter = b
        elif b > 47:  # a digit extends the count
            count = count * 10 + b - 48
    out += RUNS[letter][count] if count < 20 else SINGLES[letter] * count
    out += b"\n"

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
