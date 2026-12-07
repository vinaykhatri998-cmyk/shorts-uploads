# ---------------------------------------------------------------- toothbrush shots
TOOTH = mat("tooth", "#FFFDF4", rough=0.3, spec=0.5)
GUM = mat("gum", "#E07A8A", rough=0.5)
PLAQUE = mat("plaque", "#E8D06A", rough=0.6)
CAVITY = mat("cavity", "#3A2418")
TWIG = mat("twig", "#9B7A55", noise=("#86663F", 6))
FRAY = mat("fray", "#D9C08F")
BONE = mat("bone", "#EDE6D2", rough=0.4)
HOG = mat("hog", "#5A4A3A")
NYLON_W = mat("nylon_w", "#F4F4F2", rough=0.3)
NYLON_B = mat("nylon_b", "#4DA3FF", rough=0.3)
HANDLE = mat("handle_t", "#2F7BE0", rough=0.3)
EHANDLE = mat("ehandle", "#F4F4F2", rough=0.25)
RINGM = mat("ringm", "#3BE37A", emit=3.0)
SPARK = mat("spark", "#FFFFFF", emit=6.0)
DRIP = mat("drip_t", "#8FC9EC", alpha=0.7)
BATH = mat("bath", "#9FC7E0")
COUNTER = mat("counter_t", "#5E8FC2", rough=0.3)
YEAR = mat("yr_tb", "#F2C14E", emit=1.2)
for _m in (YEAR, SPARK):
    _m.shadow_method = "NONE"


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


def teeth_row(n=5, x0=-1.6, gap=0.8):
    box((n * gap + 0.6, 1.2, 0.5), (x0 + (n - 1) * gap / 2, 0.2, 0.25), GUM, bevel=0.15)
    teeth = []
    for k in range(n):
        x = x0 + k * gap
        t = box((0.66, 0.6, 0.8), (x, 0.2, 0.85), TOOTH, bevel=0.14)
        teeth.append((x, t))
    return teeth


def bathroom():
    box((400, 400, 0.02), (0, 0, -0.01), COUNTER)
    box((60, 0.3, 30), (0, 2.4, 15), BATH)


