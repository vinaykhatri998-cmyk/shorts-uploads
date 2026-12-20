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


# ---------------------------------------------------------------- Skyscrapers (1 unit = about 8 m)
STONE_S = mat("stone_s", "#BFAE8E", rough=0.85, noise=("#A89878", 14))
STONE_D = mat("stoned_s", "#9E8E70", rough=0.85, noise=("#8A7A5E", 14))
WOODF = mat("woodf_s", "#9B6B3D", rough=0.8, noise=("#7E5530", 8))
STEELR = mat("steelr_s", "#B5482E", rough=0.5, metal=0.5)
ASPH = mat("asph_s", "#3A3D42", rough=0.8)
WALK = mat("walk_s", "#B9B4AA", rough=0.8, noise=("#A8A398", 20))
GLASS_S = mat("glass_s", "#3A6890", rough=0.12, metal=0.25)
BAND = mat("band_s", "#D8DDE2", rough=0.4, metal=0.5)
GHOSTG = mat("ghostg_s", "#BFE9FF", alpha=0.18, emit=0.2)
GHOSTG.shadow_method = "NONE"
WINDC = mat("windc_s", "#BFF3FF", emit=2.0, alpha=0.8)
WINDC.shadow_method = "NONE"
LOADY = mat("loady_s", "#FFC23A", emit=4.0)
LOADY.shadow_method = "NONE"
CAR = mat("car_s", "#C9A04A", rough=0.3, metal=0.8)
CARIN = mat("carin_s", "#FFE7B0", emit=1.0)
CARGL = mat("cargl_s", "#CFEFFF", alpha=0.25, rough=0.1)
CARGL.shadow_method = "NONE"
RAIL = mat("rail_s", "#7A8088", rough=0.3, metal=0.9)
SPARK = mat("spark_s", "#FFD27A", emit=10.0)
SPARK.shadow_method = "NONE"
CABLE = mat("cable_s", "#2C2F33", rough=0.4, metal=0.8)
SHAFT = mat("shaft_s", "#B9B4AA", rough=0.8, noise=("#A8A398", 20))
OLDB = [mat("old%d_s" % i, c, rough=0.8, noise=(c2, 10)) for i, (c, c2) in enumerate([("#B8735A", "#A4644C"), ("#C9B79A", "#B5A386"), ("#9A6A52", "#865A44")])]
MODB = [mat("mod%d_s" % i, c, rough=0.35, metal=0.3, noise=(c2, 10)) for i, (c, c2) in enumerate([("#6E8EA8", "#5E7E98"), ("#4E6E8A", "#3E5E7A"), ("#9AB0C4", "#8AA0B4")])]


def street(modern=False, seed=1, n=40, keep=6.0):
    box((200, 200, 0.02), (0, 0, -0.01), ASPH)
    rnd = random.Random(seed)
    pool = MODB if modern else OLDB
    for i in range(n):
        x, y = rnd.uniform(-22, 22), rnd.uniform(-6, 30)
        if abs(x) < keep and y < keep + 3:
            continue
        w, d = rnd.uniform(1.4, 2.6), rnd.uniform(1.4, 2.6)
        h = rnd.uniform(2.0, 4.0) if not modern else rnd.uniform(3, 9)
        box((w, d, 0.06), (x, y, 0.03), WALK)
        box((w * 0.92, d * 0.92, h), (x, y, h / 2), rnd.choice(pool), bevel=0.03)
    box((8.0, 7.0, 0.06), (0, 0.6, 0.03), WALK)


def shot_stone():
    sunset(strength=1.0, sun_e=3.8)
    street(seed=1)
    W, D, h, n = 3.0, 2.4, 0.5, 10
    adds = [14 + i * 26 for i in range(n)]
    walls = []
    for i in range(n):
        z = 0.06 + i * h
        f = adds[i]
        sl = box((W - 0.05, D - 0.05, 0.06), (0, 0, z + 0.03), WOODF)
        pop_in(sl, f, 6)
        L = box((1, D, h - 0.06), (0, 0, z + h / 2 + 0.03), STONE_S if i % 2 else STONE_D, bevel=0.01)
        R = box((1, D, h - 0.06), (0, 0, z + h / 2 + 0.03), STONE_S if i % 2 else STONE_D, bevel=0.01)
        B = box((W, 1, h - 0.06), (0, 0, z + h / 2 + 0.03), STONE_S if i % 2 else STONE_D, bevel=0.01)
        for o in (L, R, B):
            key(o, "scale", 1, (0, 0, 0))
            key(o, "scale", max(1, f - 1), (0, 0, 0))
        walls.append((i, L, R, B))
    # every new floor makes all the walls below it thicker (they grow inward)
    for k in range(1, n + 1):
        f = adds[k - 1] + 6
        for i, L, R, B in walls[:k]:
            t = 0.12 + 0.085 * (k - 1 - i)
            key(L, "scale", f, (t, 1, 1))
            key(L, "location", f, (-W / 2 + t / 2, 0, L.location.z))
            key(R, "scale", f, (t, 1, 1))
            key(R, "location", f, (W / 2 - t / 2, 0, R.location.z))
            key(B, "scale", f, (1, t, 1))
            key(B, "location", f, (0, D / 2 - t / 2, B.location.z))
    from_ = person(0.0, -0.4, 0.09, s=0.55, shirt=mat("shirt_s", "#3A6EA5"))
    cornice = box((W + 0.2, D + 0.2, 0.12), (0, 0, n * h + 0.12), STONE_D, bevel=0.03)
    pop_in(cornice, adds[-1] + 10, 6)
    camera((5.0, -8.5, 4.4), (0.0, 0.0, 2.6), lens=28,
           moves=[(adds[6] / N, (5.0, -8.5, 4.4), (0.0, 0.0, 2.8)), (250 / N, (4.4, -7.0, 2.6), (0.0, 0.0, 1.8)), (1.0, (4.0, -6.4, 2.2), (0.0, 0.0, 1.6))])


