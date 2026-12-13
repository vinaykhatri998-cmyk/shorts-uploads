# ---------------------------------------------------------------- helmet shots
LEATHER = mat("leather_h", "#7A4E2D", rough=0.7)
BRONZE = mat("bronze_h", "#B8863B", rough=0.3, metal=0.9)
STEELH = mat("steel_h", "#5E6B4E", rough=0.5, metal=0.5)
SHELL = mat("shell_h", "#2E6FD8", rough=0.25)
FOAM = mat("foam_h", "#F2F2EA", rough=0.9)
YELLOWH = mat("yellow_h", "#F2B632", rough=0.35)
REDH = mat("red_h", "#C8312B", rough=0.3)
BLADE = mat("blade_h", "#C8CDD2", rough=0.2, metal=1.0)
HILT = mat("hilt_h", "#4A3322")
FLASH = mat("flash_h", "#FF4D4D", emit=4.0, alpha=0.7)
SPARK = mat("spark_h", "#FFE07A", emit=6.0)
SHOCK = mat("shock_h", "#FF8A3D", emit=3.0, alpha=0.6)
SOFT = mat("soft_h", "#7BE36A", emit=2.0, alpha=0.6)
SWEATH = mat("sweat_h", "#8FC9EC", emit=0.6)
HEAT = mat("heat_h", "#FF8A3D", emit=1.5, alpha=0.4)
STONEH = mat("stone_h", "#8E8A82", noise=("#77736B", 6))
YEAR = mat("yr_hn", "#F2C14E", emit=1.2)
for _m in (YEAR, FLASH, SPARK, SHOCK, SOFT, HEAT):
    _m.shadow_method = "NONE"

HEAD = (0.0, 0.0, 2.25)
HR = 0.39


