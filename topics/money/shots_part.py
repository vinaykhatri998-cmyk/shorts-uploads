# ---------------------------------------------------------------- money shots
GOATM = mat("goat_m", "#EDE6DA")
GRAIN = mat("grain", "#E2C46A", noise=("#C8A850", 8))
SACK = mat("sack", "#B89C70", noise=("#A2865C", 8))
SHELL = mat("shell", "#F4EDE0", rough=0.3)
COINM = mat("coinm", "#E8C547", metal=0.9, rough=0.3)
SILVERM = mat("silverm", "#D8DCE0", metal=0.9, rough=0.25)
NOTE = mat("note", "#8FBF7A", rough=0.7)
NOTE_D = mat("note_d", "#5E8F4A")
CARDM = mat("cardm", "#2F7BE0", rough=0.3)
CHIP = mat("chip", "#E8C547", metal=0.8, rough=0.3)
BODYB = mat("bodyb_m", "#22252A", rough=0.4)
TERM = mat("term", "#3A3E45", rough=0.4)
OKM = mat("okm", "#3BE37A", emit=4.0)
WAVEM = mat("wavem", "#7FE3FF", emit=3.0, alpha=0.6)
BUBBLE = mat("bubble", "#FFFFFF", emit=0.6)
NOPE = mat("nope", "#FF4D4D", emit=4.0)
MARKET = mat("market", "#C8A860", noise=("#A88C48", 6))
DESK = mat("desk_m", "#9B7A55", noise=("#86663F", 6))
YEAR = mat("yr_mn", "#F2C14E", emit=1.2)
for _m in (YEAR, WAVEM):
    _m.shadow_method = "NONE"


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def goat(loc):
    bpy.ops.object.empty_add(location=loc)
    g = bpy.context.object
    parts = [box((0.9, 0.42, 0.42), (0, 0, 0.62), GOATM, bevel=0.05), ball(0.17, (0.55, 0, 0.85), GOATM, seg=10)]
    for lx in (-0.32, 0.32):
        for ly in (-0.14, 0.14):
            parts.append(cyl(0.05, 0.45, (lx, ly, 0.22), mat("gleg", "#8A7A68"), verts=8))
    for hy in (-0.07, 0.07):
        parts.append(cyl(0.025, 0.2, (0.6, hy, 1.02), BLACK, verts=6))
    for o in parts:
        o.parent = g
    return g


def sack(loc, s=1.0):
    x, y, z = loc
    b = ball(0.35 * s, (x, y, z + 0.3 * s), SACK, seg=12, squash=1.2)
    ball(0.25 * s, (x, y, z + 0.68 * s), GRAIN, seg=10, squash=0.5)
    return b


def bubble(loc, inner_fn, f):
    x, y, z = loc
    b = ball(0.45, (x, y + 0.2, z), BUBBLE, seg=14, squash=0.15)
    b.rotation_euler = (math.radians(90), 0, 0)
    pop_in(b, f, 6)
    for o in inner_fn((x, y - 0.0, z)):
        pop_in(o, f + 2, 6)


def shot_barter():
    m2 = MARKS[2]
    ground()
    box((2.2, 1.0, 0.8), (0, 0.6, 0.4), MARKET)
    a = person(-1.6, 0, 0, s=1.5, shirt=mat("ta", "#C8553D"))
    b = person(1.6, 0, 0, s=1.5, shirt=mat("tb", "#3A6EA5"))
    goat((-2.3, -0.3, 0))
    sack((2.3, -0.3, 0))
    sack((2.4, 0.4, 0), s=0.8)
    # person B wants shoes, not a goat
    def shoe(l):
        return [box((0.4, 0.2, 0.16), (l[0], l[1] - 0.05, l[2] - 0.05), mat("shoe_b", "#7A4A28"), bevel=0.04)]

    def goat_icon(l):
        return [box((0.36, 0.06, 0.2), (l[0], l[1] - 0.05, l[2]), GOATM)]
    bubble((-1.6, 0, 2.8), goat_icon, 20)
    bubble((1.6, 0, 2.8), shoe, m2 + 10)
    x = box((0.7, 0.05, 0.12), (1.6, -0.15, 2.8), NOPE, rot=(0, math.radians(45), 0))
    x2 = box((0.7, 0.05, 0.12), (1.6, -0.15, 2.8), NOPE, rot=(0, math.radians(-45), 0))
    pop_in(x, m2 + 70, 5)
    pop_in(x2, m2 + 70, 5)
    camera((0, -6.2, 2.0), (0, 0, 1.5), lens=21, moves=[(m2 / N, (0, -5.6, 2.0), (0, 0, 1.7)), (1.0, (0.4, -5.0, 2.1), (0.4, 0, 1.9))])


