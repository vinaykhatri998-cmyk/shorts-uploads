# ---------------------------------------------------------------- phone shots
HORSE = mat("horse", "#7A4E2A", noise=("#5E3A1E", 6))
PAPER = mat("paper", "#F4EFE2")
ROADM = mat("roadm", "#B89C70", noise=("#A2865C", 5))
PULSE = mat("pulse", "#FFD23F", emit=4.0)
WIREM = mat("wirem", "#2A2A2A")
BODYB = mat("bodyb", "#22252A", rough=0.4)
SCREENG = mat("screeng", "#9BE36A", emit=1.5)
DESK = mat("desk", "#9B7A55", noise=("#86663F", 6))
STUDIO = mat("studio", "#DCE6EA")
WALLP = mat("wallp", "#E7D9C2")
DENIM = mat("denim", "#3C5C8C", noise=("#324E78", 8))
SCREENB = mat("screenb", "#1E2A44", emit=0.6)
YEAR = mat("yr_ph", "#F2C14E", emit=1.2)
ICONS = [mat(f"icon{i}", c, emit=1.6) for i, c in enumerate(["#FF5A5F", "#3BB273", "#4DA3FF", "#FFC845", "#A66CFF", "#FF8A3D"])]


def studio(m=STUDIO):
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 4.0, 15), m)


def shot_rider():
    m2 = MARKS[2]
    ground()
    box((400, 1.6, 0.03), (0, 1.0, 0.0), ROADM)
    house((-9.0, 3.2), s=1.0)
    house((-10.6, 3.6), s=0.8, color="#D9C8A8")
    house((9.0, 3.2), s=1.0)
    house((10.6, 3.6), s=0.8, color="#D9C8A8")
    bpy.ops.object.empty_add(location=(-8, 1.0, 0))
    h = bpy.context.object
    parts = [box((1.3, 0.45, 0.55), (0, 0, 1.05), HORSE, bevel=0.06),
             box((0.35, 0.3, 0.6), (0.7, 0, 1.45), HORSE),
             box((0.5, 0.26, 0.26), (0.95, 0, 1.7), HORSE),
             box((0.6, 0.08, 0.1), (-0.75, 0, 1.15), mat("tail", "#3A2414"))]
    for lx in (-0.45, 0.45):
        for ly in (-0.15, 0.15):
            parts.append(cyl(0.07, 0.8, (lx, ly, 0.4), HORSE, verts=8))
    rider = cyl(0.16, 0.6, (0, 0, 1.6), mat("rid", "#3A6EA5"), verts=12)
    parts += [rider, ball(0.13, (0, 0, 2.05), mat("skin", "#E0A982"), seg=12),
              box((0.25, 0.04, 0.18), (0.25, -0.22, 1.6), PAPER)]
    for p in parts:
        p.parent = h
    key(h, "location", 1, (-8, 1.0, 0))
    key(h, "location", N, (8, 1.0, 0))
    for fc in h.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    for f in range(1, N, 10):
        key(h, "rotation_euler", f, (0, math.radians(4), 0))
        key(h, "rotation_euler", f + 5, (0, math.radians(-4), 0))
    for i, d in enumerate(("DAY 3", "DAY 9", "DAY 21")):
        f = m2 + 30 + i * 45
        x = -8 + 16 * f / N
        t = text3d(d, (x + 0.3, -0.5, 3.0), size=0.4, m=mat(f"day{i}", "#F2F2F2", emit=0.8))
        pop_in(t, f, 8)
    cam, tgt = camera((-8.0, -6.0, 2.4), (-7.5, 1.0, 1.4), lens=28, moves=[(1.0, (8.0, -6.0, 2.4), (8.5, 1.0, 1.4))])
    for o in (cam, tgt):
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def shot_telegraph():
    ground()
    for x in (-3, 0, 3, 6, 9, 12):
        cyl(0.08, 3.2, (x, 2.0, 1.6), WOOD, verts=8)
        box((0.6, 0.08, 0.08), (x, 2.0, 3.1), WOOD)
    beam((-4.0, 2.0, 3.0), (14, 2.0, 3.0), 0.02, WIREM)
    beam((-4.0, 2.0, 3.0), (-4.0, 0.6, 1.0), 0.02, WIREM)
    # operator at a table with a telegraph key
    box((1.6, 0.9, 0.08), (-4.3, 0.4, 0.9), WOOD)
    for x in (-5.0, -3.6):
        cyl(0.05, 0.9, (x, 0.4, 0.45), WOOD, verts=6)
    box((0.5, 0.3, 0.06), (-4.0, 0.4, 0.97), BRASS_DK)
    bpy.ops.object.empty_add(location=(-4.2, 0.4, 1.02))
    kp = bpy.context.object
    lev = box((0.5, 0.06, 0.05), (0.25, 0, 0.04), BRASS)
    knob = cyl(0.06, 0.05, (0.48, 0, 0.09), BLACK, verts=12)
    for o in (lev, knob):
        o.parent = kp
    person(-4.4, 1.2, 0, s=1.3, shirt=mat("op", "#5A4A3A"))
    for i, f in enumerate(range(6, N - 30, 14)):
        key(kp, "rotation_euler", f, (0, 0, 0))
        key(kp, "rotation_euler", f + 4, (0, math.radians(12), 0))
        key(kp, "rotation_euler", f + 8, (0, 0, 0))
    stream([(-4.0, 0.6, 1.0), (-4.0, 2.0, 3.0), (14, 2.0, 3.0)], 40, PULSE, t0=10, every=7, travel=50, r=0.09)
    yr = text3d("1840s", (-2.4, 1.0, 3.8), size=0.6, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-2.4, -5.0, 2.0), (-3.0, 1.0, 1.7), lens=26, moves=[(1.0, (-1.4, -5.4, 2.3), (-2.0, 1.0, 2.0))])


