# ---------------------------------------------------------------- fan shots
SUNM = mat("sun_f", "#FFD84A", emit=6.0)
HEATM = mat("heat_f", "#FF8A3D", emit=2.0, alpha=0.5)
AIRM = mat("air_f", "#BFE6FF", emit=1.2, alpha=0.6)
WOVEN = mat("woven_f", "#C8A860", noise=("#A88C48", 10))
CLOTH = mat("cloth_f", "#F4EFE2")
ROPEF = mat("rope_f", "#7A5A3C")
BRASSF = mat("brass_f", "#D4A845", rough=0.3, metal=0.9)
BLACKF = mat("black_f", "#22252A", rough=0.3)
WHITEF = mat("white_f", "#F4F4F2", rough=0.3)
WOODF = mat("wood_f", "#8A5E35", noise=("#73492A", 6))
ROOMW = mat("room_f", "#E7D9C2")
FLOORF = mat("floor_f", "#B08A63", noise=("#9A7652", 5))
SWEAT = mat("sweat", "#8FC9EC", emit=0.6)
OUCHF = mat("ouch_f", "#FF4D4D", emit=4.0, alpha=0.7)
YEAR = mat("yr_fn", "#F2C14E", emit=1.2)
for _m in (YEAR, HEATM, AIRM, OUCHF):
    _m.shadow_method = "NONE"


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def room():
    box((400, 400, 0.02), (0, 0, -0.01), FLOORF)
    box((60, 0.3, 30), (0, 3.0, 15), ROOMW)


def air(src, dst, t0, n=30, every=5, spread=0.4, seed=1, travel=24, m=None):
    rnd = random.Random(seed)
    for i in range(n):
        d = (dst[0] + rnd.uniform(-spread, spread), dst[1] + rnd.uniform(-spread, spread), dst[2] + rnd.uniform(-spread, spread))
        stream([src, d], 1, m or AIRM, t0=t0 + i * every, every=every, travel=travel, r=0.04)


def sweat(p, f0, n=4):
    for i in range(n):
        d = ball(0.04, (0, 0, 0), SWEAT, seg=6, squash=1.4)
        d.parent = p
        d.location = (-0.1 + i * 0.07, -0.13, 0.55)
        key(d, "location", f0 + i * 12, (-0.1 + i * 0.07, -0.13, 0.55))
        key(d, "location", f0 + i * 12 + 20, (-0.1 + i * 0.07, -0.15, 0.1))
        pop_in(d, f0 + i * 12, 3)


def spin_blades(o, turns, f0=1, f1=None, axis=1):
    spin(o, axis, turns, f0=f0, f1=f1)


