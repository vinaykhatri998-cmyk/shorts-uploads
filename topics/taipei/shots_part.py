# ---------------------------------------------------------------- Taipei 101 shots (detailed style)
def facade(name, glass="#6E95B8", frame="#A9B4BF", scale=(22, 22, 60), emit_win=0.0, win_col="#FFD27A"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = scale
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.0
    br.inputs["Color1"].default_value = lin(glass)
    br.inputs["Color2"].default_value = lin(glass)
    br.inputs["Mortar"].default_value = lin(frame)
    br.inputs["Mortar Size"].default_value = 0.035
    br.inputs["Brick Width"].default_value = 0.5
    br.inputs["Row Height"].default_value = 0.25
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Metallic"].default_value = 0.55
    p.inputs["Roughness"].default_value = 0.18
    if emit_win:
        br.inputs["Color1"].default_value = lin("#10161F")
        br.inputs["Color2"].default_value = lin(win_col)
        br.inputs["Bias"].default_value = -0.35
        nt.links.new(br.outputs["Color"], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit_win
    return m


GLASS = facade("glass_b")
GLASSN = facade("glassn_b", glass="#1E2A3A", frame="#3A434E", emit_win=3.0)
STEELB = mat("steel_b", "#C9CED4", rough=0.25, metal=0.9)
CONC = mat("conc_b", "#B9B4AA", rough=0.8, noise=("#A8A398", 30))
CONCD = mat("concd_b", "#8E8A82", rough=0.8, noise=("#7E7A72", 30))
SANDB = mat("sand_b", "#E2C48E", rough=0.9, noise=("#D3B27A", 3))
DUNE = mat("dune_b", "#D9B57A", rough=0.9, noise=("#C9A46A", 2))
SOFT1 = mat("soft1_b", "#C9A06A", noise=("#B88F5A", 8))
SOFT2 = mat("soft2_b", "#B08A5A", noise=("#9C784C", 8))
SOFT3 = mat("soft3_b", "#9C7A52", noise=("#8A6A44", 8))
SALT = mat("salt_b", "#7FB0C8", noise=("#6E9FB8", 6))
ROAD = mat("road_b", "#3A3D42", rough=0.7)
BLDG = [mat("bl%d" % i, c, rough=0.7) for i, c in enumerate(["#E9DCC6", "#D8CBB2", "#CFC6B8", "#E3D5BC"])]
BLDG_G = [facade("blg%d" % i, glass=c, scale=(8, 8, 16)) for i, c in enumerate(["#6F94B4", "#7D9DB0"])]
FRICT = mat("frict_b", "#4FD8FF", emit=2.5)
FRICT.shadow_method = "NONE"
WINDM = mat("wind_b", "#BFE9FF", emit=1.5, alpha=0.85)
WINDM.shadow_method = "NONE"
VORT = mat("vort_b", "#FFFFFF", emit=1.2, alpha=0.6)
VORT.shadow_method = "NONE"
CONCF = mat("concf_b", "#C9C3B6", emit=0.8)
CONCF.shadow_method = "NONE"
ICE = mat("ice_b", "#D8F3FF", rough=0.05, alpha=0.6, emit=0.4)
YELLOW = mat("yel_b", "#F2B632", rough=0.4)
REDL = mat("redl_b", "#FF3B30", emit=6.0)
REDL.shadow_method = "NONE"
LAMP = mat("lamp_b", "#FFE7B0", emit=8.0)
LAMP.shadow_method = "NONE"
YEARB = mat("yr_b", "#F2C14E", emit=1.2)
YEARB.shadow_method = "NONE"

def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def show_at(o, f):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=f)


def hide_at(o, f):
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=1)
    o.keyframe_insert("hide_render", frame=max(1, f - 1))
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=f)


def sunset(strength=0.9, sun_e=4.0):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#F3C79A")
    ramp.color_ramp.elements[1].color = lin("#6F98C8")
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(70), 0, math.radians(-50))
    s.data.energy = sun_e
    s.data.color = (1.0, 0.85, 0.68)


