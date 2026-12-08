"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula (prompt template, workflow, tool chain with settings,
and the scene-by-scene application to Milo the Orange Cat and the Rain
Lantern, 30 scenes) to /output/entry.txt. The gate requires UTF-8 text
of 1 to 1000 characters, not only white space, so the text is kept dense
and the program refuses to write it if it ever leaves that range.
Python 3.13, standard library only.
"""

import os

TEXT = (
    "MILO FORMULA.\n"
    "CHARACTER (in EVERY prompt): \"Milo, orange tabby kitten, green eyes, "
    "pink nose, blue scarf, 3D Pixar style.\" Seed 4242 + ref milo.png; "
    "never retype it.\n"
    "TEMPLATE: [SHOT]+[SHEET]+[ACTION]+[LIGHT: gold lantern vs blue rain]"
    "+9:16,24fps,push-in,seed 4242,ref milo.png.\n"
    "FLOW: 1 Lock sheet+seed+ref. 2 Gen S1, check vs ref; fix sheet not "
    "seed. 3 Last frame=next first frame. 4 One gold LUT, all scenes. "
    "5 QC face/scarf/glow each scene.\n"
    "TOOLS: Kling img-to-video, ElevenLabs, CapCut; -14 LUFS.\n"
    "SOUND: rain -18dB + lantern hum 220Hz -24dB in all scenes; piano "
    "60bpm; warm narrator; Milo meows only.\n"
    "SCENES: S1-8 alley rain, lantern shop, unlit lantern, first spark, "
    "glow spreads, rain sparks, mouse friend, one umbrella; S9-16 bridge, "
    "market, lost kitten, Milo guides, lantern dims, shelter it, storm, "
    "relight; S17-24 town lights, parade, dance, lullaby, dawn, lantern "
    "fades, rekindle, friends back; S25-30 big glow, rain stops, rainbow, "
    "lantern home, Milo sleeps, glow on town."
)

MIN_LEN = 1
MAX_LEN = 1000


def main():
    text = TEXT
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"text is {len(text)} chars, must be {MIN_LEN}-{MAX_LEN}")
    if text.strip() == "":
        raise ValueError("text must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise ValueError("round-trip mismatch writing entry.txt")


if __name__ == "__main__":
    main()
