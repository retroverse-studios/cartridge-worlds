#!/usr/bin/env python3
"""Build the Cartridge Worlds sites.

Reads worlds/*.json (one per world) and worlds/hub.json, and writes:
  site/                 the hub, served at worlds.retroverse.studio
  build/<slug>/         one folder per world; each is its own git repo
                        (retroverse-studios/<slug>), served at <slug>.retroverse.studio

Paintings come from art-src/*.png (made with limn, see art-src/README.md) and
are written as JPEGs. The map on the hub is put together by tools/map.py.

    python3 tools/build.py
"""
import html
import json
import shutil
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "art-src"
CSS = ROOT / "site-src" / "world.css"
HUB_URL = "https://worlds.retroverse.studio/"
E = html.escape

FOOTER = """<footer><div class="wrap">
  <p>This is an unofficial, non-commercial fan project by <a href="https://retroverse.studio">RetroVerse Studios</a>. It is not affiliated with, endorsed by or sponsored by Atari, Activision or any other company. All game titles, trademarks and copyrights belong to their respective owners and are named here only to identify the original cartridges. No game software is hosted or distributed on this site.</p>
  <p>The world, story, paintings and text are original fan work, inspired by the Atari Force mini-comics that once shipped with Atari 2600 games. Rights holders can ask for a change or removal by opening an issue on <a href="https://github.com/retroverse-studios/{repo}/issues">GitHub</a>, and we will act on it.</p>
  <p>Text © Michael Borck, CC BY-NC 4.0. Page code under the MIT licence. Atari and Atari 2600 are trademarks of Atari Interactive, Inc.</p>
</div></footer>"""

MADE = """<p>The world, the order and the rules that link the carts are Michael Borck's. The text and the paintings were developed with the help of generative AI models, working under his direction; the paintings were made on his own machine with an open image model, and none of them copy box art, labels or screens. He reviews, edits and approves all of it. <a href="https://github.com/retroverse-studios/cartridge-worlds/blob/main/AI-USE.md">How AI was used, in full</a>.</p>
<p>The idea of reading unrelated carts as one universe comes from Atari Force, the comics that came in the box with a handful of 1982 Atari games and turned them into one story. This page only borrows the idea.</p>"""

FAVICON = ("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 16 16%27%3E"
           "%3Crect x=%272%27 y=%273%27 width=%2712%27 height=%2710%27 rx=%271%27 fill=%27%23{c}%27/%3E"
           "%3Crect x=%274%27 y=%275%27 width=%278%27 height=%274%27 fill=%27%230b0a0d%27/%3E%3C/svg%3E")


def jpg(src: str, dest: Path, width: int, quality: int = 82) -> tuple[int, int]:
    """Write art-src/<src>.png to dest as a JPEG `width` pixels wide; return its size."""
    im = Image.open(ART / f"{src}.png").convert("RGB")
    # the model signs the bottom-right corner; trim a sliver off every edge
    w, h = im.size
    im = im.crop((8, 8, w - 8, h - 20))
    h2 = round(im.height * width / im.width)
    im = im.resize((width, h2), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "JPEG", quality=quality, optimize=True, progressive=True)
    return width, h2


def head(title, desc, accent, url, image):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{url}{image}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON.format(c=accent.lstrip('#'))}">
<link rel="stylesheet" href="assets/world.css">
</head>"""


def world_page(w: dict, out: Path):
    a = out / "assets"
    cw, ch = jpg(w["cover"], a / "cover.jpg", 720)
    url = f"https://{w['domain']}/"
    parts = [head(f"{w['title']}: a Cartridge World", w["description"], w["accent"], url, "assets/cover.jpg")]
    parts.append(f'<body style="--accent:{w["accent"]};--accent-2:{w["accent2"]};--wash:url(assets/cover.jpg)">')
    parts.append(f"""<a class="skip" href="#main">Skip to the page</a>
<header class="bar"><div class="wrap">
  <a class="brand" href="{HUB_URL}">Cartridge Worlds</a>
  <nav>
    <a href="#premise">The premise</a>
    {'<a href="#song">The song</a>' if w.get('song') else ''}
    <a href="#chapters">The chapters</a>
    <a href="#handoffs">The hand-offs</a>
    <a href="#play">How to play</a>
    <a href="#made">How it was made</a>
  </nav>
