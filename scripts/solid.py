"""Fill Lucide outlines and knock their details out of the same silhouette."""
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path
import pathops as sk


def path(d):
    p = sk.Path()
    parse_path(d, p.getPen())
    return p


def union(*paths):
    result = sk.Path()
    for p in paths:
        result = sk.op(result, p, sk.PathOp.UNION)
    return result


def cut(base, *details):
    return sk.op(base, union(*details), sk.PathOp.DIFFERENCE)


def stroke(p, width=2):
    # Skia's tolerance is in pixels. Work on a larger grid so small dots
    # and tight radii stay round when the resulting SVG is scaled up.
    scale = 16
    result = p.transform(scale, 0, 0, scale)
    result.stroke(width*scale, sk.LineCap.ROUND_CAP, sk.LineJoin.ROUND_JOIN, 4)
    result.convertConicsToQuads(.015*scale)
    result = result.transform(1/scale, 0, 0, 1/scale)
    result.simplify()
    return result


def fill(p, width=2):
    # Close open faces (e.g. shoulders) along their endpoints.
    return union(p, stroke(p, width))


def silhouette(p):
    # Flood enclosed spaces, including boundaries made of multiple elements.
    return union(*p.contours)


def separate(front, back, gap=1.5):
    return union(front, cut(back, stroke(front, 2*gap)))


# Element indices refer to the order in svg/icon-*.svg. For these icons one
# shape is the body and every other shape is a transparent mark or divider.
BODIES = {
    0: """backspace browser calculator checkbox circleCheck circleInfo circleMinus
          circlePause circlePlus circleQuestion circleXmark columns cookie creditCard
          cube dice file fileCheck filePlus fileText film footer globe grid header
          laptop map mobile mouse note pencil pill receipt ruler save sidebar
          smile squareMinus squarePlus squareX tablet ticket toast triangleExclamation
          windowTab windowTabs envelopeOpen fileDown instagram whatsapp""",
    1: "addressBook bookOpen clock envelope inbox magnet table",
    2: "bag folderPlus",
    4: "gamepad",
    8: "keyboard",
    10: "building",
}
BODY_INDEX = {n: i for i, names in BODIES.items() for n in names.split()}

# The selected elements take a fill, the others keep a rounded supporting line.
FILLS = {
    (0,): """copy crown gitCommit layers lightbulb lock monitor
             skipBack sun tree unlock volumeHigh volumeLow volumeMute""",
    (1,): "bell buildingColumns canvasEdit handHoldingHeart pin presentation skipForward tv",
    (3,): "bowArrow",
    (3, 4): "handHoldingSeedling",
    (2,): "key microphone phoneCall plug signpost umbrella",
    (4,): "trophy",
    (0, 1): "seedling gitMerge gitPullRequest userMinus userPlus userXmark",
    (1, 2): "chartBar gitBranch percent userCheck",
    (0, 3): "dumbbell",
    (0, 1, 2): "steps",
    (4, 5, 6, 7): "vector",
}
FILL_INDICES = {n: ids for ids, names in FILLS.items() for n in names.split()}
FULL = set("""bolt bookmark chatBubble circle cloud diamond droplet ellipsis
    ellipsisVertical facebook filter flag folder gridLayout heart icons layout linkedin moon mountain
    pause paw peopleGroup phone play puzzle quote shield sparkle star stop thermometer user
    volume""".split())

# These symbols are strokes by construction. Expanding the stroke preserves
# their open spaces instead of closing the ends with an arbitrary straight line.
LINES = set("""alignCenter alignLeft alignRight anchor arrowDown arrowLeft arrowRight
    arrowUp arrowUpRight at ban bluetooth braces breadcrumb check checkDouble chevronDown
    chevronLeft chevronRight chevronUp close code compress download expand
    externalLink filterLines hamburger hamburgerTwo
    handHoldingHand hashtag history info language link linkSlash list login logout
    minus move paperclip people person plus power redo refresh reply scissors share sliders
    snowflake sort sortDown sortUp summary swap terminal typography undo upload
    wheelchair wifi wifiSlash chartLine circleNodes exclamation forklift hammer handshake headset motorcycle
    personCane recycle spinner wheat personRunning route""".split())


