"""Cut from the font built by build.py the stylesheet of the pack, every glyph, and the core font mypgs carries.

Reads myicons.css (written by build.py): the variable font it embeds and the code point of every glyph.
Needs only fonttools and brotli, not the outline tools of build.py, so it runs on its own:

    python3 scripts/package_icons.py

Writes:
- dist/core.woff2 and dist/core.json: the glyphs marked core in ICONS.md. mypgs reads both (npm run icons:sync there) and embeds the font in its own stylesheet.
- dist/icons.css and dist/icons.min.css: every glyph, the core ones too, so a project that loads them can leave
  the font out of mypgs ("iconFont": false in its mypgs.config.json). Their @font-face has the same family as
  the one of mypgs. The drawing rules (size, color, weight, outline, duotone) are in mypgs:
  this stylesheet only says which character each option draws, so it goes after mypgs.
- dist/core/svg and dist/core/solid: the source drawings of the core glyphs.
"""
import base64
import io
import json
import re
import shutil
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT/'dist'
TABLE = (ROOT/'ICONS.md').read_text()
NAMES = re.findall(r"^\| (\w+) \| `icon\['icon-\1'\]", TABLE, re.M)
CORE = re.findall(r"^\| (\w+) \| .*?\| core", TABLE, re.M)
assert {'check', 'close'} <= set(CORE), CORE

css = (ROOT/'myicons.css').read_text()
license = css.split('*/', 1)[0] + '*/'
woff = base64.b64decode(re.search(r'base64,([A-Za-z0-9+/=]+)', css).group(1))
cmap = {name: int(cp, 16) for name, cp in
        re.findall(r"^\[pgs\*=\"'icon-([\w-]+)'\"\]\{--mi-char:\"\\([0-9a-f]+)\"\}", css, re.M)
        if name in NAMES}
assert set(cmap) == set(NAMES), set(NAMES) - set(cmap)

core = CORE


def add_space(face):
    """An empty glyph for U+0020, as wide as the em. The browser takes the ascent and descent of a line from the
    first font of the family that has a space: without one in myIcons it takes the fallback font of the system,
    and every glyph sits off the middle of its box by the difference between the two."""
    from fontTools.ttLib.tables._g_l_y_f import Glyph
    order = face.getGlyphOrder() + ['space']
    face.setGlyphOrder(order)
    face['glyf'].glyphs['space'] = Glyph()
    face['glyf'].glyphOrder = order
    face['hmtx'].metrics['space'] = (face['head'].unitsPerEm, 0)
    if 'gvar' in face:
        face['gvar'].variations['space'] = []
    for table in face['cmap'].tables:
        if table.isUnicode():
            table.cmap[0x20] = 'space'
    face['maxp'].numGlyphs = len(order)
    face['hhea'].numberOfHMetrics = len(order)


# The core glyphs are drawings of our own: the font mypgs carries has none of Lucide, so it does not repeat its
# license. A glyph drawn from Lucide that becomes core needs that license back, here and in sync-icons.js of mypgs.
CORE_LICENSE = 'myIcons core · myPgs (ISC) https://github.com/Marcix25/myPgs'


def font(names, space=False, license=None):
    options = subset.Options()
    options.flavor = 'woff2'
    options.layout_features = ['*']
    options.name_IDs = ['*']
    options.notdef_outline = False
    face = TTFont(io.BytesIO(woff))
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=[cmap[n] for n in names])
    subsetter.subset(face)
    if space:
        add_space(face)
    if license:
        for record in face['name'].names:
            if record.nameID == 13:
                record.string = license
    out = io.BytesIO()
    face.save(out)
    return out.getvalue()


def unicode_range(names):
    return ','.join('U+%X' % cmap[n] for n in sorted(names, key=cmap.get))


def char(name):
    return '"\\%x"' % cmap[name]


DIST.mkdir(exist_ok=True)
(DIST/'core.woff2').write_bytes(font(core, space=True, license=CORE_LICENSE))
(DIST/'core.json').write_text(json.dumps({
    'unicodeRange': 'U+20,' + unicode_range(core),
    'glyphs': {n: '%x' % cmap[n] for n in CORE},
}, indent=2) + '\n')

face = ('@font-face{font-family:myIcons;font-weight:100 900;font-style:normal;font-display:block;'
        'unicode-range:U+20,' + unicode_range(NAMES) + ';'
        'src:url(data:font/woff2;base64,' + base64.b64encode(font(NAMES, space=True)).decode() + ') format("woff2")}')
glyphs = ':root{' + ''.join(f'--icon-glyph-{n}:{char(n)};' for n in NAMES) + '}'
options = '\n'.join(f""":where([pgs*="'icon-{n}'"]){{--icon:var(--icon-glyph-{n})}}""" for n in NAMES)
body = '\n'.join([face, glyphs, options])
(DIST/'icons.css').write_text(license + '\n' + body + '\n')
(DIST/'icons.min.css').write_text(license + '\n' + body.replace('\n', '') + '\n')

for folder in ('svg', 'solid'):
    shutil.rmtree(DIST/'core'/folder, ignore_errors=True)
    (DIST/'core'/folder).mkdir(parents=True)
    for name in core:
        shutil.copyfile(ROOT/folder/f'icon-{name}.svg', DIST/'core'/folder/f'icon-{name}.svg')

print(f'core {len(CORE)} glyphs, {(DIST/"core.woff2").stat().st_size / 1024:.1f} KB; '
      f'all {len(NAMES)} glyphs, dist/icons.css {(DIST/"icons.css").stat().st_size / 1024:.1f} KB')