def shot_steel():
    sunset(strength=1.0, sun_e=3.8)
    street(seed=2)
    nxs, nys, n, h = 5, 4, 12, 0.45
    W, D = 3.0, 2.4
    xs = [-W / 2 + W * i / (nxs - 1) for i in range(nxs)]
    ys = [-D / 2 + D * j / (nys - 1) for j in range(nys)]
    fl, fg = 143, 249
    for k in range(n):
        f = 6 + k * 8
        z0, z1 = k * h, (k + 1) * h
        for x in xs:
            for y in ys:
                c = beam((x, y, z0), (x, y, z1), 0.07, STEELR)
                pop_in(c, f, 5)
        for y in ys:
            b = beam((xs[0], y, z1), (xs[-1], y, z1), 0.06, STEELR)
            pop_in(b, f + 3, 5)
        for x in xs:
            b = beam((x, ys[0], z1), (x, ys[-1], z1), 0.06, STEELR)
            pop_in(b, f + 3, 5)
        sl = box((W, D, 0.04), (0, 0, z1 - 0.03), mat("slab_s", "#B9B4AA", rough=0.8))
        pop_in(sl, f + 4, 5)
    # weight flows down the columns into the ground
    for x in (xs[0], xs[2], xs[-1]):
        for y in (ys[0], ys[-1]):
            stream([(x, y - 0.05 if y < 0 else y, n * h), (x, y, 0.0), (x, y, -0.2)], 20, LOADY, t0=fl + random.Random(int(x * 10 + y)).randint(0, 8), every=5, travel=40, r=0.11, t1=fg + 30)
    gg = cyl(2.6, 0.03, (0, 0, 0.02), mat("gglow_s", "#FFC23A", emit=2.0, alpha=0.5), verts=32)
    gg.data.materials[0].shadow_method = "NONE"
    pop_in(gg, fl + 40, 10)
    pop_out(gg, fg + 20, 10)
    # thin glass walls hung on the frame
    for k in range(n):
        f = fg + 4 + k * 6
        z = k * h + h / 2
        ps = []
        for q in range(nxs - 1):
            xc = (xs[q] + xs[q + 1]) / 2
            ps.append(box((W / (nxs - 1) - 0.1, 0.03, h - 0.1), (xc, -D / 2 - 0.06, z), GLASS_S))
        for q in range(nys - 1):
            yc = (ys[q] + ys[q + 1]) / 2
            for sx in (-1, 1):
                ps.append(box((0.03, D / (nys - 1) - 0.1, h - 0.1), (sx * (W / 2 + 0.06), yc, z), GLASS_S))
        for p in ps:
            pop_in(p, f, 6)
    t = text3d("1885", (-1.4, -1.8, 6.2), size=0.6, m=YEARB, rot=(math.radians(90), 0, math.radians(25)), extrude=0.08)
    pop_in(t, 14, 8)
    camera((6.0, -9.0, 4.0), (0.0, 0.0, 2.6), lens=28,
           moves=[(fl / N, (5.0, -7.5, 3.2), (0.0, 0.0, 2.4)), ((fg - 10) / N, (4.2, -6.0, 1.6), (0.0, 0.0, 1.6)), (1.0, (6.0, -8.8, 4.2), (0.0, 0.0, 2.8))])


