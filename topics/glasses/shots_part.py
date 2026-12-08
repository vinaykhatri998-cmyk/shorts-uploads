# ---------------------------------------------------------------- glasses shots
PAGE = mat("page_g", "#F4EFE2")
TEXTM = mat("textm", "#3A2A1A")
LENSM = mat("lensm", "#CFE8F7", rough=0.05, alpha=0.35, spec=0.8)
STONEL = mat("stonel", "#DCEFFA", rough=0.05, alpha=0.45, spec=0.8)
FRAME_W = mat("frame_w", "#6B4426", noise=("#563519", 6))
FRAME_M = mat("frame_m", "#C9A64A", metal=0.9, rough=0.3)
FRAME_B = mat("frame_b", "#22252A", rough=0.3)
SKINF = mat("skin_g", "#E0A982")
EYEW = mat("eyew", "#FFFFFF")
IRIS = mat("iris", "#3A6EA5")
PUPIL = mat("pupil", "#111111")
FOG = mat("fog", "#E8E8E8", alpha=0.75)
DESK = mat("desk_g", "#9B7A55", noise=("#86663F", 6))
CANDLE = mat("candle_g", "#F2E6C8")
YEAR = mat("yr_gl", "#F2C14E", emit=1.2)
for _m in (YEAR, FOG, LENSM, STONEL):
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


def desk(wall="#E7D9C2"):
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 3.0, 15), mat("wall_" + wall, wall))


def book(loc=(0, 0.3, 0.0), lines=7):
    x, y, z = loc
    box((1.8, 1.3, 0.08), (x, y, z + 0.04), mat("cover", "#7A1E2E"))
    box((1.7, 1.2, 0.02), (x, y, z + 0.09), PAGE)
    rows = []
    for r in range(lines):
        yy = y + 0.45 - r * 0.15
        for c in range(2):
            xx = x - 0.42 + c * 0.84
            rows.append(box((0.68, 0.04, 0.012), (xx, yy, z + 0.105), TEXTM))
    return rows


def head(loc, s=1.0):
    """Head facing -y. Returns head empty and nose/ear anchor points."""
    bpy.ops.object.empty_add(location=loc)
    h = bpy.context.object
    parts = [ball(0.7 * s, (0, 0, 0), SKINF, seg=20),
             box((0.14 * s, 0.25 * s, 0.3 * s), (0, -0.7 * s, -0.08 * s), SKINF, bevel=0.05),
             ball(0.15 * s, (-0.7 * s, 0, 0), SKINF, seg=10, squash=1.3),
             ball(0.15 * s, (0.7 * s, 0, 0), SKINF, seg=10, squash=1.3)]
    for ex in (-0.26, 0.26):
        parts.append(ball(0.13 * s, (ex * s, -0.6 * s, 0.12 * s), EYEW, seg=12))
        parts.append(ball(0.07 * s, (ex * s, -0.71 * s, 0.12 * s), IRIS, seg=10))
        parts.append(ball(0.035 * s, (ex * s, -0.77 * s, 0.12 * s), PUPIL, seg=8))
    parts.append(cyl(0.25 * s, 0.6 * s, (0, 0, -0.9 * s), SKINF, verts=16))
    parts.append(cyl(0.9 * s, 1.0 * s, (0, 0, -1.6 * s), mat("shirt_g", "#3A6EA5"), verts=20))
    for o in parts:
        o.parent = h
    return h


def specs(loc, frame_m, arms=False, bifocal=False, rnd_lens=0.2):
    bpy.ops.object.empty_add(location=loc)
    e = bpy.context.object
    parts = []
    for ex in (-0.28, 0.28):
        parts.append(torus(rnd_lens, 0.025, (ex, 0, 0), frame_m, rot=(math.radians(90), 0, 0)))
        parts.append(cyl(rnd_lens - 0.01, 0.02, (ex, 0, 0), LENSM, rot=(math.radians(90), 0, 0), verts=20))
        if bifocal:
            parts.append(box((rnd_lens * 1.6, 0.03, 0.015), (ex, -0.01, -0.04), frame_m))
    parts.append(beam((-0.08, 0, 0.04), (0.08, 0, 0.04), 0.025, frame_m))
    if arms:
        for ex in (-0.48, 0.48):
            parts.append(beam((ex, 0, 0.0), (ex * 1.4, 0.75, 0.0), 0.02, frame_m))
    for o in parts:
        o.parent = e
    return e


def shot_blur():
    m2 = MARKS[2]
    desk()
    rows = book()
    # page text fogs over (blur) as the reader's eyes age
    fog = box((1.75, 1.25, 0.02), (0, 0.3, 0.13), FOG)
    fs = tuple(fog.scale)
    key(fog, "scale", 1, (0, 0, 0))
    key(fog, "scale", m2 - 20, (0, 0, 0))
    key(fog, "scale", m2 + 30, fs)
    cyl(0.12, 0.5, (1.4, 1.0, 0.25), CANDLE, verts=12)
    flame((1.4, 1.0, 0.5), s=0.6, seed=2)
    point_light((1.4, 0.9, 0.8), 25, seed=3)
    # a tool falls from a hand: work stopped
    pen = cyl(0.03, 0.7, (-1.2, 0.0, 0.6), mat("quill_g", "#F4F4F2"), rot=(0, math.radians(60), 0), verts=6)
    key(pen, "location", m2 + 80, (-1.2, 0.0, 0.6))
    key(pen, "location", m2 + 100, (-1.3, -0.2, 0.03))
    key(pen, "rotation_euler", m2 + 80, (0, math.radians(60), 0))
    key(pen, "rotation_euler", m2 + 100, (0, math.radians(90), math.radians(30)))
    camera((0.2, -2.6, 2.2), (0, 0.3, 0.1), lens=30, moves=[(m2 / N, (0.2, -2.2, 2.0), (0, 0.3, 0.1)), (1.0, (0.1, -1.8, 1.7), (0, 0.3, 0.1))])


