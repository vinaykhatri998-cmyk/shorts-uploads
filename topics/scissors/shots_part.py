# ---------------------------------------------------------------- scissors shots
DESKM = mat("desk_x", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_x", "#E7D9C2")
CAVE = mat("cave_x", "#7A6A58", noise=("#665846", 5))
CLOTHX = mat("cloth_x", "#C8473B", noise=("#B03C31", 14))
WOOL = mat("wool_x", "#F4F1E8", rough=0.95)
PAPERX = mat("paper_x", "#F4EEDF")
PAPERB = mat("paperb_x", "#6FB3E0")
FLINT = mat("flint_x", "#4A4E57", rough=0.3)
CHIP = mat("chip_x", "#6A6E77", rough=0.3)
TEAR = mat("tear_x", "#2A1A10")
BRONZE = mat("bronze_x", "#B8863A", rough=0.3, metal=0.9)
IRON = mat("iron_x", "#6E7378", rough=0.4, metal=0.8)
RUST = mat("rust_x", "#A0461E", rough=0.9)
STEELX = mat("steel_x", "#E4E8EC", rough=0.3, metal=0.6)
GRIP = mat("grip_x", "#E3802B", rough=0.6)
SKINX = mat("skin_x", "#E0A982")
ACHE = mat("ache_x", "#FF3B30", emit=3.0, alpha=0.75)
ACHE.shadow_method = "NONE"
SPARK = mat("spark_x", "#FFFFFF", emit=4.0)
SPARK.shadow_method = "NONE"


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def desk(m=DESKM, wall=WALLM):
    box((12, 6, 1), (0, 0, -0.5), m)
    box((30, 0.3, 20), (0, 2.6, 10), wall)


def ache(loc, f0, r=0.07):
    a = ball(r, loc, ACHE, seg=12)
    key(a, "scale", 1, (0, 0, 0))
    key(a, "scale", f0, (0, 0, 0))
    f = f0 + 6
    while f < N:
        key(a, "scale", f, (1.3, 1.3, 1.3))
        key(a, "scale", f + 8, (0.8, 0.8, 0.8))
        f += 16
    return a


def snip(halves, f0, f1, period=16, open_deg=22):
    a, b = halves
    f = f0
    while f < f1:
        key(a, "rotation_euler", f, (0, 0, math.radians(open_deg)))
        key(b, "rotation_euler", f, (0, 0, math.radians(-open_deg)))
        key(a, "rotation_euler", f + period // 2, (0, 0, math.radians(1)))
        key(b, "rotation_euler", f + period // 2, (0, 0, math.radians(-1)))
        f += period


def cut_line(x0, x1, y, z, f0, f1, m, ragged=0.0, seed=0, w=0.02):
    rnd = random.Random(seed)
    n = 24
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        s = box(((x1 - x0) / n * 1.1, w + rnd.uniform(0, ragged), 0.004), (x, y + rnd.uniform(-ragged, ragged) * 0.5, z), m,
                rot=(0, 0, rnd.uniform(-ragged, ragged) * 6))
        show_at(s, int(f0 + (f1 - f0) * i / n))


def shot_flint():
    m1, m2 = MARKS[1], MARKS[2]
    desk(m=CAVE, wall=CAVE)
    box((1.8, 1.2, 0.02), (0, 0.5, 0.01), CLOTHX)
    F = empty((-0.5, 0.5, 0.08))
    fl = ball(0.14, (0, 0, 0), FLINT, seg=6, squash=0.45)
    fl.scale = (1.4, 0.8, 0.45)
    fl.parent = F
    hand = box((0.3, 0.2, 0.12), (0, 0, 0.12), SKINX, bevel=0.05)
    hand.parent = F
    fc = int(N * 0.15)
    key(F, "location", fc, (-0.5, 0.5, 0.08))
    key(F, "location", N - 20, (0.5, 0.5, 0.08))
    cut_line(-0.5, 0.5, 0.5, 0.022, fc, N - 20, TEAR, ragged=0.04, seed=1, w=0.03)
    rnd = random.Random(2)
    for k in range(8):
        f = m2 + 5 + k * 12
        if f > N - 10:
            break
        c = ball(0.025, (0, 0, 0), CHIP, seg=5)
        x = -0.5 + 1.0 * (f - fc) / (N - 20 - fc)
        key(c, "location", f, (x + 0.15, 0.5, 0.08))
        key(c, "location", f + 14, (x + 0.15 + rnd.uniform(0.1, 0.4), 0.5 + rnd.uniform(-0.4, 0.2), 0.02))
        pop_in(c, f, 3)
    for k in range(10):
        t = box((0.02, 0.07, 0.004), (-0.45 + k * 0.1, 0.5 + (0.04 if k % 2 else -0.04), 0.025), mat("thr%d" % k, "#E86A5E"), rot=(0, 0, rnd.uniform(-0.8, 0.8)))
        show_at(t, m2 + k * 10)
    camera((0.05, -0.5, 1.6), (0.0, 0.3, 0.0), lens=28, moves=[(1.0, (0.1, -0.45, 1.55), (0.05, 0.3, 0.0))])


def shot_spring():
    desk()
    rnd = random.Random(3)
    for i in range(16):
        ball(rnd.uniform(0.1, 0.18), (rnd.uniform(0.3, 0.9), rnd.uniform(0.3, 0.9), 0.08), WOOL, seg=10, squash=0.7)
    S = empty((0, 0.6, 0.15))
    S.rotation_euler = (0, 0, math.radians(10))
    halves = []
    for sgn in (1, -1):
        h = empty((-0.55, 0, 0))
        h.parent = S
        b = box((0.55, 0.1, 0.015), (0.3, 0, 0), BRONZE)
        b.parent = h
        g = box((0.32, 0.05, 0.03), (-0.12, 0, 0), BRONZE)
        g.parent = h
        halves.append(h)
    loop = torus(0.08, 0.018, (-0.78, 0.6, 0.15), BRONZE)
    loop.scale = (1, 1, 0.3)
    snip(halves, 10, N, period=18, open_deg=14)
    hand = box((0.3, 0.22, 0.14), (-0.62, 0.55, 0.24), SKINX, bevel=0.06)
    fa = int(N * 0.55)
    ache((-0.55, 0.42, 0.34), fa, r=0.08)
    for k in range(8):
        t = ball(0.06, (0.1, 0.6, 0.15), WOOL, seg=8)
        f = 18 + k * 18
        key(t, "location", f, (0.1, 0.6, 0.15))
        key(t, "location", f + 20, (0.1 + rnd.uniform(-0.3, 0.1), 0.2 + rnd.uniform(-0.2, 0.0), 0.04))
        pop_in(t, f, 4)
    camera((-0.2, -0.5, 1.5), (-0.2, 0.35, 0.0), lens=28, moves=[(1.0, (-0.15, -0.45, 1.45), (-0.15, 0.35, 0.0))])


def pivot_scissors(loc, blade, handle, grip=None):
    S = empty(loc)
    halves = []
    for sgn in (1, -1):
        h = empty((0, 0, 0))
        h.parent = S
        b = box((0.55, 0.07, 0.012), (0.28, 0.0, sgn * 0.007), blade)
        b.parent = h
        arm = box((0.2, 0.035, 0.014), (-0.1, 0.0, sgn * 0.007), handle)
        arm.parent = h
        r = torus(0.07, 0.022 if grip is None else 0.03, (-0.26, sgn * 0.1, sgn * 0.007), grip or handle)
        r.parent = h
        halves.append(h)
    pv = cyl(0.025, 0.04, (0, 0, 0), handle, verts=12)
    pv.parent = S
    return S, halves


def shot_pivot():
    desk()
    box((1.6, 1.0, 0.004), (0.2, 0.45, 0.002), PAPERX)
    S, halves = pivot_scissors((-0.3, 0.45, 0.12), IRON, IRON)
    snip(halves, 10, N, period=14, open_deg=20)
    key(S, "location", 10, (-0.3, 0.45, 0.12))
    key(S, "location", N, (0.2, 0.45, 0.12), ease=False)
    cut_line(-0.05, 0.5, 0.45, 0.006, 10, N, TEAR, ragged=0.0, w=0.008)
    fr = int(N * 0.5)
    rnd = random.Random(5)
    for k in range(14):
        rs = ball(rnd.uniform(0.015, 0.03), (rnd.uniform(0.02, 0.5), rnd.uniform(-0.02, 0.02), 0.015), RUST, seg=6, squash=0.4)
        rs.parent = halves[k % 2]
        pop_in(rs, fr + k * 5, 6)
    camera((-0.05, -0.55, 1.5), (-0.05, 0.18, 0.0), lens=28, moves=[(1.0, (0.1, -0.5, 1.45), (0.1, 0.18, 0.0))])


def shot_modern():
    desk()
    box((1.6, 1.0, 0.004), (0.2, 0.45, 0.002), PAPERB)
    S, halves = pivot_scissors((-0.3, 0.45, 0.12), STEELX, STEELX, grip=GRIP)
    snip(halves, 10, N, period=12, open_deg=20)
    key(S, "location", 10, (-0.3, 0.45, 0.12))
    key(S, "location", N, (0.2, 0.45, 0.12), ease=False)
    cut_line(-0.05, 0.5, 0.45, 0.006, 10, N, mat("cutw_x", "#FFFFFF"), ragged=0.0, w=0.008)
    rnd = random.Random(6)
    for k in range(10):
        sp = ball(0.02, (0, 0, 0), SPARK, seg=6)
        f = 20 + k * 25
        if f > N - 10:
            break
        x = -0.3 + 0.5 * (f - 10) / (N - 10)
        key(sp, "location", f, (x + 0.35 + rnd.uniform(-0.1, 0.1), 0.45 + rnd.uniform(-0.05, 0.05), 0.15))
        pop_in(sp, f, 4)
        pop_out(sp, f + 8, 4)
    camera((-0.05, -0.55, 1.5), (-0.05, 0.18, 0.0), lens=28, moves=[(1.0, (0.1, -0.5, 1.45), (0.1, 0.18, 0.0))])
