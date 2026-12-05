# ---------------------------------------------------------------- oven shots
BREAD = mat("bread", "#D9A45A", noise=("#C08A40", 5))
CHAR = mat("char", "#2A1A10")
RAWM = mat("rawm", "#E07A7A")
BRICK = mat("brick", "#A4532A", noise=("#8A4220", 6))
CASTI = mat("casti_o", "#2E3035", rough=0.55, metal=0.6)
ENAMEL = mat("enamel", "#F2EFE8", rough=0.25)
GLASSD = mat("glassd", "#3A3A3A", rough=0.05, alpha=0.3)
GASFL = mat("gasfl", "#4DA3FF", emit=8.0)
WAVE = mat("wave", "#7FE3FF", emit=3.0, alpha=0.6)
STEAMM = mat("steam_o", "#F4F4F4", alpha=0.5)
KITCH = mat("kitch", "#E7D9C2")
COUNTER = mat("counter", "#9B7A55", noise=("#86663F", 6))
DIAL = mat("dial", "#C8302C")
YEAR = mat("yr_ov", "#F2C14E", emit=1.2)
for _m in (YEAR, WAVE, STEAMM, GASFL):
    _m.shadow_method = "NONE"


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def frame_door(w, h, loc, m):
    x, y, z = loc
    box((w, 0.05, 0.06), (x, y, z + h / 2), m)
    box((w, 0.05, 0.06), (x, y, z - h / 2), m)
    box((0.06, 0.05, h), (x - w / 2, y, z), m)
    box((0.06, 0.05, h), (x + w / 2, y, z), m)


def kitchen():
    box((400, 400, 0.02), (0, 0, -0.01), mat("kfloor", "#B08A63", noise=("#9A7652", 5)))
    box((40, 0.3, 14), (0, 2.4, 7), KITCH)


def shot_fire():
    m2 = MARKS[2]
    ground()
    for k in range(6):
        a = math.tau * k / 6
        cyl(0.07, 1.0, (0.25 * math.cos(a), 0.25 * math.sin(a), 0.12), LOG, rot=(0, math.radians(80), a), verts=8)
    for k in range(8):
        a = math.tau * k / 8
        ball(0.16, (0.75 * math.cos(a), 0.75 * math.sin(a), 0.08), STONE, seg=8, squash=0.6)
    for i, (x, y) in enumerate([(0, 0), (0.15, 0.1), (-0.12, 0.08), (0.05, -0.12)]):
        flame((x, y, 0.15), s=0.9 + 0.2 * (i % 2), seed=i)
    point_light((0, -0.6, 0.5), 50, seed=1)
    # meat on a stick: outside chars, cut open later shows raw inside
    beam((-1.0, 0, 1.3), (1.0, 0, 1.3), 0.03, WOOD)
    for x in (-1.0, 1.0):
        beam((x, 0, 0), (x, 0, 1.35), 0.04, WOOD)
    meat = ball(0.32, (0, 0, 1.3), BREAD, seg=14, squash=0.8)
    burnt = ball(0.33, (0, 0, 1.3), CHAR, seg=14, squash=0.8)
    show_at(burnt, m2 + 20)
    inner = cyl(0.22, 0.02, (0, -0.31, 1.3), RAWM, rot=(math.radians(90), 0, 0), verts=20)
    show_at(inner, m2 + 80)
    rnd = random.Random(1)
    for i in range(14):
        stream([(rnd.uniform(-0.2, 0.2), 0, 1.3), (rnd.uniform(-0.4, 0.4), 0.3, 2.4), (rnd.uniform(-0.6, 0.6), 0.6, 3.4)], 1, SMOKE,
               t0=10 + i * 22, every=22, travel=50, r=0.12)
    camera((0.6, -3.6, 1.7), (0, 0, 0.95), lens=30, moves=[(m2 / N, (0.4, -3.0, 1.6), (0, 0, 1.0)), (1.0, (0.2, -2.4, 1.5), (0, 0, 1.15))])


