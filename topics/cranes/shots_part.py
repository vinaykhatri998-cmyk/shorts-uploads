# ---------------------------------------------------------------- crane shots
BLOCK = mat("block_c", "#CDBB94", noise=("#B8A57C", 5))
ROPE = mat("rope", "#7A5A3C")
TIMBER = mat("timber", "#8A5E35", noise=("#73492A", 6))
YELLOW = mat("crane_y", "#F2B632", rough=0.4, metal=0.3)
STEEL_D = mat("steel_d", "#4A4E55", rough=0.45, metal=0.7)
STEAMM = mat("steam_m", "#E8E8E8", alpha=0.5)
GLASSB = mat("glassb", "#8FB8D6", rough=0.15, metal=0.3)
CONC = mat("conc_c", "#BDBAB3", noise=("#A8A59E", 3))
YEAR = mat("yr_c", "#F2C14E", emit=1.2)


def lift(o, f0, f1, dz):
    l = tuple(o.location)
    key(o, "location", f0, l)
    key(o, "location", f1, (l[0], l[1], l[2] + dz))


def shot_ramp():
    m2 = MARKS[2]
    ground()
    sun_obj().data.energy = 3.6
    # half-built stepped pyramid
    for k in range(5):
        w = 7.0 - k * 1.3
        box((w, w, 0.8), (3.0, 6.0, 0.4 + k * 0.8), BLOCK)
    # long ramp up its side
    L = 9.0
    ang = math.atan2(4.0, L)
    box((L / math.cos(ang), 1.4, 0.3), (-2.0, 3.0, 2.0), mat("rampm", "#B89C70", noise=("#A2865C", 5)), rot=(0, -ang, 0))
    # a stone on a sledge being hauled up by a line of workers
    def on_ramp(t):
        x = -6.5 + t * L
        return (x, 3.0, 0.15 + (x + 6.5) * math.tan(ang) + 0.45)
    st = box((1.0, 1.0, 0.8), on_ramp(0.0), BLOCK, rot=(0, -ang, 0))
    key(st, "location", 1, on_ramp(0.05))
    key(st, "location", N, on_ramp(0.55))
    for i in range(8):
        p = person(0, 0, 0, s=1.1, shirt=mat(f"w{i}", ("#E9DCC6", "#C8B48A")[i % 2]))
        a = on_ramp(0.18 + i * 0.06)
        b = on_ramp(0.68 + i * 0.06)
        key(p, "location", 1, (a[0], 2.6 + (i % 2) * 0.8, a[2] - 0.3))
        key(p, "location", N, (b[0], 2.6 + (i % 2) * 0.8, b[2] - 0.3))
    curve_tube([on_ramp(0.1), on_ramp(0.6)], 0.03, ROPE)
    camera((-9.0, -7.0, 4.5), (-1.0, 3.5, 1.6), lens=30,
           moves=[(m2 / N, (-6.5, -7.5, 4.0), (0.0, 3.5, 2.0)), (1.0, (-3.0, -8.5, 5.0), (1.0, 4.0, 2.4))])


def shot_shaduf():
    ground()
    box((0.3, 0.3, 2.4), (0, 1.0, 1.2), TIMBER)
    bpy.ops.object.empty_add(location=(0, 1.0, 2.4))
    piv = bpy.context.object
    pole = beam((-1.2, 0, 0), (3.4, 0, 0), 0.12, TIMBER)
    pole.parent = piv
    cw = ball(0.45, (-1.3, 1.0, 2.4), STONE, seg=10)
    cw.parent = piv
    cw.location = (-1.3, 0, 0)
    rope = beam((3.3, 0, 0), (3.3, 0, -1.3), 0.03, ROPE)
    rope.parent = piv
    ld = box((0.5, 0.5, 0.45), (3.3, 1.0, 0.8), BLOCK)
    ld.parent = piv
    ld.location = (3.3, 0, -1.5)
    for f in range(1, N, 70):
        key(piv, "rotation_euler", f, (0, math.radians(12), 0))
        key(piv, "rotation_euler", f + 35, (0, math.radians(-12), 0))
    # a low wall it lifts onto, and a big block it can't lift
    box((2.0, 1.4, 0.9), (4.6, 1.0, 0.45), BLOCK)
    box((1.6, 1.6, 1.6), (-3.0, 0.5, 0.8), BLOCK)
    person(2.6, 0.2, 0, s=1.4, shirt=mat("sh_s", "#C8553D"))
    camera((1.0, -7.0, 2.8), (1.0, 1.0, 1.8), lens=30, moves=[(1.0, (1.6, -5.8, 2.6), (1.4, 1.0, 1.8))])


