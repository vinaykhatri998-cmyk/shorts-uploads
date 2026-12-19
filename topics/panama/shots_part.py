# ---------------------------------------------------------------- Panama Canal shots (detailed style)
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


# ---------------------------------------------------------------- Panama Canal
from mathutils import noise as mnoise

JUNGLE = mat("jungle_p", "#3F7A3A", rough=0.95, noise=("#2F6630", 4))
JUNGLE2 = mat("jungle2_p", "#4E8C42", rough=0.95)
DIRT = mat("dirt_p", "#A9744A", rough=0.9, noise=("#8E5E3A", 6))
CLAY = mat("clay_p", "#C48A5A", rough=0.9, noise=("#A87048", 9))
CONCP = mat("conc_p", "#C9C4B8", rough=0.8, noise=("#B3AEA2", 25))
CONCPD = mat("concd_p", "#8F8A80", rough=0.8)
GATE = mat("gate_p", "#4E5560", rough=0.5, metal=0.6)
SHIPR = mat("shipr_p", "#B8322C", rough=0.5)
SHIPB = mat("shipb_p", "#1F2E44", rough=0.5)
SHIPW = mat("shipw_p", "#EDEDE8", rough=0.5)
CONT = [mat("ct%d" % i, c, rough=0.6) for i, c in enumerate(["#D9822B", "#2F7FB8", "#C9C2B0", "#3E9A5A", "#B8322C"])]
FLOW = mat("flow_p", "#4FD8FF", emit=3.0)
FLOW.shadow_method = "NONE"
ROUTE = mat("route_p", "#FF8A3C", emit=3.0)
ROUTE.shadow_method = "NONE"
RAINP = mat("rain_p", "#CFE6F7", emit=0.5, alpha=0.5)
RAINP.shadow_method = "NONE"


def water(name="sea_p", c1="#2B7FA6", c2="#56A9C9"):
    return flowing(name, c1, c2, scale=2.5, speed=(0.5, 0.3, 0))


SEAP = water()
LAKEP = water("lake_p", "#2F8A8C", "#5DB3B0")


def make_mesh(name, fz, x0, x1, y0, y1, step, matfn, mats):
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    verts, faces, mi = [], [], []
    for j in range(ny):
        for i in range(nx):
            x, y = x0 + i * step, y0 + j * step
            verts.append((x, y, fz(x, y)))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            q = (a, a + 1, a + nx + 1, a + nx)
            faces.append(q)
            mi.append(matfn([verts[k] for k in q]))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for m in mats:
        me.materials.append(m)
    for p, k in zip(me.polygons, mi):
        p.material_index = k
        p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o


LAKE_Z = 1.3


def isthmus_z(x, y):
    a = abs(x)
    land = (1.0 - min(1.0, max(0.0, (a - 7.0) / 1.5))) * min(1.0, max(0.0, (y + 13.0) / 2.5))
    h = 1.6 + 1.4 * math.exp(-((x - 1.5) ** 2) / 3.0)
    n = mnoise.noise(Vector((x * 0.45, y * 0.45, 2.0))) * 0.6 + mnoise.noise(Vector((x * 1.3, y * 1.3, 9.0))) * 0.2
    z = land * (h + n) - (1 - land) * 0.6
    # Gatun Lake basin on the left
    lk = math.exp(-(((x + 3.2) / 2.4) ** 2 + ((y - 0.6) / 2.6) ** 2))
    z = z * (1 - lk) + (LAKE_Z - 0.4) * lk
    # canal channel along y = 0
    if a < 7.6:
        ch = math.exp(-(y / 0.42) ** 4)
        if a > 7.0:
            bed = -0.25
        elif a > 5.2:
            bed = max(-0.25, LAKE_Z - (math.floor((a - 5.2) / 0.6) + 1) * LAKE_Z / 3 - 0.1)
        else:
            bed = LAKE_Z - 0.35
        z = z * (1 - ch) + bed * ch
    return z


def isthmus():
    def mf(q):
        zs = [v[2] for v in q]
        if max(zs) < 0.05:
            return 2
        if max(zs) - min(zs) > 0.12:
            return 1
        return 0
    make_mesh("isthmus", isthmus_z, -14, 14, -18, 16, 0.16, mf, [JUNGLE, DIRT, mat("sandp", "#D9C49A", rough=0.9)])
    box((80, 80, 0.02), (0, 10, 0.0), SEAP)
    lake = box((7.0, 9.0, 0.02), (-2.6, 0.8, LAKE_Z), LAKEP)
    ch = box((11.0, 0.6, 0.02), (0.0, 0, LAKE_Z), LAKEP)
    return lake


