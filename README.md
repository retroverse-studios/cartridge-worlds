# Cartridge Worlds

Existing Atari 2600 cartridges, played in a new order, tell stories nobody
wrote. Each world takes three to six carts and frames them as chapters of one
story, with hand-off rules that carry a result from one cart to the next.
No ROMs, no emulators, no box art. Live at https://worlds.retroverse.studio/.

The idea and the rules are in
[the brief](Cartridge%20Worlds%20Atari%202600%20Mashup%20Project%20Brief.md).

## Layout

- `worlds/*.json`: the content of each world, and `hub.json` for the hub.
- `site-src/world.css`: the one stylesheet for every page.
- `art-src/`: the paintings and the prompts that made them (see its README).
- `tools/map.py`: puts the hub map together from the aerial paintings.
- `tools/build.py`: writes `site/` (this repo's page) and `build/<slug>/`.
- `site/`: the hub, published by `.github/workflows/pages.yml`.
- `build/<slug>/`: each world's page. Each is its own git repo,
  `retroverse-studios/<slug>`, served at `<slug>.retroverse.studio`, and is
  left out of this repo.

## Build

    python3 tools/map.py && python3 tools/build.py

Then commit here, and commit and push each changed `build/<slug>/` repo.

## Worlds

| World | Repo | Status |
| --- | --- | --- |
| The Last Range | `last-range` | built, private until the Gunfight and Casey's Gold authors agree |
| One Driver | `one-driver` | live |
| The Space Age | `space-age` | live |
| The Long War | `long-war` | live |
| The Chalice Kingdom | `chalice-kingdom` | live |
| The Other Expeditions | `other-expeditions` | live |
| The Resort | `the-resort` | live |
| The Ark Cycle | `ark-cycle` | live |
| Lights Out | `lights-out` | live |
| One Year | `one-year` | live |
| One Bad Day | `one-bad-day` | live |
| The Cartridge Games | `cartridge-games` | live |

## Licence

Text and paintings © Michael Borck, CC BY-NC 4.0 (`LICENSE-DOCS`). Code MIT
(`LICENSE`). An unofficial, non-commercial fan project, not affiliated with
or endorsed by Atari, Activision or any other rights holder.
