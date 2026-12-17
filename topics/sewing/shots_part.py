# ---------------------------------------------------------------- sewing shots
DESKM = mat("desk_w", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_w", "#E7D9C2")
CAVE = mat("cave_w", "#7A6A58", noise=("#665846", 5))
HIDE = mat("hide_w", "#B07A48", noise=("#9A6538", 5))
HOLE = mat("hole_w", "#2A1A10")
BONE = mat("bone_w", "#EFE6CF", rough=0.6)
SINEW = mat("sinew_w", "#D9B77E")
CLOTH = mat("cloth_w", "#3A6EA5", noise=("#335F90", 14))
CLOTH2 = mat("cloth2_w", "#C8473B", noise=("#B03C31", 14))
THREAD = mat("thread_w", "#F2C14E", emit=0.6)
THREAD.shadow_method = "NONE"
STEEL = mat("steel_w", "#D0D4D8", rough=0.2, metal=1.0)
BLACKW = mat("black_w", "#1E2126", rough=0.3)
GOLDW = mat("goldw_w", "#C9A040", rough=0.3, metal=0.9)
WHITEW = mat("white_w", "#F2F2EE", rough=0.35)
GREYW = mat("grey_w", "#9AA3AD", rough=0.4)
LCDW = mat("lcd_w", "#6FC3FF", emit=1.5)
SKINW = mat("skin_w", "#E0A982")
CLOCKF = mat("clockf_w", "#F4EEDF")
YEAR = mat("yr_w", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def hide_at(o, f):
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=f)


def desk(m=DESKM, wall=WALLM):
    box((12, 6, 1), (0, 0, -0.5), m)
    box((30, 0.3, 20), (0, 2.6, 10), wall)


def year(s, loc=(0.0, 2.3, 1.5), size=0.32):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def stitches(path, z, f0, every, m=THREAD, w=0.035, l=0.09):
    out = []
    for i, (x, y, a) in enumerate(path):
        s = box((l, w, 0.012), (x, y, z), m, rot=(0, 0, a))
        show_at(s, f0 + i * every)
        out.append(s)
    return out


def shot_bone():
    m1, m2 = MARKS[1], MARKS[2]
    desk(m=CAVE, wall=CAVE)
    # two hides being joined
    box((1.0, 1.2, 0.03), (-0.52, 0.45, 0.015), HIDE)
    box((1.0, 1.2, 0.03), (0.52, 0.45, 0.015), mat("hide2_w", "#9A6538", noise=("#85552C", 5)))
    # the needle sews across the seam, leaving big holes and thick stitches
    nd = empty((0, 0, 0))
    n = cyl(0.03, 0.5, (0, 0, 0.25), BONE, r2=0.008, verts=8)
    n.parent = nd
    nd.rotation_euler = (math.radians(20), math.radians(-30), 0)
    holes = []
    n_st = 9
    for i in range(n_st):
        y = 0.95 - i * 0.12
        f = 12 + i * 22
        if f > m2 + 20:
            break
        for sx in (-1, 1):
            h = cyl(0.03, 0.005, (sx * 0.08, y, 0.033), HOLE, verts=10)
            pop_in(h, f + 6, 4)
            holes.append(h)
        st = box((0.2, 0.025, 0.012), (0, y, 0.04), SINEW, rot=(0, 0, 0.15 * (-1) ** i))
        show_at(st, f + 10)
        key(nd, "location", f, (-0.08, y, 0.25))
        key(nd, "location", f + 8, (-0.08, y, 0.04))
        key(nd, "location", f + 16, (0.08, y - 0.06, 0.25))
    # the needle snaps
    fs = m2 + 40
    tip = cyl(0.02, 0.22, (0, 0, 0.11), BONE, r2=0.008, verts=8)
    tip.parent = nd
    key(nd, "location", fs, (0.0, 0.0, 0.2))
    key(n, "scale", fs, (1, 1, 1))
    key(n, "scale", fs + 1, (1, 1, 0.5))
    key(n, "location", fs + 1, (0, 0, 0.37))
    show_at(tip, fs + 1)
    key(tip, "location", fs + 1, (0, 0, 0.11))
    key(tip, "location", fs + 14, (0.25, -0.3, -0.25))
    key(tip, "rotation_euler", fs + 14, (1.2, 0.6, 0))
    hide_at(tip, 2) if False else None
    tip.hide_render = True
    tip.keyframe_insert("hide_render", frame=1)
    tip.keyframe_insert("hide_render", frame=fs)
    tip.hide_render = False
    tip.keyframe_insert("hide_render", frame=fs + 1)
    # cold wind through the holes
    for k in range(10):
        w = box((0.25, 0.01, 0.01), (-0.9, 0.9 - k * 0.09, 0.12), mat("wind%d" % k, "#BFE6FF", emit=1.0, alpha=0.7))
        key(w, "location", fs + 20 + k * 6, (-0.9, 0.9 - k * 0.09, 0.12))
        key(w, "location", fs + 50 + k * 6, (0.9, 0.9 - k * 0.09, 0.12))
        pop_in(w, fs + 20 + k * 6, 4)
    camera((0.3, -1.7, 1.8), (0.0, 0.45, -0.4), lens=30, moves=[(1.0, (0.4, -1.5, 1.7), (0.05, 0.45, -0.35))])


def shot_steel():
    desk()
    box((1.6, 1.2, 0.02), (0, 0.4, 0.01), CLOTH)
    rnd = random.Random(2)
    path = [(-0.7 + i * 0.065, 0.4 + 0.01 * math.sin(i), 0) for i in range(22)]
    every = max(6, (N - 30) // len(path))
    stitches(path, 0.025, 10, every, w=0.012, l=0.04)
    nd = empty((0, 0, 0))
    n = cyl(0.006, 0.32, (0, 0, 0.16), STEEL, r2=0.002, verts=8)
    n.parent = nd
    nd.rotation_euler = (0, math.radians(-25), 0)
    for i, (x, y, a) in enumerate(path):
        f = 10 + i * every
        key(nd, "location", f - every // 2, (x + 0.03, y, 0.05))
        key(nd, "location", f, (x + 0.03, y, 0.18))
    hand = box((0.25, 0.16, 0.1), (0, 0, 0), SKINW, bevel=0.04)
    hand.parent = nd
    hand.location = (0.12, 0, 0.3)
    # clock races through the hours
    cyl(0.32, 0.05, (0.55, 2.42, 1.0), CLOCKF, rot=(math.radians(90), 0, 0), verts=32)
    torus(0.32, 0.03, (0.55, 2.39, 1.0), GOLDW, rot=(math.radians(90), 0, 0))
    for nm, L, turns in (("hh", 0.16, 1.5), ("mm", 0.26, 18)):
        p = empty((0.55, 2.36, 1.0))
        hnd = box((0.02, 0.01, L), (0, 0, L / 2), BLACKW)
        hnd.parent = p
        spin(p, 1, turns, f0=1, f1=N)
    year("10+ HOURS", (0.9, 2.3, 1.4), size=0.2) if False else None
    camera((0.2, -1.6, 1.5), (0.2, 0.6, 0.1), lens=30, moves=[(1.0, (0.3, -1.45, 1.45), (0.25, 0.6, 0.12))])


def machine(x0=0.0, m_body=BLACKW, m_trim=GOLDW):
    base = box((1.5, 0.6, 0.12), (x0, 0.6, 0.06), m_body, bevel=0.03)
    box((0.22, 0.4, 0.7), (x0 + 0.55, 0.65, 0.45), m_body, bevel=0.06)
    box((1.3, 0.35, 0.22), (x0 + 0.05, 0.65, 0.85), m_body, bevel=0.06)
    box((0.2, 0.35, 0.35), (x0 - 0.55, 0.65, 0.7), m_body, bevel=0.05)
    box((1.25, 0.01, 0.03), (x0 + 0.05, 0.47, 0.85), m_trim)
    bar = box((0.03, 0.03, 0.3), (x0 - 0.55, 0.55, 0.45), STEEL)
    return bar


def needle_bob(bar, f0, f1, period=4, z0=0.45, dz=0.1):
    f = f0
    while f < f1:
        key(bar, "location", f, (bar.location.x, bar.location.y, z0), ease=False)
        key(bar, "location", f + period // 2, (bar.location.x, bar.location.y, z0 - dz), ease=False)
        f += period


def shot_crank():
    desk()
    bar = machine()
    needle_bob(bar, 5, N, period=4)
    # crank wheel on the right with a hand turning it
    wh = empty((0.7, 0.65, 0.75))
    kid = cyl(0.3, 0.05, (0, 0, 0), STEEL, rot=(0, math.radians(90), 0), verts=24)
    kid.parent = wh
    for k in range(4):
        sp = box((0.02, 0.4, 0.02), (0, 0, 0), BLACKW, rot=(k * math.pi / 4, 0, 0))
        sp.parent = wh
    hdl = cyl(0.025, 0.15, (0.08, 0, 0.2), mat("hdl_w", "#6B4A2E"), rot=(0, math.radians(90), 0), verts=8)
    hdl.parent = wh
    hand = box((0.18, 0.12, 0.1), (0.2, 0, 0.2), SKINW, bevel=0.04)
    hand.parent = wh
    spin(wh, 0, -14, f0=5, f1=N)
    # cloth slides under the needle with a fast line of stitches, one hand guiding
    cl = empty((0, 0, 0))
    c = box((1.4, 0.7, 0.015), (0, 0.45, 0.13), CLOTH2)
    c.parent = cl
    path = [(-0.55 + i * 0.05, 0.55, 0) for i in range(28)]
    for i, (x, y, a) in enumerate(path):
        s = box((0.035, 0.012, 0.01), (x, y, 0.142), THREAD)
        s.parent = cl
        show_at(s, 5 + i * 8)
    key(cl, "location", 5, (0, 0, 0))
    key(cl, "location", N, (-1.4, 0, 0), ease=False)
    lh = box((0.22, 0.14, 0.08), (-0.75, 0.35, 0.18), SKINW, bevel=0.04)
    key(lh, "location", 5, (-0.75, 0.35, 0.18))
    key(lh, "location", N, (-0.9, 0.35, 0.18))
    year("1846", (-0.4, 2.3, 1.6))
    camera((1.9, -1.6, 1.5), (0.0, 0.6, 0.2), lens=30, moves=[(1.0, (1.8, -1.4, 1.45), (0.05, 0.6, 0.22))])


def shot_electric():
    m1 = MARKS[1]
    desk()
    bar = machine(m_body=WHITEW, m_trim=GREYW)
    box((0.25, 0.01, 0.14), (0.15, 0.47, 0.85), LCDW)
    needle_bob(bar, 5, N, period=3)
    curve_tube([(0.55, 0.85, 0.2), (0.7, 1.2, 0.02), (1.2, 1.6, 0.02), (1.6, 2.4, 0.3)], 0.015, BLACKW)
    cl = box((1.6, 1.1, 0.015), (-0.3, 0.3, 0.13), CLOTH)
    for x in (-1.0, 0.1):
        h = box((0.22, 0.14, 0.08), (x, 0.1, 0.18), SKINW, bevel=0.04)
        key(h, "location", 20, (x, 0.1, 0.18))
        key(h, "location", int(N * 0.4), (x, 0.2, 0.18))
    # a star design stitches itself
    fd = int(N * 0.42)
    pts = []
    for k in range(11):
        a = math.pi / 2 + k * math.tau / 10
        r = 0.3 if k % 2 == 0 else 0.13
        pts.append((-0.45 + r * math.cos(a), 0.22 + r * math.sin(a)))
    seq = []
    for k in range(10):
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        for t in range(4):
            u = (t + 0.5) / 4
            seq.append((x1 + (x2 - x1) * u, y1 + (y2 - y1) * u, math.atan2(y2 - y1, x2 - x1)))
    every = max(2, (m1 - fd) // len(seq))
    stitches(seq, 0.142, fd, every, w=0.014, l=0.045)
    camera((0.9, -1.9, 1.7), (-0.05, 0.5, 0.15), lens=30, moves=[(1.0, (0.9, -1.7, 1.65), (-0.1, 0.45, 0.15))])
