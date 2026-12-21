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


# ---------------------------------------------------------------- Millau Viaduct (1 unit = 50 m)
from mathutils import noise as mnoise

GRASSM = mat("grass_m", "#7E9A56", rough=0.95, noise=("#6A8648", 4))
GRASS2 = mat("grass2_m", "#93A866", rough=0.95, noise=("#80955A", 5))
ROCKM = mat("rock_m", "#B8AE98", rough=0.9, noise=("#A09682", 6))
CONCM = mat("conc_m", "#E8E6E0", rough=0.6, noise=("#D8D6CE", 30))
DECKW = mat("deck_m", "#F2F2EE", rough=0.45)
ASPHM = mat("asph_m", "#3A3D42", rough=0.7)
LINEM = mat("line_m", "#F4F4F2", emit=0.4)
CABLEW = mat("cable_m", "#F2F2EE", rough=0.3, metal=0.6)
SCREEN = mat("screen_m", "#CFEFFF", alpha=0.35, rough=0.1)
SCREEN.shadow_method = "NONE"
RIVERM = flowing("tarn_m", "#3E7F86", "#7FB9BC", scale=3.0, speed=(0, 1.2, 0))
FORMY = mat("form_m", "#F2B632", rough=0.5)
TEMPR = mat("temp_m", "#D8452E", rough=0.5, metal=0.3)
JACK = mat("jack_m", "#F2B632", rough=0.4, metal=0.6, emit=0.6)
GHOSTR = mat("ghostr_m", "#FF5A3C", alpha=0.35, emit=1.0)
GHOSTR.shadow_method = "NONE"
GHOSTW = mat("ghostw_m", "#BFE9FF", alpha=0.25, emit=0.6)
GHOSTW.shadow_method = "NONE"
GPSG = mat("gps_m", "#3DFF7A", emit=5.0)
GPSG.shadow_method = "NONE"
WINDM = mat("windm_m", "#BFF3FF", emit=2.2, alpha=0.85)
WINDM.shadow_method = "NONE"
TREEM = mat("tree_m", "#3E6A36", rough=0.9)
TREEM2 = mat("tree2_m", "#557A40", rough=0.9)
CARCOL = [mat("car%d_m" % i, c, rough=0.3, metal=0.5) for i, c in enumerate(("#C8463A", "#2E5EAA", "#E8E8E4", "#2C2F33"))]

DECK_Z = 5.4
PIERS = [-20.52 + k * 6.84 for k in range(7)]
HALF = 24.6


def tz(x, y):
    a = abs(x)
    t = min(1.0, max(0.0, (a - 2.0) / 18.0))
    s = t * t * (3 - 2 * t)
    z = 5.25 * s
    n = mnoise.noise(Vector((x * 0.18, y * 0.18, 3.0))) * 0.5 + mnoise.noise(Vector((x * 0.6, y * 0.6, 9.0))) * 0.12
    return z + n * min(1.0, a / 3.0) - (0.25 if a < 1.0 else 0)


