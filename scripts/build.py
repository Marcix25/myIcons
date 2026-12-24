"""Build both styles from the source SVGs in svg/."""
from solid import make_solid
import base64
import io
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.ttLib.tables.otTables import PaintFormat
from fontTools.varLib.featureVars import addFeatureVariations

from fontTools.fontBuilder import FontBuilder
from fontTools.misc.transform import Transform
from fontTools.pens.basePen import BasePen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import PathBuilder, parse_path
from fontTools.ttLib.tables.TupleVariation import TupleVariation

ROOT = Path(__file__).resolve().parents[1]
NAMES = re.findall(r"^\| (\w+) \| `icon\['icon-\1'\]", (ROOT/'ICONS.md').read_text(), re.M)
EM = 2400
ASCENT = 2100


class Centerlines(BasePen):
    """Approximate Béziers to within 0.015 units on the 24-unit grid."""
    def __init__(self):
        super().__init__(None)
        self.paths = []

    def _moveTo(self, p):
        self.points = [complex(*p)]

    def _lineTo(self, p):
        self.points.append(complex(*p))

    def _curveToOne(self, a, b, c):
        self.flatten(self.points[-1], complex(*a), complex(*b), complex(*c))

    def flatten(self, p, a, b, q):
        if max(abs(p-2*a+b), abs(a-2*b+q)) < .018:
            self.points.append(q)
            return
        u, v, w = (p+a)/2, (a+b)/2, (b+q)/2
        l, r = (u+v)/2, (v+w)/2
        self.flatten(p, u, l, (l+r)/2)
        self.flatten((l+r)/2, r, w, q)

    def _endPath(self):
        points = [self.points[0]]
        for p in self.points[1:]:
            if abs(p-points[-1]) > .0001:
                points.append(p)
        if len(points) > 1:
            self.paths.append((points, self.width))

    def _closePath(self):
        self.points.append(self.points[0])
        self._endPath()


def shapes(name):
    elements = []

    def visit(node, matrix=Transform(), width=2):
        width = float(node.get('stroke-width', width))
        for op, args in re.findall(r'(\w+)\(([^)]+)\)', node.get('transform', '')):
            values = list(map(float, re.split('[, ]+', args)))
            if op == 'rotate':
                deg, x, y = (values+[0, 0])[:3]
                matrix = matrix.translate(x, y).rotate(math.radians(deg)).translate(-x, -y)
            elif op in ('translate', 'scale'):
                matrix = getattr(matrix, op)(*values)
            else:
                raise ValueError(op)
        if len(node):
            for child in node:
                visit(child, matrix, width)
            return
        builder = PathBuilder()
        node.attrib.pop('transform', None)
        assert builder.add_path_from_element(node)
        for d in builder.paths:
            elements.append((d, matrix, width))

    if name.startswith('chevron'):
        # The source chevron is an expanded stroke. Recover its centre line.
        angle = ['Down', 'Left', 'Up', 'Right'].index(name[7:]) * 90
        visit(ET.Element('path', d='M4.2 8.4 12 15.6 19.8 8.4',
                         transform=f'rotate({angle} 12 12)'))
    else:
        visit(ET.parse(ROOT/'svg'/f'icon-{name}.svg').getroot())
    return elements


def read_paths(name):
    pen = Centerlines()
    for d, matrix, width in shapes(name):
        pen.width = width * math.hypot(matrix.xx, matrix.xy)
        parse_path(d, TransformPen(pen, matrix))
    return pen.paths


def stroke(points, radius):
    # Both sides follow the same centre line at every weight. Round joins and
    # caps retain the same point count, so gvar interpolates continuously.
    closed = points[0] == points[-1]
    if closed:
        points = points[:-1]

    def side(pts):
        normals = [-1j*(b-a)/abs(b-a) for a,b in zip(pts, pts[1:]+pts[:1] if closed else pts[1:])]
        for i,p in enumerate(pts):
            if not closed and i == 0:
                continue
            n = normals[i-1]
            cap = not closed and i == len(pts)-1
            m = -n if cap else normals[i]
            turn = math.pi if cap else math.atan2((m/n).imag, (m/n).real)
            if abs(turn) < .24:
                yield p + radius * 2*(n+m)/abs(n+m)**2
            elif turn < 0:
                yield p + radius*n
                yield p
                yield p + radius*m
            else:
                steps = math.ceil(turn/.24)
                for j in range(steps+1):
                    a = turn*j/steps
                    yield p + radius*n*complex(math.cos(a), math.sin(a))

    first, second = list(side(points)), list(side(points[::-1]))
    return [first, second] if closed else [first + second]


