# ---------------------------------------------------------------- music shots
DESKM = mat("desk_m", "#8A5E35", noise=("#73492A", 6))
WALLM = mat("wall_m", "#E7D9C2")
WOODM = mat("wood_m", "#6B3F22", rough=0.4)
BRASSM = mat("brass_m", "#D4A845", rough=0.3, metal=0.9)
STEELM = mat("steel_m", "#C8CDD2", rough=0.2, metal=1.0)
WAX = mat("wax_m", "#7A4E2D", rough=0.3)
VINYL = mat("vinyl_m", "#141518", rough=0.15)
LABEL = mat("label_m", "#C8312B", rough=0.4)
PLAT = mat("plat_m", "#3A3C40", rough=0.4)
CASS = mat("cass_m", "#2E2F33", rough=0.4)
CASSL = mat("cassl_m", "#F2D27A", rough=0.5)
TAPE = mat("tape_m", "#5A3A22", rough=0.3)
WHITEM = mat("white_m", "#F4F4F2", rough=0.3)
PHONE = mat("phone_m", "#1E2126", rough=0.2)
SCREEN = mat("screen_m", "#2A3F6A", emit=1.0)
GREENM = mat("green_m", "#3BE37A", emit=2.0)
NOTE = mat("note_m", "#1F4FA8", emit=0.6)
SCRATCH = mat("scratch_m", "#F4F4F2", emit=1.5)
FLASH = mat("flash_m", "#FF4D4D", emit=4.0, alpha=0.7)
YEAR = mat("yr_mu", "#F2C14E", emit=1.2)
for _m in (YEAR, NOTE, SCRATCH, FLASH, GREENM, SCREEN):
    _m.shadow_method = "NONE"


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def desk():
    box((12, 6, 1), (0, 0, -0.5), DESKM)
    box((30, 0.3, 20), (0, 2.6, 10), WALLM)


def cam(lens=28):
    camera((0.0, -2.6, 1.7), (0.0, 0.3, -0.05), lens=lens, moves=[(1.0, (0.15, -2.3, 1.6), (0.07, 0.3, -0.03))])


def year(s):
    t = text3d(s, (0.0, 2.3, 1.3), size=0.32, m=YEAR)
    pop_in(t, 8, 8)


def note(loc):
    r = root(loc)
    h = ball(0.06, (0, 0, 0), NOTE, seg=8, squash=0.75)
    h.scale = (1.3, 0.6, 0.75)
    s = box((0.015, 0.015, 0.22), (0.07, 0, 0.11), NOTE)
    fl = box((0.08, 0.015, 0.03), (0.1, 0, 0.2), NOTE, rot=(0, math.radians(-30), 0))
    for o in (h, s, fl):
        o.parent = r
    return r


def notes(src, f0, f1, every=12, seed=0, stop=None):
    rnd = random.Random(seed)
    f = f0
    while f < f1 - 10:
        if stop and stop[0] <= f < stop[1]:
            f += every
            continue
        n = note(src)
        key(n, "location", f, src)
        key(n, "location", min(N, f + 50), (src[0] + rnd.uniform(-0.6, 0.6), src[1] + 0.1, src[2] + 1.3))
        pop_in(n, f, 5)
        pop_out(n, min(N - 1, f + 45), 5)
        f += every


def shot_musicbox():
    m1, m2 = MARKS[1], MARKS[2]
    desk()
    bx = box((1.2, 0.8, 0.35), (0, 0.4, 0.175), WOODM)
    inner = box((1.1, 0.7, 0.35), (0, 0.4, 0.27), None)
    cut(bx, inner)
    lid = box((1.2, 0.05, 0.8), (0, 0.82, 0.75), WOODM, bevel=0.02)
    # drum with pins
    bpy.ops.object.empty_add(location=(-0.05, 0.45, 0.28))
    dr = bpy.context.object
    drum = cyl(0.11, 0.7, (0, 0, 0), BRASSM, rot=(0, math.radians(90), 0), verts=20)
    drum.parent = dr
    rnd = random.Random(1)
    for i in range(40):
        a = rnd.uniform(0, math.tau)
        x = rnd.uniform(-0.32, 0.32)
        p = box((0.012, 0.012, 0.03), (x, 0.12 * math.sin(a), 0.12 * math.cos(a)), STEELM, rot=(-a, 0, 0))
        p.parent = dr
    spin(dr, 0, 3)
    # the comb
    for k in range(14):
        box((0.035, 0.28, 0.01), (-0.33 + k * 0.05, 0.25, 0.35), STEELM)
    # crank
    bpy.ops.object.empty_add(location=(0.62, 0.4, 0.2))
    cr = bpy.context.object
    for o in (box((0.03, 0.03, 0.2), (0, 0, 0.1), BRASSM), cyl(0.025, 0.08, (0.05, 0, 0.2), WOODM, rot=(0, math.radians(90), 0), verts=8)):
        o.parent = cr
    spin(cr, 0, 6)
    notes((0, 0.4, 0.45), 6, N, every=10, seed=1)
    # the same single tune, again and again: one song card
    cam()


