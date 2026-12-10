# ---------------------------------------------------------------- car shots
ROAD = mat("road_c", "#5C5A56", noise=("#4E4C48", 6))
DIRT = mat("dirt_c", "#B89466", noise=("#A07E54", 5))
LINE = mat("line_c", "#F2E6B8")
SIDEW = mat("side_c", "#C9C2B4")
HORSE = mat("horse_c", "#7A4E2D")
MANE = mat("mane_c", "#3A2617")
CARRW = mat("carr_c", "#5A2E22", rough=0.4)
WOODW = mat("woodw_c", "#9B6B3D", noise=("#7E5530", 6))
MANURE = mat("manure_c", "#5A3E22", rough=0.7)
TIRE = mat("tire_c", "#1C1D21", rough=0.7)
SPOKE = mat("spoke_c", "#D9C9A3")
BLACKC = mat("black_c", "#1E2126", rough=0.3, metal=0.3)
BRASSC = mat("brass_c", "#D4A845", rough=0.3, metal=0.9)
REDC = mat("red_c", "#B8322B", rough=0.3)
BLUEC = mat("blue_c", "#2E6FD8", rough=0.3)
WHITEC = mat("white_c", "#F2F3F5", rough=0.25)
GLASSC = mat("glass_c", "#2C3E57", rough=0.1)
SEAT = mat("seat_c", "#6B2A22")
BELT = mat("belt_c", "#202226")
AIRBAG = mat("airbag_c", "#F4F4F2", rough=0.6)
SMOKE = mat("smoke_c", "#6E6E6E", alpha=0.6)
GREEN = mat("green_c", "#3BE37A", emit=3.0)
FLASH = mat("flash_c", "#FF4D4D", emit=4.0, alpha=0.7)
BELTM = mat("beltm_c", "#7A7F87", rough=0.5)
CONCRETE = mat("concrete_c", "#BDB8AE")
YEAR = mat("yr_cn", "#F2C14E", emit=1.2)
for _m in (YEAR, GREEN, FLASH, SMOKE):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def kids(r, objs):
    for o in objs:
        o.parent = r
    return r


def drive(r, x0, x1, f0=1, f1=None, y=0.0, z=0.0, lin=True):
    f1 = f1 or N
    key(r, "location", f0, (x0, y, z))
    key(r, "location", f1, (x1, y, z))
    if lin:
        linear(r)


def pos_x(x0, x1, f0, f1, f):
    t = min(1, max(0, (f - f0) / (f1 - f0)))
    return x0 + (x1 - x0) * t


def street(m=None, houses=True):
    ground(m=GRASS)
    box((200, 4.0, 0.04), (0, 0, 0.02), m or ROAD)
    if m is None:
        for x in range(-60, 61, 3):
            box((1.4, 0.12, 0.01), (x, 0, 0.045), LINE)
    box((200, 1.6, 0.14), (0, 2.8, 0.07), SIDEW)
    if houses:
        for k, x in enumerate(range(-30, 31, 4)):
            house((x, 5.2), s=1.6, color=("#E9DCC6", "#D8B4A0", "#C9D6C2")[k % 3])


def wheel(x, y, z, r, m_spokes=None, thin=False):
    if thin:
        t = torus(r, 0.04, (x, y, z), TIRE, rot=(math.radians(90), 0, 0))
        objs = [t]
        for k in range(6):
            a = k * math.pi / 6
            objs.append(box((0.03, 0.03, 2 * r), (x, y, z), m_spokes or SPOKE, rot=(0, a, 0)))
        return objs
    return [cyl(r, 0.22, (x, y, z), TIRE, rot=(math.radians(90), 0, 0), verts=20),
            cyl(r * 0.55, 0.24, (x, y, z), m_spokes or WHITEC, rot=(math.radians(90), 0, 0), verts=16)]


