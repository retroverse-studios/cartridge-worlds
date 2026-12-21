# How AI was used to make Cartridge Worlds

Some people in the Atari 2600 scene would rather not read or support work made with AI. This page is here so they can decide with the facts in front of them.

## Where the project is

Cartridge Worlds is a set of fan pages at <https://worlds.retroverse.studio/>. Each world takes three to six existing Atari 2600 cartridges and frames them as chapters of one story. This repo holds the text of twelve worlds, the paintings, and the code that builds the pages. It holds no ROMs, no emulator, no box art and no screenshots.

## What generative AI models did

- Helped write the text: the stories, chapter blurbs and hand-off rules in [`worlds/`](worlds/), the words on the hub, and the README.
- Made the paintings in [`art-src/`](art-src/). They came from an open image model run on my own machine. The prompts and seeds are kept beside them, and [`art-src/README.md`](art-src/README.md) says how they were made and where a painting did not follow its prompt. None of them copy box art, labels, manuals or screens.
- Wrote the build code: [`tools/build.py`](tools/build.py), which writes the pages, [`tools/map.py`](tools/map.py), which puts the hub map together from the aerial paintings, and the stylesheet.
- Made the trailer on the hub, with [Trailerwright](https://github.com/retroverse-studios/trailerwright): wrote its words, and made its music and narration. Its pictures are the paintings above; a program put the shelf of plain cartridges and the map together from them. It shows no game footage and names no game.

## What I did

The worlds, the order of the carts and the rules that link one cart to the next are mine. I directed the work, and I review, edit and approve all of it. I am a long-time watcher of the scene, not a 2600 expert.

## The songs

Each world's page has a song, which is also on the Cartridge Worlds album of [Third Voice](https://third-voice.retroverse.studio/worlds.html). Generative AI models wrote its words, from the world's own page and naming none of its carts, makers or characters, and made its music and singing. Michael Borck picked each one by ear from three takes. The MP3s are kept in the Third Voice repository, and the world pages play them from there. [How the songs were made](https://third-voice.retroverse.studio/making-of.html) is told in that project.

## What AI did not make

The cartridges. Every game named here was made by other people, and nothing in this repo changes, hosts or distributes one. Each chapter names its cart's designer, publisher and year, and links to Wikipedia, AtariAge or the author's own page. The twelve worlds have 54 chapters between them. The carts come from Atari, Activision, Imagic, Epyx and U.S. Games, and two are by people still making 2600 games: *Casey's Gold* by Dan Kitchen (Audacity Games) and *Gunfight* by Manuel Rotschkar (XYPE).

The idea is not ours either. The hub credits three earlier works that read separate carts as one world: the Atari Force comics that Atari and DC Comics packed in with five games in 1982, Imagic's link between *Atlantis* and *Cosmic Ark*, and Atari's *Swordquest* series.

The build code uses Python and the Pillow imaging library, both written by people.

## How the work is checked

- This repo has no automated tests.
- The pages are built on my machine and committed. I review them before they are published.
- The designers, publishers and years come from the world files. Mistakes may remain. If you find one, or you are a rights holder or author who wants a change, please [open an issue](https://github.com/retroverse-studios/cartridge-worlds/issues) or send a pull request.
- World suggestions from visitors are read and approved by hand before anything is published.

## The project history

All 10 commits so far carry a co-author line that names the model which helped. A co-author line marks a commit, not each change inside it. Treat the whole of Cartridge Worlds as made with AI help.
