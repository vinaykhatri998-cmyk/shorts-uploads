# ---------------------------------------------------------------- telescope shots
STAR = mat("star_t", "#FFF6D8", emit=8.0)
STARF = mat("starf_t", "#C9D2E8", emit=2.0)
MOONM = mat("moon_t", "#E8E4D8", emit=0.8)
JUP = mat("jup_t", "#D9B98A", emit=0.9)
JUPB = mat("jupb_t", "#B08A5E", emit=0.9)
MOONS = mat("moons_t", "#F4F4F2", emit=3.0)
REDF = mat("redf_t", "#FF4D4D", emit=3.0, alpha=0.5)
BLUEF = mat("bluef_t", "#4D7BFF", emit=3.0, alpha=0.5)
BRASS = mat("brass_t", "#C9A040", rough=0.3, metal=0.9)
WOODT = mat("wood_t", "#6B4A2E")
TUBE = mat("tube_t", "#8A8F99", rough=0.4)
MIRROR = mat("mirror_t", "#E8EEF4", rough=0.05, metal=1.0)
RAY = mat("ray_t", "#FFE07A", emit=4.0, alpha=0.7)
DOME = mat("dome_t", "#F2F3F5", rough=0.3)
DARKT = mat("dark_t", "#1E2126")
HILL = mat("hill_t", "#3E5A3A", noise=("#35502F", 3))
ROCKT = mat("rock_t", "#6E6A64", noise=("#5E5A54", 5))
SILVER = mat("silver_t", "#D5DAE0", rough=0.35, metal=0.2)
PANEL = mat("panel_t", "#3B6FD8", rough=0.3, metal=0.1, emit=0.15)
EARTH = mat("earth_t", "#2E6FB8", rough=0.5, emit=0.3)
LAND = mat("land_t", "#4E8C4A", rough=0.6, emit=0.2)
CLOUDT = mat("cloud_t", "#FFFFFF", emit=0.4)
WAVY = mat("wavy_t", "#9FB8E8", emit=0.6, alpha=0.25)
YEAR = mat("yr_tl", "#F2C14E", emit=1.2)
for _m in (YEAR, STAR, STARF, MOONM, JUP, JUPB, MOONS, REDF, BLUEF, RAY, WAVY):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def sky(n=160, faint=60, seed=1, dist=40, twinkle=False):
    night(strength=0.35, sun=0.9)
    rnd = random.Random(seed)
    out = []
    for i in range(n + faint):
        x = rnd.uniform(-30, 30)
        z = rnd.uniform(4, 40)
        s = ball(rnd.uniform(0.05, 0.12) if i < n else 0.03, (x, dist, z), STAR if i < n else STARF, seg=6)
        out.append(s)
        if twinkle and i < n:
            for f in range(1, N, 6):
                k = rnd.uniform(0.4, 1.6)
                key(s, "scale", f, (k, k, k))
                key(s, "location", f, (x + rnd.uniform(-0.15, 0.15), dist, z + rnd.uniform(-0.15, 0.15)))
    return out


def year(s, loc=(0, 10, 6.0), size=0.9):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def jupiter(loc, r=0.8, moons=True, f0=1):
    j = ball(r, loc, JUP, seg=24)
    for k, dz in enumerate((-0.35, 0.0, 0.3)):
        b = torus(r * math.sqrt(max(0.05, 1 - (dz / 1.0) ** 2)), 0.05 * r, (loc[0], loc[1], loc[2] + dz * r), JUPB, rot=(0, 0, 0))
    ms = []
    if moons:
        for k, dx in enumerate((-2.6, -1.6, 1.7, 2.9)):
            m = ball(0.12, (loc[0] + dx * r, loc[1], loc[2] + 0.05 * k), MOONS, seg=10)
            pop_in(m, f0 + k * 8, 6)
            ms.append(m)
    return j, ms


