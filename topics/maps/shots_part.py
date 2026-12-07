# ---------------------------------------------------------------- map shots
CLAYT = mat("clayt", "#B5643A", noise=("#9A5230", 4))
GROOVE = mat("groove", "#6E3A1E")
PARCH = mat("parch", "#E8D6A8", noise=("#D4C090", 6))
INKM = mat("inkm", "#3A2A1A")
PAPERW = mat("paperw", "#F4EFE2")
ROUTE = mat("route", "#C8302C")
SEA = mat("sea", "#4DA3D8", rough=0.4)
LAND = mat("land", "#6FA04A", noise=("#5C8A3C", 4))
SPACE_T = mat("space_t", "#0E1630")
SATB = mat("satb", "#D8DCE0", metal=0.8, rough=0.3)
SATP = mat("satp", "#1E3A6E", rough=0.2, metal=0.4)
SIG = mat("sig", "#7FE3FF", emit=4.0, alpha=0.6)
BODYB = mat("bodyb_mp", "#22252A", rough=0.4)
MAPBG = mat("mapbg", "#E8EEE4", emit=0.8)
MAPRD = mat("maprd", "#FFFFFF", emit=1.0)
MAPPK = mat("mappk", "#9BD27A", emit=0.8)
MAPWT = mat("mapwt", "#8FC9EC", emit=0.8)
DOTB = mat("dotb", "#2F7BE0", emit=3.0)
TRAF = mat("traf", "#FF5A5F", emit=1.5)
PATHM = mat("pathm", "#3A8CFF", emit=2.5)
DESKM = mat("desk_mp", "#9B7A55", noise=("#86663F", 6))
STEP = mat("step", "#A88C68")
YEAR = mat("yr_mp", "#F2C14E", emit=1.2)
for _m in (YEAR, SIG):
    _m.shadow_method = "NONE"


def desk(wall="#E7D9C2"):
    box((400, 400, 0.02), (0, 0, -0.01), DESKM)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_" + wall, wall))


def shot_lost():
    m2 = MARKS[2]
    ground()
    scatter_rocks(30, (-8, 8), (-4, 8), seed=5)
    for k, (x, y) in enumerate([(-5, 6), (4, 7), (7, 2), (-7, 1)]):
        prism(3.0, 2.5, 2.0 + k * 0.4, (x, y, 0), SANDSTONE)
    # wanders a loop and ends up back where it started
    p = person(0, 0, 0, s=1.4, shirt=mat("trav", "#C8553D"))
    pts = []
    for i in range(0, 25):
        t = i / 24
        a = math.tau * t * 1.15
        pts.append((2.0 * math.sin(a) + 0.4 * t, -1.0 + 1.6 * (1 - math.cos(a)) * 0.8, 0.42))
    for i, pt in enumerate(pts):
        key(p, "location", 1 + int(i * (N - 2) / 24), pt)
        if i % 2 == 0 and i:
            fp = box((0.14, 0.24, 0.01), (pt[0], pt[1], 0.01), STEP)
            pop_in(fp, 1 + int(i * (N - 2) / 24) + 4, 3)
    camera((0, -6.5, 3.4), (0, 0.4, 0.8), lens=28, moves=[(m2 / N, (0.4, -6.0, 3.2), (0, 0.4, 0.8)), (1.0, (0.8, -5.4, 3.0), (0.2, 0.6, 0.7))])


def shot_clay():
    desk()
    # clay tablet with carved route lines
    box((1.4, 1.0, 0.12), (-0.8, 0.2, 0.06), CLAYT, bevel=0.03)
    for (a, b) in [((-1.3, 0.0), (-0.9, 0.4)), ((-0.9, 0.4), (-0.4, 0.3)), ((-0.9, 0.4), (-0.8, -0.1)), ((-0.8, -0.1), (-0.3, -0.15))]:
        beam((a[0], a[1], 0.125), (b[0], b[1], 0.125), 0.025, GROOVE)
    for c in [(-1.3, 0.0), (-0.4, 0.3), (-0.3, -0.15)]:
        cyl(0.06, 0.02, (c[0], c[1], 0.13), GROOVE, verts=10)
    # scroll unrolls with a hand-drawn route
    scroll = box((1.3, 0.9, 0.01), (0.9, 0.2, 0.01), PARCH)
    pop_in(scroll, 20, 12)
    for x in (0.25, 1.55):
        cyl(0.06, 1.0, (x, 0.2, 0.06), DARK_WOOD, rot=(math.radians(90), 0, 0), verts=10)
    pts = [(0.4, -0.1), (0.7, 0.3), (1.0, 0.1), (1.35, 0.45)]
    for i in range(3):
        l = beam((pts[i][0], pts[i][1], 0.025), (pts[i + 1][0], pts[i + 1][1], 0.025), 0.015, INKM)
        pop_in(l, 40 + i * 12, 6)
    # a smudged wrong turn
    err = beam((1.0, 0.1, 0.025), (1.2, -0.25, 0.025), 0.015, ROUTE)
    pop_in(err, int(N * 0.65), 8)
    quill = cyl(0.02, 0.6, (1.4, -0.1, 0.35), mat("quill", "#F4F4F2"), rot=(0, math.radians(35), 0), verts=6)
    camera((0.1, -3.0, 2.2), (0.1, 0.2, 0.1), lens=28, moves=[(1.0, (0.2, -2.7, 2.0), (0.2, 0.2, 0.1))])