def shot_heat():
    m2 = MARKS[2]
    ground()
    sun = ball(0.6, (1.6, 3.0, 3.3), SUNM, seg=16)
    sun.visible_shadow = False
    for i in range(20):
        x = random.Random(i).uniform(-1.5, 1.5)
        stream([(x, 1.0, 0.1), (x + 0.1, 1.0, 2.6)], 1, HEATM, t0=4 + i * 10, every=10, travel=40, r=0.07)
    p = person(0, 0, 0, s=1.5, shirt=mat("tunic_f", "#C8553D"))
    sweat(p, 30)
    # hand fan waving, slowing down as the arm tires
    bpy.ops.object.empty_add(location=(0.45, -0.15, 1.1))
    hf = bpy.context.object
    for o in (cyl(0.35, 0.03, (0, 0, 0.3), WOVEN, rot=(math.radians(90), 0, 0), verts=16), cyl(0.025, 0.35, (0, 0, 0.0), WOODF, verts=6)):
        o.parent = hf
    f = 1
    period = 10
    while f < N - 20:
        key(hf, "rotation_euler", f, (0, math.radians(35), 0))
        key(hf, "rotation_euler", f + period // 2, (0, math.radians(-25), 0))
        f += period
        if f > m2:
            period = min(36, period + 3)
    air((0.6, -0.2, 1.4), (-0.1, -0.2, 1.4), 10, n=18, every=12, spread=0.15, travel=12)
    camera((1.0, -4.6, 1.6), (0.3, 0.2, 0.7), lens=30, moves=[(m2 / N, (0.8, -4.0, 1.5), (0.3, 0.2, 0.7)), (1.0, (0.6, -3.4, 1.4), (0.3, 0, 0.75))])


def shot_punkah():
    room()
    box((6, 4, 0.2), (0, 1.0, 3.2), mat("ceil_f", "#D9CDB6"))
    bpy.ops.object.empty_add(location=(0, 1.0, 3.1))
    pk = bpy.context.object
    for o in (box((2.6, 0.06, 0.9), (0, 0, -0.55), CLOTH), cyl(0.05, 2.7, (0, 0, -0.1), WOODF, rot=(0, math.radians(90), 0), verts=8)):
        o.parent = pk
    for x in (-1.1, 1.1):
        beam((x, 1.0, 3.1), (x, 1.0, 3.0), 0.02, ROPEF)
    for f in range(1, N, 24):
        key(pk, "rotation_euler", f, (math.radians(28), 0, 0))
        key(pk, "rotation_euler", f + 12, (math.radians(-28), 0, 0))
    # rope runs to a tired puller by the wall
    beam((1.3, 1.0, 2.4), (3.0, -0.8, 1.2), 0.02, ROPEF)
    pl = person(3.1, -0.9, 0, s=1.4, shirt=mat("pull_f", "#B5651D"))
    for f in range(1, N, 24):
        key(pl, "location", f, (3.1, -0.9, 0.42))
        key(pl, "location", f + 12, (3.25, -1.0, 0.42))
    for k, x in enumerate((-1.0, 0.0, 1.0)):
        person(x, 1.4, 0, s=1.3, shirt=mat(f"guest{k}", ("#3A6EA5", "#4E8C5A", "#7A4E9A")[k]))
    air((0, 0.6, 2.3), (0, 1.4, 1.0), 10, n=30, every=7, spread=1.0, seed=3)
    camera((0.8, -6.4, 2.4), (0.8, 0.6, 1.6), lens=28, moves=[(1.0, (1.4, -5.6, 2.3), (1.4, 0.4, 1.5))])


def desk_fan(loc, m_blade=BRASSF, cage=True):
    x, y, z = loc
    cyl(0.35, 0.08, (x, y, z + 0.04), BLACKF, verts=20)
    cyl(0.05, 0.7, (x, y, z + 0.4), BLACKF, verts=8)
    cyl(0.18, 0.35, (x, y + 0.15, z + 0.8), BLACKF, rot=(math.radians(90), 0, 0), verts=16)
    bpy.ops.object.empty_add(location=(x, y - 0.05, z + 0.8))
    hub = bpy.context.object
    for k in range(4):
        a = math.tau * k / 4
        b = box((0.18, 0.02, 0.45), (0.25 * math.sin(a), 0, 0.25 * math.cos(a)), m_blade, rot=(math.radians(20), a, 0))
        b.parent = hub
    if cage:
        torus(0.55, 0.012, (x, y - 0.1, z + 0.8), BRASSF, rot=(math.radians(90), 0, 0))
    return hub


def shot_desk():
    room()
    box((2.0, 1.0, 0.8), (0, 0.6, 0.4), WOODF)
    hub = desk_fan((-0.6, 0.6, 0.8))
    spin_blades(hub, 30)
    # one person cooled, another to the side still sweating
    a = person(-0.6, -1.0, 0, s=1.4, shirt=mat("cool_f", "#3A6EA5"))
    b = person(1.4, -0.8, 0, s=1.4, shirt=mat("hot_f", "#C8553D"))
    sweat(b, int(N * 0.45), n=5)
    air((-0.6, 0.45, 1.6), (-0.6, -1.0, 1.4), 6, n=40, every=5, spread=0.2, seed=4)
    yr = text3d("1882", (-0.2, 0.6, 2.6), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.6, -4.8, 2.2), (0.3, 0, 1.2), lens=28, moves=[(1.0, (0.8, -4.4, 2.1), (0.4, 0, 1.2))])