def valley(x0=-60, x1=60, y0=-40, y1=60, step=0.5):
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    verts, faces, mats = [], [], []
    for j in range(ny):
        for i in range(nx):
            x, y = x0 + i * step, y0 + j * step
            verts.append((x, y, tz(x, y)))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            q = (a, a + 1, a + nx + 1, a + nx)
            faces.append(q)
            zs = [verts[k][2] for k in q]
            dz = max(zs) - min(zs)
            mats.append(2 if dz > step * 0.55 else (1 if (i // 7 + j // 9) % 3 == 0 else 0))
    me = bpy.data.meshes.new("valley")
    me.from_pydata(verts, [], faces)
    for m in (GRASSM, GRASS2, ROCKM):
        me.materials.append(m)
    for p, mi in zip(me.polygons, mats):
        p.material_index = mi
        p.use_smooth = True
    o = bpy.data.objects.new("valley", me)
    bpy.context.collection.objects.link(o)
    box((1.6, 100, 0.05), (0, 10, -0.15), RIVERM)
    # trees as one mesh
    rnd = random.Random(4)
    tv, tf, tm = [], [], []
    for i in range(2500):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if abs(x) < 1.2:
            continue
        z = tz(x, y)
        h = rnd.uniform(0.2, 0.45)
        n0 = len(tv)
        tv += [(x - h * 0.4, y, z), (x + h * 0.4, y - h * 0.3, z), (x + h * 0.1, y + h * 0.4, z), (x, y, z + h * 1.5)]
        tf += [(n0, n0 + 1, n0 + 3), (n0 + 1, n0 + 2, n0 + 3), (n0 + 2, n0, n0 + 3)]
        tm += [i % 2] * 3
    tme = bpy.data.meshes.new("trees")
    tme.from_pydata(tv, [], tf)
    tme.materials.append(TREEM)
    tme.materials.append(TREEM2)
    for p, i in zip(tme.polygons, tm):
        p.material_index = i
    t = bpy.data.objects.new("trees", tme)
    bpy.context.collection.objects.link(t)
    return o


def tbox(x, y, w0, d0, w1, d1, z0, z1, m):
    v = [(x - w0 / 2, y - d0 / 2, z0), (x + w0 / 2, y - d0 / 2, z0), (x + w0 / 2, y + d0 / 2, z0), (x - w0 / 2, y + d0 / 2, z0),
         (x - w1 / 2, y - d1 / 2, z1), (x + w1 / 2, y - d1 / 2, z1), (x + w1 / 2, y + d1 / 2, z1), (x - w1 / 2, y + d1 / 2, z1)]
    f = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me = bpy.data.meshes.new("tb")
    me.from_pydata(v, [], f)
    me.materials.append(m)
    o = bpy.data.objects.new("tb", me)
    bpy.context.collection.objects.link(o)
    return o


def pier(x, m=CONCM, parent=None):
    """Tapered pier that splits into two legs for the top 1.8 units. Origin of the group at its foot."""
    zb = min(tz(x, -0.3), tz(x, 0.3)) - 0.2
    top = DECK_Z - 0.09
    h = top - zb
    P = empty((x, 0, zb))
    zs = max(0.0, h - 1.8)
    w0 = 0.18 + 0.05 * h
    parts = []
    if zs > 0:
        parts.append(tbox(0, 0, w0, 0.34, 0.22, 0.3, 0, zs, m))
    for s in (-1, 1):
        parts.append(tbox(s * 0.065, 0, 0.09, 0.3, 0.07, 0.28, zs, h, m))
    parts.append(box((0.5, 0.7, 0.2), (0, 0, 0.05), m, bevel=0.03))
    for o in parts:
        o.parent = P
    return P, h


def mast(x):
    M = empty((x, 0, DECK_Z))
    for s in (-1, 1):
        b = beam((s * 0.22, 0, 0.0), (0, 0, 0.7), 0.05, DECKW)
        b.parent = M
    b = beam((0, 0, 0.7), (0, 0, 1.74), 0.05, DECKW)
    b.parent = M
    for k in range(11):
        zt = 0.95 + k * 0.07
        for s in (-1, 1):
            c = beam((0, 0, zt), (s * (0.55 + k * 0.25), 0, 0.02), 0.008, CABLEW)
            c.parent = M
    return M


def deck_obj(x0, x1, name="deck"):
    D = empty(((x0 + x1) / 2, 0, DECK_Z))
    L = x1 - x0
    parts = [box((L, 0.64, 0.085), (0, 0, -0.045), DECKW, bevel=0.01), box((L, 0.5, 0.01), (0, 0, 0.0), ASPHM),
             box((L, 0.012, 0.012), (0, 0, 0.008), LINEM)]
    for s in (-1, 1):
        parts.append(box((L, 0.01, 0.06), (0, s * 0.31, 0.03), SCREEN))
    for o in parts:
        o.parent = D
    return D


def eiffel(loc, h=6.6):
    E = empty(loc)
    parts = [cyl(1.1, h * 0.25, (0, 0, h * 0.125), GHOSTW, verts=4, r2=0.62),
             cyl(0.6, h * 0.35, (0, 0, h * 0.25 + h * 0.175), GHOSTW, verts=4, r2=0.22),
             cyl(0.22, h * 0.4, (0, 0, h * 0.6 + h * 0.2), GHOSTW, verts=4, r2=0.02),
             box((1.5, 1.5, 0.08), (0, 0, h * 0.25), GHOSTW), box((0.85, 0.85, 0.06), (0, 0, h * 0.6), GHOSTW)]
    for p in parts:
        p.parent = E
    return E


def day(strength=1.0):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#EAD9C0")
    ramp.color_ramp.elements[1].color = lin("#5A8CC4")
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(50), 0, math.radians(-30))
    s.data.energy = 3.8


def hide_all(o, f):
    for x in [o] + list(o.children_recursive):
        if x.type != "EMPTY":
            hide_at(x, f)


def show_all(o, f):
    for x in [o] + list(o.children_recursive):
        if x.type != "EMPTY":
            show_at(x, f)


def shot_overview():
    day()
    valley()
    for x in PIERS:
        pier(x)
        mast(x)
    deck_obj(-HALF - 2, HALF + 2)
    tall = PIERS[2]
    t = text3d("343 m", (tall - 1.4, -0.6, DECK_Z + 2.2), size=1.0, m=YEARB, rot=(math.radians(85), 0, math.radians(25)), extrude=0.1)
    pop_in(t, 183, 8)
    E = eiffel((tall + 1.9, 1.6, tz(tall + 1.9, 1.6)), h=6.6)
    for p in E.children:
        pop_in(p, 243, 10)
    camera((4.0, -16.0, 7.6), (-6.0, 0.0, 3.4), lens=26,
           moves=[(170 / N, (1.5, -13.0, 7.2), (-6.84, 0.0, 3.8)), (1.0, (1.0, -12.0, 6.8), (-6.0, 0.0, 3.8))])


def shot_piers():
    day()
    valley()
    x0 = 0.0
    fl, fs, fg = 134, 183, 394
    # other piers already standing at different heights
    for k, x in enumerate(PIERS):
        if x == x0:
            continue
        P, h = pier(x)
        P.scale = (1, 1, [0.35, 0.6, 0.85, 0, 0.9, 0.7, 0.45][k])
    P, h = pier(x0)
    zb = P.location.z
    # the problem: a pier that leans
    G, _ = pier(x0, m=GHOSTR)
    key(G, "scale", 1, (1, 1, 0))
    key(G, "scale", 40, (1, 1, 0))
    key(G, "scale", 110, (1, 1, 1))
    key(G, "rotation_euler", 110, (0, 0, 0))
    key(G, "rotation_euler", 170, (0, math.radians(7), 0))
    pop_out(G, 176, 6)
    hide_at(P, 2)
    show_at_children = [o for o in P.children]
    for o in show_at_children:
        show_at(o, fs)
    # climbing formwork: the pier rises in 4 m lifts
    steps = 12
    F = empty((x0, 0, zb))
    ring = []
    for s in (-1, 1):
        ring.append(box((0.9, 0.06, 0.22), (0, s * 0.36, 0.1), FORMY, bevel=0.01))
        ring.append(box((0.06, 0.72, 0.22), (s * 0.45, 0, 0.1), FORMY, bevel=0.01))
        ring.append(box((1.1, 0.03, 0.02), (0, s * 0.5, 0.32), FORMY))
        ring.append(box((1.1, 0.25, 0.02), (0, s * 0.42, 0.0), mat("grate_m", "#5A5E63", metal=0.8)))
    for o in ring:
        o.parent = F
    for i in range(steps + 1):
        f = fs + i * 17
        frac = (i / steps) * 0.98 + 0.02
        key(P, "scale", f, (1, 1, frac))
        key(P, "scale", f + 10, (1, 1, frac))
        key(F, "location", f, (x0, 0, zb + h * frac))
        key(F, "location", f + 10, (x0, 0, zb + h * frac))
    key(P, "scale", 1, (1, 1, 0.02))
    key(P, "scale", fs, (1, 1, 0.02))
    # GPS satellite checking that it stays plumb
    S = empty((x0 - 3.0, 4.0, 13.0))
    sb = box((0.4, 0.4, 0.4), (0, 0, 0), mat("sat_m", "#C9A04A", metal=0.8, rough=0.3), bevel=0.03)
    sb.parent = S
    for s in (-1, 1):
        pnl = box((0.9, 0.35, 0.03), (s * 0.7, 0, 0), mat("panel_m", "#1E3A6A", metal=0.5, rough=0.2))
        pnl.parent = S
    pop_in(S, fg - 30, 10)
    top = (x0, 0, zb + h * 0.98)
    for k in range(4):
        r = beam((x0 - 3.0, 4.0, 13.0), (x0 + [-0.3, 0.3, 0.3, -0.3][k], [-0.15, -0.15, 0.15, 0.15][k], zb + h * 0.98), 0.03, GPSG)
        full = tuple(r.scale)
        key(r, "scale", 1, (0, 0, 0))
        key(r, "scale", fg + k * 3, (0, 0, 0))
        key(r, "scale", fg + k * 3 + 6, full)
    plumb = cyl(0.015, h, (x0, -0.42, zb + h / 2), GPSG, verts=6)
    key(plumb, "scale", 1, (0, 0, 0))
    key(plumb, "scale", fg + 10, (0, 0, 0))
    key(plumb, "scale", fg + 20, (1, 1, 1))
    camera((3.6, -6.0, 1.6), (0.0, 0.0, 2.4), lens=24,
           moves=[(fs / N, (2.6, -4.4, 1.0), (0.0, 0.0, 1.2)), ((fs + 6 * 17) / N, (2.6, -4.4, 2.8), (0.0, 0.0, 2.8)),
                  ((fg - 20) / N, (2.6, -4.4, 5.2), (0.0, 0.0, 4.8)), (1.0, (4.6, -8.0, 6.6), (-0.6, 0.6, 6.0))])


def lattice_tower(x, zb, top, m=TEMPR, w=0.22):
    T = empty((x, 0, 0))
    for sx in (-1, 1):
        for sy in (-1, 1):
            b = beam((sx * w, sy * w, zb), (sx * w * 0.6, sy * w * 0.6, top), 0.025, m)
            b.parent = T
    z = zb
    while z < top - 0.3:
        z2 = z + 0.45
        for (a, c) in (((-w, -w), (w, -w)), ((-w, w), (w, w)), ((-w, -w), (-w, w)), ((w, -w), (w, w))):
            b = beam((a[0], a[1], z), (c[0], c[1], z2), 0.015, m)
            b.parent = T
        z = z2
    return T


def shot_launch():
    day()
    valley()
    fcr, fp, fj = 22, 193, 323
    for x in PIERS:
        pier(x)
        j = box((0.3, 0.45, 0.12), (x, 0, DECK_Z - 0.12), JACK, bevel=0.02)
        f = fp
        while f < N - 6:
            key(j, "scale", f, (1, 1, 1))
            key(j, "scale", f + 6, (1.15, 1.15, 1.25))
            key(j, "scale", f + 12, (1, 1, 1))
            f += 14
    temps = []
    for k in range(len(PIERS) + 1):
        if k == 0:
            xm = (PIERS[0] - HALF) / 2
        elif k == len(PIERS):
            xm = (PIERS[-1] + HALF) / 2
        else:
            xm = (PIERS[k - 1] + PIERS[k]) / 2
        if abs(xm) > 20:
            continue
        zb = min(tz(xm, -0.3), tz(xm, 0.3)) - 0.1
        T = lattice_tower(0, zb, DECK_Z - 0.12)
        T.location.x = xm
        jt = box((0.3, 0.45, 0.1), (xm, 0, DECK_Z - 0.12), JACK, bevel=0.02)
        temps.append(T)
    # the problem: a crane can't lift a deck that high (it tips)
    C = empty((-5.0, -3.5, tz(-5.0, -3.5)))
    for k in range(4):
        b = lattice_tower(0, 0, 4.0, m=FORMY, w=0.12)
        b.parent = C
        break
    jib = beam((0, 0, 4.0), (3.0, 0, 4.0), 0.07, FORMY)
    jib.parent = C
    seg = box((1.4, 0.64, 0.09), (2.8, 0, 2.2), DECKW)
    seg.parent = C
    hook = beam((2.8, 0, 4.0), (2.8, 0, 2.25), 0.01, CABLEW)
    hook.parent = C
    key(C, "rotation_euler", fcr + 30, (0, 0, 0))
    key(C, "rotation_euler", fcr + 80, (0, math.radians(32), 0))
    hide_all(C, fcr + 92)
    # two deck halves pushed out from each plateau, 60 cm per jack stroke
    L = HALF
    left = deck_obj(-L * 2, -0.02)
    right = deck_obj(0.02, L * 2)
    for D, s in ((left, -1), (right, 1)):
        noseL = beam((0, 0, -0.04), (0, 0, -0.04), 0.01, TEMPR)
        x_start = D.location.x + s * L
        x_end = D.location.x
        key(D, "location", 1, (x_start, 0, DECK_Z))
        key(D, "location", fp - 2, (x_start, 0, DECK_Z))
        n = 14
        for i in range(1, n + 1):
            f = fp - 2 + i * 14
            xx = x_start + (x_end - x_start) * i / n
            key(D, "location", f - 8, (x_start + (x_end - x_start) * (i - 1) / n, 0, DECK_Z))
            key(D, "location", f, (xx, 0, DECK_Z))
        nose = []
        tipx = (L if s < 0 else -L)
        for sy in (-1, 1):
            b = beam((tipx, sy * 0.25, -0.05), (tipx - s * 1.8, sy * 0.08, -0.03), 0.04, TEMPR)
            b.parent = D
        b = beam((tipx, 0, 0.0), (tipx - s * 1.8, 0, -0.02), 0.03, TEMPR)
        b.parent = D
    camera((6.0, -14.0, 9.0), (-3.0, 0.0, 4.0), lens=26,
           moves=[(fcr / N, (5.0, -12.0, 7.0), (-4.0, -2.0, 3.4)), ((fp - 10) / N, (-9.0, -8.0, 7.0), (-16.0, 0.0, 5.0)),
                  ((fj - 30) / N, (-4.0, -8.5, 7.2), (-10.0, 0.0, 5.0)), ((fj + 5) / N, (9.4, -2.8, 6.2), (6.84, 0.0, 5.3)),
                  (1.0, (9.0, -2.6, 6.0), (6.84, 0.0, 5.3))])


def deck_section(L=6.0, flat=False, m=DECKW):
    """Close-up deck segment along x (1 unit = 5 m): wing-like box girder, or a plain slab."""
    if flat:
        prof = [(-1.6, 0.0), (1.6, 0.0), (1.6, -0.6), (-1.6, -0.6)]
    else:
        prof = [(-3.2, -0.05), (3.2, -0.05), (2.6, -0.5), (1.4, -0.84), (-1.4, -0.84), (-2.6, -0.5)]
    verts, faces = [], []
    for x in (-L / 2, L / 2):
        for (y, z) in prof:
            verts.append((x, y, z))
    n = len(prof)
    faces.append(tuple(range(n))[::-1])
    faces.append(tuple(range(n, 2 * n)))
    for i in range(n):
        a, b = i, (i + 1) % n
        faces.append((a, b, b + n, a + n))
    me = bpy.data.meshes.new("sec")
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    o = bpy.data.objects.new("sec", me)
    bpy.context.collection.objects.link(o)
    return o


def shot_wind():
    day()
    fw, fd, fs, fc = 34, 81, 216, 253
    V = empty((0, 0, -150))
    V.scale = (9, 9, 9)
    v = valley(x0=-40, x1=40, y0=-30, y1=40, step=0.8)
    v.parent = V
    for o in bpy.data.objects:
        if o.name.startswith(("trees", "Cube")) and o.parent is None and o != V:
            o.parent = V
    # the problem: a plain slab deck twists and flutters in strong wind
    bad = deck_section(flat=True, m=GHOSTR)
    f, k = 20, 0
    while f < fd - 6:
        key(bad, "rotation_euler", f, (math.radians((4 + k * 1.5) * (1 if k % 2 else -1)), 0, 0))
        f += 8
        k += 1
    key(bad, "rotation_euler", fd - 6, (0, 0, 0))
    pop_out(bad, fd - 6, 6)
    # the real deck: an upside-down wing
    D = empty((0, 0, 0))
    good = deck_section()
    good.parent = D
    road = box((6.0, 5.0, 0.04), (0, 0, -0.03), ASPHM)
    road.parent = D
    for y in (-0.9, 0.9):
        ln = box((6.0, 0.05, 0.01), (0, y, 0.0), LINEM)
        ln.parent = D
    show_all(D, fd)
    # wind screens along both edges
    scr = []
    for s in (-1, 1):
        for i in range(12):
            x = -2.75 + i * 0.5
            p = box((0.46, 0.02, 0.6), (x, s * 2.9, 0.28), SCREEN)
            p.parent = D
            post = box((0.04, 0.04, 0.62), (x - 0.25, s * 2.9, 0.28), CABLEW)
            post.parent = D
            for z in (0.1, 0.3, 0.5):
                sl = box((0.46, 0.025, 0.04), (x, s * 2.9, z), CABLEW)
                sl.parent = D
                scr.append(sl)
    for o in [o for o in D.children_recursive if o.data and o.data.materials and o.data.materials[0] in (SCREEN, CABLEW)]:
        pop_in(o, fs, 8)
    # wind streams: chaotic around the slab, smooth around the wing
    rnd = random.Random(3)
    for i in range(70):
        z = rnd.uniform(-1.2, 1.0)
        x = rnd.uniform(-2.8, 2.8)
        t0 = rnd.randint(1, fd - 20)
        stream([(x, -9, z), (x, -2.0, z), (x, 0.0, z + rnd.uniform(-1.0, 1.0)), (x, 2.0, z + rnd.uniform(-1.2, 1.2)), (x, 9, z + rnd.uniform(-1.5, 1.5))], 1, WINDM, t0=t0, every=1, travel=30, r=0.1)
    for i in range(110):
        z = rnd.choice((rnd.uniform(0.15, 1.2), rnd.uniform(-1.6, -0.95)))
        x = rnd.uniform(-2.8, 2.8)
        t0 = rnd.randint(fd + 4, N - 30)
        zz = z + (0.25 if z > 0 else -0.15)
        slow = 1.0 if (t0 < fs or z < 0 or z > 0.65) else 1.6
        stream([(x, -9, z), (x, -3.4, z), (x, 0.0, zz), (x, 3.4, z), (x, 9, z)], 1, WINDM, t0=t0, every=1, travel=int(30 * slow), r=0.09)
    # cars sheltered behind the screens
    for i in range(4):
        y = [-1.4, -0.5, 0.5, 1.4][i]
        c = box((0.9, 0.42, 0.32), (0, 0, 0.2), CARCOL[i], bevel=0.06)
        top = box((0.5, 0.38, 0.2), (-0.05, 0, 0.42), mat("cwin_m", "#1A2430", rough=0.1), bevel=0.04)
        top.parent = c
        top.location = (-0.05, 0, 0.22)
        x0 = -4.5 if y < 0 else 4.5
        key(c, "location", 1, (x0, y, 0.2))
        key(c, "location", fc, (x0, y, 0.2))
        key(c, "location", N, (-x0 * 1.6, y, 0.2))
        for o in (c, top):
            show_at(o, fc)
    camera((7.0, -7.0, 2.4), (0.0, 0.0, -0.2), lens=26,
           moves=[(fd / N, (7.5, -7.5, 2.2), (0.0, 0.0, -0.3)), ((fd + 40) / N, (8.5, -1.0, 0.4), (0.0, 0.0, -0.3)),
                  ((fs - 10) / N, (8.5, -0.6, 0.3), (0.0, 0.0, -0.3)), ((fs + 30) / N, (4.0, -6.5, 1.8), (0.0, 0.0, 0.1)),
                  (MARKS[1] / N, (4.4, -6.4, 2.0), (0.0, 0.5, 0.0)), (1.0, (6.5, -9.0, 3.2), (0.0, 0.0, -0.2))])