def shot_phonograph():
    desk()
    box((0.9, 0.6, 0.3), (0, 0.4, 0.15), WOODM, bevel=0.02)
    bpy.ops.object.empty_add(location=(0, 0.4, 0.45))
    cy = bpy.context.object
    c = cyl(0.12, 0.45, (0, 0, 0), WAX, rot=(0, math.radians(90), 0), verts=20)
    c.parent = cy
    spin(cy, 0, 6)
    box((0.04, 0.04, 0.25), (0.1, 0.3, 0.55), BRASSM)
    horn = cyl(0.05, 1.1, (0.55, 0.7, 1.05), BRASSM, r2=0.45, verts=24, rot=(math.radians(-25), math.radians(40), 0))
    notes((0.75, 0.6, 1.3), 6, int(N * 0.55), every=10, seed=2)
    # a spare cylinder slips and cracks in two
    fh = int(N * 0.6)
    halves = []
    for d in (-1, 1):
        h = cyl(0.12, 0.22, (0, 0, 0), WAX, rot=(0, math.radians(90), 0), verts=20)
        key(h, "location", 1, (-0.9 + d * 0.11, 0.0, 0.9))
        key(h, "location", fh, (-0.9 + d * 0.11, 0.0, 0.9))
        key(h, "location", fh + 8, (-0.9 + d * 0.11, 0.0, 0.12))
        key(h, "location", fh + 20, (-0.9 + d * 0.4, -0.1, 0.12))
        key(h, "rotation_euler", fh + 8, (0, math.radians(90), 0))
        key(h, "rotation_euler", fh + 20, (d * 0.6, math.radians(90), d * 0.8))
    fl = ball(0.25, (-0.9, 0.0, 0.15), FLASH, seg=10)
    pop_in(fl, fh + 8, 2)
    pop_out(fl, fh + 11, 8)
    year("1877")
    cam()


def shot_vinyl():
    desk()
    box((1.4, 1.1, 0.15), (0, 0.35, 0.075), PLAT, bevel=0.02)
    bpy.ops.object.empty_add(location=(-0.1, 0.35, 0.17))
    rec = bpy.context.object
    d = cyl(0.5, 0.012, (0, 0, 0), VINYL, verts=40)
    l = cyl(0.16, 0.014, (0, 0, 0), LABEL, verts=24)
    for o in (d, l):
        o.parent = rec
    for k in range(4):
        g = torus(0.22 + k * 0.07, 0.003, (0, 0, 0.007), mat("groove_m", "#2A2C30"))
        g.parent = rec
    spin(rec, 2, -4)
    arm = root((0.55, 0.75, 0.2))
    a = box((0.04, 0.55, 0.03), (0, -0.27, 0.0), STEELM)
    a.parent = arm
    key(arm, "rotation_euler", 1, (0, 0, math.radians(20)))
    fs = int(N * 0.55)
    key(arm, "rotation_euler", fs, (0, 0, math.radians(20)))
    key(arm, "rotation_euler", fs + 8, (0, 0, math.radians(55)))
    sc = box((0.45, 0.012, 0.004), (0.0, 0.15, 0.185), SCRATCH, rot=(0, 0, math.radians(35)))
    pop_in(sc, fs + 4, 4)
    fl = ball(0.18, (0.05, 0.15, 0.25), FLASH, seg=10)
    pop_in(fl, fs + 6, 2)
    pop_out(fl, fs + 9, 8)
    notes((-0.1, 0.35, 0.3), 6, N, every=10, seed=3, stop=(fs, N))
    # a tall stack of records: too big to carry around
    for i in range(10):
        sl = box((0.7, 0.7, 0.04), (1.25, 0.6, 0.02 + i * 0.045), mat("sleeve%d" % (i % 3), ["#2E6FD8", "#E3A22B", "#5A3A7A"][i % 3]))
        pop_in(sl, 10 + i * 6, 4)
    cam()