def horse(x):
    r = root((x, 0, 0))
    body = box((1.4, 0.5, 0.55), (0, 0, 1.15), HORSE, bevel=0.1)
    neck = box((0.35, 0.3, 0.7), (0.75, 0, 1.5), HORSE, rot=(0, math.radians(30), 0), bevel=0.05)
    head = box((0.6, 0.26, 0.28), (1.05, 0, 1.75), HORSE, rot=(0, math.radians(20), 0), bevel=0.05)
    mane = box((0.3, 0.1, 0.6), (0.65, 0, 1.6), MANE, rot=(0, math.radians(30), 0))
    tail = box((0.1, 0.1, 0.6), (-0.75, 0, 1.0), MANE, rot=(0, math.radians(-20), 0))
    legs = [box((0.14, 0.14, 0.9), (dx, dy, 0.45), HORSE) for dx, dy in ((0.5, -0.17), (0.5, 0.17), (-0.5, -0.17), (-0.5, 0.17))]
    kids(r, [body, neck, head, mane, tail] + legs)
    return r, legs


def trot(legs, f0, f1, period=16):
    for i, lg in enumerate(legs):
        f = f0 + (i % 2) * period // 2
        while f < f1:
            key(lg, "rotation_euler", f, (0, math.radians(18), 0))
            key(lg, "rotation_euler", f + period // 2, (0, math.radians(-18), 0))
            f += period
        key(lg, "rotation_euler", f1 + 4, (0, 0, 0))


def carriage(x):
    r = root((x, 0, 0))
    objs = [box((2.0, 1.4, 1.1), (0, 0, 1.35), CARRW, bevel=0.06), box((2.2, 1.5, 0.08), (0, 0, 1.94), BLACKC),
            box((0.7, 1.42, 0.45), (0, 0, 1.5), GLASSC), box((0.6, 1.0, 0.1), (1.35, 0, 1.25), CARRW),
            box((1.0, 0.06, 0.06), (1.9, -0.3, 1.0), WOODW), box((1.0, 0.06, 0.06), (1.9, 0.3, 1.0), WOODW)]
    objs += wheel(-0.7, -0.8, 0.55, 0.55, thin=True) + wheel(0.7, -0.8, 0.45, 0.45, thin=True)
    objs += wheel(-0.7, 0.8, 0.55, 0.55, thin=True) + wheel(0.7, 0.8, 0.45, 0.45, thin=True)
    kids(r, objs)
    p = person(0, 0, 0, s=0.9, shirt=mat("driver_c", "#3A6EA5"))
    p.location = (1.3, 0, 1.3)
    p.parent = r
    return r


def shot_carriage():
    m1, m2 = MARKS[1], MARKS[2]
    street(m=DIRT)
    # horse and carriage walk slowly, then stop to rest
    x0 = -6.0
    fstop = int(N * 0.8)
    xs = -6.0 + 7.0
    h, legs = horse(0)
    drive(h, x0 + 3.3, xs + 3.3, 1, fstop, lin=False)
    c = carriage(0)
    drive(c, x0, xs, 1, fstop, lin=False)
    trot(legs, 1, fstop, period=22)
    # manure piles appear along the road behind the horse
    rnd = random.Random(2)
    for i in range(7):
        f = m2 + i * 18
        if f > N - 10:
            break
        x = pos_x(x0 + 3.3, xs + 3.3, 1, fstop, f) - 0.9 - rnd.uniform(0, 0.4)
        p = ball(0.18, (x, rnd.uniform(-0.4, 0.4), 0.08), MANURE, seg=8, squash=0.6)
        pop_in(p, f, 5)
    # more piles already on the street ahead
    for i in range(6):
        p = ball(0.2, (rnd.uniform(-4, 6), rnd.uniform(-1.3, 1.3), 0.08), MANURE, seg=8, squash=0.6)
        pop_in(p, m2 + 20 + i * 10, 5)
    # a hay bale where the horse stops to eat
    box((0.9, 0.6, 0.5), (xs + 4.6, -1.0, 0.25), STRAW)
    camera((-3.0, -9.5, 3.6), (-2.6, 0, -0.2), lens=30, moves=[(m1 / N, (-0.5, -9.0, 3.5), (0.0, 0, -0.2)), (1.0, (2.5, -8.5, 3.4), (2.6, 0, -0.2))])


def benz(x):
    r = root((x, 0, 0))
    objs = [box((1.8, 0.9, 0.12), (0, 0, 0.75), WOODW), box((0.8, 0.9, 0.5), (-0.1, 0, 1.05), SEAT, bevel=0.05),
            box((0.6, 0.6, 0.45), (-0.75, 0, 0.55), BLACKC), cyl(0.18, 0.5, (-0.75, 0, 0.95), BRASSC, verts=12),
            cyl(0.03, 0.8, (0.7, 0, 1.15), BLACKC, verts=6), box((0.3, 0.04, 0.04), (0.7, 0, 1.55), BLACKC)]
    objs += wheel(-0.5, -0.6, 0.62, 0.62, m_spokes=SPOKE, thin=True) + wheel(-0.5, 0.6, 0.62, 0.62, m_spokes=SPOKE, thin=True)
    objs += wheel(0.95, 0, 0.42, 0.42, m_spokes=SPOKE, thin=True)
    kids(r, objs)
    p = person(0, 0, 0, s=0.9, shirt=mat("rich_c", "#2A2A35"))
    p.location = (0.0, 0, 1.1)
    p.parent = r
    hat = cyl(0.11, 0.28, (0, 0, 0.72), BLACKC, verts=12)
    hat.parent = p
    return r


def shot_benz():
    street()
    b = benz(0)
    drive(b, -7, 4, 1, N)
    path = lambda f: pos_x(-7, 4, 1, N, f) - 0.8
    rnd = random.Random(4)
    f = 4
    while f < N - 10:
        x = path(f)
        p = ball(0.18, (x, 0, 0.6), SMOKE, seg=8)
        pop_in(p, f, 3)
        key(p, "location", f, (x, 0, 0.6))
        key(p, "location", min(N, f + 30), (x - 1.0, rnd.uniform(-0.3, 0.3), 1.6))
        key(p, "scale", min(N, f + 30), (2.2, 2.2, 2.2))
        pop_out(p, min(N - 1, f + 30), 1)
        f += 8
    # people on the sidewalk watch, they can't afford one
    for k, x in enumerate((-3, -1.2, 1.5, 3.4)):
        person(x, 2.6, 0.14, s=1.2, shirt=mat(f"walker{k}", ("#3A6EA5", "#4E8C5A", "#C8553D", "#8A3FD1")[k]))
    yr = text3d("1886", (0.0, 7.0, 4.4), size=0.8, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-3.0, -8.5, 3.4), (-3.0, 0.5, -0.1), lens=30, moves=[(1.0, (2.5, -8.0, 3.4), (2.5, 0.5, -0.1))])