def lock_steps(side=1, x0=5.2, n=3, w=0.5):
    """Three lock chambers stepping down from the lake to the sea."""
    objs = []
    for k in range(n + 1):
        x = side * (x0 + k * 0.6)
        z = LAKE_Z - k * (LAKE_Z / n)
        for y in (-w / 2 - 0.08, w / 2 + 0.08):
            objs.append(box((0.62, 0.16, 0.7), (x + side * 0.3, y, z - 0.15), CONCP, bevel=0.02))
        if k < n:
            objs.append(box((0.6, w, 0.02), (x + side * 0.3, 0, z - (LAKE_Z / n) * 0.0), SEAP))
            objs.append(box((0.04, w, 0.3), (x + side * 0.6, 0, z - 0.1), GATE))
    return objs


def ship(loc, s=1.0, rot=0.0):
    S = empty(loc)
    S.rotation_euler.z = rot
    parts = [box((2.0 * s, 0.4 * s, 0.22 * s), (0, 0, 0.0), SHIPB, bevel=0.03 * s),
             box((2.02 * s, 0.41 * s, 0.06 * s), (0, 0, -0.1 * s), SHIPR),
             cyl(0.2 * s, 0.22 * s, (1.0 * s, 0, 0), SHIPB, verts=3),
             box((0.3 * s, 0.36 * s, 0.4 * s), (-0.8 * s, 0, 0.3 * s), SHIPW, bevel=0.02 * s)]
    rnd = random.Random(int(s * 100))
    for i in range(6):
        for j in range(2):
            parts.append(box((0.24 * s, 0.17 * s, 0.13 * s), (-0.45 * s + i * 0.25 * s, (j - 0.5) * 0.18 * s, 0.18 * s), rnd.choice(CONT)))
    for p in parts:
        p.parent = S
    return S


def jungle_trees(fz, n=300, seed=5, xr=(-7, 7), yr=(-6, 10), zmin=0.25):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(*xr), rnd.uniform(*yr)
        if abs(y) < 0.7:
            continue
        z = fz(x, y)
        if z < zmin or abs(z - LAKE_Z) < 0.12:
            continue
        ball(rnd.uniform(0.12, 0.25), (x, y, z + 0.1), rnd.choice((JUNGLE, JUNGLE2)), seg=7, squash=0.8)


def shot_canal():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.8)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    s.data.color = (1.0, 0.95, 0.85)
    isthmus()
    jungle_trees(isthmus_z)
    lock_steps(1)
    lock_steps(-1, x0=5.6)
    # the long way round vs the shortcut
    pts = [(-11, -1.2, 0.15), (-10.5, -10, 0.15), (0, -16, 0.15), (10.5, -10, 0.15), (11, -1.2, 0.15)]
    rt = curve_tube(pts, 0.06, ROUTE)
    rt.data.bevel_factor_mapping_end = "SPLINE"
    rt.data.bevel_factor_end = 0.0
    rt.data.keyframe_insert("bevel_factor_end", frame=20)
    rt.data.bevel_factor_end = 1.0
    rt.data.keyframe_insert("bevel_factor_end", frame=110)
    hide_at(rt, m1 - 20)
    sc = curve_tube([(-12, 0, 0.3), (0, 0, LAKE_Z + 0.25), (12, 0, 0.3)], 0.07, FLOW)
    sc.data.bevel_factor_mapping_end = "SPLINE"
    sc.data.bevel_factor_end = 0.0
    sc.data.keyframe_insert("bevel_factor_end", frame=110)
    sc.data.bevel_factor_end = 1.0
    sc.data.keyframe_insert("bevel_factor_end", frame=170)
    hide_at(sc, m1 - 20)
    t = text3d("13,000 km", (0, -15.0, 1.2), size=1.1, m=YEARB, rot=(math.radians(70), 0, 0))
    pop_in(t, 60, 8)
    hide_at(t, m1 - 20)
    # ship climbs the steps into the lake
    S = ship((10.5, 0, 0.12), s=0.6, rot=math.pi)
    key(S, "location", m1, (9.0, 0, 0.12))
    for k in range(3):
        x = 7.4 - k * 0.6
        key(S, "location", m1 + 40 + k * 60, (x, 0, 0.12 + k * LAKE_Z / 3))
        key(S, "location", m1 + 70 + k * 60, (x, 0, 0.12 + (k + 1) * LAKE_Z / 3))
    key(S, "location", N, (3.5, 0, LAKE_Z + 0.12))
    camera((6.0, -22.0, 14.0), (0.0, -4.0, 0.5), lens=22,
           moves=[((m1 - 20) / N, (5.5, -21.0, 13.0), (0.0, -4.0, 0.5)), ((m1 + 30) / N, (8.8, -3.6, 3.8), (6.0, 0.0, 0.7)), (1.0, (8.0, -3.4, 4.0), (5.0, 0.0, 1.0))])