GREENG = facade("green_t", glass="#4F857E", frame="#9FB3AE", scale=(18, 18, 50))
GREENGN = facade("greenn_t", glass="#2E4F4A", frame="#5E726E", scale=(18, 18, 50))
XRAY = mat("xray_t", "#7FC9C0", alpha=0.32, rough=0.1)
XRAY.shadow_method = "NONE"
COLUMN = mat("col_t", "#FF8A3C", emit=2.0)
COLUMN.shadow_method = "NONE"
TRUSS = mat("truss_t", "#4FD8FF", emit=2.0)
TRUSS.shadow_method = "NONE"
GOLDB = mat("goldb_t", "#D9A93A", rough=0.25, metal=1.0)
SLAB = mat("slab_t", "#C9C5BC", rough=0.8)
RAIN = mat("rain_t", "#BFD9F2", emit=0.6, alpha=0.6)
RAIN.shadow_method = "NONE"
CLOUD = mat("cloud_t", "#5A6270", rough=1.0)
MOUNT = mat("mount_t", "#4E6B4A", rough=0.9, noise=("#425C3F", 3))
ROCKB = mat("rockb_t", "#6E7177", rough=0.8, noise=("#5E6167", 6))
CRACK = mat("crack_t", "#2A1A10")
PISTON = mat("piston_t", "#C9CED4", rough=0.2, metal=0.9)
PERSON = mat("person_t", "#3A6EA5")
SEG_H = 0.68


def taipei(loc=(0, 0, 0), m=GREENG, xray=False):
    """Taipei 101: tapered base, 8 flared 8-floor sections, crown and spire. 1 unit = 50 m."""
    R = empty(loc)
    parts = []
    mm = XRAY if xray else m
    b = cyl(0.95, 2.0, (0, 0, 1.0), mm, verts=4, r2=0.66, bevel=0.0)
    b.rotation_euler = (0, 0, math.radians(45))
    parts.append(b)
    z = 2.0
    for i in range(8):
        s = cyl(0.62, SEG_H * 0.97, (0, 0, z + SEG_H / 2), mm, verts=4, r2=0.76)
        s.rotation_euler = (0, 0, math.radians(45))
        parts.append(s)
        if not xray:
            band = cyl(0.78, 0.03, (0, 0, z + SEG_H), STEELB, verts=4)
            band.rotation_euler = (0, 0, math.radians(45))
            parts.append(band)
        z += SEG_H
    for r, h in ((0.5, 0.35), (0.36, 0.3), (0.24, 0.25)):
        c = cyl(r, h, (0, 0, z + h / 2), mm, verts=4, r2=r * 0.85)
        c.rotation_euler = (0, 0, math.radians(45))
        parts.append(c)
        z += h
    sp = cyl(0.05, 1.2, (0, 0, z + 0.6), STEELB, verts=8, r2=0.01)
    parts.append(sp)
    for o in parts:
        o.parent = R
    return R, z + 1.2


def mountains(seed=1):
    rnd = random.Random(seed)
    for i in range(9):
        x = -40 + i * 10 + rnd.uniform(-3, 3)
        cyl(rnd.uniform(7, 12), rnd.uniform(5, 9), (x, 45 + rnd.uniform(0, 10), 2.5), MOUNT, verts=7, r2=0.8)


def city(seed=2, n=80, dark=False):
    ground(m=mat("gnd_t", "#7E8A78" if not dark else "#3E4640", rough=0.9))
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        d = rnd.uniform(3, 35)
        x, y = d * math.cos(a), d * math.sin(a) + 6
        if y < -2.0 or (abs(x) < 2 and y < 2.5):
            continue
        h = rnd.uniform(0.3, 1.6)
        w = rnd.uniform(0.4, 1.0)
        m = rnd.choice(BLDG_G) if h > 1.2 and not dark else rnd.choice(BLDG)
        box((w, w * rnd.uniform(0.7, 1.3), h), (x, y, h / 2), m, bevel=0.03, rot=(0, 0, rnd.uniform(0, 1)))
    cyl(1.6, 0.1, (0, 0, 0.05), mat("plz_t", "#D8D2C4"), verts=40)


def storm_sky():
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#6B7380")
    ramp.color_ramp.elements[1].color = lin("#2E3440")
    w.nodes["Background"].inputs["Strength"].default_value = 0.8
    s = sun_obj()
    s.data.energy = 1.2
    s.data.color = (0.8, 0.85, 1.0)


def rain(n=160, seed=3, area=8, z0=0, z1=12, speed=10):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(-area, area), rnd.uniform(-area * 0.6, area)
        r = box((0.015, 0.015, 0.6), (x, y, z1), RAIN, rot=(0, math.radians(25), 0))
        f = rnd.randint(-speed, 0)
        while f < N:
            key(r, "location", max(1, f), (x - 3, y, z1), ease=False)
            key(r, "location", f + speed, (x + 2, y, z0), ease=False)
            f += speed + 1


def shot_tower():
    sunset(strength=0.9, sun_e=3.8)
    mountains()
    city()
    taipei()
    camera((2.0, -5.0, 0.4), (0.0, 0.0, 5.0), lens=16, moves=[(1.0, (3.2, -4.0, 0.6), (0.0, 0.0, 5.4))])