def root(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def figure(x=0.0, shirt="#3A6EA5", s=3.0):
    p = person(x, 0, 0, s=s, shirt=mat("shirt" + shirt, shirt))
    return p


def dome(r, m, loc, brim=0.0, brim_m=None, crest=None):
    d = ball(r, loc, m, seg=24)
    c = box((3 * r, 3 * r, 1.5 * r), (loc[0], loc[1], loc[2] - 0.75 * r + 0.02), None)
    cut(d, c)
    out = [d]
    if brim:
        out.append(cyl(r + brim, 0.04, (loc[0], loc[1], loc[2] + 0.02), brim_m or m, verts=24))
    if crest:
        cr = box((0.08, r * 1.6, 0.35), (loc[0], loc[1], loc[2] + r + 0.12), crest)
        out.append(cr)
    return out


def scene():
    ground(m=SAND)
    box((40, 0.3, 20), (0, 6, 10), mat("wall_h", "#E7D9C2"))


def sword(f_swing, hit_x=0.25, through=False):
    bpy.ops.object.empty_add(location=(1.6, -0.2, 2.2))
    piv = bpy.context.object
    bl = box((1.4, 0.04, 0.14), (-0.7, 0, 0), BLADE)
    hl = box((0.3, 0.08, 0.1), (0.15, 0, 0), HILT)
    gd = box((0.06, 0.08, 0.35), (0.0, 0, 0), HILT)
    for o in (bl, hl, gd):
        o.parent = piv
    piv.location = (1.6, -0.2, 3.2)
    key(piv, "rotation_euler", 1, (0, math.radians(-40), 0))
    key(piv, "rotation_euler", f_swing - 12, (0, math.radians(-60), 0))
    if through:
        key(piv, "rotation_euler", f_swing, (0, math.radians(15), 0))
        key(piv, "rotation_euler", f_swing + 6, (0, math.radians(45), 0))
    else:
        key(piv, "rotation_euler", f_swing, (0, math.radians(8), 0))
        key(piv, "rotation_euler", f_swing + 8, (0, math.radians(-50), 0))
    return piv


def cam(lens=32):
    camera((1.6, -4.6, 2.9), (0.2, 0, 1.75), lens=lens, moves=[(1.0, (1.2, -4.2, 2.8), (0.1, 0, 1.78))])


def shot_leather():
    m1, m2 = MARKS[1], MARKS[2]
    scene()
    figure()
    dome(HR + 0.04, LEATHER, HEAD)
    # stitched band
    torus(HR + 0.04, 0.025, (0, 0, HEAD[2] + 0.04), mat("stitch_h", "#4A3322"))
    f1 = m2 + 40
    sword(f1, through=True)
    fl = ball(0.35, (0.3, -0.1, 2.5), FLASH, seg=10)
    pop_in(fl, f1, 2)
    pop_out(fl, f1 + 3, 8)
    # an arrow sticks right through the cap
    ar = root((0, 0, 0))
    shaft = cyl(0.02, 1.2, (0, 0, 0), mat("shaft_h", "#9B6B3D"), rot=(0, math.radians(90), 0), verts=6)
    tip = cyl(0.05, 0.12, (-0.65, 0, 0), BLADE, rot=(0, math.radians(-90), 0), verts=6, r2=0.0)
    fe = box((0.2, 0.01, 0.1), (0.55, 0, 0), mat("fletch_h", "#F4F4F2"))
    for o in (shaft, tip, fe):
        o.parent = ar
    fa = f1 + 60
    key(ar, "location", 1, (6.0, -0.3, 2.6))
    key(ar, "location", fa, (6.0, -0.3, 2.6))
    key(ar, "location", fa + 8, (0.85, -0.1, 2.5))
    fl2 = ball(0.3, (0.3, -0.1, 2.5), FLASH, seg=10)
    pop_in(fl2, fa + 8, 2)
    pop_out(fl2, fa + 11, 8)
    cam()


def shot_bronze():
    scene()
    p = figure(shirt="#C8553D")
    out = dome(HR + 0.05, BRONZE, HEAD, crest=REDH)
    out.append(box((0.08, 0.06, 0.32), (0, -HR - 0.02, HEAD[2] - 0.12), BRONZE))
    f1 = 40
    sword(f1)
    for i in range(10):
        s = ball(0.035, (0.35, -0.2, 2.55), SPARK, seg=6)
        pop_in(s, f1, 1)
        a = i * 0.63
        key(s, "location", f1, (0.35, -0.2, 2.55))
        key(s, "location", f1 + 10, (0.35 + 0.8 * math.cos(a), -0.4, 2.55 + 0.8 * math.sin(a)))
        pop_out(s, f1 + 10, 3)
    # then the weight and heat: head sags, sweat drips, heat shimmers
    fh = 100
    hd = [o for o in p.children][0]
    for o in out:
        o.parent = hd
        o.matrix_parent_inverse = hd.matrix_world.inverted()
    key(hd, "location", fh, tuple(hd.location))
    key(hd, "location", fh + 30, (hd.location.x, hd.location.y - 0.05, hd.location.z - 0.12))
    key(hd, "rotation_euler", fh + 30, (math.radians(14), 0, 0))
    for i in range(5):
        d = ball(0.04, (-0.25 + i * 0.12, -0.36, 2.1), SWEATH, seg=6, squash=1.4)
        f = fh + i * 12
        key(d, "location", f, (-0.25 + i * 0.12, -0.36, 2.1))
        key(d, "location", f + 20, (-0.25 + i * 0.12, -0.4, 1.4))
        pop_in(d, f, 3)
        pop_out(d, f + 20, 2)
    for i in range(8):
        hq = ball(0.08, (random.Random(i).uniform(-0.4, 0.4), -0.1, 2.7), HEAT, seg=6)
        f = fh + i * 10
        key(hq, "location", f, tuple(hq.location))
        key(hq, "location", f + 30, (hq.location.x, -0.1, 3.4))
        pop_in(hq, f, 3)
        pop_out(hq, f + 30, 3)
    cam()


def shot_steel():
    scene()
    p = figure(shirt="#5E6B4E")
    hd = p.children[0]
    out = dome(HR + 0.05, STEELH, HEAD, brim=0.16, brim_m=STEELH)
    for o in out:
        o.parent = hd
        o.matrix_parent_inverse = hd.matrix_world.inverted()
    # a rock hits the helmet: it doesn't break, but the shock rings into the head
    fh = 70
    rk = ball(0.22, (0, 0, 0), STONEH, seg=8)
    key(rk, "location", 1, (2.5, -0.1, 5.0))
    key(rk, "location", fh - 16, (2.5, -0.1, 5.0))
    key(rk, "location", fh, (0.3, -0.1, 2.75))
    key(rk, "location", fh + 20, (1.6, -0.6, 0.2))
    key(hd, "location", fh, tuple(hd.location))
    key(hd, "location", fh + 3, (hd.location.x - 0.12, hd.location.y, hd.location.z - 0.08))
    key(hd, "location", fh + 12, tuple(hd.location))
    for i in range(3):
        rg = torus(0.3, 0.03, (0, 0, HEAD[2] + 0.1), SHOCK, rot=(0, math.radians(90), 0))
        f = fh + i * 6
        pop_in(rg, f, 2, final=(1, 1, 1))
        key(rg, "scale", f + 14, (2.4, 2.4, 2.4))
        pop_out(rg, f + 14, 2)
    sh2 = ball(0.18, HEAD, SHOCK, seg=10)
    pop_in(sh2, fh, 2)
    pop_out(sh2, fh + 12, 6)
    # repeat once more later
    fh2 = 160
    rk2 = ball(0.2, (0, 0, 0), STONEH, seg=8)
    key(rk2, "location", 1, (-2.5, -0.1, 5.0))
    key(rk2, "location", fh2 - 16, (-2.5, -0.1, 5.0))
    key(rk2, "location", fh2, (-0.3, -0.1, 2.75))
    key(rk2, "location", fh2 + 20, (-1.6, -0.6, 0.2))
    sh3 = ball(0.18, HEAD, SHOCK, seg=10)
    pop_in(sh3, fh2, 2)
    pop_out(sh3, fh2 + 12, 6)
    cam()


def shot_foam():
    ground(m=mat("road_h", "#5C5A56"))
    box((40, 0.3, 20), (0, 6, 10), mat("wall_h", "#E7D9C2"))
    # cut-away helmet on a head: hard shell outside, thick white foam inside
    hz = 1.0
    ball(0.58, (0, 0.3, hz), mat("skin_f", "#E0A982"), seg=20)
    cyl(0.3, 1.0, (0, 0.3, hz - 0.8), mat("neck_f", "#E0A982"), verts=16)
    outer = dome(0.9, SHELL, (0, 0.3, hz))[0]
    foam = dome(0.84, FOAM, (0, 0.3, hz))[0]
    inner = ball(0.6, (0, 0.3, hz), None, seg=20)
    cut(foam, inner)
    cut(outer, ball(0.845, (0, 0.3, hz), None, seg=24))
    cut(outer, box((3, 1.5, 3), (0, 0.3 - 0.75, hz), None))
    cut(foam, box((3, 1.5, 3), (0, 0.3 - 0.75, hz), None))
    for o in (outer, foam):
        for pg in o.data.polygons:
            pg.use_smooth = False
        o.data.use_auto_smooth = False
    # a heavy rock drops onto the top: the foam squashes and soaks up the hit
    fhit = 50
    rk = ball(0.3, (0, 0, 0), STONEH, seg=8)
    key(rk, "location", 1, (0, 0.3, 5.0))
    key(rk, "location", fhit - 18, (0, 0.3, 5.0))
    key(rk, "location", fhit, (0, 0.3, hz + 1.2))
    key(rk, "location", fhit + 20, (1.4, 0.0, 0.3))
    for o in (foam, outer):
        key(o, "scale", fhit, (1, 1, 1))
        key(o, "location", fhit, tuple(o.location))
    key(foam, "scale", fhit + 5, (1.03, 1.03, 0.9))
    key(foam, "scale", fhit + 40, (1.02, 1.02, 0.94))
    key(outer, "location", fhit + 5, (0, 0.3, hz - 0.06))
    key(outer, "location", fhit + 40, (0, 0.3, hz - 0.04))
    for i in range(2):
        rg = torus(0.6, 0.04, (0, 0.3, hz + 0.95), SOFT)
        f = fhit + i * 8
        pop_in(rg, f, 2, final=(1, 1, 1))
        key(rg, "scale", f + 20, (1.8, 1.8, 1.8))
        pop_out(rg, f + 20, 3)
    yr = text3d("1975", (0.0, 3.0, 3.4), size=0.6, m=YEAR)
    pop_in(yr, 8, 8)
    camera((2.0, -4.6, 2.6), (0.2, 0.3, 0.55), lens=32, moves=[(1.0, (1.5, -4.1, 2.5), (0.1, 0.3, 0.6))])


def shot_today():
    m1 = MARKS[1]
    ground(m=mat("road_h", "#5C5A56"))
    box((40, 0.3, 20), (0, 6, 10), mat("wall_h", "#E7D9C2"))
    cols = [("#2E6FD8", SHELL, "bike"), ("#E3A22B", YELLOWH, "hard"), ("#C8312B", REDH, "sport")]
    for k, (shirt, hm, kind) in enumerate(cols):
        x = -1.6 + k * 1.6
        p = person(x, 0, 0, s=2.4, shirt=mat("t" + shirt, shirt))
        hd = p.children[0]
        hz = 0.3 * 2.4 + 0.45 * 2.4
        hr = 0.13 * 2.4
        out = dome(hr + 0.05, hm, (x, 0, hz), brim=0.12 if kind == "hard" else 0.0)
        if kind == "bike":
            for j in range(3):
                out.append(box((0.06, 0.4, 0.04), (x - 0.12 + j * 0.12, 0, hz + hr + 0.03), mat("vent_t", "#1E2126")))
        if kind == "sport":
            out.append(box((0.04, 0.5, 0.04), (x, -hr - 0.06, hz - 0.12), mat("mask_t", "#D9D9D9"), rot=(0, math.radians(90), 0)))
            out.append(box((0.4, 0.04, 0.04), (x, -hr - 0.08, hz - 0.18), mat("mask_t", "#D9D9D9")))
        for o in out:
            o.parent = p
            o.matrix_parent_inverse = p.matrix_world.inverted()
        pop_in(p, 6 + k * 12, 8)
    camera((0.0, -6.0, 2.6), (0.0, 0, 1.3), lens=30, moves=[(1.0, (0.4, -5.4, 2.5), (0.0, 0, 1.35))])
