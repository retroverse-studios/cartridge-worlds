# Paintings: Cartridge Worlds

Every painting on the hub and the world pages. None copies box art, a label,
a manual or a screen from any game. They were made with a generative image
model run on the author's own machine: limn, through SwarmUI, with the SDXL
model `juggernautXL_v9`, the same way as the Wake Diver and Deep Six
paintings. The model cannot spell, so the prompts ask for no lettering.

`gen.sh` reads `prompts.tsv` (name, size, seed, prompt) and makes any file
that is missing. Every prompt starts with the same style line and negative
prompt, both in `gen.sh`. `redo.tsv` holds the last prompts used to replace
paintings that missed: the duel (`range-4`), the night road (`drive-6`), the
driver (`drive-cover`), the last night (`war-5`) and the ball game
(`resort-2`). Their final seeds are 131, 117, 211, 132 and 133.

The model did not always follow its prompt. In `range-4` the two gunfighters
walk out side by side instead of facing each other, so the caption says
that.

The hub map is not one painting. `tools/map.py` cuts an island from each
world's `aerial-*` painting and sets it in `aerial-ocean.png`, which is
flipped so its painted plane sits clear of the islands, and adds the sonar
rings for The Deep Six.

Under CC BY-NC 4.0: `../LICENSE-DOCS`.