def shot_wallphone():
    studio(WALLP)
    # wooden wall telephone
    box((0.7, 0.3, 1.1), (0, 3.7, 1.9), DARK_WOOD, bevel=0.03)
    for x in (-0.15, 0.15):
        ball(0.11, (x, 3.5, 2.3), BRASS, seg=12)
    cyl(0.09, 0.25, (0, 3.45, 1.9), BLACK, rot=(math.radians(90), 0, 0), verts=12)
    box((0.06, 0.15, 0.06), (0.4, 3.6, 2.05), BLACK)
    # caller holding the receiver; the cord stops them going further
    p = person(0, 0, 0, s=1.35, shirt=mat("cal", "#C8553D"))
    rec = cyl(0.06, 0.32, (0, 0, 0), BLACK, verts=10)
    rec.parent = p
    rec.location = (0.22, 0.0, 0.55)
    key(p, "location", 1, (0.9, 2.8, 0.4))
    key(p, "location", int(N * 0.45), (0.9, 2.8, 0.4))
    key(p, "location", int(N * 0.65), (1.9, 1.9, 0.4))
    key(p, "location", int(N * 0.72), (1.6, 2.2, 0.4))
    cord = curve_tube([(0.36, 3.6, 2.0), (0.6, 3.4, 1.2), (0.9, 3.1, 1.0), (1.1, 2.8, 1.2)], 0.025, BLACK)
    yr = text3d("1876", (0, 3.5, 3.2), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    camera((2.6, -2.6, 2.2), (0.6, 3.0, 1.7), lens=28, moves=[(1.0, (2.2, -1.8, 2.1), (0.7, 3.0, 1.7))])


def shot_brick():
    studio()
    bpy.ops.object.empty_add(location=(0, 0, 1.6))
    ph = bpy.context.object
    parts = [box((0.55, 0.35, 1.6), (0, 0, 0), mat("brick_ph", "#3A3A3E", rough=0.5), bevel=0.04),
             cyl(0.04, 0.6, (0.15, 0, 1.05), BODYB, verts=8),
             box((0.4, 0.02, 0.18), (0, -0.18, 0.55), SCREENG)]
    for r in range(4):
        for c in range(3):
            parts.append(box((0.1, 0.03, 0.07), (-0.13 + c * 0.13, -0.18, 0.25 - r * 0.15), mat("keys", "#9EA4AA")))
    for o in parts:
        o.parent = ph
    key(ph, "rotation_euler", 1, (0, 0, math.radians(-30)))
    key(ph, "rotation_euler", N, (0, 0, math.radians(20)))
    yr = text3d("1973", (0, 0, 3.0), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.6, -4.2, 2.0), (0, 0, 1.8), lens=30, moves=[(1.0, (0.3, -3.6, 1.9), (0, 0, 1.8))])


def shot_smart():
    m1 = MARKS[1]
    studio()
    box((2.4, 0.4, 1.6), (0, 0.3, 0.8), DENIM)
    box((1.1, 0.05, 0.9), (0.3, 0.05, 0.75), DENIM)
    beam((-0.25, 0.02, 1.2), (0.85, 0.02, 1.2), 0.02, mat("stitch", "#D8A040"))
    bpy.ops.object.empty_add(location=(0.3, -0.3, 2.4))
    ph = bpy.context.object
    parts = [box((0.8, 0.08, 1.55), (0, 0, 0), BODYB, bevel=0.06),
             box((0.7, 0.02, 1.4), (0, -0.045, 0), SCREENB)]
    for o in parts:
        o.parent = ph
    k = 0
    for r in range(4):
        for c in range(3):
            ic = box((0.15, 0.02, 0.15), (-0.2 + c * 0.2, -0.06, 0.5 - r * 0.28), ICONS[k % len(ICONS)], bevel=0.02)
            ic.parent = ph
            pop_in(ic, 10 + k * 5, 5)
            k += 1
    key(ph, "location", 1, (0.3, -0.3, 2.4))
    key(ph, "location", m1 - 10, (0.3, -0.3, 2.4))
    key(ph, "location", m1 + 25, (0.3, 0.15, 1.2))
    camera((0.6, -4.6, 2.2), (0.2, 0, 1.8), lens=30, moves=[(m1 / N, (0.5, -4.2, 2.1), (0.2, 0, 1.7)), (1.0, (0.5, -4.0, 1.7), (0.2, 0, 1.2))])
