# ---------------------------------------------------------------- bed shots
DIRT = mat("dirt_b", "#8A6040", noise=("#74502F", 4))
HAY = mat("hay", "#D6B46A", noise=("#B8964E", 10))
SACKB = mat("sackb", "#C8B48A", noise=("#B09A70", 8))
PLANK = mat("plank", "#8A5E35", noise=("#73492A", 6))
LINEN = mat("linen", "#F4EFE2")
MATT = mat("matt", "#E8E2D4", rough=0.7)
COIL = mat("coil", "#C9CED3", metal=0.9, rough=0.3)
FOAMB = mat("foamb", "#BFD8F0", rough=0.8)
BLANKET = mat("blanket", "#3A6EA5", noise=("#325E90", 5))
BUG = mat("bug", "#2A1A10")
COLDM = mat("coldm", "#BFE6FF", alpha=0.5, emit=0.8)
ROOMW = mat("roomw", "#E7D9C2")
FLOORW = mat("floorw", "#B08A63", noise=("#9A7652", 5))
ZZZ = mat("zzz", "#FFFFFF", emit=1.2)
OUCHB = mat("ouchb", "#FF4D4D", emit=4.0, alpha=0.7)
YEAR = mat("yr_bd", "#F2C14E", emit=1.2)
for _m in (YEAR, COLDM, ZZZ, OUCHB):
    _m.shadow_method = "NONE"


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def room():
    box((400, 400, 0.02), (0, 0, -0.01), FLOORW)
    box((60, 0.3, 30), (0, 2.2, 15), ROOMW)


def sleeper(loc, z, color="#C8553D"):
    """Person lying along x, head at +x."""
    x, y = loc
    bpy.ops.object.empty_add(location=(x, y, z))
    e = bpy.context.object
    body = cyl(0.22, 1.3, (-0.2, 0, 0.2), mat("sl" + color, color), rot=(0, math.radians(90), 0), verts=14)
    hd = ball(0.2, (0.65, 0, 0.25), mat("skin_b", "#E0A982"), seg=12)
    for o in (body, hd):
        o.parent = e
    return e


