# ---------------------------------------------------------------- traffic light shots
ASPH = mat("asph", "#4A4C52", noise=("#3E4046", 3))
LINE = mat("line", "#F4F4F2")
PAVE = mat("pave", "#BDBAB3", noise=("#A8A59E", 3))
POLE = mat("pole", "#2E3035", rough=0.5, metal=0.5)
RED_ON = mat("red_on", "#FF3B30", emit=6.0)
RED_OFF = mat("red_off", "#4A1A18")
YEL_ON = mat("yel_on", "#FFC21A", emit=6.0)
YEL_OFF = mat("yel_off", "#4A3A10")
GRN_ON = mat("grn_on", "#3BE37A", emit=6.0)
GRN_OFF = mat("grn_off", "#123A20")
BLUE_U = mat("blue_u", "#1F3A6E")
BOOM = mat("boom", "#FFB13B", emit=10.0)
SCAN = mat("scan", "#7FE3FF", emit=3.0, alpha=0.35)
RAINM = mat("rain_t", "#8FC9EC", alpha=0.6, emit=0.4)
YEAR = mat("yr_tl", "#F2C14E", emit=1.2)
CAR_COLS = ["#C8302C", "#3A6EA5", "#E8C547", "#4E8C5A", "#E8E8E8", "#7A4E9A"]
for _m in (YEAR, SCAN, RAINM):
    _m.shadow_method = "NONE"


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


def crossroads(old=False):
    box((400, 400, 0.02), (0, 0, -0.02), PAVE if not old else mat("dirt_t", "#B89C70", noise=("#A2865C", 4)))
    road = ASPH if not old else mat("cobble", "#8A8580", noise=("#75706A", 6))
    box((400, 3.0, 0.02), (0, 0, 0.0), road)
    box((3.0, 400, 0.02), (0, 0, 0.001), road)
    if not old:
        for k in range(-20, 21):
            if abs(k) < 2:
                continue
            box((0.6, 0.08, 0.005), (k * 1.2, 0, 0.012), LINE)
            box((0.08, 0.6, 0.005), (0, k * 1.2, 0.012), LINE)
    for sx in (-1, 1):
        for sy in (1,):
            for k in range(3):
                h = 3 + ((k + sx + sy) % 3) * 1.5
                box((2.4, 2.4, h), (sx * (3.5 + k * 3.0), sy * 4.5, h / 2), mat(f"bd{sx}{sy}{k}", ("#C9C5BD", "#B8BEC6", "#D9C8A8")[k % 3]))


def car(loc, color, rot_z=0.0, old=False):
    bpy.ops.object.empty_add(location=loc, rotation=(0, 0, rot_z))
    e = bpy.context.object
    m = mat("car" + color, color, rough=0.35, metal=0.3)
    parts = [box((1.4, 0.7, 0.35), (0, 0, 0.35), m, bevel=0.06),
             box((0.75, 0.62, 0.3), (-0.05 if not old else -0.15, 0, 0.66), m if old else mat("cabin", "#9FC7E0", rough=0.1), bevel=0.04)]
    for x in (-0.45, 0.45):
        for y in (-0.36, 0.36):
            parts.append(cyl(0.16, 0.1, (x, y, 0.16), BLACK, rot=(math.radians(90), 0, 0), verts=12))
    for o in parts:
        o.parent = e
    return e


def drive(e, pts):
    for f, l in pts:
        key(e, "location", f, l)


def signal(loc, n=3, box_m=POLE):
    """Vertical lamp head on a pole, facing -y. Returns lamp objects top->bottom (off/on pairs)."""
    x, y, z = loc
    cyl(0.07, z, (x, y, z / 2), POLE, verts=10)
    box((0.42, 0.32, 0.4 * n + 0.1), (x, y, z + 0.2 * n), box_m, bevel=0.03)
    lamps = []
    cols = [(RED_OFF, RED_ON), (YEL_OFF, YEL_ON), (GRN_OFF, GRN_ON)] if n == 3 else [(RED_OFF, RED_ON), (GRN_OFF, GRN_ON)]
    for i, (off, on) in enumerate(cols):
        zz = z + 0.4 * n - 0.2 - i * 0.4
        a = cyl(0.13, 0.05, (x, y - 0.17, zz), off, rot=(math.radians(90), 0, 0), verts=16)
        b = cyl(0.135, 0.06, (x, y - 0.17, zz), on, rot=(math.radians(90), 0, 0), verts=16)
        b.hide_render = True
        lamps.append(b)
    return lamps


def light_on(lamp, f0, f1):
    lamp.hide_render = True
    lamp.keyframe_insert("hide_render", frame=1)
    lamp.keyframe_insert("hide_render", frame=max(1, f0 - 1))
    lamp.hide_render = False
    lamp.keyframe_insert("hide_render", frame=f0)
    if f1:
        lamp.keyframe_insert("hide_render", frame=f1 - 1)
        lamp.hide_render = True
        lamp.keyframe_insert("hide_render", frame=f1)


