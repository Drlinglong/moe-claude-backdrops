"""Add the three Clawds to the chibi-library scene of moe-backdrops, using the Claude desktop app on THIS computer.

The Clawd pixel animations are Anthropic's artwork, so this repository does not ship them. This
script reads them from your own installed copy of the Claude desktop app (its app.asar), turns the
frames into vector rectangles, choreographs them with CSS, and writes them into
plugins/moe-backdrops/hooks/scenes/chibi-library.ts in this folder. Nothing is downloaded and nothing leaves your
machine. Python 3.8+ standard library only.

usage:
  python clawds/add_clawds.py              find the app automatically
  python clawds/add_clawds.py --asar PATH  use this app.asar
  python clawds/add_clawds.py --check      only report what it would use
  python clawds/add_clawds.py --remove     put back the scene without Clawds
Run it again after updating this repository; it always starts from the Clawd-free scene.
"""
import argparse, glob, json, os, re, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCENE_TS = os.path.join(ROOT, 'plugins', 'moe-backdrops', 'hooks', 'scenes', 'chibi-library.ts')
BASE = os.path.join(HERE, 'chibi-library-base.txt')  # the scene without Clawds, with three empty slots
LIMIT = 110000  # the desktop app rejects scenes over 131,072 characters after it rewrites them
FPS = 12


# ---------------------------------------------------------------- find and read the app

def candidates():
    env = os.environ
    pats = []
    if sys.platform == 'win32':
        pf = env.get('ProgramFiles', r'C:\Program Files')
        la = env.get('LOCALAPPDATA', '')
        pats += [os.path.join(pf, 'WindowsApps', 'Claude_*', 'app', 'resources', 'app.asar'),  # Microsoft Store / MSIX
                 os.path.join(pf, 'WindowsApps', 'AnthropicPBC.Claude*', 'app', 'resources', 'app.asar'),
                 os.path.join(la, 'AnthropicClaude', 'app-*', 'resources', 'app.asar'),  # installer
                 os.path.join(la, 'Programs', 'Claude', 'resources', 'app.asar')]
    elif sys.platform == 'darwin':
        pats += ['/Applications/Claude.app/Contents/Resources/app.asar',
                 os.path.expanduser('~/Applications/Claude.app/Contents/Resources/app.asar')]
    else:
        pats += ['/usr/lib/claude*/resources/app.asar', '/opt/Claude*/resources/app.asar']
    found = []
    for p in pats:
        found += glob.glob(p)
    if sys.platform == 'win32' and not found:
        # the Store install's folder can't be listed, but PowerShell knows where it is
        import subprocess
        try:
            out = subprocess.run(['powershell', '-NoProfile', '-Command',
                                  '(Get-AppxPackage -Name "*Claude*").InstallLocation'],
                                 capture_output=True, text=True, timeout=60).stdout
        except (OSError, subprocess.SubprocessError):
            out = ''
        for loc in out.splitlines():
            p = os.path.join(loc.strip(), 'app', 'resources', 'app.asar')
            if loc.strip() and os.path.isfile(p): found.append(p)
    # newest first
    return sorted(set(found), key=lambda p: os.path.getmtime(p), reverse=True)


def asar_files(path):
    """(header, base offset) of an asar archive"""
    with open(path, 'rb') as f:
        f.read(4); hs = struct.unpack('<I', f.read(4))[0]
        f.read(4); n = struct.unpack('<I', f.read(4))[0]
        return json.loads(f.read(n).decode('utf-8')), 8 + hs


def walk(node, pre=''):
    for k, v in node.get('files', {}).items():
        p = pre + '/' + k
        if 'files' in v:
            yield from walk(v, p)
        else:
            yield p, v