def scrub(o, base, f0, f1, dx=0.5, period=10, axis=0):
    for f in range(f0, f1, period):
        p = list(base)
        p[axis] += dx
        key(o, "location", f, tuple(p))
        q = list(base)
        q[axis] -= dx
        key(o, "location", f + period // 2, tuple(q))


def germs_on(teeth, f0, seed=1, n=3):
    rnd = random.Random(seed)
    for i, (x, t) in enumerate(teeth):
        for j in range(n):
            g = ball(0.07, (x + rnd.uniform(-0.25, 0.25), -0.12, rnd.uniform(0.6, 1.1)), GERM, seg=8)
            pop_in(g, f0 + i * 4 + j * 3, 5)


def cam(moves=None):
    camera((0.8, -7.0, 3.0), (0.2, 0.2, 0.3), lens=42, moves=moves or [(1.0, (0.6, -6.4, 2.8), (0.2, 0.2, 0.3))])


def shot_germs():
    m2 = MARKS[2]
    bathroom()
    teeth = teeth_row()
    rnd = random.Random(2)
    # food bits stick, germs multiply, plaque spreads, a hole opens
    for i in range(12):
        x = rnd.uniform(-1.8, 1.8)
        b = box((0.09, 0.09, 0.09), (x, -0.15, rnd.uniform(0.5, 0.7)), PLAQUE)
        pop_in(b, 20 + i * 6, 5)
    germs_on(teeth, m2 - 40, n=4)
    for x, t in teeth:
        p = box((0.68, 0.02, 0.3), (x, -0.1, 0.55), PLAQUE)
        pop_in(p, m2 + 10, 12)
    hole = ball(0.18, (0.0, -0.11, 0.95), CAVITY, seg=10, squash=0.3)
    hole.rotation_euler = (math.radians(90), 0, 0)
    pop_in(hole, m2 + 60, 15)
    cam([(m2 / N, (0.6, -6.0, 2.6), (0, 0.2, 0.3)), (1.0, (0.2, -4.4, 2.0), (0, 0.2, 0.4))])


def shot_stick():
    bathroom()
    teeth = teeth_row()
    germs_on(teeth, 1, seed=3, n=2)
    bpy.ops.object.empty_add(location=(0, -0.45, 0.85))
    br = bpy.context.object
    parts = [cyl(0.07, 2.4, (1.3, 0, 0), TWIG, rot=(0, math.radians(90), 0), verts=8)]
    for k in range(10):
        a = math.tau * k / 10
        parts.append(beam((0.1, 0, 0), (-0.12, 0.08 * math.cos(a), 0.08 * math.sin(a)), 0.012, FRAY))
    for o in parts:
        o.parent = br
    scrub(br, (0, -0.45, 0.85), 10, N, dx=0.6, period=14)
    # the gaps between teeth stay dirty
    for k in range(4):
        x = -1.2 + k * 0.8
        g = ball(0.08, (x, -0.05, 0.7), GERM, seg=8)
        pulse = g
    cam()


def flat_brush(head_m, bristle_m, handle_m, loc, length=2.4, tufts=(4, 2)):
    bpy.ops.object.empty_add(location=loc)
    e = bpy.context.object
    parts = [box((length, 0.18, 0.1), (length / 2 + 0.3, 0, 0.0), handle_m, bevel=0.04),
             box((0.6, 0.24, 0.1), (0, 0, 0.0), head_m, bevel=0.03)]
    cols, rows = tufts
    for c in range(cols):
        for r in range(rows):
            parts.append(box((0.1, 0.08, 0.22), (-0.22 + c * 0.15, -0.06 + r * 0.12, -0.15), bristle_m))
    for o in parts:
        o.parent = e
    return e


def shot_bristle():
    bathroom()
    teeth = teeth_row()
    br = flat_brush(BONE, HOG, BONE, (0.4, -0.5, 1.05))
    br.rotation_euler = (math.radians(-90), 0, 0)
    scrub(br, (0.4, -0.5, 1.05), 1, int(N * 0.45), dx=0.5, period=14)
    key(br, "location", int(N * 0.5), (0.4, -0.5, 1.05))
    key(br, "location", int(N * 0.62), (0.4, -1.2, 1.8))
    key(br, "rotation_euler", int(N * 0.5), (math.radians(-90), 0, 0))
    key(br, "rotation_euler", int(N * 0.62), (math.radians(-160), 0, 0))
    # damp bristles grow germs
    for i in range(10):
        g = ball(0.05, (0, 0, 0), GERM, seg=6)
        g.parent = br
        g.location = (-0.25 + (i % 5) * 0.12, -0.05 + (i // 5) * 0.1, -0.3)
        pop_in(g, int(N * 0.65) + i * 5, 5)
    for i in range(4):
        d = ball(0.04, (0.3 + i * 0.1, -1.25, 1.7), DRIP, seg=6, squash=1.6)
        show_at(d, int(N * 0.62) + i * 10)
        key(d, "location", int(N * 0.62) + i * 10, (0.3 + i * 0.1, -1.25, 1.7))
        key(d, "location", int(N * 0.62) + i * 10 + 15, (0.3 + i * 0.1, -1.25, 0.0))
    yr = text3d("1498", (0, 0.4, 2.0), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    cam()


def shot_nylon():
    bathroom()
    teeth = teeth_row()
    br = flat_brush(HANDLE, NYLON_W, HANDLE, (0.4, -0.5, 1.05), tufts=(5, 2))
    br.rotation_euler = (math.radians(-90), 0, 0)
    scrub(br, (0.4, -0.5, 1.05), 1, N, dx=0.5, period=14)
    rnd = random.Random(4)
    for i in range(10):
        s = ball(0.05, (rnd.uniform(-1.8, 1.8), -0.2, rnd.uniform(0.7, 1.2)), SPARK, seg=6)
        pop_in(s, 30 + i * 8, 4)
        pop_out(s, 40 + i * 8, 6)
    yr = text3d("1938", (0, 0.4, 2.0), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    cam()


def shot_electric():
    m1 = MARKS[1]
    bathroom()
    teeth = teeth_row()
    bpy.ops.object.empty_add(location=(0.2, -0.55, 1.0))
    eb = bpy.context.object
    parts = [cyl(0.16, 1.4, (0, 0, 0.9), EHANDLE, verts=20),
             cyl(0.05, 0.4, (0, 0, 0.0), EHANDLE, verts=10),
             cyl(0.14, 0.08, (0, -0.02, -0.25), NYLON_B, rot=(math.radians(90), 0, 0), verts=14),
             cyl(0.06, 0.02, (0, -0.17, 1.2), RINGM, rot=(math.radians(90), 0, 0), verts=12)]
    for o in parts:
        o.parent = eb
    eb.rotation_euler = (0, math.radians(90), 0)
    for f in range(1, N, 2):
        key(eb, "location", f, (0.2 + (0.03 if f % 4 else -0.03), -0.55, 1.0))
    move_x = [(1, 0.8), (int(N * 0.4), -0.8), (int(N * 0.8), 0.6)]
    # 2-minute timer ring fills up
    bpy.ops.object.empty_add(location=(1.3, -0.3, 2.0))
    ring = bpy.context.object
    for k in range(12):
        a = math.tau * k / 12
        seg = box((0.12, 0.04, 0.22), (0.4 * math.sin(a), 0, 0.4 * math.cos(a)), RINGM, rot=(0, a, 0))
        seg.parent = ring
        pop_in(seg, 10 + k * int((N - 40) / 12), 6)
    cam([(m1 / N, (0.8, -6.6, 2.8), (0.4, 0.2, 0.4)), (1.0, (0.8, -7.2, 3.0), (0.4, 0.2, 0.5))])