def shot_eye():
    m1, m2 = MARKS[1], MARKS[2]
    ground(m=HILL)
    sky()
    ball(1.6, (-8, 40, 22), MOONM, seg=24)
    # a tiny faint dot: Jupiter, too small to make out
    ball(0.1, (6, 40, 18), JUP, seg=8)
    p = person(0, 0, 0, s=1.6, shirt=mat("gazer_t", "#C8553D"))
    p.rotation_euler = (math.radians(-12), 0, 0)
    for k, x in enumerate((-2.0, 2.4)):
        person(x, 1.5, 0, s=1.3, shirt=mat("g%d" % k, ("#3A6EA5", "#4E8C5A")[k]))
    camera((0.5, -6.0, 1.2), (0.0, 20, 9.0), lens=24, moves=[(m2 / N, (0.5, -5.0, 1.3), (1.0, 20, 9.5)), (1.0, (1.0, -4.0, 1.4), (3.0, 20, 11.0))])


def shot_galileo():
    ground(m=HILL)
    sky(seed=2)
    # telescope on a tripod
    for a in (0, 120, 240):
        r = math.radians(a)
        box((0.04, 0.04, 1.5), (0.25 * math.cos(r), 0.25 * math.sin(r), 0.7), WOODT, rot=(0.25 * math.sin(r), -0.25 * math.cos(r), 0))
    tube = cyl(0.07, 1.6, (0.0, 0.5, 1.9), mat("leather_t", "#7A4E2D"), rot=(math.radians(-55), 0, 0), verts=14, r2=0.09)
    cyl(0.1, 0.06, (0.0, 1.15, 2.37), BRASS, rot=(math.radians(-55), 0, 0), verts=14)
    p = person(-0.6, -0.6, 0, s=1.6, shirt=mat("gal_t", "#5A2E22"))
    # Jupiter and its four moons appear, with coloured fringes
    jl = (2.0, 30, 22)
    j, ms = jupiter(jl, r=1.4, f0=30)
    fr = int(N * 0.55)
    for k, (m, d) in enumerate(((REDF, 0.25), (BLUEF, -0.25))):
        g = ball(1.55, (jl[0] + d, jl[1] + 0.5, jl[2]), m, seg=20)
        pop_in(g, fr + k * 6, 10)
    year("1609", (-2.5, 20, 14), size=1.2)
    camera((1.5, -4.5, 1.4), (0.8, 20, 11.0), lens=24, moves=[(1.0, (1.3, -3.8, 1.5), (1.4, 20, 12.0))])


def shot_newton():
    ground(m=mat("floor_t", "#5A4636"))
    box((30, 0.3, 20), (0, 4.0, 10), mat("wall_t", "#3A3550"))
    night(strength=0.4, sun=1.2)
    box((1.6, 1.0, 0.8), (0, 0.6, 0.4), WOODT)
    # short fat tube, cut open so we see the mirror at the bottom
    t = cyl(0.35, 1.3, (0, 0.6, 1.45), TUBE, verts=24)
    cutter = box((1.0, 0.6, 1.5), (0, 0.3, 1.45), None)
    cut(t, cutter)
    m = cyl(0.3, 0.06, (0, 0.6, 0.86), MIRROR, verts=24)
    box((0.12, 0.12, 0.02), (0, 0.6, 1.85), MIRROR, rot=(0, math.radians(45), 0))
    cyl(0.06, 0.25, (0.45, 0.6, 1.85), BRASS, rot=(0, math.radians(90), 0), verts=10)
    point_light((0.8, -1.2, 2.6), 120, color=(1.0, 0.8, 0.6), radius=0.3, flicker=False)
    # light rays come in, bounce off the mirror up to the small flat mirror and out the side
    for k, x in enumerate((-0.2, 0.0, 0.2)):
        for seg, (a, b) in enumerate((((x, 0.6, 2.8), (x, 0.6, 0.9)), ((x, 0.6, 0.9), (0, 0.6, 1.85)), ((0, 0.6, 1.85), (0.7, 0.6, 1.85)))):
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2)
            L = math.dist(a, b)
            r = box((0.02, 0.02, L), mid, RAY)
            dx, dy, dz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
            r.rotation_euler = (math.atan2(-dy, dz) if abs(dy) > 1e-6 else 0, math.atan2(dx, math.hypot(dy, dz)), 0)
            pop_in(r, 15 + k * 4 + seg * 12, 6)
    # but only a few rays: dim star
    for i in range(30):
        s = ball(0.04, (random.Random(i).uniform(-3, 3), 3.8, random.Random(i + 50).uniform(2, 5)), STARF, seg=6)
    p = person(-1.3, 0.6, 0, s=1.6, shirt=mat("newt_t", "#7A2E22"))
    camera((0.6, -3.6, 2.0), (0.0, 0.6, 1.0), lens=30, moves=[(1.0, (0.3, -3.2, 2.0), (0.0, 0.6, 1.05))])