def shot_treadwheel():
    ground()
    # giant wooden wheel in the x-z plane
    bpy.ops.object.empty_add(location=(-1.6, 1.0, 2.2))
    hub = bpy.context.object
    for y in (-0.6, 0.6):
        t = torus(2.0, 0.09, (0, 0, 0), TIMBER, rot=(math.radians(90), 0, 0))
        t.parent = hub
        t.location = (0, y, 0)
    for k in range(10):
        a = math.tau * k / 10
        s = beam((0, 0, 0), (2.0 * math.cos(a), 0, 2.0 * math.sin(a)), 0.08, TIMBER)
        s.parent = hub
        rung = cyl(0.05, 1.2, (0, 0, 0), TIMBER, rot=(math.radians(90), 0, 0), verts=8)
        rung.parent = hub
        rung.location = (1.95 * math.cos(a), 0, 1.95 * math.sin(a))
    spin(hub, 1, -2.5)
    # walkers inside at the bottom of the wheel
    for x in (-2.0, -1.3):
        person(x, 1.0, 0.25, s=1.3, shirt=mat(f"tw{x}", "#B5651D"))
    # A-frame mast and jib
    beam((0.6, 1.0, 0), (2.6, 1.0, 6.0), 0.18, TIMBER)
    beam((4.6, 1.0, 0), (2.6, 1.0, 6.0), 0.18, TIMBER)
    beam((2.6, 1.0, 6.0), (5.0, 1.0, 6.6), 0.14, TIMBER)
    curve_tube([(-1.6, 1.0, 2.2), (2.6, 1.0, 6.0), (5.0, 1.0, 6.6)], 0.03, ROPE)
    rope = beam((5.0, 1.0, 6.6), (5.0, 1.0, 1.0), 0.03, ROPE)
    stone = box((1.2, 1.0, 0.9), (5.0, 1.0, 0.45), BLOCK)
    lift(stone, 10, N - 10, 3.6)
    key(rope, "scale", 10, tuple(rope.scale))
    key(rope, "scale", N - 10, (rope.scale[0] * 0.35, rope.scale[1], rope.scale[2]))
    key(rope, "location", 10, tuple(rope.location))
    key(rope, "location", N - 10, (5.0, 1.0, 6.6 - (6.6 - 1.0) * 0.35 / 2))
    box((3.0, 2.0, 4.0), (8.0, 2.0, 2.0), BLOCK)
    camera((1.2, -11.0, 3.6), (1.2, 1.0, 3.2), lens=30, moves=[(1.0, (1.8, -10.0, 3.8), (1.6, 1.0, 3.4))])


def shot_steam():
    ground(m=mat("yard", "#9A8F7E", noise=("#857A6A", 4)))
    # boiler house on a turntable
    base = box((2.6, 2.0, 1.4), (0, 1.0, 1.0), STEEL_D, bevel=0.06)
    cyl(1.3, 0.3, (0, 1.0, 0.15), STEEL_D, verts=24)
    cyl(0.18, 1.6, (-0.8, 1.0, 2.5), BLACK, verts=12)
    stream([(-0.8, 1.0, 3.3), (-1.0, 1.2, 4.4), (-1.6, 1.6, 5.6)], 40, STEAMM, t0=2, every=6, travel=30, r=0.3)
    # jib
    beam((1.0, 1.0, 1.4), (5.2, 1.0, 5.6), 0.2, STEEL_D)
    beam((1.0, 1.0, 2.0), (5.2, 1.0, 5.6), 0.08, STEEL_D)
    rope = beam((5.2, 1.0, 5.6), (5.2, 1.0, 0.9), 0.04, BLACK)
    girder = box((3.0, 0.5, 0.5), (5.2, 1.0, 0.5), mat("girder", "#A4532A", rough=0.6))
    lift(girder, 10, N - 20, 3.6)
    key(rope, "scale", 10, tuple(rope.scale))
    key(rope, "scale", N - 20, (rope.scale[0] * 0.25, rope.scale[1], rope.scale[2]))
    key(rope, "location", 10, tuple(rope.location))
    key(rope, "location", N - 20, (5.2, 1.0, 5.6 - (5.6 - 0.9) * 0.25 / 2))
    for x in (8.0, 11.0):
        box((0.3, 0.3, 5.0), (x, 1.0, 2.5), mat("girder2", "#A4532A", rough=0.6))
    yr = text3d("1800s", (2.0, 2.0, 7.2), size=0.8, m=YEAR)
    pop_in(yr, 8, 8)
    camera((2.0, -9.0, 3.6), (3.0, 1.0, 3.2), lens=30, moves=[(1.0, (3.0, -8.0, 4.0), (3.4, 1.0, 3.4))])


def shot_tower():
    m1 = MARKS[1]
    ground(m=CONC)
    # building rises floor by floor
    floors = 14
    for k in range(floors):
        f = box((5.0, 5.0, 0.95), (0, 3.0, 0.5 + k * 1.0), GLASSB if k % 2 else CONC)
        pop_in(f, 4 + k * int(m1 / floors), 6)
    # crane mast grows in sections just beside the building
    for k in range(floors + 3):
        s = box((0.7, 0.7, 1.0), (3.4, 3.0, 0.5 + k * 1.0), YELLOW)
        pop_in(s, 1 + k * int(m1 / (floors + 3)), 5)
    # jib + counter-jib ride up on top of the mast
    bpy.ops.object.empty_add(location=(3.4, 3.0, 1.2))
    top = bpy.context.object
    parts = [box((9.0, 0.5, 0.45), (-2.5, 0, 0), YELLOW), box((3.0, 0.5, 0.45), (3.2, 0, 0), YELLOW),
             box((1.0, 0.9, 0.8), (4.2, 0, -0.5), CONC), box((0.9, 0.9, 0.9), (0.6, 0, -0.6), mat("cab", "#2B3440", rough=0.2))]
    for p in parts:
        p.parent = top
    key(top, "location", 1, (3.4, 3.0, 1.6))
    key(top, "location", m1, (3.4, 3.0, 0.5 + floors + 3.0))
    spin(top, 2, 0.12)
    camera((12.0, -14.0, 6.0), (1.0, 3.0, 7.0), lens=28, moves=[(m1 / N, (12.0, -16.0, 10.0), (1.0, 3.0, 9.0)), (1.0, (10.0, -17.0, 12.0), (1.0, 3.0, 10.0))])