def engine_source(asar):
    head, base = asar_files(asar)
    hits = [(p, v) for p, v in walk(head) if re.search(r'/clawdQuestEngine-[^/]*\.js$', p)]
    if not hits:
        raise SystemExit('No clawdQuestEngine-*.js inside %s; this app version may not have the Clawd animations.' % asar)
    p, v = hits[0]
    if v.get('unpacked'):
        with open(asar + '.unpacked' + p.replace('/', os.sep), encoding='utf-8') as f:
            return p, f.read()
    with open(asar, 'rb') as f:
        f.seek(base + int(v['offset']))
        return p, f.read(int(v['size'])).decode('utf-8')


def sprite_table(js):
    """the {Name:{cat,w,h,fps,palette,base,deltas,...},...} literal that holds the sprites"""
    i = js.find('CrabWalking:{')
    if i < 0:
        raise SystemExit('The Clawd sprite table was not found in the engine script.')
    j = js.rfind('={', 0, i) + 1
    depth, k, quote = 0, j, None
    while True:
        c = js[k]
        if quote:
            if c == '\\': k += 1
            elif c == quote: quote = None
        elif c in '"\'`': quote = c
        elif c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: break
        k += 1
    lit = js[j:k + 1]
    # "a,b".split(",") -> ["a","b"], then quote the bare keys; the strings hold no colons
    lit = re.sub(r'"([^"]*)"\.split\("([^"]*)"\)', lambda m: json.dumps(m.group(1).split(m.group(2))), lit)
    lit = re.sub(r'([{,])([A-Za-z_$][\w$]*):', r'\1"\2":', lit)
    lit = re.sub(r'!0\b', 'true', re.sub(r'!1\b', 'false', lit))
    return json.loads(lit)


# ---------------------------------------------------------------- frames to rectangles

T = {}


def frames(name):
    t = T[name]
    w, h = t['w'], t['h']
    r = [255 if c == '.' else int(c, 36) for c in t['base']]
    out = [r[:]]
    for d in t['deltas']:
        if d:
            for tok in d.split(','):
                r[int(tok[:-1], 36)] = 255 if tok[-1] == '.' else int(tok[-1], 36)
        out.append(r[:])
    return [[f[y * w:(y + 1) * w] for y in range(h)] for f in out], t


_cache = {}


def sprite(name):
    """name, or name + '|flip' for the sprite mirrored left-right (walking the other way)"""
    if name not in _cache:
        base, _, flip = name.partition('|')
        fr, t = frames(base)
        if flip:
            fr = [[row[::-1] for row in f] for f in fr]
        keys, order = [], []
        for f in fr:
            b = tuple(tuple(row) for row in f)
            if b not in keys: keys.append(b)
            order.append(keys.index(b))
        _cache[name] = dict(t=t, uniq=keys, order=order)
    return _cache[name]


def cover(mask):
    """greedy maximal rectangles covering mask -> [(x, y, w, h)]"""
    H, W = len(mask), len(mask[0])
    m = [row[:] for row in mask]
    out = []
    while any(any(row) for row in m):
        best = None
        for y in range(H):
            for x in range(W):
                if not m[y][x]: continue
                w = 0
                while x + w < W and mask[y][x + w]: w += 1
                h = 1
                while y + h < H and all(mask[y + h][x:x + w]): h += 1
                gain = sum(sum(m[yy][x:x + w]) for yy in range(y, y + h))
                if best is None or gain > best[0]: best = (gain, x, y, w, h)
        _, x, y, w, h = best
        out.append((x, y, w, h))
        for yy in range(y, y + h):
            for xx in range(x, x + w): m[yy][xx] = False
    return out


def layers(f, pal, main):
    """paint order: main colour over the whole silhouette, then the rest"""
    res = [(main, cover([[v != 255 for v in row] for row in f]))]
    for k in range(len(pal)):
        if k != main and any(k in row for row in f):
            res.append((k, cover([[v == k for v in row] for row in f])))
    return res


def enc(rects, ox=0):
    return ''.join('M%d %dh%dv%dh-%dz' % (x + ox, y, w, h, w) for x, y, w, h in rects)