def shot_ceiling():
    room()
    box((6, 4, 0.2), (0, 1.0, 3.2), mat("ceil_f2", "#D9CDB6"))
    cyl(0.05, 0.4, (0, 0.8, 2.9), BLACKF, verts=8)
    cyl(0.18, 0.2, (0, 0.8, 2.65), WHITEF, verts=16)
    bpy.ops.object.empty_add(location=(0, 0.8, 2.6))
    hub = bpy.context.object
    for k in range(4):
        a = math.tau * k / 4
        b = box((1.0, 0.22, 0.03), (0.6 * math.cos(a), 0.6 * math.sin(a), 0), WOODF, rot=(0, 0, a))
        b.parent = hub
    spin_blades(hub, 14, axis=2)
    rnd = random.Random(5)
    for i in range(40):
        a = rnd.uniform(0, math.tau)
        stream([(0, 0.8, 2.4), (1.6 * math.cos(a), 0.8 + 1.2 * math.sin(a), 0.6)], 1, AIRM, t0=4 + i * 5, every=5, travel=24, r=0.04)
    for k, x in enumerate((-1.8, -0.4)):
        person(x, 0.6, 0, s=1.3, shirt=mat(f"cg{k}", ("#3A6EA5", "#4E8C5A")[k]))
    # a hand reaches toward a spinning desk fan: ouch
    box((1.0, 0.6, 0.8), (1.5, -0.6, 0.4), WOODF)
    hub2 = desk_fan((1.5, -0.6, 0.8), cage=False)
    spin_blades(hub2, 30)
    hand = box((0.25, 0.15, 0.1), (2.5, -0.9, 1.6), mat("hand_f", "#E0A982"), bevel=0.04)
    f0 = int(N * 0.55)
    key(hand, "location", f0, (2.5, -0.9, 1.6))
    key(hand, "location", f0 + 20, (1.7, -0.8, 1.6))
    key(hand, "location", f0 + 30, (2.5, -0.9, 1.9))
    o = ball(0.3, (1.7, -0.8, 1.6), OUCHF, seg=10)
    pop_in(o, f0 + 20, 3)
    pop_out(o, f0 + 30, 6)
    camera((0.9, -3.8, 1.5), (0.9, 0.4, 1.35), lens=22, moves=[(1.0, (1.2, -3.4, 1.5), (1.2, 0.2, 1.35))])


def shot_bladeless():
    m1 = MARKS[1]
    room()
    box((2.0, 1.0, 0.8), (0, 0.6, 0.4), WOODF)
    cyl(0.22, 0.6, (0, 0.6, 1.1), WHITEF, verts=24)
    for k in range(6):
        box((0.04, 0.02, 0.3), (-0.12 + k * 0.05, 0.38, 1.0), BLACKF)
    ring = torus(0.45, 0.08, (0, 0.6, 1.85), WHITEF, rot=(math.radians(90), 0, 0))
    rnd = random.Random(6)
    for i in range(50):
        a = rnd.uniform(0, math.tau)
        sx, sz = 0.45 * math.cos(a), 1.85 + 0.45 * math.sin(a)
        stream([(sx, 0.55, sz), (sx * 1.3, -1.6, sz)], 1, AIRM, t0=4 + i * 4, every=4, travel=22, r=0.04)
    hand = box((0.25, 0.15, 0.1), (1.6, 0.6, 1.85), mat("hand_f2", "#E0A982"), bevel=0.04)
    key(hand, "location", int(N * 0.35), (1.6, 0.6, 1.85))
    key(hand, "location", int(N * 0.5), (0.0, 0.6, 1.85))
    key(hand, "location", int(N * 0.65), (-1.6, 0.6, 1.85))
    yr = text3d("2009", (0, 0.6, 2.75), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    camera((1.4, -3.6, 2.2), (0, 0.4, 1.5), lens=30, moves=[(m1 / N, (1.0, -3.2, 2.1), (0, 0.4, 1.5)), (1.0, (1.4, -3.8, 2.3), (0, 0.4, 1.6))])
