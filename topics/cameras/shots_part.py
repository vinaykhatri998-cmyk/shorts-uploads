# ---------------------------------------------------------------- camera shots
BEAMM = mat("beamm", "#FFF3C4", alpha=0.18, emit=1.5)
PROJ = mat("proj", "#FFE9A8", emit=2.0)
PROJ_G = mat("proj_g", "#B9E07A", emit=2.0)
INK = mat("ink", "#2A2420")
LEAF = mat("leaf", "#6FA04A", noise=("#5C8A3C", 4))
SILVER = mat("silver", "#D8DCE0", rough=0.15, metal=1.0)
BODYB = mat("bodyb", "#22252A", rough=0.4)
LENSG = mat("lensg", "#3D5A80", rough=0.05, metal=0.6)
FILMM = mat("filmm", "#5A3A1E", rough=0.4)
DENIM = mat("denim", "#3C5C8C", noise=("#324E78", 8))
DESK = mat("desk", "#9B7A55", noise=("#86663F", 6))
STUDIO = mat("studio", "#DCE6EA")
YEAR = mat("yr_cam", "#F2C14E", emit=1.2)
PHOTO_SKY = mat("ph_sky", "#7EC8F2", emit=1.6)
PHOTO_GRN = mat("ph_grn", "#7FC45A", emit=1.6)
PHOTO_SUN = mat("ph_sun", "#FFD84A", emit=2.5)
FLASH = mat("flash", "#FFFFFF", emit=6.0, alpha=0.8)


def studio():
    box((400, 400, 0.02), (0, 0, -0.01), DESK)
    box((60, 0.3, 30), (0, 6.0, 15), STUDIO)


def photo(loc, w, h, face_y=-1, depth=0.02):
    """Little landscape picture (sky, sun, grass) on a plane facing -y. Returns parts."""
    x, y, z = loc
    p = [box((w, depth, h), (x, y, z), PHOTO_SKY),
         box((w, depth, h * 0.35), (x, y - 0.012, z - h * 0.325), PHOTO_GRN),
         cyl(h * 0.12, depth, (x + w * 0.25, y - 0.012, z + h * 0.22), PHOTO_SUN, rot=(math.radians(90), 0, 0), verts=16)]
    return p


def shot_obscura():
    m2 = MARKS[2]
    ground()
    # dark room open toward the camera, pinhole in the left wall
    box((4.2, 4.2, 0.05), (0, 1, 0.02), mat("rfloor", "#4A3A2C"))
    box((4.4, 0.2, 3.0), (0, 3.1, 1.5), MUD)
    box((0.2, 4.2, 3.0), (1.95, 1, 1.5), mat("rwall", "#CDBB94"))
    # left wall with a small hole at (y=1, z=1.6)
    box((0.2, 1.9, 3.0), (-2.0, 0.05, 1.5), MUD)
    box((0.2, 1.9, 3.0), (-2.0, 2.05, 1.5), MUD)
    box((0.2, 0.2, 1.5), (-2.0, 1.0, 0.75), MUD)
    box((0.2, 0.2, 1.3), (-2.0, 1.0, 2.35), MUD)
    box((4.6, 4.6, 0.2), (0, 1, 3.1), STRAW)
    # tree outside
    cyl(0.18, 2.2, (-6.0, 1.0, 1.1), WOOD, verts=10)
    ball(1.2, (-6.0, 1.0, 2.8), LEAF, seg=10)
    # beam of light through the hole, widening to the far wall
    cone = cyl(0.05, 3.85, (-0.05, 1.0, 1.55), BEAMM, rot=(0, math.radians(90), 0), r2=0.95, verts=24)
    pop_in(cone, 30, 20)
    # upside-down tree projected on the right wall
    trunk = box((0.02, 0.12, 0.5), (1.83, 1.0, 1.95), PROJ)
    crown = cyl(0.42, 0.02, (1.83, 1.0, 1.35), PROJ_G, rot=(0, math.radians(90), 0), verts=20)
    pop_in(trunk, 40, 12)
    pop_in(crown, 40, 12)
    # artist traces it by hand
    p = person(1.1, -0.2, 0, s=1.2, shirt=mat("art", "#C8553D"))
    pts = [(1.0, 1.85), (0.85, 1.6), (0.8, 1.35), (0.85, 1.1), (1.0, 0.95), (1.15, 1.1), (1.2, 1.35), (1.15, 1.6), (1.0, 1.85)]
    for i in range(len(pts) - 1):
        (y0, z0), (y1, z1) = pts[i], pts[i + 1]
        l = beam((1.82, y0 - 0.0, z0 - 0.0), (1.82, y1, z1), 0.018, INK)
        pop_in(l, m2 + 40 + i * 18, 5)
    camera((-1.0, -6.0, 1.9), (0.6, 1.4, 1.4), lens=28,
           moves=[(m2 / N, (-0.6, -4.6, 1.7), (0.9, 1.2, 1.4)), (1.0, (-0.2, -3.6, 1.6), (1.4, 1.0, 1.4))])