# ---------------------------------------------------------------- choreography

def actor(cid, x, y, k, plan, x1=None):
    """A Clawd whose sprite's bottom-left sits at (x, y), k scene units per pixel.
    plan: [(sprite, loops, move)], move None / 'R' (walk to x1) / 'L' (walk back to x).
    Walking only slides the Clawd on frames where its legs move, so standing frames hold still."""
    names = list(dict.fromkeys(n for n, *_ in plan))
    total = sum(len(sprite(n)['order']) * loops for n, loops, _ in plan)
    P = total / FPS
    pct = lambda f: ('%.2f' % (100 * f / total)).rstrip('0').rstrip('.') + '%'
    show = {n: [] for n in names}; vis = {n: [] for n in names}
    pos = [(0, 0.0)]; tick = 0; cur = 0.0
    for name, loops, mv in plan:
        o = sprite(name)['order']; start = tick
        seq = [i for _ in range(loops) for i in o]
        if mv:
            goal = (x1 - x) / k if mv == 'R' else 0.0
            moving = [i != o[0] for i in seq]
            step = (goal - cur) / max(1, sum(moving))
            was = None
            for j, m in enumerate(seq):
                if moving[j] != was: pos.append((tick + j, round(cur, 2)))
                if moving[j]: cur += step
                was = moving[j]
            pos.append((tick + len(seq), round(goal, 2))); cur = goal
        for i in seq:
            show[name].append((tick, i)); tick += 1
        vis[name].append((start, tick))
    pos.append((total, 0.0))
    marks, css = [], []
    for j, name in enumerate(names):
        s = sprite(name); t = s['t']; w, h = t['w'], t['h']; stride = w + 2; c = '%s%d' % (cid, j)
        main = t['palette'].index('#d97757') if '#d97757' in t['palette'] else 0
        paths = {}
        for u, f in enumerate(s['uniq']):
            for col, r in layers(f, t['palette'], main):
                paths.setdefault(col, []).append(enc(r, u * stride))
        cols = [main] + [q for q in paths if q != main]
        body = ''.join('<path fill="%s" d="%s"/>' % (t['palette'][q], ''.join(paths[q])) for q in cols)
        marks.append('<clipPath id="c%s"><rect width="%d" height="%d"/></clipPath>' % (c, w, h))
        marks.append('<g class="v%s" transform="translate(0 %d)" clip-path="url(#c%s)"><g class="f%s">%s</g></g>'
                     % (c, -h, c, c, body))
        by, prev = {}, None
        for tk, i in show[name]:
            if i != prev: by.setdefault(i, []).append(pct(tk)); prev = i
        kf = ''.join('%s{transform:translate(%dpx)}' % (','.join(v), -i * stride) for i, v in by.items())
        css.append('.f%s{animation:f%s %.3fs step-end infinite}@keyframes f%s{%s}' % (c, c, P, c, kf))
        if len(names) > 1:
            first = vis[name][0][0] == 0
            on = ','.join(pct(a) for a, b in vis[name]); off = ','.join(pct(b) for a, b in vis[name])
            if not first: off = '0%,' + off
            css.append('.v%s{opacity:%d;animation:v%s %.3fs step-end infinite}@keyframes v%s{%s{opacity:1}%s{opacity:0}}'
                       % (c, first, c, P, c, on, off))
    inner = ''.join(marks)
    if len(pos) > 2:
        dedup = []
        for tk, v in pos:
            if dedup and dedup[-1][0] == tk: dedup[-1] = (tk, v)
            else: dedup.append((tk, v))
        mv = ''.join('%s{transform:translate(%gpx)}' % (pct(tk), v) for tk, v in dedup)
        css.append('.m%s{animation:m%s %.3fs linear infinite}@keyframes m%s{%s}' % (cid, cid, P, cid, mv))
        inner = '<g class="m%s">%s</g>' % (cid, inner)
    return ('<g class="clawd" transform="translate(%g %g) scale(%g)">%s</g>' % (x, y, k, inner)), ''.join(css)


