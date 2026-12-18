# ---------------------------------------------------------------- Burj Khalifa shots (detailed style)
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

T = 24          # tiers in the wings
DZ = 0.25       # tier height (1 unit = 100 m)
ANG = [math.radians(90 + 120 * k) for k in range(3)]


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


def wing_len(t, k):
    # each wing steps back on its own tier: the setbacks spiral round the tower
    step = (t - k) // 3 if t >= k else -1
    return max(0.0, 1.2 - 0.12 * (step + 1))


def burj(loc=(0, 0, 0), m=GLASS, tiers=T, spire=True, core_top=7.2, s=1.0):
    R = empty(loc)
    parts = []
    for t in range(tiers):
        z = (t + 0.5) * DZ
        for k, a in enumerate(ANG):
            L = wing_len(t, k)
            if L < 0.25:
                continue
            w = 0.4 - 0.005 * t
            b = box((L, w, DZ * 0.98), (math.cos(a) * L / 2, math.sin(a) * L / 2, z), m, bevel=0.02, rot=(0, 0, a))
            e = cyl(w / 2, DZ * 0.98, (math.cos(a) * L, math.sin(a) * L, z), m, verts=16)
            for o in (b, e):
                o.parent = R
                parts.append(o)
        # thin bright floor band between tiers
        if t % 2 == 0:
            band = cyl(0.36, 0.015, (0, 0, (t + 1) * DZ), STEELB, verts=6)
            band.parent = R
    h0 = tiers * DZ
    if core_top > h0:
        c = cyl(0.34, core_top - h0, (0, 0, (h0 + core_top) / 2), m, verts=6, r2=0.2, bevel=0.01)
        c.parent = R
        parts.append(c)
    c0 = cyl(0.36, h0, (0, 0, h0 / 2), m, verts=6)
    c0.parent = R
    sp = None
    if spire:
        sp = cyl(0.12, 8.28 - core_top, (0, 0, (core_top + 8.28) / 2), STEELB, verts=12, r2=0.01)
        sp.parent = R
    R.scale = (s, s, s)
    return R, sp


def desert_city(seed=1, n=70, r0=3.0, r1=40.0, glassy=0.3):
    ground(m=DUNE)
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        d = rnd.uniform(r0, r1)
        x, y = d * math.cos(a), d * math.sin(a) + 6
        if (abs(x) < 2.5 and y < 3) or y < -2.0:
            continue
        h = rnd.uniform(0.2, 1.2) * (2.2 if rnd.random() < glassy else 1)
        w = rnd.uniform(0.4, 1.0)
        m = rnd.choice(BLDG_G) if h > 1.4 else rnd.choice(BLDG)
        box((w, w * rnd.uniform(0.7, 1.3), h), (x, y, h / 2), m, bevel=0.03, rot=(0, 0, rnd.uniform(0, 1)))
    box((80, 0.6, 0.02), (0, -2.4, 0.01), ROAD)
    box((0.6, 80, 0.02), (3.2, 0, 0.01), ROAD)
    # podium and plaza around the base
    cyl(1.9, 0.12, (0, 0, 0.06), mat("plaza_b", "#D8D2C4", rough=0.6), verts=48)
    cyl(1.4, 0.04, (0.0, -0.4, 0.13), mat("pool_b", "#3F86BC", rough=0.05, metal=0.2), verts=48)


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


def shot_tower():
    sunset()
    desert_city(seed=1)
    burj()
    camera((2.2, -5.2, 0.4), (0.0, 0.0, 3.4), lens=18,
           moves=[(1.0, (3.6, -4.0, 0.6), (0.0, 0.0, 3.8))])