</div></header>
<main id="main">
<section class="cover" id="top"><div class="wrap">
  <div>
    <p class="over">{'A community world, suggested by ' + E(w['community_by']) if w.get('community_by') else 'A Cartridge World'} · {len(w['chapters'])} cartridges · {E(w['span'])}</p>
    <h1>{E(w['title'])}</h1>
    <p class="lede">{E(w['tagline'])}</p>
    <div class="facts">
      <div><b>{len(w['chapters'])}</b>carts, in order</div>
      <div><b>{E(w['players'])}</b>players</div>
      <div><b>{E(w['time'])}</b>to play through</div>
    </div>
    <div class="buttons"><a class="btn solid" href="#chapters">Read the chapters</a><a class="btn" href="#handoffs">Get the passport</a>{'<a class="btn" href="#song">Listen to the song</a>' if w.get('song') else ''}</div>
  </div>
  <img class="box" src="assets/cover.jpg" width="{cw}" height="{ch}" alt="{E(w['cover_alt'])}">
</div></section>
""")
    # premise
    prem = "".join(f"<p>{p}</p>" for p in w["premise"])
    parts.append(f"""<section id="premise"><div class="wrap prose">
  <p class="over">The premise</p>
  <h2>{E(w['premise_title'])}</h2>
  {prem}
  <div class="thread"><p class="over">The thread</p>{w['thread']}</div>
</div></section>
""")
    # the song, from Third Voice (third-voice/tools/to_world.py writes w["song"])
    if w.get("song"):
        s = w["song"]
        parts.append(f"""<section id="song"><div class="wrap prose">
  <p class="over">The song</p>
  <h2>{E(s['title'])}</h2>
  <p><em>{E(s['title'])}</em>, {E(s['genre'])}. {E(s['about'])} It is a song to listen to, not music from the cartridges.</p>
  <audio controls preload="none" src="{E(s['mp3'])}"></audio>
  <div class="buttons"><a class="btn solid" href="{E(s['mp3'])}" download>Download the MP3 · {s['mb']} MB</a><a class="btn" href="{E(s['lyrics'])}">The lyrics</a><a class="btn" href="{E(s['album'])}">All the world songs</a></div>
  <details><summary>The words</summary><p class="words">{E(s['words'])}</p></details>
  <p class="dim" style="font-size:.9rem">Words and music made with generative AI models, and picked by ear by Michael Borck from three takes. <a href="{E(s['making_of'])}">How the song was made</a> · one of the songs on <a href="https://third-voice.retroverse.studio/">Third Voice</a> · CC BY-NC-SA 4.0</p>
</div></section>
""")
    # chapters
    items = []
    for i, c in enumerate(w["chapters"], 1):
        iw, ih = jpg(c["art"], a / f"chapter-{i}.jpg", 900, 80)
        note = f'<p class="note">{c["note"]}</p>' if c.get("note") else ""
        items.append(f"""<li class="chapter">
    <div class="art"><span class="num" aria-hidden="true">{i}</span><img src="assets/chapter-{i}.jpg" width="{iw}" height="{ih}" loading="lazy" alt="{E(c['alt'])}"></div>
    <div>
      <p class="over">Chapter {i}</p>
      <h3>{E(c['subtitle'])}</h3>
      <p class="cart"><a href="{E(c['link'])}">{E(c['cart'])}</a> · {E(c['designer'])} · {E(c['publisher'])}, {c['year']}</p>
      <p>{c['blurb']}</p>
      {note}
    </div>
  </li>""")
    parts.append(f"""<section id="chapters"><div class="wrap">
  <p class="over">The chapters</p>
  <h2>Play them in this order</h2>
  <p class="lede" style="margin-bottom:3rem">{w['chapters_intro']}</p>
  <ol class="chapters">
  {''.join(items)}
  </ol>
</div></section>
""")
    # hand-offs + passport
    hos = "".join(f'<li><p class="over">{E(h["from"])} → {E(h["to"])}</p>{h["text"]}</li>' for h in w["handoffs"])
    rows = "".join(
        f'<tr><td>{i}</td><td>{E(c["cart"])}</td><td><input type="text" data-k="r{i}" aria-label="{E(p)}" placeholder="{E(p)}"></td>'
        f'<td><input type="checkbox" data-k="d{i}" aria-label="Chapter {i} played"></td></tr>'
        for i, (c, p) in enumerate(zip(w["chapters"], w["passport"]["prompts"]), 1))
    parts.append(f"""<section id="handoffs"><div class="wrap">
  <p class="over">The hand-offs</p>
  <h2>What you carry from cart to cart</h2>
  <div class="prose"><p>{w['handoffs_intro']}</p></div>
  <ul class="handoffs">{hos}</ul>
  <div class="passport" id="passport">
    <div class="stamp">{E(w['passport']['stamp'])}</div>
    <h3>{E(w['passport']['title'])}</h3>
    <p>{E(w['passport']['line'])}</p>
    <table><thead><tr><th>#</th><th>Cart</th><th>Result</th><th>Done</th></tr></thead><tbody>{rows}</tbody></table>
    <p style="margin-top:1rem"><label>Name on the passport <input type="text" data-k="name" style="max-width:20rem"></label></p>
    <div class="row"><button class="btn" type="button" onclick="window.print()">Print the passport</button><button class="btn" type="button" id="clear">Clear it</button></div>
  </div>