def shot_lift():
    sunset(strength=0.7, sun_e=2.6)
    fsnap, fbr, fstop = 155, 202, 228
    # shaft cut-away: back wall, side walls, floor slabs with door openings
    box((2.2, 0.12, 9.0), (0, 0.9, 3.5), SHAFT)
    for s in (-1, 1):
        if s < 0:
            box((0.12, 1.9, 9.0), (s * 1.1, 0.0, 3.5), SHAFT)
        r = box((0.08, 0.12, 9.0), (s * 0.82, 0.0, 3.5), RAIL)
        box((0.16, 0.04, 9.0), (s * 0.86, 0.0, 3.5), RAIL)
    for k in range(9):
        z = -1 + k * 1.1
        box((2.4, 0.4, 0.1), (0, -1.1, z), SHAFT)
    C = empty((0, 0, 4.2))
    def cp(o):
        o.parent = C
        return o
    for (sx, sy, x, y) in ((1.4, 0.06, 0, 0.67), (0.06, 1.4, -0.67, 0), (0.06, 1.4, 0.67, 0)):
        cp(box((sx, sy, 1.0), (x, y, 0), CAR, bevel=0.02))
    cp(box((1.4, 1.4, 0.08), (0, 0, -0.5), CAR, bevel=0.02))
    cp(box((1.4, 1.4, 0.08), (0, 0, 0.5), CAR, bevel=0.02))
    cp(box((1.3, 0.03, 0.9), (0, 0.62, 0), CARIN))
    cp(box((1.3, 0.02, 0.9), (0, -0.7, 0), CARGL))
    cp(box((0.04, 0.03, 0.9), (0, -0.73, 0.02), CAR))
    cp(box((1.0, 0.1, 0.1), (0, 0, 0.55), CAR))
    pr = person(0.25, -0.2, -0.45, s=0.7, shirt=mat("shirtl_s", "#3A6EA5"))
    pr.parent = C
    pr.location = (0.25, -0.2, -0.45)
    brakes = []
    for s in (-1, 1):
        for z in (-0.35, 0.35):
            A = empty((s * 0.7, 0, z))
            A.parent = C
            w = box((0.3, 0.22, 0.12), (s * 0.12, 0, 0), mat("brake_s", "#F2B632", rough=0.4, metal=0.6, emit=1.5))
            w.parent = A
            key(A, "rotation_euler", fbr, (0, 0, 0))
            key(A, "rotation_euler", fbr + 8, (0, math.radians(-s * 35), 0))
            brakes.append(A)
    sp = []
    for k in range(3):
        s1 = cyl(0.12, 0.01, (0, 0, 0), SPRING if "SPRING" in globals() else RAIL, verts=8)
        s1.parent = C
        s1.location = (0, 0, 0.6 + 0.05 * k)
    # cable: one piece above the car that snaps
    up = cyl(0.03, 4.0, (0, 0, 6.8), CABLE, verts=8)
    lo = cyl(0.03, 1.4, (0, 0, 0.6 + 0.7), CABLE, verts=8)
    lo.parent = C
    lo.location = (0, 0, 1.3)
    key(up, "location", fsnap, (0, 0, 6.8))
    key(up, "location", fsnap + 20, (0, 0, 8.6))
    pop_out(up, fsnap + 24, 6)
    key(lo, "rotation_euler", fsnap, (0, 0, 0))
    key(lo, "rotation_euler", fsnap + 20, (math.radians(25), 0, 0))
    snap = ball(0.2, (0, 0, 4.85 + 1.4), SPARK, seg=10)
    key(snap, "scale", 1, (0, 0, 0))
    key(snap, "scale", fsnap, (0, 0, 0))
    key(snap, "scale", fsnap + 3, (1.5, 1.5, 1.5))
    key(snap, "scale", fsnap + 8, (0, 0, 0))
    key(C, "location", 1, (0, 0, 4.0))
    key(C, "location", fsnap, (0, 0, 4.2))
    key(C, "location", fbr + 4, (0, 0, 2.9))
    key(C, "location", fstop, (0, 0, 2.2))
    key(C, "location", N, (0, 0, 2.2))
    rnd = random.Random(3)
    for i in range(24):
        f = fbr + 8 + i
        s = rnd.choice((-1, 1))
        z = 2.9 - (f - fbr - 4) / (fstop - fbr - 4) * 0.7
        p = ball(0.03, (s * 0.84, 0, z), SPARK, seg=6)
        key(p, "scale", 1, (0, 0, 0))
        key(p, "scale", f, (0, 0, 0))
        key(p, "scale", f + 1, (1, 1, 1))
        key(p, "location", f, (s * 0.84, 0, z))
        key(p, "location", f + 10, (s * 0.84 - s * rnd.uniform(0.1, 0.4), -rnd.uniform(0.2, 0.6), z - 0.3))
        key(p, "scale", f + 10, (0, 0, 0))
    camera((2.6, -4.4, 5.4), (0.0, 0.0, 4.4), lens=26,
           moves=[(fsnap / N, (2.6, -4.4, 5.8), (0.0, 0.0, 5.0)), ((fbr - 4) / N, (2.4, -4.2, 3.8), (0.0, 0.0, 3.0)),
                  ((fbr + 12) / N, (1.8, -3.2, 3.2), (0.0, 0.0, 2.6)), (1.0, (2.2, -3.8, 3.0), (0.0, 0.0, 2.3))])