def glyph(paths, factor):
    pen = TTGlyphPen(None, outputImpliedClosingLine=True)
    for points, width in paths:
        # Keep small lettering and tightly spaced details legible in bold.
        scale = factor if width >= 1.9 or factor <= 1 else 1 + .3*(factor-1)
        for contour in stroke(points, width*scale/2):
            for i, p in enumerate(contour):
                pt = (round(p.real*100), ASCENT-round(p.imag*100))
                (pen.lineTo if i else pen.moveTo)(pt)
            pen.closePath()
    g = pen.glyph(dropImpliedOnCurves=False)
    g.flags[0] |= 0x40  # OVERLAP_SIMPLE
    return g


def solid_glyph(d, expansion):
    # Offset each contour along its normals, retaining point correspondence.
    pen = Centerlines()
    pen.width = 1
    parse_path(d, pen)
    out = TTGlyphPen(None, outputImpliedClosingLine=True)
    for points, _ in pen.paths:
        pts = points[:-1] if points[0] == points[-1] else points
        if len(pts) < 3:
            continue
        for i, z in enumerate(pts):
            a, b = z - pts[i-1], pts[(i+1) % len(pts)] - z
            normal = -1j*(a/abs(a) + b/abs(b))
            z += expansion * normal * 2/max(1, abs(normal)**2)
            xy = round(z.real*100), ASCENT-round(z.imag*100)
            (out.lineTo if i else out.moveTo)(xy)
        out.closePath()
    return out.glyph()


def tone_paint(name):
    def layer(glyph_name, alpha):
        return dict(Format=PaintFormat.PaintGlyph, Glyph=glyph_name,
                    Paint=dict(Format=PaintFormat.PaintSolid, PaletteIndex=0xffff, Alpha=alpha))
    return dict(Format=PaintFormat.PaintColrLayers,
                Layers=[layer(name+'.solid', .32), layer(name, 1)])


def font(cmap, solids):
    fb = FontBuilder(EM, isTTF=True)
    glyphs = {'.notdef': TTGlyphPen(None).glyph()}
    variations = {}
    for name in cmap.values():
        paths = read_paths(name)
        base = glyphs[name] = glyph(paths, 1)
        variations[name] = []
        for axis, scale in [((-1,-1,0), .45), ((0,1,1), 1.55)]:
            other = glyph(paths, scale)
            assert other.endPtsOfContours == base.endPtsOfContours, name
            delta = list(other.coordinates - base.coordinates) + [(0,0)]*4
            variations[name].append(TupleVariation({'wght': axis}, delta))
        solid = name + '.solid'
        base = glyphs[solid] = solid_glyph(solids[name], 0)
        variations[solid] = []
        for axis, offset in [((-1,-1,0), -.32), ((0,1,1), .32)]:
            other = solid_glyph(solids[name], offset)
            delta = list(other.coordinates - base.coordinates) + [(0,0)]*4
            variations[solid].append(TupleVariation({'wght': axis}, delta))
        glyphs[name+'.tone'] = base
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({n:(EM, getattr(g,'xMin',0)) for n,g in glyphs.items()})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=ASCENT-EM)
    fb.setupNameTable(dict(familyName='myIcons', styleName='Regular',
                           psName='myIcons-Regular', fullName='myIcons',
                           licenseDescription=(ROOT/'LICENSE-ICONS.txt').read_text()))
    fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=ASCENT-EM,
                usWinAscent=ASCENT, usWinDescent=EM-ASCENT)
    fb.setupPost()
    fb.setupFvar([('wght',100,400,900,'Weight'), ('FILL',0,0,1,'Fill'), ('TONE',0,0,1,'Duotone')], [])
    fb.setupGvar(variations)
    fb.setupStat([dict(tag=t, name=n) for t,n in
                  [('wght','Weight'), ('FILL','Fill'), ('TONE','Duotone')]])
    # Keep one code point per icon. Different topologies switch at the midpoint.
    addFeatureVariations(fb.font, [
        ([{'TONE': (.5, 1)}], {n:n+'.tone' for n in cmap.values()}),
        ([{'FILL': (.5, 1), 'TONE': (0, .4999)}], {n:n+'.solid' for n in cmap.values()})
    ])
    fb.font['CPAL'] = buildCPAL([[(0, 0, 0, 1)]])
    fb.font['COLR'] = buildCOLR({n+'.tone': tone_paint(n) for n in cmap.values()},
                                version=1, glyphMap=fb.font.getReverseGlyphMap())
    fb.font.recalcTimestamp = False
    fb.font['head'].created = fb.font['head'].modified = 3800000000
    fb.font.flavor = 'woff2'
    buf = io.BytesIO()
    fb.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def selector(name):
    return f"""[pgs*="'icon-{name}'"]"""