def shot_storm():
    storm_sky()
    mountains()
    city(dark=True)
    R, top = taipei(m=GREENGN)
    f = 1
    k = 0
    while f < N:
        key(R, "rotation_euler", f, (0, math.radians(1.6 if k % 2 else -1.6), 0))
        f += 30
        k += 1
    rnd = random.Random(5)
    for i in range(10):
        c = ball(rnd.uniform(3, 5), (rnd.uniform(-20, 10), rnd.uniform(10, 30), rnd.uniform(12, 16)), CLOUD, seg=10, squash=0.35)
        key(c, "location", 1, tuple(c.location))
        key(c, "location", N, (c.location.x + 6, c.location.y, c.location.z))
    rain()
    for i in range(14):
        z = rnd.uniform(2, 9)
        st = box((1.2, 0.05, 0.05), (-7, -0.6, z), WINDM)
        t0 = rnd.randint(1, 40)
        while t0 < N - 5:
            key(st, "location", t0, (-7, -0.8, z), ease=False)
            key(st, "location", t0 + 25, (7, -0.8, z), ease=False)
            t0 += 26
    camera((3.2, -7.5, 1.5), (0.0, 0.0, 4.6), lens=20, moves=[(1.0, (2.4, -6.8, 2.2), (0.0, 0.0, 5.0))])


def shot_damper():
    m1 = MARKS[1]
    sunset(strength=0.7, sun_e=3.0)
    # cut-away of the top floors: slabs, back wall, glass, the golden ball hanging in the middle
    B = empty((0, 0, 0))
    for i in range(6):
        if i in (2, 3):
            # floors around the ball have an opening for it to swing in
            for (w, d, x, y) in ((1.7, 4.0, -2.15, 1.0), (1.7, 4.0, 2.15, 1.0), (2.6, 0.7, 0, -0.65), (2.6, 0.7, 0, 2.65)):
                sl = box((w, d, 0.12), (x, y, i * 1.0), SLAB, bevel=0.02)
                sl.parent = B
        else:
            sl = box((6.0, 4.0, 0.12), (0, 1.0, i * 1.0), SLAB, bevel=0.02)
            sl.parent = B
    for x in (-3.0, 3.0):
        for y in (-1.0, 3.0):
            c = box((0.3, 0.3, 5.2), (x, y, 2.5), SLAB, bevel=0.03)
            c.parent = B
    wall = box((6.0, 0.1, 5.2), (0, 3.0, 2.5), GREENG)
    wall.parent = B
    for x in (-2.0, 2.0):
        g = box((1.6, 0.05, 5.0), (x, -1.0, 2.5), mat("gl_t", "#BFE6FF", alpha=0.15, rough=0.05))
        g.parent = B
    # the opening in floors 2-4 where the ball hangs
    hole = []
    for i in (2, 3, 4):
        pass
    # ball on 4 pairs of cables, hung from the top slab
    P = empty((0, 1.0, 5.0))
    P.parent = B
    ball_o = ball(1.0, (0, 0, 0), GOLDB, seg=32)
    ball_o.parent = P
    ball_o.location = (0, 0, -2.6)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        cb = cyl(0.03, 2.0, (0, 0, 0), STEELB, verts=6)
        cb.parent = P
        cb.location = (0.6 * math.cos(a), 0.6 * math.sin(a), -1.0)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        pi = cyl(0.07, 1.1, (1.4 * math.cos(a), 1.0 + 1.4 * math.sin(a), 1.45), PISTON, verts=10, rot=(0, math.radians(45), a))
        pi.parent = B
    # people for scale
    for x in (-2.3, 2.2):
        p = person(x, 0.2, 0.06, s=0.9, shirt=PERSON)
        p.parent = B
    # sway: the building moves one way, the ball swings the other
    f = 1
    k = 0
    while f < N:
        s = 1 if k % 2 else -1
        key(B, "location", f, (0.35 * s, 0, 0))
        key(P, "rotation_euler", f, (0, math.radians(-9 * s), 0))
        f += 45
        k += 1
    t = text3d("660 t", (2.0, 1.0, 3.4), size=0.4, m=YEARB)
    t.parent = B
    pop_in(t, 40, 8)
    pc = text3d("-40%", (-2.0, 1.0, 3.4), size=0.45, m=YEARB)
    pc.parent = B
    pop_in(pc, m1, 8)
    camera((2.6, -4.6, 3.3), (0.0, 1.0, 1.6), lens=22, moves=[(1.0, (1.8, -4.0, 3.1), (0.0, 1.0, 1.7))])


