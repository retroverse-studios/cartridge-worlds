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
| The Last Range | `last-range` | live |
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

## How it was made

The worlds, the order and the rules that link the carts are Michael Borck's. The text, the paintings and the build code were developed with the help of generative AI models under his direction. The paintings were made on his own machine with an open image model, and none of them copy box art, labels or screens. He reviews, edits and approves all of it. [`AI-USE.md`](AI-USE.md) has the full account.

## Licence

Text and paintings © Michael Borck, CC BY-NC 4.0 (`LICENSE-DOCS`). Code MIT
(`LICENSE`). An unofficial, non-commercial fan project, not affiliated with
or endorsed by Atari, Activision or any other rights holder.

## Community worlds

Visitors suggest worlds through the issue form in
`.github/ISSUE_TEMPLATE/suggest-world.yml`; each suggestion arrives labelled
`world suggestion`. To accept one:

1. Check the carts against the cartridge rule (on the hub, in
   `worlds/hub.json`) and add the `approved` label.
2. Write `worlds/<slug>.json` like the others, with `"community_by"` set to
   the credit the suggester asked for, add paintings to `art-src/`, and add
   the slug to `"community"` in `hub.json` (not `"order"`, which is the map).
3. Build, then create the world's repo, DNS record and Pages site the same
   way as the others: add the DNS record before turning on Pages.
4. Close the issue with a link to the page.
