# ---------------------------------------------------------------- mail shots
DIRT = mat("dirt_m", "#B89466", noise=("#A07E54", 5))
HORSEM = mat("horse_m", "#7A4E2D")
HORSE2 = mat("horse2_m", "#3A2A20")
SCROLLM = mat("scroll_m", "#E8D39A")
SWEATM = mat("sweat_m", "#8FC9EC", emit=0.6)
GOLDM = mat("gold_m", "#E2B33C", rough=0.3, metal=0.9)
DESKM = mat("desk_m", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_m", "#E7D9C2")
ENV = mat("env_m", "#F4EFE2")
STAMPM = mat("stamp_m", "#1E2126")
STAMPF = mat("stampf_m", "#C8312B")
SKINM = mat("skin_m", "#E0A982")
CALM = mat("cal_m", "#F4F4F2")
CALR = mat("calr_m", "#C8312B")
SEA = mat("sea_m", "#2F6E9E", noise=("#3F7FAE", 4))
CLOUDM = mat("cloud_m", "#FFFFFF")
SILVER = mat("silver_m", "#C9CED4", rough=0.3, metal=0.8)
REDM = mat("red_m", "#B8322B", rough=0.4)
WINM = mat("win_m", "#2C3E57", rough=0.1)
PROPM = mat("prop_m", "#3A2C22")
DARKM = mat("dark_m", "#1E2126", rough=0.3)
SCREENM = mat("screen_m", "#5CC8FF", emit=1.5)
OCEAN = mat("ocean_m", "#2E6FB8", rough=0.4)
LANDM = mat("land_m", "#5FA35A", rough=0.6)
GLOW = mat("glow_m", "#FFE07A", emit=4.0)
YEAR = mat("yr_mn", "#F2C14E", emit=1.2)
for _m in (YEAR, GLOW, SCREENM):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def kids(r, objs):
    for o in objs:
        o.parent = r
    return r


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def hide_at(o, f):
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=f)


def land():
    ground(m=GRASS)
    box((400, 2.4, 0.03), (0, 0, 0.015), DIRT)
    rnd = random.Random(2)
    for i in range(8):
        ball(rnd.uniform(3, 6), (rnd.uniform(-30, 30), rnd.uniform(14, 24), -2), GRASS, seg=12)


def animal(m=HORSEM, s=1.0):
    r = root((0, 0, 0))
    body = box((1.4 * s, 0.55 * s, 0.6 * s), (0, 0, 1.15 * s), m, bevel=0.1)
    neck = box((0.35 * s, 0.3 * s, 0.6 * s), (0.75 * s, 0, 1.45 * s), m, rot=(0, math.radians(35), 0), bevel=0.05)
    head = box((0.55 * s, 0.28 * s, 0.3 * s), (1.0 * s, 0, 1.6 * s), m, rot=(0, math.radians(20), 0), bevel=0.05)
    legs = [box((0.15 * s, 0.15 * s, 0.9 * s), (dx * s, dy * s, 0.45 * s), m) for dx, dy in ((0.5, -0.18), (0.5, 0.18), (-0.5, -0.18), (-0.5, 0.18))]
    kids(r, [body, neck, head] + legs)
    return r, legs


