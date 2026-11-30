# ---------------------------------------------------------------- brake shots
DARK_WOOD = mat("dark_wood", "#6B4A2B", noise=("#563A20", 6))
IRON = mat("iron", "#4A4E55", rough=0.45, metal=0.7)
STEEL = mat("steel", "#B9BEC4", rough=0.3, metal=0.8)
RUBBER = mat("rubber", "#1C1D21", rough=0.7)
PAD = mat("pad", "#C9A27A", rough=0.8)
RED_CAL = mat("caliper", "#C8302C", rough=0.35)
AIR = mat("air", "#8FD3FF", emit=2.0, alpha=0.6)
CHIP = mat("chip", "#C9A27A")
ROAD = mat("road", "#3A3D42", noise=("#33363A", 6))
LINE = mat("line", "#F1EEE6", rough=0.6)
SKID = mat("skid", "#15161A", rough=0.9)
YEAR = mat("yr_b", "#F2C14E", emit=1.2)


def rim_wheel(r, loc, spokes=12, m=None, tire=0.07):
    """Wooden wagon wheel in the x-z plane; returns hub empty (spin around y)."""
    bpy.ops.object.empty_add(location=loc)
    hub = bpy.context.object
    t = torus(r, tire, (0, 0, 0), IRON, rot=(math.radians(90), 0, 0))
    t.parent = hub
    t.location = (0, 0, 0)
    t2 = torus(r - tire * 1.6, tire * 0.9, (0, 0, 0), m or DARK_WOOD, rot=(math.radians(90), 0, 0))
    t2.parent = hub
    t2.location = (0, 0, 0)
    for k in range(spokes):
        a = math.tau * k / spokes
        s = beam((0, 0, 0), (r * 0.9 * math.cos(a), 0, r * 0.9 * math.sin(a)), 0.05, m or DARK_WOOD)
        s.parent = hub
    c = cyl(0.14, 0.3, (0, 0, 0), IRON, rot=(math.radians(90), 0, 0), verts=12)
    c.parent = hub
    c.location = (0, 0, 0)
    return hub


def ease_spin(o, axis, keys):
    """keys: [(frame, angle_radians)] with linear interpolation."""
    for f, a in keys:
        r = [0, 0, 0]
        r[axis] = a
        key(o, "rotation_euler", f, tuple(r))
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def shot_wagon():
    m2 = MARKS[2]
    ground()
    sun_obj().data.energy = 3.4
    # wagon bed behind, big wheel in front
    box((3.6, 1.6, 0.5), (0.4, 1.4, 1.75), WOOD, bevel=0.03)
    for x in (-1.2, 2.0):
        box((0.12, 1.5, 0.6), (x, 1.4, 2.25), WOOD)
    hub = rim_wheel(1.25, (0, 0.4, 1.3))
    # wheel spins fast, slows only a little after the block bites (wood can't hold)
    ease_spin(hub, 1, [(1, 0.0), (m2, -6.0), (N, -8.5)])
    # lever and wooden block
    bpy.ops.object.empty_add(location=(1.9, 0.2, 2.4))
    piv = bpy.context.object
    lev = beam((0, 0, 0), (0.0, 0, 1.4), 0.08, DARK_WOOD)
    lev.parent = piv
    arm = beam((0, 0, 0), (-0.45, 0, -0.75), 0.07, DARK_WOOD)
    arm.parent = piv
    blk = box((0.16, 0.22, 0.34), (-0.48, 0, -0.95), mat("block", "#B58A55", noise=("#9A7445", 6)))
    blk.parent = piv
    key(piv, "rotation_euler", 1, (0, math.radians(-14), 0))
    key(piv, "rotation_euler", m2, (0, math.radians(-14), 0))
    key(piv, "rotation_euler", m2 + 10, (0, 0, 0))
    # the block wears down: shrinks while chips fly
    key(blk, "scale", m2 + 10, (0.16, 0.22, 0.34))
    key(blk, "scale", N, (0.07, 0.22, 0.34))
    stream([(1.35, 0.2, 1.45), (1.7, -0.3, 1.0), (2.2, -0.6, 0.1)], 40, CHIP, t0=m2 + 12, every=5, travel=16, r=0.05)
    scatter_rocks(14, (-4, 4), (-2, 4), seed=4)
    camera((0.6, -7.2, 2.4), (0.6, 0.4, 1.9), lens=30,
           moves=[(m2 / N, (1.2, -5.6, 2.3), (1.0, 0.3, 1.8)), (1.0, (1.6, -4.4, 2.0), (1.3, 0.3, 1.6))])


