#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula (make.fun).

Writes the 987-character formula to /output/entry.txt.
Deterministic: the same bytes on every run, verified by a pinned sha256.

The formula: one verbatim character LOCK pasted into every scene, with the
lantern's brightness as the single story variable. Rain level, lantern hum,
camera and light are all keyed to that brightness in a per-scene table, so a
studio can follow it shot by shot without guessing.
"""

import hashlib
import os
from pathlib import Path

ENTRY = """MILO LOCK: paste LOCK verbatim each scene; change ONLY [ACTION]+lantern brightness.
LOCK: 'Milo, small orange tabby, cream belly, 3 forehead stripes, nicked L ear, amber eyes, teal collar+brass bell, blue scarf, head 1/3 body, 3D fur.' Seed 4217, ref 0.85, 16:9 24fps 5s.
TABLE lantern/rain/hum/cam: S1 dark/-18/off/wide, rainy street, Milo shakes off rain. S2 flicker/-20/-36/low track, follows glow to puddle. S3 lit/-24/-30/close-up, paws lantern, bell rings. S4 blaze/-28/-24/push-in, glow spreads, rain turns gold. S5 ember/-30/-27/wide hold 2s, Milo asleep by lantern.
PROMPT: [LOCK]+[ACTION]+'indigo rain, lantern 3200K #FFB347, 35mm'+[CAMERA]. NEG: redesign, extra limbs, text.
SOUND: rain loop; piano A-C-E 66 BPM -28dB; bell on steps; meow S3 only; -14 LUFS.
FLOW: Midjourney --cref hero --cw80 > Runway Gen-4 I2V motion 3, start on last frame > Topaz 1080p grain 12% > Resolve teal-amber.
QC: freeze vs hero: stripes, ear, collar, bell; drift=regen same seed; never edit LOCK."""

ENTRY_SHA256 = "c380210d450da48ddc36b44f2e3b24277fa779fc1cfe35955a44fcefb83b5499"


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    assert digest == ENTRY_SHA256, f"sha256 mismatch: {digest}"
    print(f"wrote {out} ({len(data)} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
