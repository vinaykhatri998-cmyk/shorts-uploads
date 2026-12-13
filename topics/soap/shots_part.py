# ---------------------------------------------------------------- soap shots
DESKM = mat("desk_s", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_s", "#E7D9C2")
TILE = mat("tile_s", "#BFD6E0", noise=("#A9C4D0", 6))
CLAYS = mat("clay_s", "#A85E3A", noise=("#8E4E30", 6))
GREASE = mat("grease_s", "#8A7A4A", rough=0.4)
BUBBLE = mat("bubble_s", "#F4F6F8", rough=0.2, alpha=0.7)
STINK = mat("stink_s", "#9BE36A", alpha=0.55, emit=0.8)
OLIVEO = mat("olive_s", "#C9B13A", rough=0.15, alpha=0.85)
OLIVEB = mat("oliveb_s", "#B8B468", rough=0.5)
JAR = mat("jar_s", "#C9895A", noise=("#B0744A", 6))
GOLDS = mat("gold_s", "#E2B33C", rough=0.3, metal=0.9)
SKINS = mat("skin_s", "#E0A982")
BELTS = mat("belt_s", "#7A7F87", rough=0.5)
PINK = mat("pink_s", "#F2A7B8", rough=0.4)
WHITES = mat("white_s", "#F4F4F2", rough=0.3)
BLUES = mat("blue_s", "#5CA8E0", rough=0.2, alpha=0.8)
SLIME = mat("slime_s", "#B7C98A", rough=0.1, alpha=0.75)
GERM = mat("germ_s", "#7BE36A", emit=1.5)
FOAMS = mat("foam_s", "#FFFFFF", rough=0.6)
YEAR = mat("yr_sn", "#F2C14E", emit=1.2)
for _m in (YEAR, STINK, GERM):
    _m.shadow_method = "NONE"
BARS = [PINK, WHITES, mat("green_s", "#9BD88A", rough=0.4), mat("yel_s", "#F2D27A", rough=0.4)]


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def desk(wall=WALLM, top=DESKM):
    box((12, 6, 1), (0, 0, -0.5), top)
    box((30, 0.3, 20), (0, 2.6, 10), wall)


def cam(dx=0.15):
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=28, moves=[(1.0, (dx, -2.3, 1.6), (dx * 0.5, 0.3, -0.03))])


def bar(loc, m, s=1.0, rot=0.0):
    return box((0.42 * s, 0.26 * s, 0.13 * s), loc, m, bevel=0.04 * s, rot=(0, 0, rot))


def shot_pot():
    m1, m2 = MARKS[1], MARKS[2]
    ground(m=SAND)
    # clay pot on a fire, stirred
    pot = cyl(0.7, 0.9, (0, 0.5, 0.75), CLAYS, verts=20, r2=0.55)
    inner = cyl(0.6, 0.9, (0, 0.5, 0.95), None, verts=20, r2=0.5)
    cut(pot, inner)
    cyl(0.58, 0.04, (0, 0.5, 1.05), GREASE, verts=20)
    for i, (x, y) in enumerate(((-0.4, 0.2), (0.4, 0.2), (0, 0.85), (-0.35, 0.8), (0.35, 0.8))):
        cyl(0.08, 0.7, (x, y, 0.15), mat("logs_s", "#6B4A2E"), rot=(math.radians(80), 0, i), verts=6)
    flame((0, 0.5, 0.15), s=1.2, seed=1)
    flame((0.25, 0.4, 0.1), s=0.8, seed=2)
    rnd = random.Random(3)
    for i in range(40):
        f = 4 + i * 10
        if f > N - 10:
            break
        b = ball(rnd.uniform(0.05, 0.1), (rnd.uniform(-0.35, 0.35), 0.5 + rnd.uniform(-0.3, 0.3), 1.07), BUBBLE, seg=8)
        pop_in(b, f, 5)
        pop_out(b, f + 12, 3)
    # stink wisps rise once the voice explains the smell
    for i in range(14):
        f = m2 + 20 + i * 9
        if f > N - 20:
            break
        w = ball(0.14, (rnd.uniform(-0.3, 0.3), 0.5, 1.15), STINK, seg=8)
        key(w, "location", f, tuple(w.location))
        key(w, "location", f + 40, (w.location.x + rnd.uniform(-0.5, 0.5), 0.5, 2.6))
        key(w, "scale", f + 40, (2.4, 2.4, 2.4))
        pop_in(w, f, 4)
        pop_out(w, f + 38, 3)
    p = person(-1.3, 0.5, 0, s=1.6, shirt=mat("cook_s", "#C8553D"))
    stick = cyl(0.03, 1.4, (-0.55, 0.5, 1.4), mat("stick_s", "#9B6B3D"), rot=(0, math.radians(40), 0), verts=6)
    for f in range(1, N, 30):
        key(stick, "rotation_euler", f, (math.radians(10), math.radians(40), 0))
        key(stick, "rotation_euler", f + 15, (math.radians(-10), math.radians(40), 0))
    camera((0.6, -4.2, 2.6), (-0.1, 0.5, 0.55), lens=30, moves=[(1.0, (0.4, -3.6, 2.4), (-0.1, 0.5, 0.6))])


