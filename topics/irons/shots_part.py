# ---------------------------------------------------------------- iron shots
DESKM = mat("desk_i", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_i", "#E7D9C2")
CAVE = mat("cave_i", "#7A6A58", noise=("#665846", 5))
SHIRT = mat("shirt_i", "#F2F2EE", noise=("#E2E2DC", 10))
SHIRTB = mat("shirtb_i", "#BFD9F2", noise=("#AFCBE6", 10))
WRINK = mat("wrink_i", "#D8D8D0")
WRINKB = mat("wrinkb_i", "#A7C4E0")
STONE = mat("stone_i", "#8E8A82", rough=0.6)
CASTI = mat("casti_i", "#2B2E34", rough=0.5)
SOOT = mat("soot_i", "#2A2A2A", rough=0.9)
STOVE = mat("stove_i", "#1E2126", rough=0.4)
CHROMEI = mat("chrome_i", "#D8DCE0", rough=0.15, metal=1.0)
BLACKI = mat("black_i", "#1E2126", rough=0.4)
WOODI = mat("wood_i", "#6B4A2E")
SCORCH = mat("scorch_i", "#6B3E1E", rough=0.9)
MODERN = mat("modern_i", "#3B82F6", rough=0.3)
WHITEI = mat("white_i", "#F4F6F8", rough=0.3)
STEAM = mat("steam_i", "#FFFFFF", alpha=0.45, emit=0.4)
STEAM.shadow_method = "NONE"
SMOKE = mat("smoke_i", "#777777", alpha=0.35)
SMOKE.shadow_method = "NONE"
SKINI = mat("skin_i", "#E0A982")
YEAR = mat("yr_i", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def year(s, loc=(0.0, 1.6, 0.9), size=0.25):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def heat(m, frames_vals, color=None):
    p = m.node_tree.nodes["Principled BSDF"]
    if color:
        p.inputs["Emission Color"].default_value = lin(color)
    inp = p.inputs["Emission Strength"]
    for f, v in frames_vals:
        inp.default_value = v
        inp.keyframe_insert("default_value", frame=f)


def table(m=DESKM, wall=WALLM):
    box((12, 6, 1), (0, 0, -0.5), m)
    box((30, 0.3, 20), (0, 2.0, 10), wall)


def shirt(m, mw, y=0.45, seed=0, flat_from=None):
    box((0.8, 0.9, 0.01), (0, y, 0.005), m)
    for sx in (-1, 1):
        box((0.45, 0.25, 0.01), (sx * 0.5, y + 0.3, 0.005), m, rot=(0, 0, sx * -0.5))
    box((0.3, 0.08, 0.012), (0, y + 0.45, 0.008), m)
    rnd = random.Random(seed)
    wr = []
    for i in range(9):
        w = cyl(0.018, rnd.uniform(0.25, 0.5), (rnd.uniform(-0.2, 0.2), y - 0.35 + i * 0.085, 0.012), mw,
                rot=(0, math.radians(90), rnd.uniform(-0.4, 0.4)), verts=8)
        wr.append(w)
    return wr


def iron_shape(loc, body, handle, sole=None):
    R = empty(loc)
    s = cyl(0.16, 0.05, (0, 0, 0.025), sole or body, verts=3)
    s.scale = (1.6, 1.0, 1.0)
    s.parent = R
    b = cyl(0.13, 0.1, (0, 0, 0.09), body, verts=3)
    b.scale = (1.5, 1.0, 1.0)
    b.parent = R
    for x in (-0.08, 0.1):
        p = box((0.03, 0.03, 0.12), (x, 0, 0.18), handle)
        p.parent = R
    h = box((0.24, 0.04, 0.04), (0.01, 0, 0.25), handle, bevel=0.01)
    h.parent = R
    return R


def glide(R, wr, f0, f1, y=0.45, z=0.0, x0=-0.3, x1=0.3, period=40, flatten=True):
    f = f0
    k = 0
    while f < f1:
        key(R, "location", f, (x0 if k % 2 == 0 else x1, y + 0.08 * math.sin(k), z))
        f += period // 2
        k += 1
    if flatten:
        for i, w in enumerate(wr):
            ff = f0 + 10 + i * max(3, (f1 - f0 - 20) // len(wr))
            key(w, "scale", ff, tuple(w.scale))
            key(w, "scale", ff + 6, (w.scale[0], w.scale[1] * 0.05 + 0.0001, w.scale[2]))


def puffs(loc_fn, m, t0, t1, every=10, seed=0, rise=0.5, size=0.05):
    rnd = random.Random(seed)
    f = t0
    while f < t1 - 10:
        x, y, z = loc_fn(f)
        b = ball(size, (x + rnd.uniform(-0.05, 0.05), y, z), m, seg=8)
        pop_in(b, f, 5)
        key(b, "location", f, tuple(b.location))
        key(b, "location", f + 30, (b.location.x + rnd.uniform(-0.1, 0.1), b.location.y + 0.1, b.location.z + rise))
        key(b, "scale", f + 30, (3, 3, 3))
        pop_out(b, f + 30, 5)
        f += every


def shot_stone():
    m1, m2 = MARKS[1], MARKS[2]
    table(m=CAVE, wall=CAVE)
    wr = shirt(SHIRT, WRINK, seed=1)
    # fire on the right
    for k in range(6):
        a = k * math.tau / 6
        ball(0.07, (0.85 + 0.18 * math.cos(a), 0.95 + 0.18 * math.sin(a), 0.03), mat("ring%d" % k, "#77736C"), seg=6)
    flame((0.85, 0.95, 0.0), s=0.7)
    point_light((0.85, 0.9, 0.4), 8)
    st = ball(0.12, (0, 0, 0), STONE, seg=10, squash=0.5)
    R = empty((0.85, 0.95, 0.08))
    st.parent = R
    hand = box((0.22, 0.15, 0.1), (0, 0, 0.1), SKINI, bevel=0.04)
    hand.parent = R
    # press, cool, back to the fire, again
    cyc = [(20, 150), (190, 330), (370, N - 10)]
    vals = [(1, 2.5)]
    for a, b in cyc:
        key(R, "location", a - 18, (0.85, 0.95, 0.08))
        glide(R, [], a, b, z=0.06, period=36, flatten=False)
        key(R, "location", b + 18, (0.85, 0.95, 0.08))
        vals += [(a, 2.5), (b, 0.0), (b + 18, 0.0), (b + 34, 2.5)]
    heat(STONE, vals, color="#FF7A2F")
    for i, w in enumerate(wr):
        ff = 30 + i * 50
        key(w, "scale", ff, tuple(w.scale))
        key(w, "scale", ff + 8, (w.scale[0], w.scale[1] * 0.05 + 0.0001, w.scale[2]))
    camera((0.15, -0.75, 1.6), (0.15, 0.22, 0.0), lens=28, moves=[(1.0, (0.2, -0.7, 1.55), (0.2, 0.22, 0.0))])


def shot_sad():
    table()
    wr = shirt(SHIRT, WRINK, seed=2)
    box((0.6, 0.5, 0.25), (0.85, 1.05, 0.125), STOVE, bevel=0.02)
    hot = mat("hotplate_i", "#3A1A10", emit=0.0)
    box((0.5, 0.4, 0.01), (0.85, 1.05, 0.255), hot)
    heat(hot, [(1, 1.5)], color="#FF5A1F")
    spare = iron_shape((0.85, 1.05, 0.26), CASTI, CASTI)
    R = iron_shape((-0.3, 0.45, 0.0), CASTI, CASTI)
    glide(R, wr, 10, int(N * 0.45), period=34)
    fs = int(N * 0.45)
    key(R, "location", fs + 15, (0.85, 0.85, 0.26))
    key(spare, "location", fs + 15, (0.85, 1.05, 0.26))
    key(spare, "location", fs + 35, (0.0, 0.45, 0.0))
    glide(spare, [], fs + 40, N, period=34, flatten=False)
    rnd = random.Random(4)
    for k in range(10):
        sm = ball(0.05, (rnd.uniform(-0.3, 0.3), rnd.uniform(0.15, 0.8), 0.012), SOOT, seg=8, squash=0.08)
        pop_in(sm, fs + 45 + k * 9, 6, final=(rnd.uniform(1, 2.2), rnd.uniform(0.6, 1.2), 1))
    q = text3d("?", (0.35, 1.0, 0.45), size=0.25, m=YEAR)
    pop_in(q, int(N * 0.8), 8)
    camera((0.15, -0.75, 1.6), (0.15, 0.22, 0.0), lens=28, moves=[(1.0, (0.2, -0.7, 1.55), (0.2, 0.22, 0.0))])


def shot_electric():
    table()
    wr = shirt(SHIRT, WRINK, seed=3)
    sole = mat("sole_i", "#B8BCC2", rough=0.3, metal=0.8)
    R = iron_shape((-0.3, 0.45, 0.0), CHROMEI, WOODI, sole=sole)
    curve_tube([(0.0, 0.0, 0.25), (0.2, 0.3, 0.5), (0.6, 1.2, 0.4), (0.9, 1.85, 0.6)], 0.012, BLACKI) if False else None
    fs = int(N * 0.5)
    glide(R, wr, 10, fs, period=34)
    key(R, "location", fs, (0.0, 0.45, 0.0))
    key(R, "location", fs + 50, (0.0, 0.45, 0.0))
    key(R, "location", fs + 70, (0.45, 0.75, 0.15))
    heat(sole, [(1, 0.0), (fs - 20, 3.0)], color="#FF3B1F")
    sc = cyl(0.16, 0.004, (0.0, 0.45, 0.013), SCORCH, verts=3)
    sc.scale = (1.6, 1.0, 1.0)
    show_at(sc, fs + 62)
    puffs(lambda f: (0.12, 0.6, 0.1), SMOKE, fs + 20, N, every=12, seed=3, rise=0.6, size=0.035)
    year("1882", (0.15, 1.6, 0.9))
    camera((0.15, -0.75, 1.6), (0.15, 0.22, 0.0), lens=28, moves=[(1.0, (0.2, -0.7, 1.55), (0.2, 0.22, 0.0))])


def shot_steam():
    table()
    wr = shirt(SHIRTB, WRINKB, seed=5)
    R = iron_shape((-0.3, 0.45, 0.0), WHITEI, MODERN, sole=CHROMEI)
    dial = cyl(0.04, 0.02, (0, 0, 0.0), MODERN, verts=16)
    dial.parent = R
    dial.location = (-0.1, -0.06, 0.12)
    dial.rotation_euler = (math.radians(90), 0, 0)
    tick = box((0.008, 0.004, 0.035), (0, 0, 0), WHITEI)
    tick.parent = dial
    tick.location = (0, 0.012, 0.012)
    key(dial, "rotation_euler", 10, (math.radians(90), math.radians(-60), 0))
    key(dial, "rotation_euler", 40, (math.radians(90), math.radians(30), 0))
    glide(R, wr, 45, N, period=40)

    def at(f):
        loc = R.matrix_world.translation
        fc = R.animation_data.action.fcurves
        x = fc[0].evaluate(f)
        y = fc[1].evaluate(f)
        return (x + 0.1, y, 0.05)
    puffs(at, STEAM, 50, N, every=5, seed=6, rise=0.4, size=0.04)
    camera((0.15, -0.75, 1.6), (0.15, 0.22, 0.0), lens=28, moves=[(1.0, (0.2, -0.7, 1.55), (0.2, 0.22, 0.0))])
