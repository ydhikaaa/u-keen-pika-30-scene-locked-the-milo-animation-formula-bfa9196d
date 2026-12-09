#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern — the scene-locked animation formula.

Writes the complete formula to /output/entry.txt (UTF-8, 1-1000 chars).
Deterministic: same text on every run, no clock, no randomness, no network.
"""
import os

ENTRY = (
    "MILO LOCK - repeat verbatim in every scene: Milo, small orange tabby, round face, "
    "big amber eyes, white chest patch, short tail with dark tip, head:body 1:1.2, "
    "soft cel-shaded fur, warm orange #E8893B.\n"
    "S1 RAINY STREET: Milo shelters under an awning, rain streaks, puddles mirror neon; "
    "low tracking shot.\n"
    "S2 LANTERN WAKES: Milo touches the lantern; warm gold glow #FFC46B blooms, rain slows; "
    "close-up, glow lights his face.\n"
    "S3 GLOW WALK HOME: Milo carries the lit lantern down the street, glow pool following; "
    "wide shot, wet cobbles mirror gold.\n"
    "SOUND LOCK: rain loop -18dB throughout; lantern hum 220Hz sine under glow scenes; "
    "gentle piano 72bpm, same motif every scene; one meow in S2, no dialogue.\n"
    "WORKFLOW: Kling 2.1, 24fps, 5s clips, seed 7 locked, CFG 7.0, motion 5; "
    "negative: extra limbs, morphing, text; upscale Topaz 2x; "
    "grade teal shadows, warm highlights, grain 8%.\n"
    "CONSISTENCY: paste MILO LOCK into every clip prompt; check frame 1 of each clip, "
    "re-render on drift; one LUT all scenes."
)


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