def model_t(m=None):
    r = root((0, 0, 0))
    objs = [box((2.6, 1.4, 0.6), (0, 0, 0.75), m or BLACKC, bevel=0.06), box((1.3, 1.36, 0.75), (-0.4, 0, 1.4), m or BLACKC, bevel=0.04),
            box((1.2, 1.38, 0.4), (-0.4, 0, 1.45), GLASSC), box((0.06, 1.0, 0.5), (1.32, 0, 0.9), BRASSC)]
    for x in (-0.85, 0.85):
        for y in (-0.72, 0.72):
            objs += wheel(x, y, 0.42, 0.42, m_spokes=SPOKE)
    kids(r, objs)
    return r


def shot_modelt():
    ground(m=mat("floor_c", "#8E8A82", noise=("#77736B", 6)))
    box((60, 0.3, 30), (0, 4.0, 15), mat("factory_c", "#C9B9A0"))
    belt = box((60, 2.0, 0.3), (0, 0, 0.15), BELTM)
    for x in range(-30, 31, 2):
        box((0.12, 2.02, 0.32), (x, 0, 0.16), mat("beltl_c", "#5C6066"))
    xs0, xs1 = -14.0, 8.0
    fcr = int(N * 0.72)
    cars = []
    for k in range(7):
        c = model_t()
        off = -k * 3.4
        drive(c, xs0 - off, xs1 - off, 1, N, z=0.3)
        cars.append(c)
    # workers along the line
    for k, x in enumerate((-4, -1, 2)):
        person(x, 1.6, 0, s=1.3, shirt=mat(f"work{k}", "#3A6EA5"))
    yr = text3d("1913", (0.0, 3.6, 4.4), size=0.8, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-1.0, -9.0, 3.8), (-1.0, 0, -0.1), lens=30, moves=[(1.0, (0.5, -8.5, 3.6), (0.5, 0, -0.1))])