def shot_ground():
    m1 = MARKS[1]
    sunset(strength=0.8, sun_e=3.5)
    front = -1.6
    layers = [(0.0, -0.3, SANDB), (-0.3, -1.4, SOFT1), (-1.4, -2.6, SOFT2), (-2.6, -2.9, SALT), (-2.9, -6.5, SOFT3)]
    section(front=front, half_w=6, depth=12, layers=layers)
    rnd = random.Random(2)
    # pebbles in the cut face so the layers read as rock and sand
    for i in range(140):
        top, bot, m = layers[rnd.randrange(1, len(layers))]
        z = rnd.uniform(bot + 0.05, top - 0.05)
        ball(rnd.uniform(0.03, 0.08), (rnd.uniform(-5.5, 5.5), front - 0.01, z), mat("peb%d" % (i % 4), ["#8E7A5E", "#A58D6A", "#7A6A52", "#B49C78"][i % 4]), seg=6, squash=0.5)
    # a test column sinks into the soft ground before the piles go in
    tc = box((0.7, 0.7, 1.4), (0.0, -1.2, 0.7), CONC, bevel=0.04)
    key(tc, "location", 20, (0.0, -1.2, 0.7))
    key(tc, "location", m1 - 30, (0.0, -1.2, -0.15))
    key(tc, "rotation_euler", m1 - 30, (0, math.radians(8), 0))
    hide_at(tc, m1)
    # 9 visible piles drill down one by one, cut in half so we see them in the section
    xs = [-1.6 + i * 0.4 for i in range(9)]
    piles = []
    for i, x in enumerate(xs):
        p = cyl(0.12, 4.6, (x, front + 0.0, -2.3), CONC, verts=20)
        f0 = m1 + 6 + i * 8
        key(p, "location", 1, (x, front, 2.8))
        key(p, "location", f0, (x, front, 2.8))
        key(p, "location", f0 + 22, (x, front, -2.3))
        piles.append(p)
        # friction arrows along both sides
        for side in (-1, 1):
            for j in range(5):
                ar = cyl(0.045, 0.12, (x + side * 0.17, front - 0.02, -0.8 - j * 0.75), FRICT, r2=0.0, verts=8)
                pop_in(ar, f0 + 40 + j * 4, 6)
    # the raft and the tower base come down on top
    fr = m1 + 6 + 9 * 8 + 60
    raft = box((4.4, 2.4, 0.3), (0.0, -0.4, 0.15), CONCD, bevel=0.03)
    key(raft, "location", 1, (0.0, -0.4, 3.5))
    key(raft, "location", fr, (0.0, -0.4, 3.5))
    key(raft, "location", fr + 18, (0.0, -0.4, 0.15))
    tb, _ = burj((0, 0.2, 0.3), tiers=10, spire=False, core_top=0)
    key(tb, "location", 1, (0, 0.2, 9.0))
    key(tb, "location", fr + 20, (0, 0.2, 9.0))
    key(tb, "location", fr + 50, (0, 0.2, 0.3))
    camera((2.4, -7.2, 1.2), (0.0, 0.0, -1.6), lens=26,
           moves=[(m1 / N, (1.6, -6.6, 0.5), (0.0, 0.0, -2.0)), (1.0, (2.8, -7.8, 1.6), (0.0, 0.0, -0.9))])


def wind_streams(f0, f1, z0=0.6, z1=6.0, broken=False, seed=3):
    rnd = random.Random(seed)
    for i in range(40):
        z = rnd.uniform(z0, z1)
        y = rnd.uniform(-1.2, 1.2)
        t0 = f0 + rnd.randint(0, 30)
        while t0 < f1 - 10:
            st = box((1.0, 0.06, 0.06), (-6, y, z), WINDM)
            show_at(st, t0)
            if broken:
                pts = [(-6, y, z), (-1.4, y, z), (1.2, y + rnd.uniform(-1.0, 1.0), z + rnd.uniform(-0.3, 0.3)), (6, y + rnd.uniform(-1.5, 1.5), z)]
            else:
                pts = [(-6, y, z), (-1.0, y * 1.5 + (0.8 if y > 0 else -0.8), z), (6, y, z)]
            for q, p in enumerate(pts):
                key(st, "location", t0 + q * 12, p)
            hide_at(st, t0 + (len(pts) - 1) * 12 + 1) if False else None
            t0 += 40


def vortices(f0, f1, x0=1.0, every=24):
    f = f0
    k = 0
    while f < f1 - 10:
        side = 1 if k % 2 else -1
        for z in (1.5, 3.0, 4.5):
            v = torus(0.6, 0.07, (x0, side * 0.7, z), VORT, rot=(0, 0, 0))
            pop_in(v, f, 6)
            key(v, "location", f, (x0, side * 0.6, z))
            key(v, "location", f + 40, (x0 + 3.5, side * 0.9, z))
            key(v, "rotation_euler", f, (0, 0, 0))
            key(v, "rotation_euler", f + 40, (0, 0, math.radians(side * 360)))
            pop_out(v, f + 36, 4)
        f += every
        k += 1


def shot_wind():
    m1 = MARKS[1]
    sunset(strength=0.85, sun_e=3.5)
    ground(m=DUNE)
    rnd = random.Random(4)
    for i in range(40):
        x, y = rnd.uniform(-20, 20), rnd.uniform(4, 30)
        h = rnd.uniform(0.2, 0.9)
        box((0.6, 0.6, h), (x, y, h / 2), rnd.choice(BLDG), bevel=0.03)
    cyl(1.6, 0.1, (0, 0, 0.05), mat("plaza2_b", "#D8D2C4"), verts=48)
    # a plain round tower first: swirls peel off each side in turn and rock it
    plain = empty((0, 0, 0))
    pc = cyl(0.55, 6.2, (0, 0, 3.1), GLASS, verts=32)
    pc.parent = plain
    f = 10
    k = 0
    while f < m1:
        key(plain, "rotation_euler", f, (math.radians(2.2 if k % 2 else -2.2), 0, 0))
        f += 24
        k += 1
    hide_at(pc, m1)
    vortices(15, m1)
    # then the real Y-shaped, spiralling tower: the swirls break up and it stands still
    R, _ = burj(spire=True)
    for o in [R] + list(R.children_recursive):
        if o.type == "MESH":
            show_at(o, m1)
    key(R, "rotation_euler", m1, (0, 0, 0))
    key(R, "rotation_euler", N, (0, 0, math.radians(25)))
    wind_streams(5, m1, broken=False, seed=3)
    wind_streams(m1, N, broken=True, seed=5)
    camera((3.4, -5.2, 4.2), (0.0, 0.0, 2.4), lens=24,
           moves=[(m1 / N, (3.2, -5.0, 4.0), (0.0, 0.0, 2.6)), (1.0, (4.6, -4.6, 5.0), (0.0, 0.0, 3.0))])