def shot_printed():
    desk()
    # press plate stamps sheet after sheet
    bpy.ops.object.empty_add(location=(-0.8, 0.4, 1.4))
    pr = bpy.context.object
    for o in (box((1.0, 0.8, 0.2), (0, 0, 0), DARK_WOOD), cyl(0.06, 0.8, (0, 0, 0.5), IRON, verts=8)):
        o.parent = pr
    for f in range(8, int(N * 0.55), 22):
        key(pr, "location", f, (-0.8, 0.4, 1.4))
        key(pr, "location", f + 8, (-0.8, 0.4, 0.25))
        key(pr, "location", f + 16, (-0.8, 0.4, 1.4))
    box((1.2, 1.0, 0.15), (-0.8, 0.4, 0.07), DARK_WOOD)
    for k in range(10):
        sh = box((0.9, 0.7, 0.01), (0.7, 0.3, 0.02 + k * 0.012), PARCH)
        for (a, b) in [((0.4, 0.1), (0.7, 0.4)), ((0.7, 0.4), (1.0, 0.25))]:
            l = beam((a[0], a[1], 0.03 + k * 0.012), (b[0], b[1], 0.03 + k * 0.012), 0.01, INKM)
            pop_in(l, 16 + k * 10, 4)
        pop_in(sh, 16 + k * 10, 4)
    yr = text3d("1400s", (0, 1.2, 1.6), size=0.35, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.0, -3.6, 2.2), (0, 0.3, 0.6), lens=26, moves=[(1.0, (0.1, -3.3, 2.1), (0, 0.3, 0.6))])


def shot_gps():
    world_bg = box((200, 0.2, 200), (0, 30, 0), SPACE_T)
    earth = ball(2.2, (0, 0, 0), SEA, seg=24)
    rnd = random.Random(2)
    for i in range(10):
        a, b = rnd.uniform(0, math.tau), rnd.uniform(-1.0, 1.0)
        c = ball(rnd.uniform(0.5, 0.9), (2.0 * math.cos(b) * math.cos(a), 2.0 * math.cos(b) * math.sin(a), 2.0 * math.sin(b)), LAND, seg=10, squash=0.4)
        c.parent = earth
    spin(earth, 2, 0.15)
    sats = []
    for k in range(3):
        bpy.ops.object.empty_add(location=(0, 0, 0), rotation=(math.radians(30 + k * 50), 0, math.radians(k * 120)))
        orb = bpy.context.object
        s = box((0.4, 0.4, 0.4), (3.6, 0, 0), SATB)
        for d in (-1, 1):
            box((0.8, 0.05, 0.3), (3.6, d * 0.6, 0), SATP).parent = orb
        s.parent = orb
        spin(orb, 2, 0.25, base=tuple(orb.rotation_euler))
        sats.append(s)
    # receiver dot on the surface, signals come in from three directions
    rcv = ball(0.12, (0.3, -2.18, 0.4), DOTB, seg=10)
    for k, src in enumerate([(-2.6, -2.4, 2.4), (2.8, -2.2, 1.8), (0.6, -2.6, 3.4)]):
        stream([src, (0.3, -2.18, 0.4)], 12, SIG, t0=20 + k * 5, every=16, travel=16, r=0.06)
    yr = text3d("1990s", (0, -2.4, 3.2), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.6, -12.0, 2.0), (0, 0, 0.6), lens=38, moves=[(1.0, (0.4, -11.0, 1.8), (0.1, 0, 0.5))])


def shot_phone():
    m1 = MARKS[1]
    desk("#DCE6EA")
    bpy.ops.object.empty_add(location=(0, 0, 1.6))
    ph = bpy.context.object
    parts = [box((1.0, 0.08, 1.9), (0, 0, 0), BODYB, bevel=0.07),
             box((0.9, 0.02, 1.75), (0, -0.045, 0), MAPBG)]
    for (x0, z0, x1, z1) in [(-0.45, -0.5, 0.45, -0.5), (-0.1, -0.85, -0.1, 0.85), (-0.45, 0.35, 0.45, 0.35), (0.25, -0.85, 0.25, 0.85)]:
        parts.append(beam((x0, -0.06, z0), (x1, -0.06, z1), 0.035, MAPRD))
    parts.append(box((0.25, 0.01, 0.3), (0.12, -0.058, 0.62), MAPPK))
    parts.append(box((0.3, 0.01, 0.25), (-0.3, -0.058, -0.75), MAPWT))
    for o in parts:
        o.parent = ph
    route = [(-0.1, -0.85), (-0.1, -0.5), (0.25, -0.5), (0.25, 0.35), (0.45, 0.35)]
    for i in range(len(route) - 1):
        (a, b), (c, d) = route[i], route[i + 1]
        r = beam((a, -0.068, b), (c, -0.068, d), 0.045, PATHM)
        r.parent = ph
        r.location = (r.location.x, r.location.y, r.location.z)
        pop_in(r, 10 + i * 6, 6)
    jam = beam((-0.45, -0.07, 0.35), (0.25, -0.07, 0.35), 0.04, TRAF)
    jam.parent = ph
    pop_in(jam, 20, 6)
    dot = ball(0.07, (0, 0, 0), DOTB, seg=12)
    dot.parent = ph
    seg = int((N - 40) / (len(route) - 1))
    for i, (x, z) in enumerate(route):
        key(dot, "location", 30 + i * seg, (x, -0.09, z))
    camera((0.3, -3.2, 1.9), (0, 0, 1.6), lens=30, moves=[(m1 / N, (0.2, -2.8, 1.8), (0, 0, 1.6)), (1.0, (0.3, -3.2, 2.0), (0, 0, 1.6))])