def bugs(n, area, z, f0, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        x0, y0 = rnd.uniform(*area[0]), rnd.uniform(*area[1])
        b = ball(0.05, (x0, y0, z), BUG, seg=6, squash=0.6)
        pop_in(b, f0 + i * 5, 3)
        for k in range(4):
            key(b, "location", f0 + i * 5 + k * 20, (x0 + rnd.uniform(-0.6, 0.6), y0 + rnd.uniform(-0.3, 0.3), z))


def zzz(loc, f0, n=3):
    for i in range(n):
        t = text3d("z", (loc[0] + i * 0.2, loc[1], loc[2] + i * 0.25), size=0.25 + i * 0.07, m=ZZZ)
        pop_in(t, f0 + i * 10, 6)


def cam(moves=None):
    camera((1.2, -4.0, 2.2), (0, 0.3, 0.5), lens=30, moves=moves or [(1.0, (0.9, -3.6, 2.0), (0, 0.3, 0.5))])


def shot_ground():
    m2 = MARKS[2]
    ground(m=DIRT)
    scatter_rocks(20, (-3, 3), (-1, 3), seed=4)
    s = sleeper((0, 0.3), 0.0)
    # shivering
    for f in range(m2, N, 6):
        key(s, "location", f, (0.03, 0.3, 0.0))
        key(s, "location", f + 3, (-0.03, 0.3, 0.0))
    rnd = random.Random(2)
    for i in range(30):
        stream([(-3.5, rnd.uniform(-0.5, 1.0), rnd.uniform(0.2, 0.8)), (3.5, rnd.uniform(-0.5, 1.0), rnd.uniform(0.2, 0.8))], 1, COLDM,
               t0=m2 - 20 + i * 5, every=5, travel=30, r=0.05)
    bugs(10, ((-1.5, 1.5), (-0.4, 1.0)), 0.03, m2 + 40)
    cam([(m2 / N, (1.0, -3.6, 2.0), (0, 0.3, 0.3)), (1.0, (0.8, -3.0, 1.8), (0, 0.3, 0.3))])


def shot_straw():
    room()
    pile = box((2.4, 1.2, 0.35), (0, 0.4, 0.17), SACKB, bevel=0.12)
    for i in range(14):
        r = random.Random(i)
        beam((r.uniform(-1.2, 1.2), r.uniform(-0.2, 1.0), 0.33), (r.uniform(-1.2, 1.2), r.uniform(-0.2, 1.0), 0.36), 0.015, HAY)
    s = sleeper((0, 0.4), 0.33)
    zzz((0.9, 0.4, 1.0), 10)
    # goes flat and lumpy: sack squashes, lumps appear
    s0 = tuple(pile.scale)
    f0 = int(N * 0.45)
    key(pile, "scale", f0, s0)
    key(pile, "scale", f0 + 30, (s0[0], s0[1], s0[2] * 0.5))
    key(s, "location", f0, (0, 0.4, 0.33))
    key(s, "location", f0 + 30, (0, 0.4, 0.2))
    for i in range(5):
        l = ball(0.14, (-0.9 + i * 0.45, 0.0, 0.18), SACKB, seg=8)
        pop_in(l, f0 + 30 + i * 4, 6)
    bugs(12, ((-1.1, 1.1), (-0.1, 0.9)), 0.28, f0 + 60, seed=3)
    cam()


def bedframe(z=0.6, legs=0.6):
    for x in (-1.2, 1.2):
        for y in (-0.15, 0.95):
            box((0.12, 0.12, legs), (x, y, legs / 2), PLANK)
    for k in range(5):
        box((2.5, 0.2, 0.05), (0, -0.1 + k * 0.25, legs), PLANK)
    box((0.1, 1.3, 0.9), (1.25, 0.4, legs + 0.3), PLANK)


def shot_frame():
    room()
    bedframe()
    sack = box((2.3, 1.1, 0.12), (0, 0.4, 0.69), SACKB, bevel=0.05)
    s = sleeper((0, 0.4), 0.72)
    # tosses and turns, back aches
    for f in range(20, N, 30):
        key(s, "rotation_euler", f, (0, 0, 0))
        key(s, "rotation_euler", f + 15, (math.radians(30), 0, 0))
    for i in range(3):
        o = ball(0.25, (-0.4 + i * 0.35, 0.3, 0.95), OUCHB, seg=10)
        pop_in(o, int(N * 0.5) + i * 15, 4)
        pop_out(o, int(N * 0.5) + i * 15 + 8, 6)
    cam([(1.0, (0.9, -3.6, 2.2), (0, 0.3, 0.7))])


def shot_springs():
    room()
    bedframe()
    m = box((2.4, 1.2, 0.4), (0, 0.4, 0.82), MATT, bevel=0.06)
    # cutaway: front of mattress opens to show coils
    cut(m, box((2.2, 0.3, 0.3), (0, -0.2, 0.82)))
    for k in range(7):
        x = -0.9 + k * 0.3
        for t in range(3):
            torus(0.09, 0.012, (x, -0.1, 0.72 + t * 0.08), COIL)
    s = sleeper((0, 0.4), 1.02)
    for f in range(10, int(N * 0.5), 16):
        key(s, "location", f, (0, 0.4, 1.02))
        key(s, "location", f + 8, (0, 0.4, 1.12))
    # later sag
    s0 = tuple(m.scale)
    f0 = int(N * 0.6)
    key(s, "location", f0, (0, 0.4, 1.02))
    key(s, "location", f0 + 30, (0, 0.4, 0.88))
    sq = text3d("squeak", (1.0, 0.0, 1.6), size=0.25, m=ZZZ)
    pop_in(sq, f0 + 20, 6)
    yr = text3d("1870s", (0, 0.6, 2.2), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    cam([(1.0, (0.9, -3.6, 2.2), (0, 0.3, 0.9))])


def shot_foam():
    m1 = MARKS[1]
    room()
    bedframe()
    foam = box((2.4, 1.2, 0.4), (0, 0.4, 0.82), FOAMB, bevel=0.05)
    # a hand presses in, the dent stays, then springs back
    dent = ball(0.35, (0, -0.21, 0.98), mat("dent", "#9FC0E0"), seg=14, squash=0.25)
    dent.rotation_euler = (math.radians(90), 0, 0)
    hand = box((0.35, 0.2, 0.12), (0, 0.4, 1.6), mat("hand_b", "#E0A982"), bevel=0.05)
    key(hand, "location", 10, (0, 0.4, 1.6))
    key(hand, "location", 30, (0, 0.4, 1.06))
    key(hand, "location", 50, (0, 0.4, 1.06))
    key(hand, "location", 70, (0, 0.4, 1.8))
    pop_out(hand, 72, 6)
    imp = box((0.5, 0.35, 0.03), (0, 0.4, 1.03), mat("imp", "#6E95C0"))
    show_at(imp, 70)
    d0 = tuple(imp.scale)
    key(imp, "scale", 110, d0)
    key(imp, "scale", 140, (0, 0, 0))
    dent.hide_render = True
    s = sleeper((0, 0.4), 1.02, color="#4E8C5A")
    show_at(s, 150)
    for c in s.children:
        show_at(c, 150)
    zzz((0.9, 0.4, 1.6), 175)
    yr = text3d("1960s", (0, 0.6, 2.2), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    cam([(m1 / N, (0.8, -3.4, 2.1), (0, 0.3, 0.9)), (1.0, (1.0, -3.8, 2.3), (0, 0.3, 0.9))])