def shot_police():
    m2 = MARKS[2]
    crossroads(old=True)
    # officer on a box in the middle, arms waving
    cyl(0.4, 0.4, (0, 0, 0.2), mat("podium", "#E8E8E8"), verts=16)
    off = person(0, 0, 0.4, s=1.4, shirt=BLUE_U)
    ball(0.15, (0, 0, 1.48), BLUE_U, seg=10, squash=0.8)
    bpy.ops.object.empty_add(location=(0, 0, 1.15))
    arm = bpy.context.object
    for s in (-1, 1):
        a = box((0.5, 0.09, 0.09), (s * 0.4, 0, 0), BLUE_U)
        a.parent = arm
    for f in range(1, N, 30):
        key(arm, "rotation_euler", f, (0, math.radians(25), 0))
        key(arm, "rotation_euler", f + 15, (0, math.radians(-25), math.radians(90)))
    # cars from two directions, two of them bump in the rain
    rnd = random.Random(2)
    for i in range(4):
        c = car((-14, -0.75, 0), CAR_COLS[i], old=True)
        drive(c, [(1 + i * 40, (-14, -0.75, 0)), (60 + i * 40, (-2.2 - i * 1.6, -0.75, 0))])
    c1 = car((0.75, 14, 0), CAR_COLS[4], rot_z=math.radians(-90), old=True)
    drive(c1, [(m2, (0.75, 14, 0)), (m2 + 70, (0.75, 1.0, 0)), (m2 + 80, (0.75, 0.6, 0))])
    c2 = car((14, 0.75, 0), CAR_COLS[5], rot_z=math.radians(180), old=True)
    drive(c2, [(m2, (14, 0.75, 0)), (m2 + 75, (1.2, 0.75, 0)), (m2 + 85, (1.1, 0.75, 0))])
    key(c2, "rotation_euler", m2 + 78, (0, 0, math.radians(180)))
    key(c2, "rotation_euler", m2 + 90, (0, 0, math.radians(160)))
    bang = ball(0.5, (1.0, 0.8, 0.6), mat("bang", "#FFD23F", emit=5.0, alpha=0.7), seg=12)
    pop_in(bang, m2 + 80, 4)
    pop_out(bang, m2 + 92, 6)
    for i in range(140):
        x, y = rnd.uniform(-6, 6), rnd.uniform(-6, 4)
        s = m2 - 60 + i
        b = ball(0.04, (x, y, 7), RAINM, seg=5, squash=3)
        pop_in(b, s, 1)
        key(b, "location", s + 16, (x, y, 0.1))
        pop_out(b, s + 16, 1)
    camera((-6.0, -9.0, 4.5), (0, 0, 0.9), lens=28, moves=[(m2 / N, (-4.6, -7.6, 3.6), (0, 0, 0.9)), (1.0, (-3.0, -6.6, 3.0), (0.6, 0.4, 0.8))])


def shot_gas():
    crossroads(old=True)
    # tall pillar with a gas lamp and semaphore arms
    cyl(0.18, 5.0, (1.8, -1.8, 2.5), mat("pillar", "#4E5A4A", metal=0.4, rough=0.5), verts=12)
    box((0.5, 0.5, 0.6), (1.8, -1.8, 5.3), mat("lampbox", "#2E3035"))
    lamp_r = cyl(0.14, 0.05, (1.8, -2.06, 5.3), RED_ON, rot=(math.radians(90), 0, 0), verts=16)
    for s in (-1, 1):
        box((1.0, 0.08, 0.14), (1.8 + s * 0.7, -1.8, 4.6), mat("sema", "#C8302C"))
    person(2.4, -2.4, 0, s=1.4, shirt=BLUE_U)
    f_boom = int(N * 0.55)
    leak = [ball(0.12, (1.8, -1.8, 4.9), mat("gasleak", "#C8E0A0", alpha=0.35), seg=8) for _ in range(6)]
    for i, b in enumerate(leak):
        pop_in(b, int(N * 0.25) + i * 10, 10)
        key(b, "location", int(N * 0.25) + i * 10, (1.8, -1.8, 4.9))
        key(b, "location", f_boom, (1.8 + random.Random(i).uniform(-0.6, 0.6), -1.8, 5.0 + i * 0.1))
    boom = ball(0.4, (1.8, -1.8, 5.2), BOOM, seg=16)
    pop_in(boom, f_boom, 6, final=(2.2, 2.2, 2.2))
    pop_out(boom, f_boom + 14, 10)
    hide_at(lamp_r, f_boom)
    for b in leak:
        hide_at(b, f_boom)
    yr = text3d("1868", (0, -1.0, 6.6), size=0.6, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-2.0, -9.5, 3.6), (1.4, -1.8, 3.6), lens=28, moves=[(1.0, (-1.0, -8.5, 3.8), (1.4, -1.8, 3.8))])


