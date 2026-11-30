# ---------------------------------------------------------------- washing shots
CLOTH_R = mat("cloth_r", "#C8553D")
CLOTH_B = mat("cloth_b", "#3A6EA5")
CLOTH_Y = mat("cloth_y", "#E8C547")
CLOTH_W = mat("cloth_w", "#F1EEE6")
TUB_WOOD = mat("tub_wood", "#9B6B3D", noise=("#7E5530", 6))
SOAPY = mat("soapy", "#CFE6F2", rough=0.2, alpha=0.75)
FOAM = mat("foam", "#FFFFFF", rough=0.6)
DROP = mat("drop", "#7FC4EC", rough=0.1, emit=0.4)
FLOOR = mat("floor", "#B08A63", noise=("#9A7652", 5))
HOMEWALL = mat("homewall", "#E7D9C2")
ENAMEL = mat("enamel", "#F2F2EE", rough=0.25, spec=0.6)
DARKM = mat("darkm", "#2B2D33", rough=0.4, metal=0.5)
ROLLER = mat("roller", "#E9E4D8", rough=0.5)
YEAR = mat("yr_w", "#F2C14E", emit=1.2)


def room(wall=HOMEWALL):
    box((400, 400, 0.02), (0, 0, -0.01), FLOOR)
    box((40, 0.3, 14), (0, 3.0, 7), wall)


def bob(o, f0, f1, every, dz, axis=2):
    """Up-down scrubbing motion along an axis."""
    base = list(o.location)
    f = f0
    up = True
    while f < f1:
        p = list(base)
        if up:
            p[axis] += dz
        key(o, "location", f, tuple(p))
        f += every
        up = not up


