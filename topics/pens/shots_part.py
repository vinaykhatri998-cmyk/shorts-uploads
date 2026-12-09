# ---------------------------------------------------------------- pen shots
DESKM = mat("desk_p", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_p", "#E7D9C2")
PAPER = mat("paper_p", "#FBF7EC")
INK = mat("ink_p", "#1B2440", rough=0.3)
INK2 = mat("ink2_p", "#59617A", rough=0.5)
INK3 = mat("ink3_p", "#A7ACBA", rough=0.6)
BLUEINK = mat("blueink_p", "#2346B8", rough=0.25)
FEATHER = mat("feather_p", "#F3F0E6")
QSHAFT = mat("qshaft_p", "#E8D9A8")
GLASS = mat("glass_p", "#7FA7B8", rough=0.1, alpha=0.55)
STEEL = mat("steel_p", "#C8CDD2", rough=0.2, metal=1.0)
GOLD = mat("gold_p", "#D4A845", rough=0.3, metal=0.9)
BLACKP = mat("black_p", "#1E2126", rough=0.25)
HOLDER = mat("holder_p", "#A0522D", rough=0.4)
SKINP = mat("skin_p", "#E0A982")
SMUDGE = mat("smudge_p", "#6F86D6", rough=0.5)
YEAR = mat("yr_pn", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"
PENCOLS = [mat(f"pc{i}", c, rough=0.3) for i, c in enumerate(["#2E6FD8", "#D8342E", "#2EA35A", "#1E2126", "#F2B632", "#8A3FD1"])]

TILT = (math.radians(28), math.radians(-18), 0)


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def show_hier(r, f):
    for c in r.children:
        show_at(c, f)


def desk(paper=True):
    box((12, 6, 1), (0, 0, -0.5), DESKM)
    box((30, 0.3, 20), (0, 2.6, 10), WALLM)
    if paper:
        box((2.6, 1.7, 0.01), (0, -0.05, 0.005), PAPER, rot=(0, 0, math.radians(-3)))


def inkwell(loc):
    x, y, z = loc
    cyl(0.25, 0.32, (x, y, 0.16), GLASS, verts=16)
    cyl(0.22, 0.02, (x, y, 0.25), INK, verts=16)
    cyl(0.1, 0.08, (x, y, 0.36), GLASS, verts=12)


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    r = bpy.context.object
    r.rotation_euler = TILT
    return r


def kids(r, objs):
    for o in objs:
        o.parent = r


def quill(loc):
    r = root(loc)
    shaft = cyl(0.02, 1.3, (0, 0, 0.65), QSHAFT, verts=8, r2=0.035)
    tip = cyl(0.03, 0.08, (0, 0, 0.04), INK, verts=8, r2=0.0, rot=(math.pi, 0, 0))
    vane = ball(0.5, (0.06, 0, 1.0), FEATHER, seg=12)
    vane.scale = (0.28, 0.05, 1.0)
    kids(r, [shaft, tip, vane])
    return r


def dip_pen(loc):
    r = root(loc)
    kids(r, [cyl(0.045, 1.0, (0, 0, 0.62), HOLDER, verts=12), cyl(0.05, 0.12, (0, 0, 0.18), STEEL, verts=12),
             cyl(0.045, 0.14, (0, 0, 0.06), STEEL, verts=12, r2=0.003)])
    return r


def fountain(loc):
    r = root(loc)
    kids(r, [cyl(0.075, 0.95, (0, 0, 0.62), BLACKP, verts=16), cyl(0.078, 0.06, (0, 0, 0.42), GOLD, verts=16),
             cyl(0.06, 0.16, (0, 0, 0.1), GOLD, verts=12, r2=0.004), cyl(0.07, 0.5, (0, 0, 0.62), BLUEINK, verts=12)])
    # see-through window strip on the barrel
    kids(r, [box((0.02, 0.152, 0.4), (0, -0.002, 0.62), GLASS)])
    return r


def ballpoint(loc, m=None):
    r = root(loc)
    kids(r, [cyl(0.06, 1.0, (0, 0, 0.65), m or PENCOLS[0], verts=6), cyl(0.06, 0.12, (0, 0, 0.09), WHITEF_P, verts=12, r2=0.015),
             ball(0.018, (0, 0, 0.01), STEEL, seg=10), cyl(0.04, 0.1, (0, 0, 1.18), BLACKP, verts=8)])
    return r


WHITEF_P = mat("whitep", "#F2F2F0", rough=0.3)


def write(pen, x0, x1, y, f0, f1, m, z=0.012, wob=0.05, gap=False, seed=0):
    """Move the pen tip from x0 to x1 along y between f0 and f1, leaving ink dashes behind."""
    rnd = random.Random(seed)
    n = max(2, int((x1 - x0) / 0.06))
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y + wob * math.sin(i * 1.7) * (1 if i % 3 else 0.4)
        f = int(f0 + (f1 - f0) * t)
        key(pen, "location", f, (x, yy, z + (0.04 if i % 7 == 6 else 0)))
        if i and not (gap and rnd.random() < 0.3):
            d = box((0.09, 0.04 + rnd.uniform(0, 0.015), 0.004), (x - 0.03, yy, 0.012), m, rot=(0, 0, rnd.uniform(-0.6, 0.6)))
            show_at(d, f)


def dip(pen, well, f0, length=24, z_end=None):
    x, y, _ = well
    key(pen, "location", f0, tuple(pen.location))
    key(pen, "location", f0 + length // 3, (x, y, 0.55))
    key(pen, "location", f0 + length // 2, (x, y, 0.22))
    key(pen, "location", f0 + 2 * length // 3, (x, y, 0.55))


def hold(pen, f, loc):
    key(pen, "location", f, loc)


def blot(loc, f, m=INK, r=0.09):
    b = cyl(r, 0.006, (loc[0], loc[1], 0.013), m, verts=14)
    pop_in(b, f, 6)
    return b


def shot_quill():
    m1, m2 = MARKS[1], MARKS[2]
    desk()
    well = (1.2, 0.95, 0)
    inkwell(well)
    q = quill((-0.95, 0.5, 0.012))
    rows = [0.5, 0.2, -0.1, -0.4]
    f = 10
    # each line: write, ink runs out (lighter dashes), then go back to the inkwell
    for k, y in enumerate(rows):
        a = -0.95
        for seg, m in enumerate((INK, INK2, INK3)):
            b = a + 0.5
            write(q, a, b, y, f, f + 34, m, seed=k * 10 + seg)
            a, f = b + 0.03, f + 36
        if k == 1:
            blot((0.62, 0.22), f - 30)
        dip(q, well, f, 30)
        hold(q, f + 30, (-0.95, rows[(k + 1) % 4] if k < 3 else -0.7, 0.3))
        f += 36
        if f > N - 40:
            break
    camera((0.2, -2.6, 1.7), (0.15, 0.3, -0.05), lens=28, moves=[(m1 / N, (0.2, -2.4, 1.65), (0.15, 0.3, -0.05)), (1.0, (0.3, -2.1, 1.5), (0.2, 0.3, -0.02))])


def shot_nib():
    desk()
    well = (1.2, 0.95, 0)
    inkwell(well)
    # a tray of factory-made steel nibs
    box((0.9, 0.5, 0.06), (-0.75, 1.15, 0.03), DESKM)
    for i in range(12):
        n = cyl(0.035, 0.14, (-1.08 + (i % 6) * 0.13, 1.03 + (i // 6) * 0.22, 0.12), STEEL, verts=8, r2=0.004, rot=(math.radians(90), 0, 0))
        pop_in(n, 6 + i * 3, 6)
    p = dip_pen((-0.95, 0.4, 0.3))
    f = 30
    for k, y in enumerate((0.4, 0.05, -0.3)):
        write(p, -0.95, 0.05, y, f, f + 50, INK, seed=40 + k)
        write(p, 0.08, 0.85, y, f + 52, f + 90, INK2, seed=50 + k)
        dip(p, well, f + 92, 30)
        hold(p, f + 122, (-0.95, y - 0.35, 0.3))
        f += 126
        if f > N - 40:
            break
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=28, moves=[(1.0, (0.1, -2.3, 1.6), (0.0, 0.3, -0.03))])


def shot_fountain():
    desk()
    p = fountain((-0.95, 0.4, 0.3))
    yr = text3d("1884", (0.0, 1.6, 1.05), size=0.34, m=YEAR)
    pop_in(yr, 8, 8)
    write(p, -0.95, 0.85, 0.4, 14, 70, BLUEINK, seed=60)
    write(p, -0.95, 0.85, 0.05, 76, 130, BLUEINK, seed=61)
    hold(p, 140, (0.3, -0.25, 0.25))
    # leak: drips fall from the nib and spread into a blot
    for i in range(3):
        d = ball(0.035, (0.3, -0.25, 0.22), BLUEINK, seg=8, squash=1.4)
        pop_in(d, 140 + i * 14, 3)
        key(d, "location", 140 + i * 14, (0.3, -0.25, 0.22))
        key(d, "location", 148 + i * 14, (0.3, -0.25, 0.02))
        pop_out(d, 149 + i * 14, 2)
    b = blot((0.3, -0.25), 150, BLUEINK, r=0.07)
    key(b, "scale", 190, (2.6, 2.2, 1.0))
    key(p, "location", 196, (1.1, -0.9, 0.6))
    # a hand slides across the wet line and smears it
    hand = box((0.35, 0.22, 0.12), (-1.3, 0.0, 0.07), SKINP, bevel=0.05)
    key(hand, "location", 196, (-1.3, 0.0, 0.07))
    key(hand, "location", 236, (0.9, 0.05, 0.07))
    sm = box((1.0, 0.16, 0.004), (-0.3, 0.02, 0.011), SMUDGE)
    sm.scale = (1.0, 0.16, 0.004)
    key(sm, "scale", 1, (0, 0, 0))
    key(sm, "scale", 205, (0, 0, 0))
    key(sm, "scale", 236, (1.9, 0.18, 0.004))
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=28, moves=[(1.0, (0.1, -2.3, 1.6), (0.0, 0.3, -0.03))])


def shot_ballpoint():
    desk()
    p = ballpoint((-1.0, 0.45, 0.012))
    yr = text3d("1938", (0.0, 1.6, 1.05), size=0.34, m=YEAR)
    pop_in(yr, 8, 8)
    rows = [0.45, 0.15, -0.15, -0.45]
    f = 14
    for k, y in enumerate(rows):
        write(p, -1.0, 0.95, y, f, f + 44, BLUEINK, wob=0.04, seed=70 + k)
        f += 44
        if k < 3:
            hold(p, f + 6, (-1.0, rows[k + 1], 0.06))
            f += 8
    # a hand slides over the fresh ink: nothing smears
    hand = box((0.35, 0.22, 0.12), (-1.4, 0.05, 0.07), SKINP, bevel=0.05)
    key(hand, "location", f + 2, (-1.4, 0.05, 0.07))
    key(hand, "location", min(N - 2, f + 34), (0.9, 0.05, 0.07))
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=28, moves=[(1.0, (0.1, -2.3, 1.6), (0.0, 0.3, -0.03))])


def shot_today():
    desk(paper=False)
    cup = cyl(0.42, 0.75, (0, 0.4, 0.375), mat("cup_p", "#3A6EA5", rough=0.4), verts=24)
    inner = cyl(0.37, 0.8, (0, 0.4, 0.42), None, verts=24)
    cut(cup, inner)
    rnd = random.Random(9)
    for i in range(14):
        a = rnd.uniform(0, math.tau)
        x, y = 0.18 * math.cos(a), 0.4 + 0.18 * math.sin(a)
        p = ballpoint((x, y, 0.15), PENCOLS[i % 6])
        p.rotation_euler = (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.25), rnd.uniform(0, 6))
        z0 = 0.15
        key(p, "location", 1, (x, y, z0 + 4))
        key(p, "location", 6 + i * 5, (x, y, z0 + 4))
        key(p, "location", 16 + i * 5, (x, y, z0))
        show_hier(p, 6 + i * 5)
    # pens piling up on the desk around the cup
    for i in range(30):
        x = rnd.uniform(-1.6, 1.6)
        y = rnd.uniform(-0.6, 0.9)
        if abs(x) < 0.55 and y > -0.2:
            x += 1.1 * (1 if x > 0 else -1)
        p = ballpoint((x, y, 0.065), PENCOLS[i % 6])
        p.rotation_euler = (math.radians(90), 0, rnd.uniform(0, math.pi))
        key(p, "location", 1, (x, y, 4))
        key(p, "location", 60 + i * 3, (x, y, 4))
        key(p, "location", 70 + i * 3, (x, y, 0.065))
        show_hier(p, 60 + i * 3)
    camera((0.0, -2.8, 2.0), (0.0, 0.3, -0.2), lens=28, moves=[(1.0, (0.2, -2.5, 2.1), (0.0, 0.3, -0.15))])