def shot_pour():
    night(strength=0.25, top="#0B1430", bottom="#22325A", sun=0.3)
    ground(m=mat("dune_n", "#8A7552", rough=0.9))
    rnd = random.Random(7)
    for i in range(50):
        x, y = rnd.uniform(-25, 25), rnd.uniform(5, 35)
        h = rnd.uniform(0.2, 1.4)
        box((0.6, 0.6, h), (x, y, h / 2), GLASSN, bevel=0.02)
    # tower under construction, lit floors, crane on top
    R, _ = burj(m=GLASSN, tiers=16, spire=False, core_top=0)
    top = 16 * DZ
    core = cyl(0.36, 0.5, (0, 0, top + 0.25), CONC, verts=6)
    box((0.08, 0.08, 1.2), (0.0, 0.0, top + 0.6), YELLOW)
    jib = box((2.4, 0.07, 0.07), (0.7, 0.0, top + 1.2), YELLOW)
    ball(0.05, (1.9, 0.0, top + 1.25), REDL, seg=8)
    for z in (1.0, 2.0, 3.0, top):
        point_light((1.2, -1.2, z), 30, color=(1.0, 0.85, 0.6), flicker=False)
    # pump pipe up the side, concrete climbing it
    px, py = 0.0, -0.55
    cyl(0.04, top + 0.6, (px, py, (top + 0.6) / 2), STEELB, verts=10)
    stream([(px, py, 0.1), (px, py, top + 0.6)], 400, CONCF, t0=5, every=5, travel=60, r=0.06)
    t = text3d("600 m", (-1.4, -0.6, top + 0.4), size=0.35, m=YEARB)
    pop_in(t, int(N * 0.6), 8)
    # mixer truck at the base, ice dropping into the drum
    truck = empty((2.4, -1.0, 0))
    for o in (box((1.2, 0.45, 0.35), (0, 0, 0.35), YELLOW, bevel=0.04),
              box((0.4, 0.45, 0.4), (0.75, 0, 0.45), mat("cab_b", "#E9E4DA"), bevel=0.04)):
        o.parent = truck
    drum = cyl(0.28, 0.9, (2.25, -1.0, 0.78), mat("drum_b", "#E9E4DA"), rot=(0, math.radians(80), 0), verts=20)
    spin(drum, 0, 4, f0=1, f1=N)
    for k in range(14):
        c = box((0.09, 0.09, 0.09), (2.0 + rnd.uniform(-0.1, 0.1), -1.0, 2.2), ICE, bevel=0.015)
        f = 10 + k * 12
        pop_in(c, f, 3)
        key(c, "location", f, (2.0 + rnd.uniform(-0.1, 0.1), -1.0, 2.2))
        key(c, "location", f + 14, (2.05, -1.0, 1.0))
        pop_out(c, f + 14, 3)
    for x in (-2.5, 2.5):
        cyl(0.03, 1.5, (x, -1.5, 0.75), STEELB, verts=6)
        ball(0.09, (x, -1.5, 1.55), LAMP, seg=8)
        point_light((x, -1.5, 1.4), 15, color=(1.0, 0.9, 0.7), flicker=False)
    sky_stars = [ball(0.03, (rnd.uniform(-30, 30), 40, rnd.uniform(5, 30)), LAMP, seg=4) for _ in range(80)]
    camera((3.8, -6.0, 1.2), (0.0, 0.0, 2.2), lens=24,
           moves=[(1.0, (4.6, -5.0, 1.8), (0.0, 0.0, 2.8))])


def shot_spire():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=4.0)
    desert_city(seed=8)
    R, sp = burj(spire=True)
    # spire slides up out of the core
    key(sp, "location", 1, (0, 0, (7.2 + 8.28) / 2 - 1.0))
    key(sp, "location", 8, (0, 0, (7.2 + 8.28) / 2 - 1.0))
    key(sp, "location", m1 - 20, (0, 0, (7.2 + 8.28) / 2))
    # jacks glinting on the roof
    for k in range(3):
        a = ANG[k] + math.radians(60)
        box((0.06, 0.06, 0.18), (0.18 * math.cos(a), 0.18 * math.sin(a), 7.25), YELLOW)
    tipl = ball(0.02, (0, 0, 8.3), REDL, seg=8)
    key(tipl, "location", 8, (0, 0, 7.3))
    key(tipl, "location", m1 - 20, (0, 0, 8.3))
    camera((1.4, -2.6, 7.0), (0.0, 0.0, 7.0), lens=30,
           moves=[(m1 / N, (1.6, -2.9, 7.3), (0.0, 0.0, 7.4)), (1.0, (6.0, -9.0, 1.0), (0.0, 0.0, 3.4))])
