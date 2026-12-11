# ---------------------------------------------------------------- airplane shots
CLOTHP = mat("cloth_a", "#EFE3C4", rough=0.8)
WOODA = mat("wood_a", "#8A5E35", noise=("#73492A", 6))
SILVER = mat("silver_a", "#C9CED4", rough=0.3, metal=0.8)
WHITEA = mat("white_a", "#F4F5F7", rough=0.3)
BLUEA = mat("blue_a", "#1F4FA8", rough=0.3)
REDA = mat("red_a", "#B8322B", rough=0.4)
DARKA = mat("dark_a", "#2A2C30", rough=0.4)
WINA = mat("win_a", "#2C3E57", rough=0.1)
CLOUD = mat("cloud_a", "#FFFFFF", rough=0.9)
STORM = mat("storm_a", "#5E6470", rough=0.9)
BOLT = mat("bolt_a", "#FFF3A0", emit=8.0)
SMOKEA = mat("smoke_a", "#5A5A5A", alpha=0.55)
TRAIL = mat("trail_a", "#FFFFFF", emit=0.6, alpha=0.35)
BIRD = mat("bird_a", "#2A2C30")
PROP = mat("prop_a", "#3A2C22", rough=0.5)
FANA = mat("fan_a", "#7A7F87", rough=0.3, metal=0.8)
YEAR = mat("yr_an", "#F2C14E", emit=1.2)
for _m in (YEAR, BOLT, SMOKEA, TRAIL):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def kids(r, objs):
    for o in objs:
        o.parent = r
    return r


def cloud(loc, s=1.0, m=None, seed=0):
    rnd = random.Random(seed)
    out = []
    for i in range(5):
        out.append(ball(s * rnd.uniform(0.7, 1.2), (loc[0] + s * rnd.uniform(-1.4, 1.4), loc[1] + s * rnd.uniform(-0.5, 0.5), loc[2] + s * rnd.uniform(-0.2, 0.4)), m or CLOUD, seg=10, squash=0.7))
    return out


def scroller(speed, clouds, z_range, y_range=(4, 30), x_range=(-40, 120), m=None, size=(1.5, 3.5), seed=1, flip=False):
    """Clouds that drift past -x at `speed` units per frame (plane stays near the origin)."""
    r = root((0, 0, 0))
    rnd = random.Random(seed)
    objs = []
    for i in range(clouds):
        objs += cloud((rnd.uniform(*x_range), rnd.uniform(*y_range) * (rnd.choice((1, 1, -1)) if flip else 1), rnd.uniform(*z_range)), rnd.uniform(*size), m, seed=seed * 100 + i)
    kids(r, objs)
    key(r, "location", 1, (0, 0, 0))
    key(r, "location", N, (-speed * N, 0, 0))
    linear(r)
    return r