</div></section>
""")
    # how to play
    srows = "".join(
        f"<tr><td>{i}</td><td>{E(c['cart'])}</td><td>{E(c['controller'])}</td><td>{c['setup']}</td></tr>"
        for i, c in enumerate(w["chapters"], 1))
    extra = "".join(f"<p>{p}</p>" for p in w.get("play_notes", []))
    parts.append(f"""<section id="play"><div class="wrap">
  <p class="over">How to play it</p>
  <h2>Bring your own carts</h2>
  <div class="prose">
    <p>This page has no games on it and links to none. You need the original cartridges, or a collection sold by the people who own the games today. Each title below links to its Wikipedia or AtariAge entry, where you can read about it and see who sells it now.</p>
    {extra}
  </div>
  <table class="setup"><thead><tr><th>#</th><th>Cart</th><th>Controller</th><th>Set it up like this</th></tr></thead><tbody>{srows}</tbody></table>
</div></section>
""")
    # made
    parts.append(f"""<section id="made"><div class="wrap prose">
  <p class="over">How it was made</p>
  <h2>A world nobody wrote</h2>
  {w.get('made_extra', '')}
  {MADE}
  <p>This world is one of several <a href="{HUB_URL}">Cartridge Worlds</a>. The idea grew out of <a href="https://deep-six.retroverse.studio/">The Deep Six</a>, six original 4K carts by RetroVerse Studios that tell one story in their numbered order.</p>
</div></section>
</main>
""")
    parts.append(FOOTER.format(repo=w["slug"]))
    parts.append(PASSPORT_JS.replace("@KEY@", w["slug"]))
    parts.append("</body>\n</html>\n")
    (out / "index.html").write_text("\n".join(parts))
    shutil.copy(CSS, a / "world.css")
    (out / "CNAME").write_text(w["domain"] + "\n")
    (out / ".nojekyll").write_text("")
    (out / ".gitignore").write_text("._*\n.DS_Store\n")
    for f in ("LICENSE", "LICENSE-DOCS"):
        shutil.copy(ROOT / f, out / f)
    (out / "README.md").write_text(WORLD_README.format(**w, n=len(w["chapters"]),
        carts=", ".join(c["cart"] for c in w["chapters"])))


WORLD_README = """# {title}

A Cartridge World: {n} existing Atari 2600 cartridges ({carts}) read as the
chapters of one story. Live at https://{domain}/.