def shot_quake():
    m1 = MARKS[1]
    sunset(strength=0.85, sun_e=3.5)
    mountains()
    city(seed=4, n=60)
    R, top = taipei()
    X, _ = taipei(xray=True)
    # first: the ground shakes and a stiff block tower cracks
    G = [o for o in bpy.data.objects if o.type == "MESH" and o.location.z < 2 and o.name.startswith("Cube")]
    rnd = random.Random(6)
    f = 10
    while f < m1 - 10:
        for o in (R,):
            key(o, "location", f, (rnd.uniform(-0.06, 0.06), rnd.uniform(-0.06, 0.06), 0), ease=False)
        f += 3
    key(R, "location", m1 - 8, (0, 0, 0))
    for k in range(8):
        a = rnd.uniform(0, math.tau)
        cr = box((rnd.uniform(0.5, 1.1), 0.035, 0.01), (1.35 * math.cos(a), 1.35 * math.sin(a), 0.105), CRACK, rot=(0, 0, a + rnd.uniform(-0.5, 0.5)))
        show_at(cr, 30 + k * 12)
    # then the tower turns see-through: 8 glowing mega-columns and cyan truss rings every section
    for o in R.children:
        hide_at(o, m1)
    for o in X.children:
        show_at(o, m1)
    zc = 2.0 + 8 * SEG_H
    for k in range(8):
        a = math.radians(45 * k + 22.5)
        col = cyl(0.045, zc, (0.55 * math.cos(a), 0.55 * math.sin(a), zc / 2), COLUMN, verts=8)
        show_at(col, m1 + 10 + k * 4)
    for i in range(9):
        z = 2.0 + i * SEG_H
        ring = torus(0.62, 0.03, (0, 0, z), TRUSS, rot=(0, 0, math.radians(45)))
        show_at(ring, m1 + 50 + i * 6)
    f = m1 + 110
    k = 0
    while f < N:
        key(X, "rotation_euler", f, (0, math.radians(0.8 if k % 2 else -0.8), 0))
        f += 20
        k += 1
    camera((3.0, -7.0, 1.2), (0.0, 0.0, 4.4), lens=20, moves=[(m1 / N, (2.6, -6.5, 1.4), (0.0, 0.0, 4.4)), (1.0, (1.6, -4.6, 3.0), (0.0, 0.0, 4.2))])


def shot_piles():
    m1 = MARKS[1]
    sunset(strength=0.85, sun_e=3.5)
    front = -1.6
    layers = [(0.0, -0.3, mat("top_t", "#8A9A78")), (-0.3, -1.6, SOFT1), (-1.6, -3.0, SOFT2), (-3.0, -3.3, SALT), (-3.3, -4.4, SOFT3), (-4.4, -8.0, ROCKB)]
    section(front=front, half_w=6, depth=12, layers=layers)
    rnd = random.Random(2)
    for i in range(120):
        top, bot, m = layers[rnd.randrange(1, len(layers))]
        z = rnd.uniform(bot + 0.05, top - 0.05)
        ball(rnd.uniform(0.03, 0.08), (rnd.uniform(-5.5, 5.5), front - 0.01, z), mat("pb%d" % (i % 3), ["#8E7A5E", "#A58D6A", "#7A6A52"][i % 3]), seg=6, squash=0.5)
    for i in range(11):
        x = -2.0 + i * 0.4
        p = cyl(0.11, 5.2, (x, front, -2.6), CONC, verts=20)
        f0 = 6 + i * 7
        key(p, "location", 1, (x, front, 3.0))
        key(p, "location", f0, (x, front, 3.0))
        key(p, "location", f0 + 24, (x, front, -2.6))
        tip = ball(0.13, (x, front - 0.02, -5.15), FRICT, seg=10)
        pop_in(tip, f0 + 30, 6)
    raft = box((5.0, 2.6, 0.35), (0.0, -0.3, 0.17), CONCD, bevel=0.03)
    key(raft, "location", 1, (0.0, -0.3, 4.0))
    key(raft, "location", 95, (0.0, -0.3, 4.0))
    key(raft, "location", 115, (0.0, -0.3, 0.17))
    R, _ = taipei((0, 0.4, 0.35))
    key(R, "location", 1, (0, 0.4, 14.0))
    key(R, "location", 115, (0, 0.4, 14.0))
    key(R, "location", 150, (0, 0.4, 0.35))
    t = text3d("80 m", (-3.0, front - 0.05, -2.6), size=0.6, m=YEARB)
    pop_in(t, 60, 8)
    camera((2.4, -7.4, 0.6), (0.0, 0.0, -2.2), lens=24,
           moves=[(m1 / N, (2.0, -7.6, 1.4), (0.0, 0.0, -0.6)), (1.0, (3.2, -9.0, 3.0), (0.0, 0.0, 2.0))])