def shot_clay():
    ground()
    # beehive oven: dome with an arched opening toward the camera
    box((2.8, 2.8, 0.4), (0, 0.6, 0.2), BRICK)
    dome = ball(1.2, (0, 0.6, 0.4), CLAY, seg=24)
    arch = cyl(0.42, 0.1, (0, -0.55, 0.75), BLACK, rot=(math.radians(90), 0, 0), verts=24)
    box((0.84, 0.1, 0.35), (0, -0.55, 0.58), BLACK)
    glow = ball(0.35, (0, -0.2, 0.75), FLAME, seg=10)
    point_light((0, -0.3, 0.8), 60, seed=2)
    loaf = ball(0.22, (0, -0.62, 0.55), RAWM, seg=12, squash=0.6)
    done = ball(0.23, (0, -0.62, 0.55), BREAD, seg=12, squash=0.6)
    show_at(done, int(N * 0.45))
    # clock face showing hours pass
    cyl(0.35, 0.05, (-1.1, -0.6, 2.1), PORCELAIN, rot=(math.radians(90), 0, 0), verts=32)
    bpy.ops.object.empty_add(location=(-1.1, -0.65, 2.1))
    hand = bpy.context.object
    h = box((0.03, 0.02, 0.28), (0, 0, 0.12), BLACK)
    h.parent = hand
    spin(hand, 1, -4.0, f0=int(N * 0.55))
    camera((0.5, -4.6, 1.6), (-0.2, 0.2, 1.1), lens=30, moves=[(1.0, (0.3, -4.0, 1.5), (-0.2, 0.2, 1.1))])