def build():
    # A glyph keeps its code point forever: mypgs carries the core ones and a site may load another version of
    # the rest. A name added to ICONS.md takes the next free code, whatever its place in the alphabet.
    file = ROOT/'scripts/codepoints.json'
    codes = json.loads(file.read_text())
    for name in NAMES:
        if name not in codes:
            codes[name] = '%x' % (max(int(c, 16) for c in codes.values()) + 1)
    file.write_text(json.dumps(codes, indent=0) + '\n')
    cmap = {int(codes[name], 16): name for name in NAMES}
    assert len(cmap) == len(NAMES)
    styles = ['/*! myIcons · Generated by scripts/build.py\n' +
              (ROOT/'LICENSE-ICONS.txt').read_text() + '\n*/']
    solids = {}
    defs = []
    declarations = {}
    (ROOT/'solid').mkdir(exist_ok=True)
    for cp, name in cmap.items():
        src = make_solid(name, shapes(name))
        (ROOT/'solid'/f'icon-{name}.svg').write_text(src + '\n')
        ET.fromstring(src)
        body = src.split('>', 1)[1].split('</svg>')[0].strip()
        defs.append(f'<symbol id="icon-{name}" viewBox="0 0 24 24">{body}</symbol>')
        solids[name] = ET.fromstring(src)[0].get('d')
        declarations[name] = f"""{{--mi-char:"\\{cp:x}"}}"""
        styles.append(selector(name) + declarations[name])

    styles.insert(1, '@font-face{font-family:myIcons;font-weight:100 900;'
                  'font-style:normal;font-display:block;src:url(data:font/woff2;base64,'
                  + font(cmap, solids) + ') format("woff2")}')
    icons = ':is(' + ','.join(map(selector, NAMES)) + ')'
    tint = f"""ICONS[pgs*="'iconDuotone'"]"""
    styles.append((ROOT/'scripts/style.css').read_text()
                  .replace('TINT', tint).replace('ICONS', icons))
    (ROOT/'myicons.css').write_text('\n'.join(styles))
    sheet = (ROOT/'myIcons.svg').read_text()
    assert set(re.findall('<use xlink:href="#icon-(.*?)"', sheet)) == set(NAMES)
    (ROOT/'myIcons-solid.svg').write_text(sheet.split('<defs>')[0] + '<defs>\n' +
        '\n'.join(defs) + '\n</defs>' + sheet.split('</defs>')[1])


def preview():
    template = (ROOT/'scripts/preview.html').read_text()
    weights = range(100, 901, 100)
    options = ''.join(f'<label><input type="radio" name="w" value="{w}"'
                      f'{" checked" if w == 500 else ""}><span>{w}</span></label>' for w in weights)
    rules = '\n'.join(f"""form:has([value="{w}"]:checked) ~ section i"""
                      f'{{--icon-weight:{w}}}' for w in weights)
    cards = '\n'.join(f"""<div><i pgs="icon['icon-{n}']" aria-hidden="true"></i>"""
                      f"""<i pgs="icon['icon-{n}','iconSolid']" aria-hidden="true"></i>"""
                      f"""<i pgs="icon['icon-{n}','iconDuotone']" aria-hidden="true"></i>"""
                      f'<code>{n}</code></div>' for n in NAMES)
    (ROOT/'preview.html').write_text(template.replace('COUNT', str(len(NAMES)))
        .replace('OPTIONS', options).replace('WEIGHTS', rules).replace('CARDS', cards))


if __name__ == '__main__':
    build()
    preview()
