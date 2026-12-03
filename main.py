import os
import sys
import json
import pathlib

BOUND = 159
VOW = "commitment"
NOTE = "entry.txt"


def recall():
    porch = pathlib.Path(__file__).resolve().parent
    return (porch / NOTE).read_text(encoding="utf-8").strip()


def weigh(text):
    bad = [tag for tag, hit in (
        ("blank slip", not text),
        ("over the door frame", len(text) > BOUND),
        ("promise never made", VOW not in text),
    ) if hit]
    return bad


def margin(text):
    return {"frame": BOUND, "wiggle": BOUND - len(text)}


def drop_off(text):
    booth = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    booth.mkdir(parents=True, exist_ok=True)
    slip = booth / NOTE
    slip.write_bytes(text.encode("utf-8") + b"\n")
    return slip


def arrive():
    text = recall()
    bad = weigh(text)
    if bad:
        print(json.dumps({"gate": "turned away", "because": bad}))
        return 1
    slip = drop_off(text)
    print(json.dumps({"gate": "waved in", "chars": len(text), "destination": str(slip), "margin": margin(text)}))
    return 0


if __name__ == "__main__":
    sys.exit(arrive())
