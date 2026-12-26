#!/usr/bin/env python3
"""python3 add_the_flyer.py TURBINE : puts the flying person into a checkout of tangle-discovery/ride-the-tip.
Copies fly.js and flyhere.js beside the turbine's page programs, adds fly.css to its styles and changes three files.
It stops without writing anything if one of the places it looks for is not there exactly once."""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent.parent / 'fly'
page = Path(sys.argv[1]) / 'page' if len(sys.argv) == 2 else sys.exit(__doc__)

# file, the text to find, what goes in behind it
CHANGES = [
    ('src/full.js', "import { makeCrew } from './crew.js'\n", "import { joinFly } from './flyhere.js'\n"),
    ('src/full.js', "Object.assign(app, { renderer, scene, cam, world, blades, mach, group, wind, trail, tier })\n", "  joinFly(app)\n"),
    # when the window changes size, draw at once, or the picture stays empty until the next frame
    ('src/main.js', "app.hud.layout(); if (app.full) app.full.size()", "; if (!app.shot.up && app.frame) try { app.frame(0) } catch {}"),
    # on a phone the first view keeps two buttons: Fly and More
    ('post.mjs', ".post #ways button{padding:0 8px;font-size:14px;flex:1 1 auto}}", "@media (max-width:719px){.post.few #foot:not(.busy) #verbs button:not(#fly):not(#more){display:none}.post.few #foot:not(.busy) #verbs{flex-wrap:nowrap;justify-content:flex-start}.post.few #foot:not(.busy) #verbs button{flex:0 0 auto!important;min-height:44px;padding:0 16px;font-size:15px}}"),
]

if (page / 'src/flyhere.js').exists():
    sys.exit('the flying person is already in this checkout')
new = {}
for name, find, add in CHANGES:
    text = new.get(name) or (page / name).read_text(encoding='utf8')
    if text.count(find) != 1:
        sys.exit(f'page/{name}: found {text.count(find)} times, wanted once: {find[:70]!r}')
    new[name] = text.replace(find, find + add)
new['src/style.css'] = (page / 'src/style.css').read_text(encoding='utf8') + (here / 'fly.css').read_text(encoding='utf8')
for name in ('fly.js', 'flyhere.js'):
    new['src/' + name] = (here / name).read_text(encoding='utf8')
for name, text in new.items():
    (page / name).write_text(text, encoding='utf8')
print('changed or added:', ', '.join('page/' + n for n in new))