def prop(loc, r, m=PROP, axis=0, turns=None):
    bpy.ops.object.empty_add(location=loc)
    hub = bpy.context.object
    b = box((0.04, r * 2, 0.12), (0, 0, 0), m)
    b.parent = hub
    if axis == 0:
        b.rotation_euler = (math.radians(90), 0, 0)
        b.dimensions
    spin(hub, axis, turns or N // 2)
    return hub


def bob(o, amp=0.15, period=60, f0=1, f1=None, base=(0, 0, 0)):
    f1 = f1 or N
    f = f0
    k = 0
    while f <= f1:
        key(o, "location", f, (base[0], base[1], base[2] + (amp if k % 2 else -amp)))
        f += period // 2
        k += 1


def fuselage(L, R, m, nose_m=None):
    objs = [cyl(R, L, (0, 0, 0), m, rot=(0, math.radians(90), 0), verts=20)]
    n = ball(R, (L / 2, 0, 0), nose_m or m, seg=16)
    n.scale = (1.8, 1.0, 1.0)
    t = cyl(R, L * 0.25, (-L / 2 - L * 0.12, 0, R * 0.3), m, rot=(0, math.radians(90), 0), verts=20, r2=R * 0.3)
    objs += [n, t]
    return objs


def birds(n, f0, seed=0, z=3.0):
    rnd = random.Random(seed)
    for i in range(n):
        r = root((0, 0, 0))
        wl = box((0.35, 0.08, 0.03), (0, -0.18, 0), BIRD)
        wr = box((0.35, 0.08, 0.03), (0, 0.18, 0), BIRD)
        bd = ball(0.08, (0, 0, 0), BIRD, seg=8)
        bd.scale = (2.0, 1, 1)
        kids(r, [wl, wr, bd])
        wl.rotation_euler = (0, 0, math.radians(90))
        wr.rotation_euler = (0, 0, math.radians(90))
        y = rnd.uniform(1, 4)
        zz = z + rnd.uniform(-0.6, 1.2)
        s = f0 + i * 12
        key(r, "location", 1, (-14, y, zz))
        key(r, "location", s, (-14, y, zz))
        key(r, "location", min(N, s + 160), (14, y, zz + 0.8))
        linear(r)
        for f in range(1, N, 10):
            key(wl, "rotation_euler", f, (math.radians(30 if (f // 10) % 2 else -30), 0, math.radians(90)))
            key(wr, "rotation_euler", f, (math.radians(-30 if (f // 10) % 2 else 30), 0, math.radians(90)))


def glider():
    r = root((0, 0, 0))
    objs = []
    w = box((1.2, 5.0, 0.04), (0, 0, 0.9), CLOTHP, rot=(math.radians(8), 0, 0))
    w2 = box((1.2, 5.0, 0.04), (0, 0, 0.9), CLOTHP, rot=(math.radians(-8), 0, 0))
    w.location = (0, -1.2, 0.95)
    w2.location = (0, 1.2, 0.95)
    w.scale = (1.2, 2.5, 0.04)
    w2.scale = (1.2, 2.5, 0.04)
    objs += [w, w2, box((2.6, 0.05, 0.05), (-0.6, 0, 0.9), WOODA), box((0.5, 1.2, 0.03), (-1.8, 0, 0.95), CLOTHP)]
    kids(r, objs)
    p = person(0, 0, 0, s=1.0, shirt=mat("pilot_g", "#3A6EA5"))
    p.parent = r
    p.location = (0.1, 0, 0.05)
    return r


def shot_glider():
    m1, m2 = MARKS[1], MARKS[2]
    ground(m=GRASS)
    hill = ball(9, (-8, 4, -5.5), GRASS, seg=24)
    hill.scale = (1.0, 1.0, 0.9)
    for i in range(4):
        cloud((-10 + i * 9, 30, 12 + i % 2 * 3), 2.5, seed=i)
    birds(5, 4, seed=1, z=5.0)
    g = glider()
    top = (-6.0, 4.0, 2.6)
    key(g, "location", 1, top)
    key(g, "location", m2, top)
    key(g, "location", m2 + 60, (-1.5, 4.0, 2.2))
    key(g, "location", N - 30, (7.0, 4.0, 0.0))
    key(g, "rotation_euler", m2, (0, 0, 0))
    key(g, "rotation_euler", m2 + 30, (0, math.radians(8), 0))
    key(g, "rotation_euler", N - 30, (0, math.radians(12), 0))
    key(g, "rotation_euler", N - 10, (0, 0, 0))
    camera((-2.5, -3.0, 4.2), (-6.0, 4, 1.4), lens=30, moves=[(m2 / N, (-2.5, -2.5, 4.2), (-6.0, 4, 1.3)), ((m2 + 60) / N, (1.5, -2.5, 3.8), (-1.5, 4, 1.0)), ((N - 30) / N, (10.5, -3.0, 2.2), (7.0, 4, -0.8)), (1.0, (10.5, -3.0, 2.2), (7.0, 4, -0.8))])


def shot_wright():
    ground(m=SAND)
    for i in range(6):
        cloud((-10 + i * 6, 30, 10 + i % 2 * 3), 2.2, seed=10 + i)
    r = root((0, 0, 0))
    objs = []
    for z in (0.0, 1.0):
        objs.append(box((1.0, 6.0, 0.05), (0, 0, z), CLOTHP))
    for y in (-2.8, -1.4, 0, 1.4, 2.8):
        for x in (-0.4, 0.4):
            objs.append(box((0.04, 0.04, 1.0), (x, y, 0.5), WOODA))
    objs += [box((0.5, 1.2, 0.04), (1.5, 0, 0.5), CLOTHP), box((0.04, 0.04, 1.2), (1.0, 0, 0.5), WOODA, rot=(0, math.radians(90), 0)),
             box((0.6, 0.04, 0.6), (-1.8, 0, 0.5), CLOTHP), box((1.4, 0.04, 0.04), (-1.1, 0, 0.5), WOODA),
             box((0.3, 0.3, 0.25), (-0.1, 0.4, 0.15), DARKA)]
    kids(r, objs)
    for y in (-1.0, 1.0):
        pr = prop((-0.6, y, 0.5), 0.5, axis=0, turns=N // 3)
        pr.parent = r
        pr.location = (-0.6, y, 0.5)
    pil = person(0, 0, 0, s=0.8, shirt=mat("pilot_w", "#3A3A44"))
    pil.parent = r
    pil.location = (0.1, -0.3, 0.05)
    pil.rotation_euler = (0, math.radians(90), 0)
    f_up = 30
    key(r, "location", 1, (-9, 0, 0.3))
    key(r, "location", f_up, (-6, 0, 0.3))
    # wobbly, slow hop
    for k, f in enumerate(range(f_up + 20, N, 30)):
        x = -6 + (f - f_up) * 0.04
        key(r, "location", f, (x, 0, 1.4 + (0.35 if k % 2 else 0)))
        key(r, "rotation_euler", f, (math.radians(6 if k % 2 else -6), 0, 0))
    # a bird flies past it: the plane is slow
    birds(2, 60, seed=4, z=2.6)
    yr = text3d("1903", (-2.0, 4.0, 4.6), size=0.9, m=YEAR)
    pop_in(yr, 8, 8)
    mv = []
    for f in range(f_up, N + 1, 30):
        x = -6 + (f - f_up) * 0.04
        mv.append((f / N, (x + 1.5, -9.5, 3.8), (x, 0, 0.5)))
    camera((-7.5, -9.5, 3.4), (-9.0, 0, 0.0), lens=30, moves=mv)


def propliner(m=SILVER):
    r = root((0, 0, 0))
    objs = fuselage(7.0, 0.55, m)
    objs += [box((1.4, 11.0, 0.12), (0.4, 0, -0.1), m), box((0.9, 3.4, 0.08), (-4.0, 0, 0.3), m),
             box((1.0, 0.08, 1.4), (-4.1, 0, 1.0), REDA)]
    for k in range(7):
        objs.append(box((0.25, 0.04, 0.18), (2.2 - k * 0.6, -0.54, 0.15), WINA))
    for y in (-2.4, 2.4):
        objs.append(cyl(0.3, 1.2, (1.2, y, -0.1), m, rot=(0, math.radians(90), 0), verts=14))
    kids(r, objs)
    for y in (-2.4, 2.4):
        pr = prop((0, 0, 0), 0.9, axis=0, turns=N // 2)
        pr.parent = r
        pr.location = (1.85, y, -0.1)
    return r


def shot_metal():
    ground(m=GRASS)
    sc = scroller(0.25, 18, (-3, 4), y_range=(5, 14), m=STORM, size=(1.8, 3.5), seed=3)
    scroller(0.25, 10, (-14, -9), y_range=(0, 20), seed=4)
    # the plane flies at cloud level, so the ground sits far below
    bpy.data.objects[0]
    for o in bpy.data.objects:
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == GRASS:
            o.location.z = -30
    p = propliner()
    bob(p, amp=0.25, period=24)
    for k in range(4):
        b = box((0.15, 0.15, 4.0), (6 + k * 7, 8.0, 0.0), BOLT, rot=(0, math.radians(15), 0))
        b.hide_render = True
        for f0 in range(20 + k * 37, N, 70):
            key(b, "hide_render", f0 - 1, True)
            key(b, "hide_render", f0, False)
            key(b, "hide_render", f0 + 3, True)
        b.parent = sc
    camera((8.0, -12.0, 2.8), (0.0, 0, -1.6), lens=30, moves=[(1.0, (6.0, -13.0, 2.6), (0.0, 0, -1.6))])


def jetliner(m=SILVER, fan=False, tail=REDA, engines=4, L=9.0):
    r = root((0, 0, 0))
    objs = fuselage(L, 0.6, m)
    w = box((1.6, 12.0, 0.1), (0.2, 0, -0.25), m, rot=(0, 0, 0))
    objs += [w, box((1.0, 3.6, 0.08), (-L / 2 - 0.6, 0, 0.35), m), box((1.3, 0.08, 1.6), (-L / 2 - 0.8, 0, 1.2), tail)]
    for k in range(10):
        objs.append(box((0.2, 0.04, 0.18), (3.0 - k * 0.6, -0.59, 0.15), WINA))
    ys = (-2.0, -4.0, 2.0, 4.0) if engines == 4 else (-2.6, 2.6)
    er = 0.28 if engines == 4 else 0.55
    for y in ys:
        objs.append(cyl(er, 1.4, (0.8, y, -0.55 - er * 0.5), m if not fan else WHITEA, rot=(0, math.radians(90), 0), verts=18))
        if fan:
            objs.append(cyl(er * 0.85, 0.05, (1.52, y, -0.55 - er * 0.5), FANA, rot=(0, math.radians(90), 0), verts=18))
    kids(r, objs)
    return r, [(1.5 - 1.5, y, -0.55 - er * 0.5) for y in ys]


def shot_jet():
    ground(m=GRASS)
    for o in bpy.data.objects:
        if o.type == "MESH":
            o.location.z = -40
    scroller(0.5, 34, (-9, -6), y_range=(-5, 30), x_range=(-40, 180), size=(2.5, 4.5), seed=5)
    p, engs = jetliner()
    bob(p, amp=0.05, period=80)
    # thick dark exhaust from every engine
    for (x, y, z) in engs:
        for i in range(0, N, 3):
            s = ball(0.25, (x - 0.8, y, z), SMOKEA, seg=6)
            pop_in(s, i, 2)
            key(s, "location", i, (x - 0.8, y, z))
            key(s, "location", min(N, i + 30), (x - 16, y, z + 0.4))
            key(s, "scale", min(N, i + 30), (3, 3, 3))
            pop_out(s, min(N - 1, i + 30), 1)
    yr = text3d("1952", (0.0, 8.0, 4.0), size=0.9, m=YEAR)
    pop_in(yr, 8, 8)
    camera((9.0, -14.0, 3.4), (1.8, 0, -1.6), lens=30, moves=[(1.0, (7.0, -15.0, 3.0), (1.8, 0, -1.6))])


def shot_today():
    ground(m=GRASS)
    for o in bpy.data.objects:
        if o.type == "MESH":
            o.location.z = -40
    scroller(0.5, 34, (-12, -9), y_range=(2, 30), x_range=(-40, 180), size=(2.5, 4.5), seed=6)
    p, engs = jetliner(m=WHITEA, fan=True, tail=BLUEA, engines=2, L=10.0)
    bob(p, amp=0.05, period=80)
    for (x, y, z) in engs:
        curve_tube([(x - 0.8, y, z), (x - 12, y, z + 0.2), (x - 30, y, z + 0.4)], 0.12, TRAIL)
    camera((10.0, -13.0, 3.4), (1.8, 0, -1.6), lens=30, moves=[(1.0, (5.0, -15.0, 2.6), (1.8, 0, -1.6))])