def shot_plate():
    studio()
    # big wooden box camera on a tripod
    for a in (0, 120, 240):
        r = math.radians(a)
        beam((0, -1.0, 1.3), (0.55 * math.cos(r), -1.0 + 0.55 * math.sin(r), 0), 0.04, WOOD)
    box((0.8, 1.0, 0.7), (0, -1.0, 1.7), DARK_WOOD, bevel=0.03)
    cyl(0.4, 0.5, (0, -0.25, 1.7), mat("bellows", "#2B2B2B"), rot=(math.radians(90), 0, 0), r2=0.25, verts=16)
    cyl(0.16, 0.3, (0, 0.1, 1.7), BRASS, rot=(math.radians(90), 0, 0), verts=16)
    # sitter held still by a head brace
    box((0.6, 0.6, 0.5), (0, 2.6, 0.25), DARK_WOOD)
    box((0.6, 0.1, 0.8), (0, 2.9, 0.9), DARK_WOOD)
    p = person(0, 2.6, 0.5, s=1.3, shirt=mat("sit", "#3A3A55"))
    beam((0, 3.05, 0), (0, 3.05, 1.65), 0.03, IRON)
    torus(0.12, 0.02, (0, 2.9, 1.62), IRON, rot=(math.radians(90), 0, 0))
    # a clock ticking away the long exposure
    cyl(0.45, 0.06, (-1.6, 2.6, 2.3), PORCELAIN, rot=(math.radians(90), 0, 0), verts=32)
    torus(0.46, 0.04, (-1.6, 2.56, 2.3), BRASS, rot=(math.radians(90), 0, 0))
    bpy.ops.object.empty_add(location=(-1.6, 2.52, 2.3))
    hand = bpy.context.object
    h = box((0.03, 0.02, 0.36), (0, 0, 0.16), BLACK)
    h.parent = hand
    spin(hand, 1, -3.0)
    # the silver plate with the captured picture
    pl = box((0.9, 0.04, 1.1), (-1.2, -2.6, 0.8), SILVER, bevel=0.02)
    pop_in(pl, int(N * 0.35), 10)
    por = [ball(0.13, (-1.2, -2.63, 1.0), mat("porh", "#5A5148"), seg=10), box((0.32, 0.02, 0.4), (-1.2, -2.63, 0.65), mat("porb", "#5A5148"))]
    for o in por:
        pop_in(o, int(N * 0.35) + 8, 10)
    yr = text3d("1839", (-0.6, 2.6, 3.2), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    camera((-3.0, -5.6, 2.4), (0.0, 0.6, 1.6), lens=26, moves=[(1.0, (-2.2, -4.8, 2.2), (0.0, 0.6, 1.6))])


def shot_film():
    studio()
    bpy.ops.object.empty_add(location=(0, 0, 1.6))
    cam = bpy.context.object
    parts = [box((0.9, 0.6, 0.65), (0, 0, 0), BODYB, bevel=0.04),
             cyl(0.14, 0.12, (0, -0.33, 0), LENSG, rot=(math.radians(90), 0, 0), verts=16),
             box((0.12, 0.08, 0.05), (0.3, 0, 0.35), BRASS)]
    for o in parts:
        o.parent = cam
    key(cam, "rotation_euler", 1, (0, 0, math.radians(-25)))
    key(cam, "rotation_euler", N, (0, 0, math.radians(15)))
    # film strip unrolling out of it
    for k in range(10):
        f = box((0.36, 0.03, 0.3), (0.65 + k * 0.4, 0.2 + k * 0.08, 1.6 - k * 0.09), FILMM)
        for dz in (-0.12, 0.12):
            box((0.3, 0.035, 0.02), (0.65 + k * 0.4, 0.2 + k * 0.08, 1.6 - k * 0.09 + dz), mat("sprocket", "#2A1A0E"))
        pop_in(f, 20 + k * 6, 5)
    yr = text3d("1888", (0, 0, 2.6), size=0.45, m=YEAR)
    pop_in(yr, 8, 8)
    # then the wait: day, day, day
    for i in range(3):
        d = text3d(f"DAY {i + 1}", (-0.6 + i * 1.0, -0.6, 0.55), size=0.3, m=mat(f"day{i}", "#E8E8E8", emit=0.8))
        pop_in(d, int(N * 0.6) + i * 22, 8)
    camera((0.6, -5.2, 2.0), (0.4, 0.2, 1.4), lens=28, moves=[(1.0, (0.4, -4.6, 1.8), (0.3, 0.2, 1.3))])


def shot_digital():
    studio()
    bpy.ops.object.empty_add(location=(0, 0, 1.5))
    cam = bpy.context.object
    parts = [box((1.6, 0.55, 1.0), (0, 0, 0), mat("dgray", "#3A3E45", rough=0.35), bevel=0.05),
             cyl(0.32, 0.5, (0.3, 0.45, 0), BODYB, rot=(math.radians(90), 0, 0), verts=24),
             box((0.3, 0.2, 0.08), (-0.5, 0, 0.53), mat("btn", "#C8302C")),
             box((1.0, 0.02, 0.7), (-0.15, -0.28, 0), BLACK)]
    pic = photo((-0.15, -0.30, 0), 0.92, 0.62)
    for o in parts + pic:
        o.parent = cam
    for o in pic:
        pop_in(o, 40, 4)
    fl = ball(0.6, (0, -0.4, 1.5), FLASH, seg=12)
    pop_in(fl, 34, 3)
    pop_out(fl, 40, 4)
    key(cam, "rotation_euler", 1, (0, 0, math.radians(-15)))
    key(cam, "rotation_euler", N, (0, 0, math.radians(10)))
    camera((0.8, -4.2, 2.0), (0, 0, 1.5), lens=30, moves=[(1.0, (0.4, -3.6, 1.8), (0, 0, 1.5))])


def shot_phone():
    m1 = MARKS[1]
    studio()
    # jeans with a front pocket
    box((2.4, 0.4, 1.6), (0, 0.3, 0.8), DENIM)
    pocket = box((1.1, 0.05, 0.9), (0.3, 0.05, 0.75), DENIM)
    beam((-0.25, 0.02, 1.2), (0.85, 0.02, 1.2), 0.02, mat("stitch", "#D8A040"))
    bpy.ops.object.empty_add(location=(0.3, -0.3, 2.4))
    ph = bpy.context.object
    parts = [box((0.8, 0.08, 1.55), (0, 0, 0), BODYB, bevel=0.06)]
    for dz in (0.55, 0.3):
        parts.append(cyl(0.09, 0.04, (-0.22, 0.05, dz), LENSG, rot=(math.radians(90), 0, 0), verts=16))
    pic = photo((0, -0.05, 0.0), 0.7, 1.4)
    for o in parts + pic:
        o.parent = ph
    # turns from its camera lenses to the photo, then slides into the pocket
    key(ph, "rotation_euler", 1, (0, 0, math.radians(180)))
    key(ph, "rotation_euler", int(m1 * 0.6), (0, 0, 0))
    key(ph, "location", 1, (0.3, -0.3, 2.4))
    key(ph, "location", m1 - 10, (0.3, -0.3, 2.4))
    key(ph, "location", m1 + 25, (0.3, 0.15, 1.2))
    camera((0.6, -4.6, 2.2), (0.2, 0, 1.7), lens=30, moves=[(m1 / N, (0.6, -4.2, 2.0), (0.2, 0, 1.6)), (1.0, (0.5, -4.0, 1.7), (0.2, 0, 1.2))])