def modern(m, nose=False):
    r = root((0, 0, 0))
    objs = [box((3.6, 1.6, 0.6), (0, 0, 0.7), m, bevel=0.18), box((1.9, 1.5, 0.6), (-0.2, 0, 1.25), m, bevel=0.15),
            box((1.7, 1.52, 0.42), (-0.2, 0, 1.28), GLASSC)]
    for x in (-1.15, 1.15):
        for y in (-0.78, 0.78):
            objs += wheel(x, y, 0.38, 0.38, m_spokes=mat("rim_c", "#C8CDD2", metal=0.9, rough=0.3))
    kids(r, objs)
    return r


def shot_safety():
    street(houses=False)
    # crash barrier
    wall = box((0.6, 3.0, 1.4), (3.6, 0, 0.7), CONCRETE)
    c = modern(REDC)
    fhit = int(N * 0.35)
    key(c, "location", 1, (-5.0, 0, 0))
    key(c, "location", fhit, (1.55, 0, 0))
    linear(c)
    # front crumples on impact
    front = c.children[0]
    key(front, "scale", fhit, tuple(front.scale))
    key(front, "location", fhit, tuple(front.location))
    key(front, "scale", fhit + 4, (front.scale[0] * 0.8, front.scale[1], front.scale[2]))
    key(front, "location", fhit + 4, (-0.36, 0, 0.7))
    # driver held by the belt, airbag inflates
    p = person(0, 0, 0, s=0.9, shirt=mat("drv_c", "#3A6EA5"))
    p.parent = c
    p.location = (-0.2, -0.3, 0.75)
    b = box((0.05, 0.06, 0.7), (0, -0.17, 0.3), BELT, rot=(0, math.radians(35), 0))
    b.parent = p
    bag = ball(0.32, (0.35, -0.3, 1.25), AIRBAG, seg=12)
    bag.parent = c
    pop_in(bag, fhit, 3)
    fl = ball(0.6, (3.3, 0, 0.9), FLASH, seg=10)
    pop_in(fl, fhit, 2)
    pop_out(fl, fhit + 2, 6)
    # a second car drives past puffing exhaust
    c2 = modern(BLUEC)
    drive(c2, -3.5, 4, int(N * 0.5), N, y=-1.0)
    f = int(N * 0.5) + 2
    rnd = random.Random(7)
    while f < N - 4:
        x = pos_x(-3.5, 4, int(N * 0.5), N, f) - 2.0
        s = ball(0.2, (x, -1.0, 0.35), SMOKE, seg=8)
        pop_in(s, f, 3)
        key(s, "location", f, (x, -1.0, 0.35))
        key(s, "location", min(N, f + 30), (x - 0.8, -1.0 + rnd.uniform(-0.3, 0.3), 1.6))
        key(s, "scale", min(N, f + 30), (2.6, 2.6, 2.6))
        f += 5
    camera((0.0, -8.0, 3.4), (0.6, 0, -0.1), lens=30, moves=[(1.0, (-0.5, -8.0, 3.4), (0.0, 0, -0.1))])


def shot_electric():
    street()
    for x in range(-30, 31, 6):
        t = cyl(0.12, 1.4, (x + 1, 3.3, 0.7), WOODW, verts=8)
        ball(0.8, (x + 1, 3.3, 2.0), LEAF_C, seg=10)
    # charger with a glowing cable
    box((0.5, 0.4, 1.4), (0.0, 1.6, 0.84), WHITEC, bevel=0.05)
    box((0.3, 0.42, 0.3), (0.0, 1.6, 1.2), GREEN)
    c = modern(WHITEC)
    fgo = int(N * 0.35)
    key(c, "location", 1, (0.5, 0.2, 0))
    key(c, "location", fgo, (0.5, 0.2, 0))
    key(c, "location", N, (6.5, 0.2, 0))
    cab = curve_tube([(0.0, 1.4, 1.0), (0.4, 1.2, 0.6), (1.6, 0.95, 0.85)], 0.04, GREEN)
    pop_out(cab, fgo - 6, 4)
    bat = box((2.4, 1.2, 0.12), (0, 0, 0.42), GREEN)
    bat.parent = c
    bat.location = (0, 0, 0.42)
    camera((0.5, -8.0, 3.4), (0.8, 0.2, -0.1), lens=30, moves=[(1.0, (4.5, -8.0, 3.4), (5.2, 0.2, -0.1))])


LEAF_C = mat("leaf_c", "#6E9B4A", noise=("#58823A", 4))