def shot_lock():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    ground(m=JUNGLE)
    W, L, H = 2.2, 8.0, 2.6
    # chamber floor and walls; the front wall is cut away to show its water tunnel
    box((L + 4, W + 3, 0.3), (0, 0, -0.15), CONCPD)
    box((L, 0.6, H), (0, W / 2 + 0.3, H / 2), CONCP, bevel=0.03)
    box((L, 0.6, 0.9), (0, -W / 2 - 0.3, 0.45), CONCP, bevel=0.03)
    tun = box((L, 0.62, 0.36), (0, -W / 2 - 0.3, 0.55), mat("tun_p", "#2A2F36"))
    # upper level (lake side) on the left, lower on the right
    box((4, W + 1.2, H - 0.3), (-L / 2 - 2.0, 0, (H - 0.3) / 2), CONCP, bevel=0.03)
    up = box((4, W, 0.02), (-L / 2 - 2.0, 0, H - 0.1), LAKEP)
    box((4, W + 3, 0.3), (L / 2 + 2.0, 0, 0.15), CONCPD)
    low = box((4, W, 0.02), (L / 2 + 2.0, 0, 0.45), SEAP)
    # mitre gates
    for gx in (-L / 2, L / 2):
        for sy in (-1, 1):
            g = box((0.16, W / 2 + 0.05, H - 0.2), (gx, sy * W / 4, (H - 0.2) / 2 + 0.05), GATE, bevel=0.02)
            g.rotation_euler.z = sy * math.radians(12) * (1 if gx < 0 else -1)
    # water rises in the chamber; the ship floats up
    wa = box((L, W, 1.0), (0, 0, 0.5), mat("lockw_p", "#2F8A8C", rough=0.15, alpha=0.85))
    f0, f1 = 60, int(N * 0.85)
    key(wa, "scale", 1, (L, W, 0.45))
    key(wa, "location", 1, (0, 0, 0.225))
    key(wa, "scale", f0, (L, W, 0.45))
    key(wa, "location", f0, (0, 0, 0.225))
    key(wa, "scale", f1, (L, W, H - 0.1))
    key(wa, "location", f1, (0, 0, (H - 0.1) / 2))
    S = ship((0.3, 0, 0.5), s=1.5, rot=math.pi)
    key(S, "location", 1, (0.3, 0, 0.6))
    key(S, "location", f0, (0.3, 0, 0.6))
    key(S, "location", f1, (0.3, 0, H - 0.1 + 0.15))
    # flow from the upper level through the tunnel into the floor
    path = [(-L / 2 - 1.0, -W / 2 - 0.3, H - 0.4), (-L / 2 - 0.2, -W / 2 - 0.62, 0.55), (0, -W / 2 - 0.62, 0.55), (L / 2 - 0.6, -W / 2 - 0.62, 0.55)]
    stream(path, 40, FLOW, t0=f0, every=5, travel=40, r=0.1, t1=f1)
    for k in range(5):
        x = -L / 2 + 1.2 + k * 1.4
        stream([(x, -W / 2 - 0.62, 0.55), (x, -W / 2 + 0.1, 0.15), (x, 0, 0.35)], 16, FLOW, t0=f0 + 20, every=12, travel=18, r=0.07, t1=f1)
    t = text3d("26 m", (L / 2 - 1.2, -W / 2 - 0.65, H + 0.35), size=0.55, m=YEARB)
    pop_in(t, f1 - 30, 8)
    camera((3.8, -6.0, 4.4), (0.0, 0.0, 1.1), lens=22, moves=[(1.0, (2.8, -5.6, 4.8), (0.0, 0.0, 1.4))])


def rain(n=180, seed=3, area=8, z0=0, z1=12, speed=10, cx=0, cy=0):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = cx + rnd.uniform(-area, area), cy + rnd.uniform(-area * 0.6, area)
        r = box((0.02, 0.02, 0.7), (x, y, z1), RAINP)
        f = rnd.randint(-speed, 0)
        while f < N:
            key(r, "location", max(1, f), (x, y, z1), ease=False)
            key(r, "location", f + speed, (x, y, z0), ease=False)
            f += speed + 1