def shot_stone():
    desk()
    rows = book()
    fog = box((1.75, 1.25, 0.02), (0, 0.3, 0.13), FOG)
    st = ball(0.3, (-0.4, 0.75, 0.2), STONEL, seg=18, squash=0.45)
    # slides along a line, then back to the next one, magnified text under it
    mag = box((0.55, 0.06, 0.02), (-0.4, 0.75, 0.24), TEXTM)
    path = []
    for r in range(4):
        yy = 0.75 - r * 0.15
        path += [(-0.4, yy), (0.4, yy)]
    seg = int((N - 10) / len(path))
    for i, (x, y) in enumerate(path):
        key(st, "location", 5 + i * seg, (x, y, 0.2))
        key(mag, "location", 5 + i * seg, (x, y, 0.24))
    camera((0.2, -2.2, 1.9), (0, 0.4, 0.1), lens=30, moves=[(1.0, (0.1, -1.9, 1.7), (0, 0.4, 0.1))])


def shot_rivet():
    desk("#DCE6EA")
    h = head((0, 0.6, 1.6))
    sp = specs((0, -0.15, 1.72), FRAME_W, arms=False)
    # perched on the nose, then it slips down and falls
    f0 = int(N * 0.55)
    key(sp, "location", 1, (0, -0.25, 2.6))
    key(sp, "location", 25, (0, -0.15, 1.72))
    key(sp, "location", f0, (0, -0.15, 1.72))
    key(sp, "location", f0 + 18, (0, -0.2, 1.55))
    key(sp, "location", f0 + 40, (0.2, -0.6, 0.05))
    key(sp, "rotation_euler", f0 + 18, (0, 0, 0))
    key(sp, "rotation_euler", f0 + 40, (math.radians(70), 0, math.radians(20)))
    yr = text3d("1280s", (0, 0.2, 2.75), size=0.35, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.6, -3.4, 1.9), (0, 0.4, 1.5), lens=30, moves=[(1.0, (0.4, -3.0, 1.8), (0, 0.4, 1.4))])


def shot_temple():
    desk("#DCE6EA")
    h = head((0, 0.6, 1.6))
    sp = specs((0, 0, 0), FRAME_M, arms=True, bifocal=True)
    sp.parent = h
    key(sp, "location", 1, (0, -1.2, 0.12))
    key(sp, "location", 25, (0, -0.75, 0.12))
    # head nods: glasses stay on
    for f in range(40, N, 30):
        key(h, "rotation_euler", f, (0, 0, 0))
        key(h, "rotation_euler", f + 15, (math.radians(15), 0, 0))
    yr = text3d("1780s", (0, 0.2, 2.75), size=0.35, m=YEAR)
    pop_in(yr, int(N * 0.45), 8)
    camera((1.6, -3.0, 2.0), (0, 0.3, 1.6), lens=30, moves=[(1.0, (1.2, -2.8, 1.9), (0, 0.3, 1.6))])


def shot_contact():
    m1 = MARKS[1]
    desk("#DCE6EA")
    h = head((0, 0.6, 1.6))
    # heavy glass specs crack, swap to light plastic frames, then a contact lens
    old = specs((0, -0.15, 1.72), FRAME_B, arms=True)
    crack = [beam((-0.36, -0.17, 1.82), (-0.2, -0.17, 1.62), 0.008, mat("crk", "#FFFFFF", emit=2.0)),
             beam((-0.2, -0.17, 1.62), (-0.32, -0.17, 1.58), 0.008, mat("crk", "#FFFFFF", emit=2.0))]
    for c in crack:
        show_at(c, 40)
    f_swap = int(N * 0.3)
    for o in [old] + list(old.children) + crack:
        hide_at(o, f_swap)
    new = specs((0, -0.15, 1.72), mat("frame_p", "#2F7BE0", rough=0.3), arms=True)
    for o in [new] + list(new.children):
        show_at(o, f_swap)
    f_c = int(N * 0.6)
    for o in list(new.children):
        hide_at(o, f_c)
    cl = cyl(0.12, 0.02, (0.26, -1.0, 1.72), STONEL, rot=(math.radians(90), 0, 0), verts=20)
    show_at(cl, f_c - 10)
    key(cl, "location", f_c - 10, (0.6, -1.0, 1.72))
    key(cl, "location", f_c + 20, (0.26, -0.78, 1.72))
    camera((0.4, -3.0, 1.9), (0, 0.3, 1.6), lens=30, moves=[(m1 / N, (0.3, -2.2, 1.8), (0.15, 0.3, 1.7)), (1.0, (0.4, -3.0, 2.0), (0, 0.3, 1.6))])