def shot_shells():
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_m", "#E7D9C2"))
    rnd = random.Random(3)
    shells = []
    for i in range(14):
        s = rnd.uniform(0.08, 0.22)
        sh = ball(s, (-1.0 + (i % 5) * 0.4 + rnd.uniform(-0.05, 0.05), -0.2 + (i // 5) * 0.4, s * 0.4), SHELL, seg=10, squash=0.5)
        pop_in(sh, 6 + i * 3, 5)
    # grain pile turns mouldy
    pile = ball(0.6, (1.4, 0.3, 0.0), GRAIN, seg=14, squash=0.5)
    for i in range(8):
        a = math.tau * i / 8
        m = ball(0.12, (1.4 + 0.35 * math.cos(a), 0.3 + 0.35 * math.sin(a), 0.2), mat("mould", "#5E7A3A"), seg=8, squash=0.5)
        pop_in(m, int(N * 0.55) + i * 6, 6)
    camera((0.2, -3.6, 1.8), (0.2, 0.2, 0.3), lens=30, moves=[(1.0, (0.2, -3.0, 1.6), (0.2, 0.2, 0.3))])


def shot_coins():
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_m2", "#E7D9C2"))
    # a stamp presses a coin
    bpy.ops.object.empty_add(location=(-0.8, 0.3, 1.6))
    st = bpy.context.object
    for o in (cyl(0.25, 0.9, (0, 0, 0.45), IRON, verts=16), cyl(0.18, 0.1, (0, 0, -0.05), IRON, verts=16)):
        o.parent = st
    for f in (10, 40, 70):
        key(st, "location", f, (-0.8, 0.3, 1.6))
        key(st, "location", f + 8, (-0.8, 0.3, 0.2))
        key(st, "location", f + 16, (-0.8, 0.3, 1.6))
    cyl(0.5, 0.1, (-0.8, 0.3, 0.05), IRON, verts=24)
    for k in range(3):
        c = cyl(0.17, 0.04, (-0.8, 0.3, 0.12), COINM, verts=24)
        show_at(c, 18 + k * 30)
        key(c, "location", 18 + k * 30, (-0.8, 0.3, 0.12))
        key(c, "location", 30 + k * 30, (0.2 + k * 0.4, -0.4, 0.02))
    yr = text3d("~600 BC", (0.2, 0.6, 2.0), size=0.3, m=YEAR)
    pop_in(yr, 8, 8)
    # then heavy sacks of coins pile up
    for i in range(4):
        s = ball(0.38, (0.6 + (i % 2) * 0.7, 0.8 + (i // 2) * 0.5, 0.0), SACK, seg=12, squash=1.1)
        pop_in(s, int(N * 0.55) + i * 8, 6)
        for j in range(5):
            c = cyl(0.12, 0.03, (0.6 + (i % 2) * 0.7 + 0.08 * (j - 2), 0.8 + (i // 2) * 0.5 - 0.3, 0.02 + j * 0.035), COINM, verts=16)
            pop_in(c, int(N * 0.55) + i * 8 + 3, 4)
    camera((0.0, -4.0, 1.9), (0.1, 0.3, 0.8), lens=30, moves=[(1.0, (0.2, -3.6, 1.8), (0.2, 0.3, 0.7))])


def shot_paper():
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_m3", "#E7D9C2"))
    # stack of notes fanning out
    for k in range(8):
        n = box((0.9, 0.45, 0.012), (0, 0.2, 0.02 + k * 0.015), NOTE, rot=(0, 0, math.radians(-20 + k * 6)))
        box((0.3, 0.02, 0.008), (0, 0, 0), NOTE_D).parent = n
        pop_in(n, 4 + k * 4, 5)
    # a hand snatches some away
    bpy.ops.object.empty_add(location=(2.5, 0.2, 0.6))
    hand = bpy.context.object
    for o in (box((0.4, 0.3, 0.12), (0, 0, 0), mat("glove", "#3A3A3E")), box((0.9, 0.45, 0.03), (-0.2, 0, -0.06), NOTE)):
        o.parent = hand
    f0 = int(N * 0.6)
    key(hand, "location", 1, (2.5, 0.2, 0.6))
    key(hand, "location", f0, (2.5, 0.2, 0.6))
    key(hand, "location", f0 + 15, (0.3, 0.2, 0.2))
    key(hand, "location", f0 + 35, (3.0, 0.4, 0.8))
    camera((0.2, -2.6, 1.6), (0.2, 0.2, 0.2), lens=30, moves=[(1.0, (0.2, -2.3, 1.5), (0.2, 0.2, 0.2))])


def shot_tap():
    m1 = MARKS[1]
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_m4", "#DCE6EA"))
    # payment terminal
    box((0.7, 0.5, 0.25), (0.6, 0.4, 0.13), TERM, bevel=0.04)
    box((0.6, 0.12, 0.9), (0.6, 0.6, 0.6), TERM, bevel=0.04, rot=(math.radians(-15), 0, 0))
    scr = box((0.5, 0.02, 0.35), (0.6, 0.48, 0.78), mat("tscr", "#1E2A44", emit=0.5), rot=(math.radians(-15), 0, 0))
    ok = box((0.5, 0.025, 0.35), (0.6, 0.47, 0.78), OKM, rot=(math.radians(-15), 0, 0))
    # card taps first, then a phone
    bpy.ops.object.empty_add(location=(-1.0, -0.3, 1.0))
    card = bpy.context.object
    for o in (box((0.85, 0.02, 0.54), (0, 0, 0), CARDM, bevel=0.03), box((0.14, 0.025, 0.1), (-0.22, -0.01, 0.05), CHIP)):
        o.parent = card
    t1 = int(N * 0.25)
    key(card, "location", 1, (-1.0, -0.3, 1.0))
    key(card, "location", t1, (0.6, 0.32, 0.95))
    key(card, "location", t1 + 20, (0.6, 0.32, 0.95))
    key(card, "location", t1 + 40, (-1.4, -0.4, 1.2))
    show_at(ok, t1 + 5)
    for i in range(3):
        w = torus(0.15, 0.015, (0.6, 0.3, 0.95), WAVEM, rot=(math.radians(90), 0, 0))
        s = t1 + i * 5
        key(w, "scale", 1, (0, 0, 0))
        key(w, "scale", s - 1, (0, 0, 0))
        key(w, "scale", s, (1, 1, 1))
        key(w, "scale", s + 12, (1.8, 1.8, 1.8))
        key(w, "scale", s + 13, (0, 0, 0))
    bpy.ops.object.empty_add(location=(1.6, -0.3, 1.1))
    ph = bpy.context.object
    for o in (box((0.4, 0.04, 0.8), (0, 0, 0), BODYB, bevel=0.04), box((0.34, 0.02, 0.7), (0, -0.025, 0), mat("phs", "#4DA3FF", emit=1.2))):
        o.parent = ph
    t2 = int(N * 0.6)
    key(ph, "location", 1, (2.6, -0.3, 1.1))
    key(ph, "location", t2 - 20, (2.6, -0.3, 1.1))
    key(ph, "location", t2, (0.6, 0.3, 1.0))
    key(ph, "location", t2 + 20, (0.6, 0.3, 1.0))
    key(ph, "location", t2 + 40, (2.6, -0.3, 1.2))
    yr = text3d("1950", (0, 0.6, 1.8), size=0.4, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.0, -3.0, 1.6), (0.2, 0.3, 0.8), lens=30, moves=[(m1 / N, (0.1, -2.6, 1.5), (0.3, 0.3, 0.8)), (1.0, (0.1, -3.0, 1.7), (0.3, 0.3, 0.9))])