def automatic(p, width=1.7):
    """The recipe of a glyph without one of its own: its largest shapes are filled, what lies on them is cut out
    as a mark, and what sticks out of them stays a line."""
    order = sorted(range(len(p)), key=lambda i: -abs(fill(p[i]).area))
    body, marks = sk.Path(), []
    for i in order:
        shape, line = fill(p[i]), stroke(p[i])
        inside = abs(sk.op(line, body, sk.PathOp.INTERSECTION).area) / abs(line.area)
        if body.area and inside > .6:
            marks.append(stroke(p[i], width))
        elif abs(shape.area) > 1.35*abs(line.area):
            body = separate(shape, body, 1) if body.area else shape
        else:
            body = union(body, stroke(p[i], 2.4))
    return cut(body, *marks) if marks else body


def compose(name, elements):
    p = [path(d).transform(*matrix) for d, matrix, width in elements]

    def lines(indices, width=2):
        return union(*(stroke(p[i], width) for i in indices))

    def faces(indices, width=2):
        return union(*(fill(p[i], width) for i in indices))

    def engraved(i, width=1.8):
        return cut(fill(p[i]), lines([j for j in range(len(p)) if j != i], width))

    if name in LINES:
        return lines(range(len(p)), 2.65 if name in ('summary', 'at', 'snowflake', 'paperclip', 'people', 'wheelchair',
                                               'forklift', 'handshake', 'motorcycle', 'personCane', 'recycle', 'wheat', 'personRunning') else 3)
    if name in FULL or name.startswith('caret'):
        return faces(range(len(p)))
    if name in BODY_INDEX:
        return engraved(BODY_INDEX[name])
    if name in FILL_INDICES:
        ids = FILL_INDICES[name]
        return union(faces(ids), lines([j for j in range(len(p)) if j not in ids], 2.25))
    if name in ('gear', 'eye', 'camera', 'mapPin', 'circleStop', 'modal', 'radio', 'tag'):
        return cut(fill(p[0]), fill(p[1], 1.6))
    if name in ('compass', 'circlePlay', 'toggleOn', 'toggleOff'):
        return cut(fill(p[1]), fill(p[0], 1.45))
    if name in ('home', 'store'):
        body = fill(p[-1])
        if name == 'store':
            body = separate(fill(p[1]), body)
        # Extend the opening through the lower edge of the façade.
        door = path(elements[0][0] + 'V24H15Z')
        return cut(body, fill(door, 1.25))
    if name in ('archive', 'clipboard', 'clipboardCheck', 'clipboardList'):
        return cut(separate(fill(p[0]), fill(p[1])), lines(range(2, len(p))))
    if name == 'battery':
        return union(stroke(p[0], 2.8), stroke(p[1], 3))
    if name in ('batteryFull', 'batteryHalf'):
        terminal = 2 if name == 'batteryFull' else 1
        return union(stroke(p[terminal], 2.8), cut(fill(p[-1]),
                     lines([i for i in range(len(p)-1) if i != terminal])))
    if name == 'batteryCharging':
        return separate(stroke(p[0], 2.1), union(faces([1, 3]), stroke(p[2], 2.8)), 1.15)
    if name in ('bellSlash', 'microphoneSlash', 'eyeSlash'):
        slash, bodies = {'bellSlash': (2, [1, 3]), 'microphoneSlash': (4, [1, 5]),
                         'eyeSlash': (3, [0, 2])}[name]
        body = faces(bodies)
        if name == 'eyeSlash':
            body = cut(body, fill(p[1]))
        else:
            body = union(body, lines([i for i in range(slash) if i not in bodies]))
        return separate(stroke(p[slash], 2.3), body, 1.2)
    if name in ('book', 'cup', 'headphones', 'wallet', 'folderOpen'):
        outline = lines(range(len(p)))
        # Retain handle and pocket openings, fill only the main panels.
        holes = sorted(outline.contours, key=lambda c: abs(c.area), reverse=True)
        if name == 'headphones':
            return silhouette(outline)
        if name == 'folderOpen':
            return cut(silhouette(outline), stroke(path('M6 14l1.5-2.9Q8 10 9.24 10H20'), 1.8))
        return union(outline, holes[1])
    if name == 'briefcase':
        return union(engraved(1), cut(stroke(p[0]), fill(p[1])))
    if name == 'bug':
        return cut(union(faces([1, 10]), lines(range(2, 10))), stroke(p[0], 1.7))
    if name in ('car', 'bus', 'truck'):
        wheels = {'car': [1, 3], 'bus': [4, 6], 'truck': [3, 4]}[name]
        body = silhouette(lines(range(len(p))))
        if name == 'bus':
            body = cut(body, lines([0, 1, 2], 1.6))
        if name == 'truck':
            body = cut(body, stroke(path('M14 8v7'), 1.6))
        return separate(faces(wheels, 1), body, 1.1)
    if name.startswith('calendar') and name not in ('calendarDay', 'calendarClock'):
        if name == 'calendarPlus':
            return separate(lines([0, 2], 2.4), cut(union(fill(p[3]), lines([1, 5])),
                                                     stroke(p[4], 1.7)))
        return cut(union(fill(p[2]), lines([0, 1])), lines(range(3, len(p)), 1.85))
    if name == 'cart':
        return silhouette(lines(range(len(p)), 2.25))
    if name in ('cloudDownload', 'cloudUpload', 'cloudRain'):
        i = {'cloudDownload': 2, 'cloudUpload': 1, 'cloudRain': 0}[name]
        return separate(lines([j for j in range(len(p)) if i != j], 2.3), fill(p[i]))
    if name == 'cpu':
        return cut(union(fill(p[12]), lines(range(12))), fill(p[13], 1))
    if name == 'database':
        return separate(fill(p[0]), cut(fill(p[1]), stroke(p[2], 1.7)))
    if name == 'eraser':
        return cut(silhouette(stroke(p[0])), stroke(p[1], 1.8))
    if name in ('fastForward', 'rewind', 'video'):
        return separate(fill(p[0]), fill(p[1]), 1.25)
    if name == 'firstAid':
        return cut(union(fill(p[5]), stroke(p[2])), lines([0, 1, 3, 4], 1.8))
    if name == 'flower':
        return separate(fill(p[0], .7), fill(p[1]), 1.45)
    if name == 'formEdit':
        return separate(fill(p[1]), cut(fill(p[0]), stroke(p[2])))
    if name == 'gift':
        box = separate(fill(p[0]), fill(p[2]), 1.3)
        return union(cut(box, stroke(p[1], 1.8)), stroke(p[3]))
    if name == 'hourglass':
        return silhouette(lines(range(4)))
    if name == 'idCard':
        return cut(fill(p[4]), lines([0, 1], 1.8), stroke(p[2], 1.5), p[3])
    if name == 'image':
        return cut(fill(p[0]), fill(p[1], 1), stroke(p[2], 1.7))
    if name == 'images':
        return union(stroke(p[1]), cut(fill(p[3]), fill(p[2]), stroke(p[0], 1.7)))
    if name == 'leaf':
        return union(cut(fill(p[0]), stroke(p[1], 1.7)), cut(stroke(p[1]), fill(p[0])))
    if name == 'locationCrosshairs':
        return cut(union(fill(p[4]), lines(range(4))), fill(p[5], 1))
    if name in ('magnifyingGlass', 'zoomIn', 'zoomOut'):
        circle = 1 if name == 'magnifyingGlass' else 0
        return cut(union(fill(p[circle]), stroke(p[1-circle], 3)), lines(range(2, len(p))))
    if name == 'medal':
        return separate(cut(fill(p[4]), stroke(p[5], 1.65)), cut(fill(p[0]), lines([1, 2, 3], 1.4)))
    if name == 'music':
        return union(stroke(p[0], 2.65), faces([1, 2]))
    if name == 'newspaper':
        return cut(silhouette(stroke(p[2])), lines([0, 1]), fill(p[3], 1))
    if name == 'palette':
        return cut(fill(p[0]), faces(range(1, 5)))
    if name == 'pizza':
        return cut(fill(p[4]), lines(range(4), 1.65))
    if name == 'print':
        return separate(fill(p[2]), separate(fill(p[0]), fill(p[1]), 1.3), 1.3)
    if name == 'rocket':
        return separate(faces([0, 1]), faces([2, 3]), 1.1)
    if name in ('rulerAngle', 'rulerStraight', 'tabSteps'):
        base, *marks = p[0].contours
        if name == 'tabSteps':
            return union(fill(base), *(stroke(mark, 2.7) for mark in marks))
        return cut(fill(base), *(stroke(mark, 1.8) for mark in marks))
    if name == 'send':
        # Leave the tip connected while carving the folded edge.
        fold = p[1].transform(.75, 0, 0, .75, 2.73, 3.27)
        return cut(fill(p[0]), stroke(fold, 1.7))
    if name == 'server':
        return cut(faces([0, 1]), lines([2, 3]))
    if name == 'stopwatch':
        return union(stroke(p[0]), cut(fill(p[2]), stroke(p[1])))
    if name == 'trash':
        return separate(lines([1, 2]), fill(p[0]), 1.3)
    if name == 'users':
        second = path(elements[2][0] + 'V21Z')
        return union(faces([0, 1, 3]), fill(second))
    if name == 'userGear':
        shoulders = path(elements[0][0] + 'H13V19Q13 15 10 15Z')
        return separate(lines(range(1, 10)), union(fill(shoulders), fill(p[9])), 1.15)
    if name == 'school':
        front = path('M6 21V5L12 2 18 5V21Z')
        door = path(elements[0][0] + 'V24H14Z')
        return cut(union(fill(p[3]), fill(front), stroke(p[2])), lines([1, 4], 1.5), fill(p[5], .4), fill(door, 1.25))
    if name == 'userKey':
        shoulders = path(elements[2][0] + 'V21Z')
        return union(fill(shoulders), fill(p[3]), lines([0, 1, 4], 2.25))
    if name == 'watch':
        return separate(cut(fill(p[3]), stroke(p[0], 1.75)), faces([1, 2]), 1.1)
    if name == 'addressCard':
        return cut(union(fill(p[4]), lines([0, 2])), stroke(p[1], 1.7), fill(p[3], 1))
    if name == 'buildings':
        return cut(separate(fill(p[4]), fill(p[3]), 1.2), lines([0, 1, 2], 1.7))
    if name == 'doorClosed':
        return cut(union(fill(p[0]), stroke(p[1])), stroke(p[2], 2.4))
    if name == 'doorOpen':
        return union(lines([0, 1, 4]), cut(fill(p[3]), stroke(p[2], 2.4)))
    if name == 'fileSignature':
        return separate(fill(p[0]), cut(fill(p[2]), lines([1, 3], 1.7)), 1.1)
    if name == 'graduationCap':
        return union(stroke(p[1]), separate(fill(p[0]), fill(p[2]), 1.2))
    if name == 'idBadge':
        return cut(fill(p[1]), lines([0, 2, 3], 1.6), fill(p[4], 1))
    if name == 'mapPinned':
        return separate(cut(fill(p[0]), fill(p[2], 1)), fill(p[1]), 1.2)
    if name == 'peopleArrows':
        return union(faces([1, 2, 4, 5]), lines([0, 3]))
    return automatic(p)


def make_solid(name, elements):
    body = compose(name, elements)
    if not body.area or min(body.bounds[:2]) < -.01 or max(body.bounds[2:]) > 24.01:
        raise ValueError(f'{name}: invalid solid bounds {body.bounds}')
    pen = SVGPathPen(None, ntos=lambda x: str(round(x, 3)).removesuffix('.0'))
    body.draw(pen)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" '
            'viewBox="0 0 24 24" color="#182962">\n'
            f'  <path fill="currentColor" d="{pen.getCommands()}"/>\n</svg>')