def clawds():
    """(markup on the desk, markup on the shelf, css)"""
    css = ['@media (prefers-color-scheme: dark){.clawd{filter:brightness(.85)}}']
    # on the desk: walks over, waves, types on the laptop, walks back, looks around, dances
    desk, c = actor('d', 700, 470, 2.6, [('CrabWalking', 4, 'R'), ('Waving', 2, None), ('Laptop', 1, None),
                                          ('CrabWalking|flip', 4, 'L'), ('LookingAround', 1, None),
                                          ('DancingHappy', 1, None)], x1=770)
    css.append(c)
    # top right: dangling from the curtain rod on a thread, looking at the moon
    m, c = actor('h', -19.2, 86, 1.6, [('LookingAround', 1, None)])
    desk += ('<g transform="translate(848 27)"><g class="pd"><path d="M0 0v60" stroke="#b9a48f" '
             'stroke-width=".7" opacity=".8"/>%s</g></g>' % m)
    css.append(c + '.pd{animation:pd 7s ease-in-out infinite alternate}'
               '@keyframes pd{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}')
    # top left: meditating on the wall shelf
    shelf, c = actor('s', 92, 150, 1.6, [('Meditating', 1, None)])
    css.append(c)
    return desk, shelf, ''.join(css)


# ---------------------------------------------------------------- main

def write(scene):
    with open(SCENE_TS, 'w', encoding='utf-8', newline='\n') as f:
        f.write('export const SCENE: string = ' + json.dumps(scene, ensure_ascii=False) + '\n')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--asar', help='path to the Claude desktop app\'s app.asar')
    ap.add_argument('--check', action='store_true', help='only report what would be used')
    ap.add_argument('--remove', action='store_true', help='put back the scene without Clawds')
    a = ap.parse_args()
    if a.remove:
        write(open(BASE, encoding='utf-8').read())
        print('written  :', SCENE_TS, '(no Clawds)')
        return
    asar = a.asar or next(iter(candidates()), None)
    if not asar or not os.path.isfile(asar):
        raise SystemExit('Could not find the Claude desktop app (app.asar). Pass it with --asar PATH.\n'
                         'Windows: C:\\Program Files\\WindowsApps\\Claude_*\\app\\resources\\app.asar or '
                         '%LOCALAPPDATA%\\AnthropicClaude\\app-*\\resources\\app.asar\n'
                         'macOS: /Applications/Claude.app/Contents/Resources/app.asar')
    p, js = engine_source(asar)
    T.update(sprite_table(js))
    need = ['CrabWalking', 'Waving', 'Laptop', 'LookingAround', 'DancingHappy', 'Meditating']
    missing = [n for n in need if n not in T]
    print('app.asar :', asar)
    print('engine   :', p)
    print('sprites  :', len(T), 'found;', 'missing ' + ', '.join(missing) if missing else 'all six needed are there')
    if missing:
        raise SystemExit('This app version lacks some of the animations used here.')
    if a.check:
        return
    desk, shelf, css = clawds()
    scene = open(BASE, encoding='utf-8').read()
    for slot, body in (('<g id="clawd-room"/>', desk), ('<g id="clawd-shelf"/>', shelf), ('/*clawd-css*/', css)):
        if scene.count(slot) != 1:
            raise SystemExit('chibi-library-base.txt has no single %s slot' % slot)
        scene = scene.replace(slot, '<g id="%s">%s</g>' % (slot[7:-3], body) if slot.startswith('<g') else body)
    if len(scene) > LIMIT:
        raise SystemExit('The scene came out at %d characters, over the safe limit %d; nothing written.' % (len(scene), LIMIT))
    write(scene)
    print('written  :', SCENE_TS, '(%d characters)' % len(scene))
    print('Done. Restart the Claude desktop app (or start a new session) to see the Clawds.')


if __name__ == '__main__':
    main()