def shot_olive():
    desk()
    # olive oil pours into a wooden mould; bars appear one by one
    jar = cyl(0.25, 0.6, (-1.0, 0.6, 0.3), JAR, verts=16, r2=0.15)
    for k in range(4):
        b = ball(0.07, (-1.2 + k * 0.1, 1.1, 0.06), mat("olv_s", "#4E6B2A"), seg=8, squash=1.3)
    box((1.6, 0.6, 0.12), (0.2, 0.3, 0.06), DESKM)
    stream_m = OLIVEO
    s = cyl(0.03, 0.5, (-0.45, 0.3, 0.45), stream_m, verts=8)
    key(s, "scale", 1, (0, 0, 0))
    key(s, "scale", 8, (1, 1, 1))
    key(s, "location", 8, (-0.45, 0.3, 0.45))
    key(s, "location", 120, (0.85, 0.3, 0.45))
    key(s, "scale", 120, (1, 1, 1))
    key(s, "scale", 126, (0, 0, 0))
    for k in range(4):
        b = bar((-0.4 + k * 0.4, 0.3, 0.14), OLIVEB)
        pop_in(b, 20 + k * 28, 8)
    # a hand stamps each bar, slowly
    hand = box((0.3, 0.2, 0.12), (-0.4, 0.3, 0.6), SKINS, bevel=0.04)
    for k in range(4):
        f = 140 + k * 26
        if f > N - 10:
            break
        key(hand, "location", f, (-0.4 + k * 0.4, 0.3, 0.6))
        key(hand, "location", f + 8, (-0.4 + k * 0.4, 0.3, 0.28))
        key(hand, "location", f + 16, (-0.4 + k * 0.4, 0.3, 0.6))
    # gold coins: a luxury
    for i in range(8):
        c = cyl(0.12, 0.035, (0.95, -0.25, 0.02 + i * 0.04), GOLDS, verts=14)
        pop_in(c, 150 + i * 8, 3)
    cam()


