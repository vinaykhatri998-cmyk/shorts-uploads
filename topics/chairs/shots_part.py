# ---------------------------------------------------------------- chair shots
SAND = mat("sand_h", "#D9B77E", noise=("#C9A46A", 5))
ROCKH = mat("rock_h", "#8E8A82", rough=0.9, noise=("#77736C", 4))
LOGM = mat("log_h", "#6B4A2E", noise=("#59391F", 6))
LOGEND = mat("loge_h", "#C9A36A")
DAMP = mat("damp_h", "#7FC4F0", rough=0.1, emit=0.6)
WOODH = mat("wood_h", "#A8743F", noise=("#8F5F30", 6))
WOODD = mat("woodd_h", "#6B4423")
FLOOR = mat("floor_h", "#9C6B3E", noise=("#83562E", 8))
WALL = mat("wall_h", "#E7D9C2")
VELVET = mat("velvet_h", "#9B2D30", rough=0.95)
VELD = mat("veld_h", "#7A2023", rough=0.95)
SPRING = mat("spring_h", "#C9CED4", rough=0.3, metal=0.9)
MESH = mat("mesh_h", "#2B2E34", rough=0.6)
PLAST = mat("plast_h", "#3A3D44", rough=0.4)
CHROME = mat("chrome_h", "#D0D4D8", rough=0.2, metal=0.9)
SCREEN = mat("screen_h", "#6FC3FF", emit=1.5)
DESKH = mat("desk_h", "#E9E4DA")
ACHE = mat("ache_h", "#FF3B30", emit=3.0, alpha=0.75)
ACHE.shadow_method = "NONE"
YEAR = mat("yr_h", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"
SHIRT = mat("shirt_h", "#3A6EA5")
PANTS = mat("pants_h", "#2F3A4A")
SKINH = mat("skin_h", "#E0A982")


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def kid(parent, o):
    o.parent = parent
    return o


def sitter(loc, rot_z=0.0, s=1.0, shirt=SHIRT):
    """seated figure facing -y. returns (root, torso_root). root sits at the hip point"""
    r = empty(loc)
    r.rotation_euler = (0, 0, rot_z)
    t = kid(r, empty((0, 0, 0)))
    kid(t, cyl(0.17 * s, 0.6 * s, (0, 0, 0.3 * s), shirt, verts=14))
    kid(t, ball(0.14 * s, (0, 0, 0.75 * s), SKINH, seg=14))
    for x in (-0.1, 0.1):
        kid(r, box((0.14 * s, 0.46 * s, 0.15 * s), (x * s, -0.2 * s, 0.03 * s), PANTS, bevel=0.03))
        kid(r, box((0.13 * s, 0.13 * s, 0.48 * s), (x * s, -0.4 * s, -0.22 * s), PANTS, bevel=0.03))
        kid(r, box((0.14 * s, 0.24 * s, 0.07 * s), (x * s, -0.48 * s, -0.44 * s), WOODD, bevel=0.02))
    return r, t


def wiggle(o, f0, f1, amp=6, every=10, seed=0, axis=1):
    rnd = random.Random(seed)
    base = tuple(o.rotation_euler)
    f = f0
    while f < f1:
        v = list(base)
        v[axis] = base[axis] + math.radians(rnd.uniform(-amp, amp))
        key(o, "rotation_euler", f, tuple(v))
        f += every
    key(o, "rotation_euler", f1, base)


def ache(loc, f0, r=0.09):
    a = ball(r, loc, ACHE, seg=12)
    key(a, "scale", 1, (0, 0, 0))
    key(a, "scale", f0, (0, 0, 0))
    f = f0 + 6
    while f < N:
        key(a, "scale", f, (1.3, 1.3, 1.3))
        key(a, "scale", f + 8, (0.8, 0.8, 0.8))
        f += 16
    return a


def year(s, loc, size=0.4):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def room():
    box((30, 20, 1), (0, 0, -0.5), FLOOR)
    box((30, 0.3, 20), (0, 2.2, 10), WALL)
    box((0.3, 30, 20), (-2.6, 0, 10), WALL)


def shot_rock():
    m1, m2 = MARKS[1], MARKS[2]
    ground(m=SAND)
    rnd = random.Random(3)
    for i in range(10):
        ball(rnd.uniform(0.15, 0.35), (rnd.uniform(-4, 4), rnd.uniform(1.5, 8), 0), ROCKH, seg=8, squash=0.5)
    # the lumpy rock seat
    ball(0.5, (0, 0.5, 0.15), ROCKH, seg=10, squash=0.75)
    ball(0.25, (0.25, 0.35, 0.42), ROCKH, seg=8, squash=0.7)
    r, t = sitter((0, 0.55, 0.6), shirt=mat("tunic", "#8A5A3A"))
    wiggle(r, 60, N - 10, amp=7, every=12, seed=1, axis=1)
    wiggle(t, 60, N - 10, amp=8, every=14, seed=2, axis=0)
    # a log nearby with damp drops
    cyl(0.25, 1.6, (1.6, 1.2, 0.25), LOGM, rot=(0, math.radians(90), math.radians(20)), verts=14)
    for k in range(8):
        d = ball(0.05, (1.0 + k * 0.17, 0.95 + k * 0.06, 0.5 + rnd.uniform(-0.03, 0.03)), DAMP, seg=8)
        pop_in(d, m2 - 20 + k * 3, 6)
    for k in range(6):
        d = ball(0.045, (-0.35 + k * 0.14, 0.15, 0.45 + rnd.uniform(0, 0.08)), DAMP, seg=8)
        pop_in(d, m2 - 10 + k * 3, 6)
    # a plank on bumps rocks back and forth: nothing sits level
    ball(0.12, (-1.2, 0.3, 0.0), ROCKH, seg=8)
    ball(0.1, (-0.75, 0.3, 0.0), ROCKH, seg=8, squash=0.6)
    pv = empty((-1.2, 0.3, 0.12))
    kid(pv, box((1.1, 0.4, 0.06), (0.25, 0, 0.03), WOODH))
    kid(pv, cyl(0.08, 0.16, (0.35, 0, 0.14), LOGEND, verts=12))
    f = m2 + 30
    while f < N - 10:
        key(pv, "rotation_euler", f, (0, math.radians(-12), 0))
        key(pv, "rotation_euler", f + 10, (0, math.radians(6), 0))
        f += 20
    camera((1.3, -3.2, 1.3), (0.0, 0.6, 0.2), lens=32, moves=[(m1 / N, (1.0, -2.9, 1.25), (0.0, 0.6, 0.2)), (1.0, (0.3, -2.9, 1.25), (-0.3, 0.6, 0.15))])


def stool(loc, legs=3, h=0.55, r=0.32, m=WOODH):
    root = empty(loc)
    kid(root, cyl(r, 0.07, (0, 0, h), m, verts=24))
    for k in range(legs):
        a = k * math.tau / legs + 0.3
        kid(root, box((0.05, 0.05, h + 0.05), (0.6 * r * math.cos(a), 0.6 * r * math.sin(a), h / 2), WOODD,
                      rot=(-0.18 * math.sin(a), 0.18 * math.cos(a), 0)))
    return root


def shot_stool():
    room()
    rnd = random.Random(4)
    for i in range(14):
        ball(rnd.uniform(0.06, 0.1), (rnd.uniform(-2.5, 2.5), rnd.uniform(-1, 1.5), 0), FLOOR, seg=8, squash=0.4)
    # four legs rock on a bumpy floor, three legs stay put
    s4 = stool((-1.3, 0.8, 0), legs=4, h=0.5, r=0.26, m=WOODD)
    f = 15
    while f < int(N * 0.45):
        key(s4, "rotation_euler", f, (math.radians(4), 0, 0))
        key(s4, "rotation_euler", f + 6, (math.radians(-4), 0, 0))
        f += 12
    stool((0.2, 0.6, 0))
    r, t = sitter((0.2, 0.6, 0.62))
    fs = int(N * 0.55)
    key(t, "rotation_euler", fs, (0, 0, 0))
    key(t, "rotation_euler", fs + 40, (math.radians(25), 0, 0))
    ache((0.38, 0.72, 0.95), fs + 30, r=0.1)
    camera((1.8, -2.5, 1.3), (-0.4, 0.6, 0.4), lens=32, moves=[(1.0, (1.5, -2.3, 1.3), (-0.2, 0.6, 0.45))])


def wood_chair(loc):
    root = empty(loc)
    kid(root, box((0.6, 0.55, 0.06), (0, 0, 0.5), WOODH, bevel=0.01))
    for x in (-0.26, 0.26):
        for y in (-0.24, 0.24):
            kid(root, box((0.05, 0.05, 0.5), (x, y, 0.25), WOODD))
        kid(root, box((0.05, 0.05, 0.75), (x, 0.25, 0.9), WOODD))
    for z in (0.75, 0.95, 1.15):
        kid(root, box((0.52, 0.04, 0.08), (0, 0.25, z), WOODH))
    return root


def shot_chair():
    room()
    wood_chair((0, 0.6, 0))
    r, t = sitter((0, 0.55, 0.6), shirt=mat("vest", "#4E8C5A"))
    t.rotation_euler = (math.radians(-6), 0, 0)
    f2 = int(N * 0.45)
    wiggle(r, f2, N - 4, amp=6, every=10, seed=5, axis=1)
    for x in (-0.1, 0.1):
        ache((x * 2.2, 0.4, 0.64), f2 + 5, r=0.07)
    ache((0.2, 0.7, 0.95), f2 + 15, r=0.08)
    camera((1.5, -2.2, 1.35), (0.0, 0.6, 0.45), lens=32, moves=[(1.0, (1.2, -2.0, 1.3), (0.0, 0.6, 0.5))])


def shot_armchair():
    room()
    A = empty((0, 0.6, 0))
    kid(A, box((0.9, 0.8, 0.3), (0, 0, 0.2), VELD, bevel=0.06))
    for x in (-0.48, 0.48):
        kid(A, box((0.16, 0.8, 0.6), (x, 0, 0.35), VELVET, bevel=0.07))
    kid(A, box((1.1, 0.2, 1.0), (0, 0.38, 0.7), VELVET, bevel=0.08))
    # springs appear first, then the padding drops on
    sp = []
    for x in (-0.25, 0, 0.25):
        for y in (-0.2, 0.15):
            g = empty((x, 0.6 + y, 0.35))
            for k in range(4):
                kid(g, torus(0.09, 0.012, (0, 0, k * 0.045), SPRING))
            pop_in(g, 10 + len(sp) * 4, 8)
            sp.append(g)
    cush = box((0.8, 0.72, 0.16), (0, 0.55, 0.6), VELVET, bevel=0.06)
    key(cush, "location", 1, (0, 0.55, 1.6))
    key(cush, "location", 45, (0, 0.55, 1.6))
    key(cush, "location", 58, (0, 0.55, 0.6))
    cush.hide_render = True
    cush.keyframe_insert("hide_render", frame=1)
    cush.keyframe_insert("hide_render", frame=44)
    cush.hide_render = False
    cush.keyframe_insert("hide_render", frame=45)
    # someone slumps in it at a desk
    fs = int(N * 0.45)
    r, t = sitter((0, 0.5, 0.6), shirt=mat("suit", "#3A3D55"))
    r.hide_render = True
    for o in [r] + list(r.children_recursive):
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=1)
        o.keyframe_insert("hide_render", frame=fs - 1)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=fs)
    key(t, "rotation_euler", fs, (math.radians(-12), 0, 0))
    key(t, "rotation_euler", fs + 30, (math.radians(30), 0, 0))
    desk = box((1.6, 0.6, 0.05), (0, -0.45, 0.78), WOODD)
    show_at(desk, fs)
    for x in (-0.7, 0.7):
        show_at(box((0.06, 0.5, 0.78), (x, -0.45, 0.39), WOODD), fs)
    ache((0.16, 0.62, 1.3), fs + 35, r=0.08)
    ache((0.22, 0.6, 0.85), fs + 45, r=0.09)
    year("1800s", (-0.6, 1.9, 1.75), size=0.4)
    camera((2.6, -1.4, 1.6), (-0.2, 0.75, 0.45), lens=32, moves=[(1.0, (2.4, -1.1, 1.55), (-0.2, 0.75, 0.5))])


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def shot_office():
    m1 = MARKS[1]
    room()
    # desk with a glowing monitor
    box((1.8, 0.7, 0.05), (0, -0.6, 0.74), DESKH)
    for x in (-0.85, 0.85):
        box((0.05, 0.6, 0.74), (x, -0.6, 0.37), PLAST)
    box((0.7, 0.04, 0.42), (0, -0.85, 1.1), PLAST)
    box((0.64, 0.01, 0.36), (0, -0.83, 1.1), SCREEN)
    C = empty((0, 0.4, 0))
    base = kid(C, empty((0, 0, 0)))
    for k in range(5):
        a = k * math.tau / 5
        kid(base, box((0.34, 0.05, 0.04), (0.17 * math.cos(a), 0.17 * math.sin(a), 0.08), PLAST, rot=(0, 0, a)))
        kid(base, ball(0.04, (0.34 * math.cos(a), 0.34 * math.sin(a), 0.04), PLAST, seg=8))
    lift = kid(C, empty((0, 0, 0)))
    kid(lift, cyl(0.035, 0.4, (0, 0, 0.3), CHROME, verts=12))
    seat = kid(lift, empty((0, 0, 0)))
    kid(seat, box((0.55, 0.52, 0.09), (0, 0, 0.5), MESH, bevel=0.03))
    kid(seat, box((0.5, 0.06, 0.7), (0, 0.3, 0.95), MESH, bevel=0.04))
    kid(seat, box((0.3, 0.07, 0.18), (0, 0.27, 0.72), PLAST, bevel=0.03))
    for x in (-0.3, 0.3):
        kid(seat, box((0.04, 0.04, 0.22), (x, 0.08, 0.62), PLAST))
        kid(seat, box((0.08, 0.3, 0.04), (x, 0.02, 0.74), PLAST, bevel=0.01))
    sr, st = sitter((0, 0, 0.6), shirt=mat("tee", "#E3802B"))
    sr.parent = seat
    sr.location = (0, 0.0, 0.6)
    # roll back, swivel round, raise the seat, roll in to the desk upright
    key(C, "location", 1, (-0.2, 1.1, 0))
    key(C, "location", 70, (-0.2, 1.1, 0))
    key(C, "location", 110, (0.0, 0.4, 0))
    key(seat, "rotation_euler", 1, (0, 0, math.radians(-90)))
    key(seat, "rotation_euler", 20, (0, 0, math.radians(-90)))
    key(seat, "rotation_euler", 60, (0, 0, 0))
    key(lift, "location", 120, (0, 0, -0.08))
    key(lift, "location", 150, (0, 0, 0.04))
    key(C, "location", 200, (0.0, 0.4, 0))
    key(C, "location", 230, (0.0, 0.15, 0))
    key(st, "rotation_euler", 120, (math.radians(-8), 0, 0))
    key(st, "rotation_euler", 160, (0, 0, 0))
    camera((2.8, -1.2, 1.6), (0.0, 0.45, 0.5), lens=30, moves=[(m1 / N, (2.6, -1.0, 1.6), (0.0, 0.45, 0.55)), (1.0, (2.5, -0.9, 1.55), (0.0, 0.45, 0.55))])