def shot_drum():
    m1 = MARKS[1]
    lab = box((400, 400, 0.02), (0, 0, -0.01), mat("garage", "#8C8F94", noise=("#7E8186", 4)))
    box((40, 0.3, 14), (0, 4.0, 7), mat("gwall", "#C9CED3"))
    # tyre ring
    tyre = torus(1.55, 0.32, (0, 0.6, 1.9), RUBBER, rot=(math.radians(90), 0, 0))
    # brake drum (thick ring) seen face-on with its cover cut away
    DRUM = mat("drum_m", "#5A5F66", rough=0.4, metal=0.7)
    bpy.ops.object.empty_add(location=(0, 0.6, 1.9))
    dh = bpy.context.object
    ring = torus(1.05, 0.12, (0, 0, 0), DRUM, rot=(math.radians(90), 0, 0))
    ring.parent = dh
    ring.location = (0, 0, 0)
    for k in range(8):
        a = math.tau * k / 8
        b = ball(0.06, (0.6 * math.cos(a), 0, 0.6 * math.sin(a)), IRON, seg=8)
        b.parent = dh
        b.location = (0.6 * math.cos(a), -0.05, 0.6 * math.sin(a))
    ease_spin(dh, 1, [(1, 0.0), (N, -18.0)])
    # two shoes inside (do not spin), pushing out and back
    for sx in (-1, 1):
        sh = box((0.18, 0.2, 1.1), (sx * 0.72, 0.5, 1.9), PAD, bevel=0.03)
        back = box((0.06, 0.22, 1.1), (sx * 0.6, 0.5, 1.9), STEEL)
        for f in range(12, N, 50):
            key(sh, "location", f, (sx * 0.72, 0.5, 1.9))
            key(sh, "location", f + 8, (sx * 0.86, 0.5, 1.9))
            key(sh, "location", f + 30, (sx * 0.86, 0.5, 1.9))
            key(sh, "location", f + 38, (sx * 0.72, 0.5, 1.9))
    cyl(0.12, 0.6, (0, 0.5, 1.9), mat("wcyl", "#B9BEC4", metal=0.6, rough=0.3), rot=(0, math.radians(90), 0), verts=12)
    # mud splashes hit the tyre but not the drum
    mudm = mat("mudsplash", "#6E4A2A")
    stream([(-3.0, -0.4, 0.1), (-2.0, -0.2, 1.0), (-1.4, 0.0, 1.0)], 20, mudm, t0=10, every=12, travel=14, r=0.07, t1=m1)
    # heat: drum glows red after the 'traps heat' beat
    glow_ramp(DRUM, m1 + 10, m1 + 80, 4.0)
    heat = torus(1.05, 0.16, (0, 0.55, 1.9), mat("heatglow", "#FF5A2A", emit=3.0, alpha=0.4), rot=(math.radians(90), 0, 0))
    pop_in(heat, m1 + 20, 30)
    yr = text3d("1902", (0, 1.2, 4.0), size=0.55, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0.8, -5.2, 2.6), (0, 0.6, 2.0), lens=32,
           moves=[(m1 / N, (0.0, -4.4, 2.2), (0, 0.6, 1.9)), (1.0, (-0.6, -3.6, 2.1), (0, 0.6, 1.9))])


def shot_disc():
    box((400, 400, 0.02), (0, 0, -0.01), mat("garage2", "#8C8F94", noise=("#7E8186", 4)))
    box((40, 0.3, 14), (0, 4.0, 7), mat("gwall2", "#C9CED3"))
    ROT = mat("rotor", "#9AA0A6", rough=0.3, metal=0.85)
    bpy.ops.object.empty_add(location=(0, 0.6, 1.9))
    dh = bpy.context.object
    d = cyl(1.15, 0.14, (0, 0, 0), ROT, rot=(math.radians(90), 0, 0), verts=40)
    d.parent = dh
    d.location = (0, 0, 0)
    for k in range(14):
        a = math.tau * k / 14
        h = cyl(0.05, 0.16, (0, 0, 0), BLACK, rot=(math.radians(90), 0, 0), verts=8)
        h.parent = dh
        h.location = (0.85 * math.cos(a), -0.01, 0.85 * math.sin(a))
    hubc = cyl(0.45, 0.25, (0, 0, 0), STEEL, rot=(math.radians(90), 0, 0), verts=24)
    hubc.parent = dh
    hubc.location = (0, -0.06, 0)
    for k in range(5):
        a = math.tau * k / 5
        n = cyl(0.06, 0.1, (0, 0, 0), IRON, rot=(math.radians(90), 0, 0), verts=8)
        n.parent = dh
        n.location = (0.28 * math.cos(a), -0.2, 0.28 * math.sin(a))
    ease_spin(dh, 1, [(1, 0.0), (N, -22.0)])
    # red caliper at the top, clamping
    cal = box((0.9, 0.55, 0.42), (0, 0.6, 2.95), RED_CAL, bevel=0.08)
    for sy in (-1, 1):
        p = box((0.75, 0.06, 0.32), (0, 0.6 + sy * 0.16, 2.92), PAD)
        for f in range(10, N, 40):
            key(p, "location", f, (0, 0.6 + sy * 0.16, 2.92))
            key(p, "location", f + 6, (0, 0.6 + sy * 0.1, 2.92))
            key(p, "location", f + 24, (0, 0.6 + sy * 0.1, 2.92))
            key(p, "location", f + 30, (0, 0.6 + sy * 0.16, 2.92))
    # glows hot, then cools as air flows past
    glow_ramp(ROT, 10, 70, 2.5)
    glow_ramp(ROT, 90, 200, 0.0)
    for i, z in enumerate((1.0, 1.6, 2.2, 2.8)):
        stream([(-3.0, 0.2, z), (0, -0.1, z + 0.1), (3.0, 0.2, z)], 30, AIR, t0=60 + i * 5, every=14, travel=30, r=0.05)
    yr = text3d("1950s", (0, 1.2, 4.0), size=0.55, m=YEAR)
    pop_in(yr, 10, 8)
    camera((-1.0, -5.0, 2.8), (0, 0.6, 2.1), lens=32, moves=[(1.0, (0.4, -4.0, 2.4), (0, 0.6, 2.1))])