def shot_factory():
    ground(m=mat("floor_s", "#8E8A82", noise=("#77736B", 6)))
    box((60, 0.3, 30), (0, 4.0, 15), mat("factory_s", "#C9B9A0"))
    box((60, 1.2, 0.5), (0, 0, 0.25), BELTS)
    for x in range(-30, 31, 1):
        box((0.06, 1.22, 0.52), (x, 0, 0.26), mat("beltl_s", "#5C6066"))
    rnd = random.Random(4)
    for k in range(40):
        b = bar((0, 0, 0), BARS[k % 4], s=1.4)
        x0 = -12 + k * 0.7
        key(b, "location", 1, (x0, rnd.uniform(-0.2, 0.2), 0.6))
        key(b, "location", N, (x0 + 0.05 * N, rnd.uniform(-0.2, 0.2), 0.6))
        linear(b)
    # a big pile of finished bars
    for i in range(30):
        b = bar((rnd.uniform(1.4, 2.6), rnd.uniform(-1.4, -0.9), 0.1 + (i // 10) * 0.18), BARS[i % 4], s=1.2, rot=rnd.uniform(0, 3))
        pop_in(b, 10 + i * 6, 4)
    # a stamping press
    box((0.2, 0.4, 2.0), (-0.8, 0.9, 1.0), mat("press_s", "#3A3C40", metal=0.6))
    box((1.0, 0.8, 0.2), (-0.4, 0.4, 1.9), mat("press_s", "#3A3C40", metal=0.6))
    ram = box((0.5, 0.5, 0.4), (-0.4, 0, 1.3), mat("ram_s", "#7A7F87", metal=0.8))
    for f in range(1, N, 14):
        key(ram, "location", f, (-0.4, 0, 1.3))
        key(ram, "location", f + 5, (-0.4, 0, 0.95))
        key(ram, "location", f + 10, (-0.4, 0, 1.3))
    camera((0.9, -4.2, 2.4), (0.7, 0, -0.25), lens=30, moves=[(1.0, (1.3, -3.9, 2.3), (1.0, 0, -0.2))])


def shot_liquid():
    desk(wall=TILE, top=mat("counter_s", "#5E6E78", noise=("#53626B", 5)))
    # the soggy old dish on the left
    dish = cyl(0.4, 0.06, (-0.8, 0.35, 0.03), WHITES, verts=20)
    cyl(0.33, 0.01, (-0.8, 0.35, 0.065), SLIME, verts=20)
    b = bar((-0.8, 0.35, 0.12), PINK)
    b.scale = (b.scale[0], b.scale[1], b.scale[2] * 0.7)
    for i in range(5):
        d = ball(0.04, (-0.8 + random.Random(i).uniform(-0.25, 0.25), 0.1 + random.Random(i + 5).uniform(-0.15, 0.1), 0.07), SLIME, seg=6, squash=0.6)
    # pump bottle on the right
    bt = cyl(0.22, 0.6, (0.7, 0.45, 0.3), BLUES, verts=18)
    cyl(0.06, 0.2, (0.7, 0.45, 0.7), WHITES, verts=10)
    head = box((0.12, 0.3, 0.06), (0.7, 0.33, 0.82), WHITES)
    pump = 40
    key(head, "location", pump, (0.7, 0.33, 0.82))
    key(head, "location", pump + 5, (0.7, 0.33, 0.76))
    key(head, "location", pump + 12, (0.7, 0.33, 0.82))
    hand = box((0.4, 0.28, 0.1), (0.7, 0.05, 0.35), SKINS, bevel=0.05)
    pop_in(hand, 20, 8)
    for i in range(4):
        dr = ball(0.06, (0.7, 0.2, 0.7), FOAMS, seg=8)
        f = pump + 4 + i * 2
        pop_in(dr, f, 2)
        key(dr, "location", f, (0.7, 0.2, 0.7))
        key(dr, "location", f + 6, (0.7 + (i - 1.5) * 0.05, 0.05, 0.42))
    yr = text3d("1865", (0.0, 2.3, 1.25), size=0.32, m=YEAR)
    pop_in(yr, 8, 8)
    cam()


def shot_hands():
    m1 = MARKS[1]
    desk(wall=TILE, top=mat("counter_s", "#5E6E78", noise=("#53626B", 5)))
    h1 = box((0.45, 0.3, 0.12), (-0.15, 0.3, 0.35), SKINS, bevel=0.05)
    h2 = box((0.45, 0.3, 0.12), (0.15, 0.3, 0.5), SKINS, bevel=0.05)
    for f in range(1, N, 12):
        key(h1, "location", f, (-0.2, 0.3, 0.35))
        key(h1, "location", f + 6, (0.1, 0.32, 0.35))
        key(h2, "location", f, (0.2, 0.28, 0.5))
        key(h2, "location", f + 6, (-0.1, 0.3, 0.5))
    rnd = random.Random(7)
    # germs on the hands get scrubbed off and pop
    for i in range(12):
        g = ball(0.05, (rnd.uniform(-0.3, 0.3), 0.15, rnd.uniform(0.32, 0.55)), GERM, seg=8)
        pop_out(g, 20 + i * 7, 4)
    for i in range(24):
        fm = ball(rnd.uniform(0.05, 0.1), (rnd.uniform(-0.4, 0.4), rnd.uniform(0.15, 0.45), rnd.uniform(0.3, 0.6)), FOAMS, seg=8)
        pop_in(fm, 6 + i * 4, 5)
    # running water from a tap
    box((0.12, 0.6, 0.12), (0, 0.9, 1.3), mat("chrome_s", "#D0D4D8", metal=1.0, rough=0.2))
    cyl(0.04, 0.9, (0, 0.62, 0.85), BLUES, verts=8)
    t = text3d("20", (0.75, 2.3, 1.1), size=0.5, m=YEAR)
    pop_in(t, 8, 8)
    camera((0.0, -2.2, 1.6), (0.0, 0.3, 0.12), lens=36, moves=[(1.0, (0.1, -2.0, 1.5), (0.0, 0.3, 0.14))])