def shot_dome():
    ground(m=ROCKT)
    mt = ball(12, (0, 8, -9), ROCKT, seg=20)
    mt.scale = (1.4, 1.0, 1.0)
    sky(seed=3, twinkle=True)
    # observatory: drum + dome with a slit
    cyl(1.6, 1.6, (0, 4, 3.6), DOME, verts=32)
    d = ball(1.65, (0, 4, 4.4), DOME, seg=32)
    c = box((4, 4, 2), (0, 4, 3.4), None)
    cut(d, c)
    slit = box((0.5, 3.6, 1.0), (0, 3.0, 5.4), DARKT, rot=(math.radians(-35), 0, 0))
    key(slit, "scale", 1, (0.5, 3.6, 0.01))
    key(slit, "scale", 30, (0.5, 3.6, 1.0))
    for k in range(6):
        w = box((8, 0.02, 0.4), (0, 20, 7 + k * 1.6), WAVY)
        for f in range(1, N, 20):
            key(w, "location", f, (random.Random(k * 31 + f).uniform(-1.0, 1.0), 20, 7 + k * 1.6 + random.Random(k + f).uniform(-0.4, 0.4)))
    camera((3.0, -6.0, 3.0), (0.5, 10, 5.5), lens=26, moves=[(1.0, (2.0, -5.0, 3.2), (0.3, 10, 6.0))])


def shot_space():
    m1 = MARKS[1]
    night(strength=0.15, top="#05070F", bottom="#0A0F1F", sun=2.0)
    rnd = random.Random(5)
    for i in range(200):
        a = rnd.uniform(0, math.tau)
        b = rnd.uniform(-0.2, 1.2)
        ball(rnd.uniform(0.04, 0.1), (40 * math.cos(a), 40 * math.sin(a) + 20, 40 * math.sin(b)), STAR, seg=6)
    e = ball(18, (0, 10, -27), EARTH, seg=48)
    for i in range(14):
        a = rnd.uniform(0, math.tau)
        bl = ball(rnd.uniform(2, 4), (18 * math.cos(a) * 0.7, 10 + 18 * math.sin(a) * 0.7, -27 + 13), LAND, seg=12, squash=0.4)
    spin(e, 2, 0.1)
    h = root((0, 0, 0))
    body = cyl(0.5, 2.4, (0, 0, 0), SILVER, rot=(0, math.radians(90), 0), verts=24)
    cap = cyl(0.52, 0.2, (1.25, 0, 0), DARKT, rot=(0, math.radians(90), 0), verts=24)
    p1 = box((1.6, 0.04, 0.8), (0, -1.0, 0), PANEL)
    p2 = box((1.6, 0.04, 0.8), (0, 1.0, 0), PANEL)
    bar = box((0.05, 2.0, 0.05), (0, 0, 0), SILVER)
    for o in (body, cap, p1, p2, bar):
        o.parent = h
    key(h, "location", 1, (0, 0, 0))
    key(h, "location", N, (0.4, 0, 0.2))
    key(h, "rotation_euler", 1, (0, 0, math.radians(-10)))
    key(h, "rotation_euler", N, (0, math.radians(-6), math.radians(8)))
    point_light((2.0, -3.0, 2.0), 300, color=(1.0, 0.95, 0.9), radius=0.5, flicker=False)
    year("1990", (0, 6, 2.6), size=0.6)
    camera((3.0, -6.5, 0.6), (0.2, 0, -1.4), lens=30, moves=[(1.0, (2.2, -6.0, 0.8), (0.2, 0, -1.3))])