def sedan(color):
    bpy.ops.object.empty_add(location=(0, 0, 0))
    r = bpy.context.object
    cm = mat("sedan" + color, color, rough=0.3, metal=0.3)
    parts = [box((1.9, 4.2, 0.6), (0, 0, 0.55), cm, bevel=0.12),
             box((1.6, 2.2, 0.5), (0, -0.2, 1.05), mat("sglass", "#2B3440", rough=0.15), bevel=0.1)]
    for sx in (-0.95, 0.95):
        for sy in (-1.35, 1.35):
            parts.append(cyl(0.34, 0.22, (sx, sy, 0.34), RUBBER, rot=(0, math.radians(90), 0), verts=16))
    lights = []
    for sx in (-0.65, 0.65):
        l = box((0.35, 0.06, 0.12), (sx, -2.12, 0.7), mat("blight", "#FF3A2A", emit=0.5))
        parts.append(l)
        lights.append(l)
    for p in parts:
        p.parent = r
    return r, lights


def shot_abs():
    m1, m2 = MARKS[1], MARKS[2]
    box((400, 400, 0.02), (0, 0, -0.02), GRASS)
    box((7, 120, 0.04), (0, 30, 0.0), ROAD)
    for k in range(30):
        box((0.15, 1.6, 0.01), (0, -10 + k * 4, 0.03), LINE)
    cone_m = mat("cone", "#FF7A1A")
    for y in (14, 15.2):
        cyl(0.3, 0.8, (0.3, y, 0.4), cone_m, verts=12, r2=0.05)
    # take 1: wheels lock, car slides straight into the cones, spinning a little
    car1, l1 = sedan("#3A6EA5")
    key(car1, "location", 1, (0.3, -2, 0))
    key(car1, "location", m1 - 20, (0.3, 9, 0))
    key(car1, "location", m1 - 4, (0.4, 12.5, 0))
    key(car1, "rotation_euler", 1, (0, 0, 0))
    key(car1, "rotation_euler", m1 - 20, (0, 0, 0))
    key(car1, "rotation_euler", m1 - 4, (0, 0, math.radians(25)))
    for i, y in enumerate((5, 7, 9, 11)):
        s = box((0.25, 1.8, 0.01), (-0.65, y + 0.5, 0.045), SKID)
        pop_in(s, 30 + i * 12, 4)
        s2 = box((0.25, 1.8, 0.01), (1.25, y + 0.5, 0.045), SKID)
        pop_in(s2, 30 + i * 12, 4)
    key(car1, "scale", m1, (1, 1, 1))
    key(car1, "scale", m1 + 1, (0, 0, 0))
    # take 2 (ABS): brake lights pulse, car steers around the cones and stops
    car2, l2 = sedan("#C8302C")
    key(car2, "scale", 1, (0, 0, 0))
    key(car2, "scale", m1, (0, 0, 0))
    key(car2, "scale", m1 + 1, (1, 1, 1))
    key(car2, "location", m1, (0.3, -2, 0))
    key(car2, "location", m1 + 50, (0.3, 8, 0))
    key(car2, "location", m1 + 110, (-1.9, 14.5, 0))
    key(car2, "location", min(N, m1 + 170), (-1.9, 18.5, 0))
    key(car2, "rotation_euler", m1 + 50, (0, 0, 0))
    key(car2, "rotation_euler", m1 + 80, (0, 0, math.radians(18)))
    key(car2, "rotation_euler", m1 + 140, (0, 0, 0))
    pulse = ball(0.25, (0, 0, 1.8), mat("abspulse", "#F2C14E", emit=4.0), seg=10)
    pulse.parent = car2
    pulse.location = (0, 0, 1.8)
    key(pulse, "scale", 1, (0, 0, 0))
    for f in range(m1 + 40, min(N - 6, m1 + 180), 8):
        key(pulse, "scale", f, (1, 1, 1))
        key(pulse, "scale", f + 4, (0.2, 0.2, 0.2))
    key(pulse, "scale", min(N - 2, m1 + 184), (0, 0, 0))
    yr = text3d("1978", (-3.2, 16, 2.4), size=0.9, m=YEAR)
    pop_in(yr, m1 + 6, 8)
    camera((6.5, -6.0, 7.5), (0, 6, 0), lens=30,
           moves=[(m1 / N, (6.5, -2.0, 7.5), (0, 9, 0)), (1.0, (6.0, 3.0, 8.0), (-0.8, 13, 0))])
