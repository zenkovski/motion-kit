"""Soundtrack of the intro. It reads the same cues.json as the picture."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib", "audio"))
from mgaudio import recipes, sfx  # noqa: E402

with open(os.path.join(HERE, "cues.json"), encoding="utf-8") as f:
    cues = json.load(f)
t = cues["t"]
m = recipes.pop(duration=cues["duration"], key="C", drop=t["wipe"], outro=t["sub"])
for name in ("bounce1", "bounce2", "bounce3"):
    m.sfx(sfx.pop("soft"), at=t[name])
for name in ("move1", "move2", "move3"):
    m.sfx(sfx.pop("bubble"), at=t[name])
m.sfx(sfx.whoosh(kind="soft"), at=t["wipe"])
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
print("warnings:", m.export(os.path.join(HERE, "out", "audio.wav")).get("warnings"))