def tower(xray=False, H=10.0, w=2.0):
    T = empty((0, 0, 0))
    m = GHOSTG if xray else GLASS_S
    for k, (hh, ww) in enumerate(((H * 0.55, w), (H * 0.3, w * 0.86), (H * 0.15, w * 0.7))):
        z0 = sum(x[0] for x in ((H * 0.55, 0), (H * 0.3, 0), (H * 0.15, 0))[:k])
        b = box((ww, ww, hh), (0, 0, z0 + hh / 2), m, bevel=0.04)
        b.parent = T
        if not xray:
            zz = z0 + 0.25
            while zz < z0 + hh - 0.1:
                bd = box((ww + 0.03, ww + 0.03, 0.05), (0, 0, zz), BAND)
                bd.parent = T
                zz += 0.5
    sp = cyl(0.05, 1.2, (0, 0, H + 0.6), STEELB, verts=8)
    sp.parent = T
    return T


def shot_wind():
    sunset(strength=1.0, sun_e=3.6)
    street(modern=True, seed=5, n=60, keep=3.0)
    fx, fc, ft = 83, 129, 197
    T = tower()
    X = tower(xray=True)
    hide_all(T, fx + 8)
    show_all(X, fx + 8)
    inner = empty((0, 0, 0))
    inner.parent = X
    core = box((0.75, 0.75, 10.0), (0, 0, 5.0), CONC, bevel=0.03)
    core.parent = inner
    for x in (-0.95, 0.95):
        for y in (-0.95, 0.95):
            c = beam((x, y, 0), (x, y * 1.0, 5.5), 0.09, STEELB)
            c.parent = inner
            c2 = beam((x * 0.84, y * 0.84, 5.5), (x * 0.84, y * 0.84, 8.5), 0.08, STEELB)
            c2.parent = inner
    trusses = []
    for z in (4.6, 8.0):
        r = 0.95 if z < 5.5 else 0.8
        for (x, y) in ((r, 0), (-r, 0), (0, r), (0, -r)):
            b1 = beam((x * 0.4, y * 0.4, z + 0.45), (x, y, z - 0.45), 0.07, FORCE if "FORCE" in globals() else LOADY)
            b2 = beam((x * 0.4, y * 0.4, z - 0.45), (x, y, z + 0.45), 0.07, LOADY)
            b3 = beam((x * 0.4, y * 0.4, z + 0.45), (x, y, z + 0.45), 0.06, LOADY)
            for b in (b1, b2, b3):
                b.parent = inner
                pop_in(b, ft + 4, 8)
                trusses.append(b)
    for o in inner.children:
        if o not in trusses:
            show_at(o, fx + 8)
    # wind and sway
    rnd = random.Random(2)
    for i in range(140):
        z = rnd.uniform(1.0, 10.0)
        y = rnd.uniform(-1.4, 1.4)
        s = rnd.randint(1, N - 40)
        side = 1.3 if y > 0 else -1.3
        stream([(-9, y, z), (-1.6, y, z), (0, y + side * 0.6, z), (1.6, y + side * 0.2, z), (9, y, z)], 1, WINDC, t0=s, every=1, travel=40, r=0.08)
    amp_before, amp_after = 2.4, 0.4
    f, k = 1, 0
    while f < N:
        a = amp_before if f < ft + 15 else amp_after
        for o in (T, X):
            key(o, "rotation_euler", f, (0, math.radians(a if k % 2 else -a * 0.4), 0))
        f += 30
        k += 1
    camera((7.0, -11.0, 3.0), (0.0, 0.0, 5.6), lens=24,
           moves=[(fx / N, (6.0, -9.5, 3.4), (0.0, 0.0, 5.4)), (fc / N, (4.0, -6.0, 4.6), (0.0, 0.0, 4.6)), ((ft + 20) / N, (3.8, -5.6, 6.6), (0.0, 0.0, 6.2)),
                  (MARKS[1] / N, (6.0, -9.0, 5.0), (0.0, 0.0, 5.4)), (1.0, (8.0, -12.0, 4.0), (0.0, 0.0, 5.0))])


def hide_all(o, f):
    for x in [o] + list(o.children_recursive):
        if x.type != "EMPTY":
            hide_at(x, f)


def show_all(o, f):
    for x in [o] + list(o.children_recursive):
        if x.type != "EMPTY":
            show_at(x, f)