def shot_cassette():
    desk()
    r = root((0, 0.3, 0.06))
    body = box((1.0, 0.62, 0.1), (0, 0, 0), CASS, bevel=0.02)
    lab = box((0.8, 0.3, 0.005), (0, 0.08, 0.052), CASSL)
    win = box((0.5, 0.14, 0.006), (0, 0.06, 0.056), mat("win_m", "#1A1A1A", alpha=0.8))
    for o in (body, lab, win):
        o.parent = r
    hubs = []
    for x in (-0.22, 0.22):
        bpy.ops.object.empty_add(location=(x, 0.36, 0.12))
        h = bpy.context.object
        w = cyl(0.06, 0.012, (0, 0, 0), WHITEM, verts=12)
        w.parent = h
        for k in range(6):
            t = box((0.02, 0.09, 0.013), (0, 0, 0), WHITEM, rot=(0, 0, k * math.pi / 6))
            t.parent = h
        hubs.append(h)
    # fast rewind spin, searching for the song
    fr = 20
    spin(hubs[0], 2, -14, f0=fr, f1=int(N * 0.5))
    spin(hubs[1], 2, -14, f0=fr, f1=int(N * 0.5))
    # then the tape tangles out of the bottom
    ft = int(N * 0.55)
    pts = [(0.0, 0.0, 0.07), (-0.2, -0.25, 0.03), (0.15, -0.45, 0.02), (-0.25, -0.6, 0.02), (0.3, -0.75, 0.02), (-0.1, -0.9, 0.02)]
    tp = curve_tube(pts, 0.012, TAPE)
    tp.location = (0, 0.3, 0)
    tp.data.bevel_factor_end = 0.0
    tp.data.keyframe_insert("bevel_factor_end", frame=ft)
    tp.data.bevel_factor_end = 1.0
    tp.data.keyframe_insert("bevel_factor_end", frame=ft + 40)
    year("1963")
    camera((0.0, -1.9, 1.6), (0.0, 0.2, -0.25), lens=32, moves=[(1.0, (0.1, -1.7, 1.5), (0.0, 0.2, -0.22))])


def shot_stream():
    m1 = MARKS[1]
    desk()
    r = root((0, 0.35, 0.03))
    ph = box((0.5, 0.95, 0.05), (0, 0, 0), PHONE, bevel=0.04)
    sc = box((0.44, 0.86, 0.006), (0, 0, 0.028), SCREEN)
    for o in (ph, sc):
        o.parent = r
    # album art and play bar
    art = box((0.3, 0.3, 0.004), (0, 0.15, 0.033), mat("art_m", "#E3802B", emit=0.8))
    art.parent = r
    bar = box((0.34, 0.02, 0.004), (0, -0.1, 0.033), mat("barbg_m", "#5A6A8A", emit=0.5))
    bar.parent = r
    prog = box((0.34, 0.022, 0.005), (-0.17, -0.1, 0.034), GREENM)
    prog.parent = r
    prog.scale = (0.01, 0.022, 0.005)
    key(prog, "scale", 1, (0.01, 0.022, 0.005))
    key(prog, "scale", N, (0.34, 0.022, 0.005))
    key(prog, "location", 1, (-0.17, -0.1, 0.034))
    key(prog, "location", N, (0.0, -0.1, 0.034))
    play = cyl(0.06, 0.006, (0, -0.28, 0.034), GREENM, verts=3)
    play.parent = r
    # song tiles flick past instantly
    for i in range(6):
        tile = box((0.26, 0.26, 0.004), (0, 0.15, 0.036), mat("tile%d" % i, ["#2E6FD8", "#C8312B", "#3BB36A", "#8A3FD1", "#F2B632", "#1FA3A8"][i], emit=0.8))
        tile.parent = r
        pop_in(tile, 20 + i * 18, 3)
        if i < 5:
            pop_out(tile, 38 + i * 18, 1)
    notes((0, 0.4, 0.15), 10, N, every=8, seed=4)
    camera((0.0, -1.8, 1.6), (0.0, 0.35, -0.2), lens=32, moves=[(1.0, (0.1, -1.6, 1.5), (0.0, 0.35, -0.18))])