This repository holds only the built page. It is made from the sources in
[cartridge-worlds](https://github.com/retroverse-studios/cartridge-worlds)
(`worlds/{slug}.json` and `tools/build.py`); change it there and rebuild,
don't edit `index.html` here by hand.

No game software is hosted or linked here. This is an unofficial,
non-commercial fan project, not affiliated with or endorsed by Atari,
Activision or any other rights holder. Text and paintings © Michael Borck,
CC BY-NC 4.0 (`LICENSE-DOCS`); page code MIT (`LICENSE`). Rights holders can
ask for a change or removal by opening an issue.
"""


PASSPORT_JS = """<script>
// The passport lives only in this browser (localStorage); nothing is sent anywhere.
(() => {
  const key = "cw-@KEY@-passport";
  const box = document.getElementById("passport");
  const data = JSON.parse(localStorage.getItem(key) || "{}");
  const fields = box.querySelectorAll("[data-k]");
  fields.forEach(f => {
    const v = data[f.dataset.k];
    if (f.type === "checkbox") f.checked = !!v; else if (v) f.value = v;
    f.addEventListener("input", () => {
      data[f.dataset.k] = f.type === "checkbox" ? f.checked : f.value;
      localStorage.setItem(key, JSON.stringify(data));
    });
  });
  document.getElementById("clear").addEventListener("click", () => {
    localStorage.removeItem(key);
    fields.forEach(f => { if (f.type === "checkbox") f.checked = false; else f.value = ""; });
  });
})();
</script>"""


def hub_page(hub: dict, worlds: list[dict], out: Path):
    a = out / "assets"
    a.mkdir(parents=True, exist_ok=True)
    shutil.copy(CSS, a / "world.css")
    mw, mh = Image.open(a / "map.jpg").size
    spots = []
    for w in worlds:
        x, y = w["map"]
        if w.get("hold"):
            spots.append(f'<div class="spot" style="left:{x}%;top:{y}%"><span>{E(w["title"])}<small>{E(w["hold"])}</small></span></div>')
        else:
            spots.append(f'<a class="spot" href="https://{w["domain"]}/" style="left:{x}%;top:{y}%"><span>{E(w["title"])}<small>{len(w["chapters"])} carts · {E(w["span"])}</small></span></a>')
    for s in hub["soon"]:
        if "map" in s:
            x, y = s["map"]
            spots.append(f'<div class="spot fog" style="left:{x}%;top:{y}%"><span>{E(s["title"])}<small>In the fog</small></span></div>')
    dx, dy = hub["deep_six_map"]
    spots.append(f'<a class="spot deep" href="https://deep-six.retroverse.studio/" style="left:{dx}%;top:{dy}%"><span>The Deep Six<small>Where this started</small></span></a>')

    shelf = []
    for w in worlds:
        jpg(w["cover"], a / f"cover-{w['slug']}.jpg", 420, 80)
        tag, end = ("div", "div") if w.get("hold") else (f'a href="https://{w["domain"]}/"', "a")
        line = f'{w["shelf_line"]} {w["hold"]}.' if w.get("hold") else w["shelf_line"]
        shelf.append(f'<{tag}><img src="assets/cover-{w["slug"]}.jpg" width="420" height="540" loading="lazy" alt="{E(w["cover_alt"])}"><h3>{E(w["title"])}</h3><p>{E(line)}</p></{end}>')
    for s in hub["soon"]:
        shelf.append(f'<div class="soon"><div class="blank">In the fog</div><h3>{E(s["title"])}</h3><p>{E(s["line"])}</p></div>')

    comm = []
    for slug in hub.get("community", []):
        w = json.loads((ROOT / "worlds" / f"{slug}.json").read_text())
        jpg(w["cover"], a / f"cover-{slug}.jpg", 420, 80)
        comm.append(f'<a href="https://{w["domain"]}/"><img src="assets/cover-{slug}.jpg" width="420" height="540" loading="lazy" alt="{E(w["cover_alt"])}"><h3>{E(w["title"])}</h3><p>{E(w["shelf_line"])} Suggested by {E(w["community_by"])}.</p></a>')
    community = f'<div class="shelf">{"".join(comm)}</div>' if comm else '<p>No community worlds yet. The first one could be yours.</p>'
    devices = "".join(f'<div><p class="over">{E(d["n"])}</p><h3>{E(d["title"])}</h3><p>{d["text"]}</p></div>' for d in hub["devices"])
    intro = "".join(f"<p>{p}</p>" for p in hub["intro"])
    origin = "".join(f"<p>{p}</p>" for p in hub["origin"])
    prior = "".join(f'<div><p class="over">{E(d["n"])}</p><h3><a href="{E(d["link"])}">{E(d["title"])}</a></h3><p>{d["text"]}</p></div>' for d in hub["prior"])
    # The trailer's files are copied to site/trailer/ by Trailerwright (python3 tools/place.py cartridge-worlds there).
    # The button plays it in the map's place.
    t = hub.get("trailer")
    watch = (f'<a class="btn solid" data-trailer data-captions="trailer/{t["name"]}.vtt" href="trailer/{t["name"]}.mp4" '
             f'data-poster="trailer/{t["name"]}.jpg" data-made="{E(t["made"])}" aria-label="Watch the Cartridge Worlds trailer, {t["seconds"]} seconds">'
             f'Watch the trailer <span class="rv-time">0:{t["seconds"]}</span></a>') if t else ""
    top = head("Cartridge Worlds", hub["description"], "#f0a040", HUB_URL, "assets/map.jpg")
    if t:
        top = top.replace("</head>", '<link rel="stylesheet" href="trailer/player.css">\n<script src="trailer/player.js" defer></script>\n</head>', 1)
    parts = [top,
             '<body style="--accent:#f0a040">',
             f"""<a class="skip" href="#main">Skip to the page</a>
<header class="bar"><div class="wrap">
  <a class="brand" href="./">Cartridge Worlds</a>
  <nav><a href="#map">The map</a><a href="#idea">The idea</a><a href="#prior">Prior art</a><a href="#rule">The rule</a><a href="#shelf">The shelf</a><a href="#community">Make your own</a><a href="#origin">Where it started</a></nav>
</div></header>
<main id="main">
<div class="hub-head"><div class="wrap">
  <p class="over">RetroVerse Studios · An unofficial fan project</p>
  <h1>Cartridge Worlds</h1>
  <p class="lede">{hub['lede']}</p>
  <div class="buttons">{watch}<a class="btn" href="https://third-voice.retroverse.studio/worlds.html">Listen to the world songs</a></div>
</div></div>
<div class="map" id="map"{" data-trailer-stage" if t else ""}>
  <img src="assets/map.jpg" width="{mw}" height="{mh}" alt="{E(hub['map_alt'])}">
  {''.join(spots)}
</div>
<section id="idea"><div class="wrap">
  <div class="prose"><p class="over">The idea</p><h2>Old carts, new order</h2>{intro}</div>
  <div class="devices">{devices}</div>
</div></section>
<section id="prior"><div class="wrap">
  <div class="prose"><p class="over">Prior art</p><h2>Who did it first</h2><p>{hub['prior_intro']}</p></div>
  <div class="devices">{prior}</div>
  <p class="dim" style="margin-top:1.5rem;font-size:.9rem">Atari Force and Swordquest are named here as inspiration only. Their names, characters and artwork belong to their owners, and none of them is used on these pages.</p>
</div></section>
<section id="rule"><div class="wrap prose">
  <p class="over">The cartridge rule</p><h2>Plain carts only</h2>
  {''.join(f"<p>{p}</p>" for p in hub['rule'])}
</div></section>
<section id="shelf"><div class="wrap">
  <p class="over">The shelf</p><h2>The worlds so far</h2>
  <p class="lede">{hub['shelf_line']}</p>
  <div class="shelf">{''.join(shelf)}</div>
</div></section>
<section id="community"><div class="wrap">
  <p class="over">Community worlds</p><h2>Make your own</h2>
  <p class="lede">{hub['community_intro']}</p>
  {community}
  <div class="buttons"><a class="btn solid" href="https://github.com/retroverse-studios/cartridge-worlds/issues/new?template=suggest-world.yml">Suggest a world</a><a class="btn" href="https://github.com/retroverse-studios/cartridge-worlds/issues?q=label%3A%22world+suggestion%22">See the suggestions</a></div>
  <p class="dim" style="margin-top:1.2rem;font-size:.9rem">Suggestions go through a short form on GitHub, so you'll need a free GitHub account. Each one is read and approved by hand before anything is published.</p>
</div></section>
<section id="origin"><div class="wrap origin">
  <div class="prose"><p class="over">Where it started</p><h2>The Deep Six</h2>{origin}
  <div class="buttons"><a class="btn" href="https://deep-six.retroverse.studio/">Visit The Deep Six</a></div></div>
  <img src="assets/deep-six.jpg" width="900" height="512" loading="lazy" alt="A painting: a small yellow submersible in black water under a shaft of light">
</div></section>
<section id="made"><div class="wrap prose">
  <p class="over">How it was made</p><h2>The fine print</h2>
  {MADE}
  <p>The rules for every page: no ROMs, no emulators, no box art, label scans or screenshots. Each cart is named plainly to identify it and linked to Wikipedia, AtariAge or its author's own page. Homebrew authors are asked before their game appears.</p>
</div></section>
</main>
""", FOOTER.format(repo="cartridge-worlds"), "</body>\n</html>\n"]
    (out / "index.html").write_text("\n".join(parts))
    (out / "CNAME").write_text("worlds.retroverse.studio\n")


def main():
    hub = json.loads((ROOT / "worlds" / "hub.json").read_text())
    worlds = [json.loads((ROOT / "worlds" / f"{s}.json").read_text()) for s in hub["order"]]
    extra = [json.loads((ROOT / "worlds" / f"{s}.json").read_text()) for s in hub.get("community", [])]
    for w in worlds + extra:
        out = ROOT / "build" / w["slug"]
        out.mkdir(parents=True, exist_ok=True)
        world_page(w, out)
        print("built", out.relative_to(ROOT))
    site = ROOT / "site"
    ds = ROOT.parent / "deep-six" / "art" / "series-key.png"
    site.joinpath("assets").mkdir(parents=True, exist_ok=True)
    im = Image.open(ds).convert("RGB").resize((900, 512), Image.LANCZOS)
    im.save(site / "assets" / "deep-six.jpg", "JPEG", quality=80, optimize=True)
    hub_page(hub, worlds, site)
    print("built site/")


if __name__ == "__main__":
    main()