def shot_lake():
    sunset(strength=0.9, sun_e=3.0)
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#AEB8C4")
    ramp.color_ramp.elements[1].color = lin("#6F86A3")

    def vz(x, y):
        v = 2.2 * (1 - math.exp(-(x / 3.2) ** 2)) + 0.25 * y * 0.1
        n = mnoise.noise(Vector((x * 0.5, y * 0.5, 4.0))) * 0.5
        return v + n - 0.2

    def mf(q):
        return 1 if max(v[2] for v in q) < 0.4 else 0
    make_mesh("valley", vz, -10, 10, -2, 16, 0.16, mf, [JUNGLE, CLAY])
    jungle_trees(vz, n=260, xr=(-9, 9), yr=(-1, 15), zmin=1.4)
    # earth dam across the valley, with a concrete spillway
    dam = cyl(1.0, 12.0, (0, 0, 0.3), mat("dam_p", "#7E9A5A", rough=0.9, noise=("#6A8448", 5)), verts=6, rot=(0, math.radians(90), 0))
    dam.scale = (0.9, 1.6, 1.0)
    box((1.4, 2.4, 1.0), (0.5, 0, 0.9), CONCP, bevel=0.03)
    for k in range(5):
        box((0.12, 2.5, 0.3), (0.0 + k * 0.25, 0, 1.45), GATE)
    # river below the dam, the lake fills behind it
    box((1.6, 8, 0.02), (0.5, -5.0, -0.25), SEAP)
    lk = box((22, 16, 0.02), (0, 8.5, 0.0), LAKEP)
    key(lk, "location", 1, (0, 8.5, -0.3))
    key(lk, "location", int(N * 0.55), (0, 8.5, 1.15))
    key(lk, "location", N, (0, 8.5, 1.2))
    rain(220, area=9, z1=8, z0=0.5, cy=7)
    S = ship((-2.0, 7.0, 1.3), s=0.5, rot=0.3)
    show_at(S, int(N * 0.6))
    for o in S.children:
        show_at(o, int(N * 0.6))
    key(S, "location", int(N * 0.6), (-2.0, 7.0, 1.3))
    key(S, "location", N, (-0.5, 6.6, 1.3))
    camera((4.0, -6.0, 6.0), (0.0, 4.0, 0.6), lens=20, moves=[(1.0, (3.4, -5.4, 6.6), (0.0, 5.0, 0.6))])


def shot_cut():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    fix = int(m1 * 0.52)
    base = 3.4

    def steep(x, y):
        a = abs(x)
        z = min(base, max(0.0, (a - 0.9) * 3.2))
        return z + mnoise.noise(Vector((x * 0.7, y * 0.7, 1.0))) * 0.15 * (z > 0.05)

    def gentle(x, y):
        a = abs(x)
        if a < 0.9:
            return 0.0
        t = (a - 0.9)
        step = math.floor(t / 0.9)
        z = min(base, step * 0.55 + max(0.0, min(0.55, (t - step * 0.9 - 0.6) * 3)))
        return z

    def mf(q):
        zs = [v[2] for v in q]
        return 1 if max(zs) - min(zs) > 0.04 or max(zs) < 0.1 else 0
    A = make_mesh("steep", steep, -8, 8, -10, 14, 0.12, mf, [JUNGLE, CLAY])
    B = make_mesh("gentle", gentle, -8, 8, -10, 14, 0.08, mf, [JUNGLE, CLAY])
    hide_at(A, fix)
    show_at(B, fix)
    wt = box((1.8, 20, 0.02), (0, 2, 0.2), LAKEP)
    # landslides: chunks slide from the steep walls into the channel
    rnd = random.Random(4)
    for i in range(16):
        sx = rnd.choice((-1, 1))
        y = rnd.uniform(-3, 6)
        c = ball(rnd.uniform(0.2, 0.4), (sx * 1.6, y, 2.0), CLAY, seg=7, squash=0.6)
        f = 30 + i * 6
        key(c, "location", 1, (sx * 1.6, y, 2.2))
        key(c, "location", f, (sx * 1.6, y, 2.2))
        key(c, "location", f + 20, (sx * rnd.uniform(0.0, 0.6), y + 0.3, 0.15))
        hide_at(c, fix)
    # steam shovels and a dirt train on the terraces
    for k, (x, y) in enumerate(((1.9, -1.0), (-2.8, 1.5), (3.7, 3.0))):
        z = gentle(x, y)
        sh = box((0.4, 0.3, 0.3), (x, y, z + 0.17), YELLOW, bevel=0.03)
        arm = beam((x - 0.1 * (1 if x > 0 else -1), y, z + 0.3), (x - 0.6 * (1 if x > 0 else -1), y, z + 0.65), 0.05, GATE)
        for o in (sh, arm):
            show_at(o, fix + 10 + k * 8)
    S = ship((0, -6, 0.32), s=0.5, rot=math.pi / 2)
    key(S, "location", 1, (0, -7, 0.32))
    key(S, "location", N, (0, 5, 0.32))
    hide_at(S, 2) if False else None
    camera((0.6, -6.5, 1.5), (0.0, 2.0, 1.0), lens=20, moves=[(fix / N, (0.5, -6.0, 1.6), (0.0, 2.0, 1.0)), ((fix + 30) / N, (3.0, -8.0, 5.0), (0.0, 2.0, 1.2)), (1.0, (3.6, -8.8, 5.8), (0.0, 2.5, 1.2))])