def shot_electric():
    crossroads()
    lamps = signal((1.8, -1.8, 3.0), n=2)
    light_on(lamps[0], 1, int(N * 0.5))
    light_on(lamps[1], int(N * 0.5), None)
    # operator in a booth with a lever
    box((1.0, 1.0, 2.0), (3.0, -2.6, 1.0), mat("booth", "#4E8C5A"))
    box((0.6, 0.05, 0.6), (3.0, -3.12, 1.4), mat("boothwin", "#9FC7E0", rough=0.1))
    person(3.0, -2.6, 0.4, s=1.2, shirt=BLUE_U)
    bpy.ops.object.empty_add(location=(3.0, -3.2, 1.0))
    lev = bpy.context.object
    l = box((0.06, 0.06, 0.5), (0, 0, 0.25), BLACK)
    l.parent = lev
    key(lev, "rotation_euler", int(N * 0.5) - 8, (math.radians(-30), 0, 0))
    key(lev, "rotation_euler", int(N * 0.5), (math.radians(30), 0, 0))
    c = car((-14, -0.75, 0), CAR_COLS[1])
    drive(c, [(1, (-14, -0.75, 0)), (int(N * 0.4), (-2.2, -0.75, 0)), (int(N * 0.55), (-2.2, -0.75, 0)), (N, (12, -0.75, 0))])
    yr = text3d("1914", (1.8, -1.6, 4.6), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-3.0, -9.0, 2.8), (1.4, -1.6, 2.2), lens=28, moves=[(1.0, (-2.0, -8.0, 2.8), (1.8, -1.8, 2.2))])


def shot_timer():
    crossroads()
    lamps = signal((1.8, -1.8, 3.0), n=3)
    f_red = int(N * 0.3)
    light_on(lamps[2], 1, int(N * 0.18))
    light_on(lamps[1], int(N * 0.18), f_red)
    light_on(lamps[0], f_red, None)
    c = car((-14, -0.75, 0), CAR_COLS[0])
    drive(c, [(1, (-14, -0.75, 0)), (f_red + 10, (-2.2, -0.75, 0))])
    # the cross road stays empty while the car waits; a clock ticks
    cyl(0.5, 0.06, (-1.0, -2.2, 3.0), PORCELAIN, rot=(math.radians(90), 0, 0), verts=32)
    bpy.ops.object.empty_add(location=(-1.0, -2.26, 3.0))
    hand = bpy.context.object
    h = box((0.04, 0.02, 0.4), (0, 0, 0.17), BLACK)
    h.parent = hand
    spin(hand, 1, -1.5, f0=f_red)
    yr = text3d("1920s", (0, -1.6, 4.4), size=0.5, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-3.0, -9.0, 3.0), (0, -1.0, 2.0), lens=28, moves=[(1.0, (-2.4, -8.4, 3.0), (-0.2, -1.0, 2.0))])


def shot_smart():
    m1 = MARKS[1]
    crossroads()
    lamps = signal((1.8, -1.8, 3.0), n=3)
    cam = box((0.3, 0.2, 0.2), (1.8, -1.8, 4.5), BLACK)
    beam((1.8, -1.8, 3.0), (1.8, -1.8, 4.4), 0.03, POLE)
    for i in range(4):
        x = -2.2 - i * 1.7
        st = (1.8, -1.8, 4.45)
        en = (x, -0.75, 0.7)
        ln = beam(st, en, 0.02, SCAN)
        pop_in(ln, 30 + i * 4, 4)
        pop_out(ln, 48, 4)
        bx = box((1.6, 0.9, 1.1), (x, -0.75, 0.5), SCAN)
        pop_in(bx, 30 + i * 4, 4)
        pop_out(bx, 48, 4)
    f_g = 50
    light_on(lamps[0], 1, f_g)
    light_on(lamps[2], f_g, None)
    for i in range(4):
        c = car((-14 - i * 2.2, -0.75, 0), CAR_COLS[i])
        drive(c, [(1, (-14 - i * 2.2, -0.75, 0)), (40, (-2.2 - i * 1.7, -0.75, 0)), (f_g + 5 + i * 6, (-2.2 - i * 1.7, -0.75, 0)), (N, (16 - i * 2.2, -0.75, 0))])
    camera((-4.0, -9.0, 3.6), (-0.6, -0.6, 1.6), lens=28, moves=[(m1 / N, (-3.0, -8.4, 3.4), (0, -0.6, 1.6)), (1.0, (-4.0, -10.0, 4.4), (0, 0, 2.0))])
