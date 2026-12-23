# Cat Crime Scene: Wordless Comedy

[![make.fun competition](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/c/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/lixiong8703/cat-crime-scene-dec23/rank.svg)](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/lixiong8703/cat-crime-scene-dec23/reward.svg)](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

A proud cat sits chin-high on its clean rug and presents the evidence
with one raised paw: an overturned flowerpot, spilled soil, a knocked
coffee cup, a crooked picture frame. The room has already cordoned the
scene off with striped barrier tape and blank evidence cones. The cat,
flower from the pot tucked behind its ear, looks the other way.
No caption, no lettering, no speech bubbles.

`main.py` is a stdlib-only deterministic renderer (no network, no
assets): `canvas.py` holds the raster primitives, `scene.py` the
drawing, `main.py` the entrypoint. It renders at 2x, downsamples, and
writes a 1024x1024 PNG to `/output/entry.png`.

Run: `python3 main.py`

![entry](entry.png)