def shot_stove():
    kitchen()
    box((1.8, 1.0, 1.0), (0, 1.6, 0.6), CASTI, bevel=0.04)
    for x in (-0.6, 0.6):
        for y in (1.3, 1.9):
            cyl(0.07, 0.12, (x * 1.3, y, 0.06), CASTI, verts=8)
    door = box((0.6, 0.05, 0.45), (-0.4, 1.08, 0.6), CASTI)
    box((0.6, 0.02, 0.45), (-0.4, 1.06, 0.6), FLAME)
    point_light((-0.4, 0.8, 0.6), 40, seed=3)
    cyl(0.14, 6.0, (0.6, 1.8, 4.1), CASTI, verts=16)
    for i in range(12):
        stream([(0.6, 1.8, 7.0), (0.7, 1.9, 8.5)], 1, SMOKE, t0=5 + i * 18, every=18, travel=30, r=0.12)
    cyl(0.3, 0.35, (0.4, 1.6, 1.28), mat("pot", "#5A5E66", metal=0.6, rough=0.4), verts=20)
    # someone keeps throwing wood in
    p = person(-1.5, 0.3, 0, s=1.3, shirt=mat("cook", "#3A6EA5"))
    for i, f in enumerate(range(int(N * 0.5), N - 10, 30)):
        l = cyl(0.06, 0.5, (-1.3, 0.4, 0.6), LOG, rot=(0, math.radians(90), 0), verts=8)
        pop_in(l, f, 3)
        key(l, "location", f, (-1.3, 0.4, 0.6))
        key(l, "location", f + 12, (-0.4, 1.1, 0.6))
        pop_out(l, f + 14, 3)
    yr = text3d("1800s", (0, 1.0, 2.4), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    camera((1.6, -3.6, 2.0), (0, 1.0, 1.1), lens=28, moves=[(1.0, (1.0, -3.2, 1.9), (-0.2, 1.0, 1.1))])


def shot_gas():
    kitchen()
    ov = box((1.6, 1.2, 1.7), (0, 1.6, 0.85), ENAMEL)
    cut(ov, box((1.2, 1.0, 0.8), (0, 1.4, 0.7)))
    frame_door(1.2, 0.8, (0, 0.99, 0.7), BLACK)
    box((1.3, 1.1, 0.02), (0, 1.6, 0.3), BLACK)
    box((1.6, 0.25, 0.3), (0, 1.1, 1.85), ENAMEL)
    bpy.ops.object.empty_add(location=(0.5, 0.95, 1.85))
    knob = bpy.context.object
    k = cyl(0.08, 0.08, (0, 0, 0), BLACK, rot=(math.radians(90), 0, 0), verts=16)
    mk = box((0.02, 0.02, 0.06), (0, -0.05, 0.04), DIAL)
    for o in (k, mk):
        o.parent = knob
    key(knob, "rotation_euler", 10, (0, 0, 0))
    key(knob, "rotation_euler", 30, (0, math.radians(-120), 0))
    for k2 in range(10):
        f = cyl(0.03, 0.08, (-0.45 + k2 * 0.1, 1.2, 0.38), GASFL, r2=0.0, verts=8)
        show_at(f, 34)
    cake = cyl(0.3, 0.2, (0, 1.4, 0.75), RAWM, verts=20)
    box((1.3, 0.05, 1.0), (0, 2.15, 0.85), mat("ovback", "#FFB45A", emit=1.2))
    # heat creeps in slowly from the outside edge
    for i, r in enumerate((0.31, 0.27, 0.22, 0.16)):
        c = cyl(r, 0.205 + i * 0.002, (0, 1.4, 0.75), BREAD, verts=20)
        show_at(c, 60 + i * 40)
    camera((0.6, -2.6, 1.6), (0, 1.2, 1.0), lens=30, moves=[(1.0, (0.3, -2.2, 1.4), (0, 1.2, 0.9))])


def shot_micro():
    m1 = MARKS[1]
    kitchen()
    box((4, 1.2, 0.9), (0, 1.8, 0.45), COUNTER)
    mw = box((1.6, 1.0, 0.9), (0, 1.8, 1.35), ENAMEL)
    cut(mw, box((1.0, 0.95, 0.6), (-0.2, 1.65, 1.35)))
    frame_door(1.0, 0.6, (-0.2, 1.28, 1.35), BLACK)
    box((1.0, 0.9, 0.02), (-0.2, 1.8, 1.06), mat('mfloor', '#DDD8CC'))
    box((0.3, 0.04, 0.6), (0.58, 1.28, 1.35), mat("panel_m", "#2A2E35"))
    disp = box((0.22, 0.02, 0.1), (0.58, 1.25, 1.55), mat("disp", "#9BE36A", emit=2.0))
    bowl = cyl(0.2, 0.12, (-0.2, 1.7, 1.13), PORCELAIN, verts=20, r2=0.14)
    soup = cyl(0.17, 0.02, (-0.2, 1.7, 1.19), mat('soup', '#E0A040'), verts=20)
    spin(bowl, 2, 3.0)
    box((1.0, 0.05, 0.7), (-0.2, 2.28, 1.35), mat("mback", "#FFE9A8", emit=1.5))
    # waves pass straight into the food
    for i in range(14):
        w = torus(0.05, 0.015, (-0.2, 1.7, 1.25), WAVE, rot=(0, 0, 0))
        s = 20 + i * 14
        key(w, "scale", 1, (0, 0, 0))
        key(w, "scale", s - 1, (0, 0, 0))
        key(w, "scale", s, (1, 1, 1))
        key(w, "scale", s + 14, (5, 5, 1))
        key(w, "scale", s + 15, (0, 0, 0))
    for i in range(8):
        stream([(-0.2 + 0.05 * i - 0.2, 1.7, 1.2), (-0.2 + 0.05 * i - 0.2, 1.6, 1.55)], 1, STEAMM, t0=110 + i * 16, every=16, travel=24, r=0.05)
    yr = text3d("1945", (0, 1.3, 2.3), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.4, -1.6, 1.6), (-0.1, 1.5, 1.3), lens=30, moves=[(m1 / N, (0.2, -1.2, 1.55), (-0.1, 1.5, 1.3)), (1.0, (0.4, -1.8, 1.8), (0, 1.5, 1.4))])
