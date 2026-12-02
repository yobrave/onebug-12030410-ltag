import json, os, pathlib

BOUND = 159


def stages():
    root = pathlib.Path(__file__).resolve().parent
    text = (root / "entry.txt").read_text(encoding="utf-8").strip()
    yield ("loaded", len(text))
    if not 0 < len(text) <= BOUND:
        raise SystemExit("excuse outside bound")
    yield ("checked", len(text))
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(text.encode("utf-8") + b"\n")
    yield ("delivered", dest.name)


def main():
    trace = list(stages())
    print(json.dumps({"trace": [t[0] for t in trace], "chars": trace[1][1], "tag": "ltag-r62"}))


if __name__ == "__main__":
    main()