def shot_river():
    m2 = MARKS[2]
    river(w=5.0, bank_h=0.5)
    sun_obj().data.energy = 3.6
    # flat rocks at the river's edge
    for i, (x, y) in enumerate(((2.3, -1.2), (2.6, 0.6), (2.2, 2.2))):
        ball(0.55, (x, y, 0.35), STONE, seg=10, squash=0.45)
    # kneeling washers beating cloth
    for i, (x, y, cm) in enumerate(((3.2, -1.2, CLOTH_R), (3.5, 0.6, CLOTH_B))):
        p = person(x, y, 0.2, s=1.4, shirt=mat(f"sh{i}", ("#7A9E7E", "#B5651D")[i]))
        cl = box((0.7, 0.5, 0.06), (x - 1.0, y, 0.62), cm, bevel=0.02)
        bob(cl, 4 + i * 3, N, 7, 0.35)
        # splashes when the cloth hits the rock
        stream([(x - 1.1, y, 0.6), (x - 1.4, y - 0.3, 1.1), (x - 1.8, y - 0.5, 0.3)], 40, DROP, t0=8 + i * 4, every=14, travel=12, r=0.05)
    # torn cloth: a hole of darker patch appears at the 'tore' beat
    torn = box((0.7, 0.5, 0.08), (2.3, 2.2, 0.62), CLOTH_Y, bevel=0.02)
    hole = cyl(0.12, 0.1, (2.35, 2.15, 0.63), mat("hole", "#4A3A2A"), verts=10)
    pop_in(hole, m2 + 70, 6)
    basket = cyl(0.5, 0.5, (4.6, 2.4, 0.5), STRAW, verts=14, r2=0.6)
    for k in range(4):
        ball(0.22, (4.6 + (k % 2) * 0.2 - 0.1, 2.4 + (k // 2) * 0.2 - 0.1, 0.85), (CLOTH_W, CLOTH_B, CLOTH_R, CLOTH_Y)[k], seg=8)
    for x in (6, 8, 9.5):
        cyl(0.12, 1.4, (x, 5, 0.7), mat("trunk", "#6B4A2B"), verts=8)
        ball(0.8, (x, 5, 1.8), GRASS, seg=8)
    camera((-1.5, -7.0, 3.6), (2.6, 0.4, 0.6), lens=34,
           moves=[(m2 / N, (0.0, -5.2, 2.6), (2.6, 0.0, 0.6)), (1.0, (0.6, -3.0, 1.8), (2.4, 1.6, 0.5))])


def shot_washboard():
    room()
    tub = cyl(1.3, 0.9, (0, 0.6, 0.45), TUB_WOOD, verts=24)
    for z in (0.15, 0.75):
        torus(1.31, 0.04, (0, 0.6, z), DARKM)
    cut_disk = cyl(1.22, 0.05, (0, 0.6, 0.86), SOAPY, verts=24)
    # washboard leaning in the tub
    bpy.ops.object.empty_add(location=(0, 0.6, 0.9))
    wb = bpy.context.object
    frame_parts = [box((0.9, 0.08, 1.8), (0, 0, 0.5), TUB_WOOD)]
    for k in range(12):
        frame_parts.append(box((0.72, 0.06, 0.05), (0, -0.07, 0.0 + k * 0.08), mat("ridge", "#C9CDD2", rough=0.3, metal=0.7)))
    for p in frame_parts:
        p.parent = wb
    wb.rotation_euler = (math.radians(-18), 0, 0)
    # cloth scrubbed up and down
    cl = box((0.6, 0.04, 0.45), (0, 0.25, 1.1), CLOTH_B, bevel=0.02)
    bob(cl, 4, N, 6, 0.4)
    # foam bubbles
    for k in range(14):
        b = ball(0.07 + 0.04 * (k % 3), (-0.9 + 0.14 * k, 0.1 + 0.05 * (k % 4), 0.9), FOAM, seg=8)
        pop_in(b, 6 + k * 4, 6)
    # hands = two small skin balls riding with the cloth
    for sx in (-0.25, 0.25):
        h = ball(0.12, (sx, 0.2, 1.3), mat("skin2", "#E0A982"), seg=10)
        h.parent = cl
        h.location = (sx, -0.06, 0.2)
    yr = text3d("1800s", (0, 0.9, 2.6), size=0.55, m=YEAR)
    pop_in(yr, 8, 8)
    camera((0, -4.8, 2.4), (0, 0.6, 1.1), lens=34, moves=[(1.0, (0.6, -3.6, 2.0), (0, 0.6, 1.1))])


def shot_wringer():
    room()
    tub = cyl(1.0, 0.7, (0, 0.5, 0.35), TUB_WOOD, verts=24)
    cyl(0.93, 0.05, (0, 0.5, 0.66), SOAPY, verts=24)
    # posts and rollers
    for sx in (-1.0, 1.0):
        box((0.12, 0.12, 2.4), (sx, 0.5, 1.2), DARKM)
    for z, d in ((1.85, 6), (1.6, -6)):
        bpy.ops.object.empty_add(location=(0, 0.5, z))
        e = bpy.context.object
        r = cyl(0.13, 1.9, (0, 0.5, z), ROLLER, rot=(0, math.radians(90), 0), verts=12, smooth=False)
        r.parent = e
        r.location = (0, 0, 0)
        spin(e, 0, d)
    # crank handle on the right
    bpy.ops.object.empty_add(location=(1.15, 0.5, 1.85))
    cr = bpy.context.object
    arm = box((0.06, 0.06, 0.5), (0, 0, 0.25), DARKM)
    knob = cyl(0.06, 0.25, (0.12, 0, 0.5), TUB_WOOD, rot=(0, math.radians(90), 0), verts=10)
    arm.parent = cr
    knob.parent = cr
    spin(cr, 0, 6)
    # sheet going in from the top and coming out flat below
    sheet = box((1.5, 0.05, 1.4), (0, 0.5, 2.7), CLOTH_W, bevel=0.01)
    key(sheet, "location", 1, (0, 0.5, 2.7))
    key(sheet, "location", N, (0, 0.5, 0.9))
    wet = mat("wet", "#B9C7CF")
    sheet2 = box((1.4, 0.06, 0.02), (0, 0.5, 1.72), wet)
    # water squeezed out, dripping into the tub
    for i, x in enumerate((-0.5, -0.2, 0.1, 0.4)):
        stream([(x, 0.45, 1.6), (x, 0.4, 1.1), (x, 0.45, 0.7)], 30, DROP, t0=6 + i * 3, every=12, travel=14, r=0.05)
    camera((-1.6, -4.4, 2.6), (0, 0.5, 1.6), lens=34, moves=[(1.0, (-0.6, -3.4, 2.0), (0, 0.5, 1.5))])


def shot_machine():
    m1 = MARKS[1]
    room()
    # early electric washer: tub on legs, motor below, wringer on top
    cyl(0.9, 1.3, (0, 0.6, 1.25), mat("tin", "#9FB3BF", rough=0.35, metal=0.6), verts=28)
    cyl(0.85, 0.05, (0, 0.6, 1.9), SOAPY, verts=24)
    for a in range(4):
        ang = a * math.pi / 2 + 0.6
        box((0.08, 0.08, 0.6), (0.6 * math.cos(ang), 0.6 + 0.6 * math.sin(ang), 0.3), DARKM)
    motor = box((0.6, 0.45, 0.35), (0, 0.6, 0.35), mat("motor", "#3E5A3E", rough=0.4))
    # agitator spinning inside
    ag = cyl(0.12, 0.6, (0, 0.6, 1.95), DARKM, verts=8)
    for k in range(3):
        fin = box((0.5, 0.04, 0.12), (0, 0, 0.0), DARKM)
        fin.parent = ag
        fin.rotation_euler = (0, 0, k * math.pi / 3)
    spin(ag, 2, 14)
    # clothes swirling
    for k in range(5):
        c = ball(0.16, (0.45 * math.cos(k), 0.6 + 0.45 * math.sin(k), 1.95), (CLOTH_R, CLOTH_B, CLOTH_Y, CLOTH_W, CLOTH_R)[k], seg=8, squash=0.6)
        bpy.ops.object.empty_add(location=(0, 0.6, 1.95))
        piv = bpy.context.object
        c.parent = piv
        c.location = (0.45 * math.cos(k * 1.26), 0.45 * math.sin(k * 1.26), 0)
        spin(piv, 2, 6)
    # power cord with a glowing plug
    curve_tube([(0.3, 0.6, 0.35), (1.2, 0.9, 0.05), (2.4, 2.8, 0.05), (2.6, 2.84, 0.6)], 0.03, BLACK)
    box((0.3, 0.1, 0.4), (2.6, 2.86, 0.6), mat("socket", "#EDE7DC"))
    # wringer on top, glows red as a warning at the 'fingers' beat
    WR = mat("wr", "#E9E4D8", rough=0.5)
    for z in (2.35, 2.15):
        r = cyl(0.1, 1.4, (0, 0.6, z), WR, rot=(0, math.radians(90), 0), verts=16)
    for sx in (-0.75, 0.75):
        box((0.08, 0.08, 0.6), (sx, 0.6, 2.2), DARKM)
    warn = box((1.5, 0.3, 0.35), (0, 0.6, 2.25), mat("warn", "#FF4A3A", alpha=0.35, emit=2.0))
    pop_in(warn, m1 + 30, 6)
    pop_out(warn, m1 + 110, 6)
    # the wringer folds away and the tub gets a spin drum ring
    spin_ring = torus(0.88, 0.05, (0, 0.6, 1.92), mat("spinring", "#5CD8FF", emit=2.0))
    pop_in(spin_ring, m1 + 120, 8)
    yr = text3d("1908", (0, 1.4, 3.3), size=0.55, m=YEAR)
    pop_in(yr, 10, 8)
    camera((0.4, -4.8, 3.2), (0, 0.6, 1.8), lens=34,
           moves=[(m1 / N, (-0.6, -4.2, 3.0), (0, 0.6, 1.9)), (1.0, (0.2, -3.4, 3.4), (0, 0.6, 2.0))])


def shot_frontload():
    m1 = MARKS[1]
    room(wall=mat("laundry_wall", "#DCE6EA"))
    body = box((1.8, 1.7, 2.0), (0, 0.8, 1.0), ENAMEL, bevel=0.08)
    box((1.7, 0.05, 0.3), (0, -0.07, 1.8), mat("panel", "#D3D8DC"), bevel=0.02)
    for k, c in enumerate(("#5CD8FF", "#3BE37A")):
        ball(0.06, (-0.5 + k * 0.25, -0.1, 1.8), mat(f"led{k}", c, emit=3.0), seg=8)
    knob = cyl(0.13, 0.08, (0.55, -0.1, 1.8), CHROME, rot=(math.radians(90), 0, 0), verts=20)
    # round glass door with drum behind it
    torus(0.62, 0.08, (0, -0.07, 0.95), CHROME, rot=(math.radians(90), 0, 0))
    cyl(0.6, 0.04, (0, -0.06, 0.95), GLASS, rot=(math.radians(90), 0, 0), verts=32)
    cyl(0.58, 0.04, (0, 0.2, 0.95), mat("drumback", "#9AA3AA", metal=0.7, rough=0.3), rot=(math.radians(90), 0, 0), verts=32)
    bpy.ops.object.empty_add(location=(0, 0.05, 0.95))
    drum = bpy.context.object
    for k in range(7):
        c = ball(0.15, (0, 0, 0), (CLOTH_R, CLOTH_B, CLOTH_Y, CLOTH_W, CLOTH_B, CLOTH_R, CLOTH_Y)[k], seg=8, squash=0.7)
        c.parent = drum
        a = k * math.tau / 7
        c.location = (0.38 * math.cos(a), 0, 0.38 * math.sin(a))
    spin(drum, 1, 8)
    # small water level: only a little water at the bottom
    cyl(0.5, 0.1, (0, 0.05, 0.5), mat("lowwater", "#8FC9EC", alpha=0.5, rough=0.1), rot=(math.radians(90), 0, 0), verts=20, r2=0.5)
    # night: moon and a dimming room at the 'sleep' beat
    moon = ball(0.35, (2.2, 2.7, 3.2), mat("moon", "#F4F1E0", emit=2.0), seg=16)
    pop_in(moon, max(2, m1 - 60), 10)
    sun = sun_obj()
    key(sun.data, "energy", 1, 3.2)
    key(sun.data, "energy", max(2, m1 - 60), 3.2)
    key(sun.data, "energy", max(3, m1 - 30), 1.0)
    camera((1.6, -4.6, 2.0), (0, 0.6, 1.1), lens=34, moves=[(1.0, (0.6, -3.4, 1.6), (0, 0.4, 1.0))])