def gait(legs, f0, f1, period=10, amp=26):
    for i, lg in enumerate(legs):
        f = f0 + (i % 2) * period // 2
        while f < f1:
            key(lg, "rotation_euler", f, (0, math.radians(amp), 0))
            key(lg, "rotation_euler", f + period // 2, (0, math.radians(-amp), 0))
            f += period
        key(lg, "rotation_euler", f1 + 3, (0, 0, 0))


def shot_runner():
    m1, m2 = MARKS[1], MARKS[2]
    land()
    p = person(0, 0, 0, s=1.5, shirt=mat("runner_m", "#C8553D"))
    sc = cyl(0.05, 0.3, (0.2, -0.2, 0.35), SCROLLM, verts=8, rot=(0, math.radians(70), 0))
    sc.parent = p
    # runs fast, then slows and stops, exhausted
    fstop = N - 50
    xs = [-6.0]
    speed = 0.06
    f = 1
    while f <= N:
        if f > m2:
            speed = max(0.0, speed - 0.0012)
        if f > fstop:
            speed = 0
        xs.append(xs[-1] + speed * 2)
        bobz = 0.45 if speed > 0.01 and (f // 6) % 2 else 0.0
        key(p, "location", f, (xs[-1], 0, bobz * min(1, speed / 0.04) * 0.3))
        key(p, "rotation_euler", f, (0, math.radians(10 + (20 if f > fstop else 0)), 0))
        f += 2
    for i in range(6):
        d = ball(0.04, (0, 0, 0), SWEATM, seg=6, squash=1.4)
        d.parent = p
        f0 = m2 + 30 + i * 20
        key(d, "location", f0, (0.1, -0.2, 0.75))
        key(d, "location", f0 + 18, (0.15, -0.25, 0.1))
        pop_in(d, f0, 3)
    xe = xs[-1]
    camera((-5.0, -6.0, 2.6), (-5.0, 0, 0.1), lens=30, moves=[(m2 / N, (-6.0 + 0.06 * m2 + 0.5, -6.0, 2.6), (-6.0 + 0.06 * m2 + 0.5, 0, 0.0)), (1.0, (xe + 0.5, -5.6, 2.4), (xe + 0.3, 0, 0.05))])


def shot_relay():
    land()
    house((0.5, 3.4), s=1.8)
    box((0.8, 0.4, 0.05), (2.2, 1.6, 1.6), WALLM)
    cyl(0.05, 1.6, (2.2, 1.6, 0.8), DESKM, verts=6)
    farr = int(N * 0.4)
    h1, l1 = animal(HORSEM)
    key(h1, "location", 1, (-9, 0, 0))
    key(h1, "location", farr, (0.0, 0, 0))
    gait(l1, 1, farr)
    h2, l2 = animal(HORSE2)
    key(h2, "location", 1, (1.8, 0.9, 0))
    key(h2, "location", farr + 10, (1.8, 0.9, 0))
    key(h2, "location", farr + 16, (2.2, 0.0, 0))
    key(h2, "location", N, (9.0, 0.0, 0))
    gait(l2, farr + 10, N)
    rider = person(0, 0, 0, s=1.1, shirt=mat("rider_m", "#3A6EA5"))
    bag = box((0.25, 0.12, 0.3), (0, -0.2, 0.25), SCROLLM)
    bag.parent = rider
    key(rider, "location", 1, (-9, 0, 1.45))
    key(rider, "location", farr, (0.0, 0, 1.45))
    key(rider, "location", farr + 8, (1.0, -0.2, 2.2))
    key(rider, "location", farr + 16, (2.2, 0, 1.45))
    key(rider, "location", N, (9.0, 0, 1.45))
    # gold coins pile up: every letter costs a fortune
    for i in range(10):
        c = cyl(0.14, 0.04, (3.2 + (i % 2) * 0.05, -1.6, 0.04 + i * 0.045), GOLDM, verts=14)
        pop_in(c, farr + 30 + i * 6, 3)
    camera((-3.0, -9.0, 3.4), (-3.0, 0, 0.0), lens=30, moves=[(farr / N, (0.5, -9.0, 3.4), (0.5, 0, 0.1)), (1.0, (3.0, -9.0, 3.4), (3.5, 0, 0.1))])


def desk():
    box((12, 6, 1), (0, 0, -0.5), DESKM)
    box((30, 0.3, 20), (0, 2.6, 10), WALLM)


def envelope(loc, rot=0.0):
    x, y, z = loc
    e = box((0.9, 0.55, 0.02), (x, y, z + 0.01), ENV, rot=(0, 0, rot))
    f1 = box((0.5, 0.012, 0.004), (x - 0.18, y + 0.12, z + 0.022), mat("flap_m", "#D9D2BE"), rot=(0, 0, rot + 0.55))
    f2 = box((0.5, 0.012, 0.004), (x + 0.18, y + 0.12, z + 0.022), mat("flap_m", "#D9D2BE"), rot=(0, 0, rot - 0.55))
    return [e, f1, f2]


def shot_stamp():
    desk()
    envelope((-0.3, 0.1, 0))
    # a hand presses the stamp into the corner
    st = box((0.14, 0.17, 0.006), (0.0, 0.0, 0.0), STAMPM)
    inner = box((0.1, 0.12, 0.004), (0, 0, 0.004), mat("queen_m", "#3A3A44"))
    inner.parent = st
    hand = box((0.3, 0.2, 0.12), (0, 0, 0.1), SKINM, bevel=0.04)
    st.parent = hand
    st.location = (0.05, 0, -0.07)
    key(hand, "location", 1, (-1.6, -0.3, 1.0))
    key(hand, "location", 30, (0.0, 0.25, 0.16))
    key(hand, "location", 36, (0.0, 0.25, 0.1))
    st2 = box((0.14, 0.17, 0.006), (0.05, 0.25, 0.025), STAMPM)
    show_at(st2, 37)
    hide_at(st, 37)
    key(hand, "location", 50, (-1.6, -0.3, 1.0))
    # a calendar flips through weeks: the letter still takes ages to cross the sea
    cal = box((0.6, 0.06, 0.75), (1.15, 0.9, 0.38), CALM)
    box((0.6, 0.065, 0.15), (1.15, 0.9, 0.68), CALR)
    for k in range(14):
        pg = box((0.56, 0.01, 0.55), (1.15, 0.86, 0.31), CALM)
        for r in range(3):
            for c in range(4):
                box_ = box((0.07, 0.005, 0.05), (0.97 + c * 0.12, 0.85, 0.48 - r * 0.13), mat("calt_m", "#555555"))
                box_.parent = pg
                box_.location = (-0.18 + c * 0.12, -0.01, 0.17 - r * 0.13)
                box_.matrix_parent_inverse.identity()
        f = 80 + k * 10
        if f > N - 8:
            break
        key(pg, "location", f, (1.15, 0.86, 0.31))
        key(pg, "location", f + 8, (1.4, 0.3, -0.4))
        key(pg, "rotation_euler", f, (0, 0, 0))
        key(pg, "rotation_euler", f + 8, (math.radians(70), 0.4, 0))
    yr = text3d("1840", (0.0, 2.3, 1.25), size=0.32, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.2, -2.6, 1.7), (0.3, 0.3, -0.05), lens=28, moves=[(1.0, (0.4, -2.3, 1.6), (0.4, 0.3, -0.03))])


def cloud(loc, s, seed):
    rnd = random.Random(seed)
    return [ball(s * rnd.uniform(0.7, 1.2), (loc[0] + s * rnd.uniform(-1.4, 1.4), loc[1] + s * rnd.uniform(-0.5, 0.5), loc[2] + s * rnd.uniform(-0.2, 0.4)), CLOUDM, seg=10, squash=0.7) for _ in range(5)]


def shot_airmail():
    box((600, 600, 0.02), (0, 0, -30), SEA)
    sc = root((0, 0, 0))
    rnd = random.Random(4)
    objs = []
    for i in range(16):
        objs += cloud((rnd.uniform(-30, 140), rnd.uniform(2, 24), rnd.uniform(-12, -8)), rnd.uniform(2, 4), seed=i)
    kids(sc, objs)
    key(sc, "location", 1, (0, 0, 0))
    key(sc, "location", N, (-0.4 * N, 0, 0))
    linear(sc)
    p = root((0, 0, 0))
    body = cyl(0.5, 6.0, (0, 0, 0), REDM, rot=(0, math.radians(90), 0), verts=18)
    nose = ball(0.5, (3.0, 0, 0), SILVER, seg=14)
    nose.scale = (1.4, 1, 1)
    parts = [body, nose, box((1.3, 9.0, 0.1), (0.6, 0, -0.1), SILVER), box((0.8, 3.0, 0.08), (-3.0, 0, 0.3), SILVER),
             box((0.9, 0.08, 1.2), (-3.1, 0, 0.8), REDM)]
    for k in range(5):
        parts.append(box((0.25, 0.04, 0.18), (1.6 - k * 0.6, -0.5, 0.15), WINM))
    kids(p, parts)
    bpy.ops.object.empty_add(location=(3.7, 0, 0))
    hub = bpy.context.object
    b = box((0.04, 1.8, 0.14), (0, 0, 0), PROPM)
    b.parent = hub
    hub.parent = p
    spin(hub, 0, N // 2)
    # a stack of mail sacks in the open door
    for k in range(3):
        s = ball(0.22, (-0.8 + k * 0.4, -0.45, -0.1), SCROLLM, seg=8, squash=0.8)
        s.parent = p
    env = envelope((0, 0, 0))
    for o in env:
        o.parent = p
        o.location = (o.location.x - 1.0, o.location.y - 0.52, o.location.z + 0.05)
        o.rotation_euler = (math.radians(90), 0, 0)
    f = 1
    k = 0
    while f < N:
        key(p, "location", f, (0, 0, 0.15 if k % 2 else -0.15))
        f += 30
        k += 1
    camera((8.0, -12.0, 2.8), (1.5, 0, -1.6), lens=30, moves=[(1.0, (6.0, -13.0, 2.6), (1.5, 0, -1.6))])


def shot_email():
    m1 = MARKS[1]
    desk()
    # laptop on the left, phone on the right, a little globe between them
    box((0.9, 0.6, 0.04), (-0.7, 0.2, 0.02), DARKM, bevel=0.01)
    box((0.9, 0.04, 0.6), (-0.7, 0.5, 0.33), DARKM, rot=(math.radians(-12), 0, 0))
    box((0.8, 0.045, 0.5), (-0.7, 0.48, 0.33), SCREENM, rot=(math.radians(-12), 0, 0))
    box((0.3, 0.05, 0.6), (0.85, 0.45, 0.3), DARKM, bevel=0.03, rot=(math.radians(-12), 0, 0))
    box((0.26, 0.055, 0.5), (0.85, 0.43, 0.3), SCREENM, rot=(math.radians(-12), 0, 0))
    g = ball(0.32, (0.05, 0.6, 0.5), OCEAN, seg=20)
    for i in range(6):
        a = i * 1.1
        lb = ball(0.12, (0.05 + 0.27 * math.cos(a), 0.6 + 0.27 * math.sin(a) * 0.5, 0.5 + 0.12 * math.sin(a * 2)), LANDM, seg=8, squash=0.6)
        lb.parent = g
        lb.matrix_parent_inverse = g.matrix_world.inverted()
    spin(g, 2, 1)
    cyl(0.04, 0.2, (0.05, 0.6, 0.1), DARKM, verts=8)
    # envelopes zip from laptop to phone in a blink, over and over
    for i in range(8):
        f0 = 10 + i * 20
        if f0 > N - 10:
            break
        e = envelope((0, 0, 0))
        r = root((0, 0, 0))
        for o in e:
            o.parent = r
        r.scale = (0.25, 0.25, 0.25)
        r.rotation_euler = (math.radians(70), 0, 0)
        key(r, "location", f0, (-0.65, 0.35, 0.4))
        key(r, "location", f0 + 6, (0.05, 0.25, 1.05))
        key(r, "location", f0 + 12, (0.85, 0.35, 0.45))
        show_at(r.children[0], f0)
        for o in r.children[1:]:
            show_at(o, f0)
        for o in r.children:
            hide_at(o, f0 + 13)
        gl = ball(0.08, (0.85, 0.38, 0.62), GLOW, seg=8)
        pop_in(gl, f0 + 12, 2)
        pop_out(gl, f0 + 15, 3)
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=28, moves=[(1.0, (0.15, -2.3, 1.6), (0.05, 0.3, -0.03))])
