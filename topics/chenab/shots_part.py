# ---------------------------------------------------------------- Chenab Bridge shots (detailed style)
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


# ---------------------------------------------------------------- Chenab Bridge (1 unit = 50 m)
from mathutils import noise as mnoise

GRASSC = mat("grass_c", "#6F8A4E", rough=0.95, noise=("#5C7642", 4))
ROCKC = mat("rock_c", "#8A8378", rough=0.85, noise=("#6E685F", 7))
GRAVEL = mat("gravel_c", "#B7AE9C", rough=0.9, noise=("#9C9483", 9))
SNOW = mat("snow_c", "#F4F7FA", rough=0.5)
MTN = mat("mtn_c", "#6C7A6A", rough=0.9, noise=("#5A6758", 3))
ARCHM = mat("arch_c", "#C4C9CF", rough=0.35, metal=0.7)
DECKM = mat("deck_c", "#AEB4BB", rough=0.45, metal=0.6)
PIERM = mat("pier_c", "#B5BBC2", rough=0.4, metal=0.6)
FOUND = mat("found_c", "#BDB7AC", rough=0.8, noise=("#A9A397", 20))
RAILM = mat("rail_c", "#5A5E63", rough=0.3, metal=0.9)
TRAINW = mat("trainw_c", "#F2F2EE", rough=0.3)
TRAINB = mat("trainb_c", "#1F4E8C", rough=0.3)
TRAINWIN = mat("trainwin_c", "#1A2430", rough=0.1)
CABLEM = mat("cable_c", "#2C2F33", rough=0.4, metal=0.8)
CRANEM = mat("crane_c", "#F2B632", rough=0.5)
GHOST = mat("ghost_c", "#BFE9FF", alpha=0.25, emit=0.6)
GHOST.shadow_method = "NONE"
HOT = mat("hot_c", "#FF8A3C", emit=4.0)
HOT.shadow_method = "NONE"
FLASH = mat("flash_c", "#FFC870", emit=12.0, alpha=0.8)
FLASH.shadow_method = "NONE"
GREENL = mat("greenl_c", "#3DFF7A", emit=6.0)
GREENL.shadow_method = "NONE"
GLOWC = mat("glowc_c", "#4FD8FF", emit=3.0)
GLOWC.shadow_method = "NONE"

DECK_Z = 0.8
SPAN_L = 4.7


def tz(x, y):
    a = abs(x)
    t = min(1.0, max(0.0, (a - 0.9) / 6.6))
    z = -7.2 + 7.6 * t ** 1.45
    if a > 7.5:
        z += 0.12 * (a - 7.5)
    n = mnoise.noise(Vector((x * 0.35, y * 0.35, 1.0))) * 0.55 + mnoise.noise(Vector((x * 1.1, y * 1.1, 7.0))) * 0.18
    damp = min(1.0, max(0.0, (a - 0.9) / 1.5))
    return z + n * damp


def terrain(x0=-30, x1=30, y0=-22, y1=40, step=0.28):
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    verts, faces, mats = [], [], []
    for j in range(ny):
        y = y0 + j * step
        for i in range(nx):
            x = x0 + i * step
            verts.append((x, y, tz(x, y)))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            q = (a, a + 1, a + nx + 1, a + nx)
            faces.append(q)
            zs = [verts[k][2] for k in q]
            dz = max(zs) - min(zs)
            if max(zs) < -6.7:
                mats.append(2)
            elif dz > step * 0.95:
                mats.append(1)
            else:
                mats.append(0)
    me = bpy.data.meshes.new("terrain")
    me.from_pydata(verts, [], faces)
    for m in (GRASSC, ROCKC, GRAVEL):
        me.materials.append(m)
    for p, mi in zip(me.polygons, mats):
        p.material_index = mi
        p.use_smooth = True
    o = bpy.data.objects.new("terrain", me)
    bpy.context.collection.objects.link(o)
    water = box((2.2, 80, 0.05), (0, 10, -7.05), flowing("chenab", "#3E7F86", "#7FB9BC", scale=3.0, speed=(0, 1.2, 0)))
    return o


PINE = mat("pine_c", "#2F5A3A", rough=0.9, noise=("#264A30", 6))
PINE2 = mat("pine2_c", "#3B6B40", rough=0.9)
BARK = mat("bark_c", "#5A4030")
BOULD = mat("bould_c", "#9A948A", rough=0.85, noise=("#7E786E", 5))


def pines(n=420, seed=11):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(-16, 16), rnd.uniform(-14, 16)
        if abs(x) < 1.5 or (abs(y) < 1.0 and abs(x) < 14):
            continue
        z = tz(x, y)
        if abs(tz(x + 0.2, y) - tz(x - 0.2, y)) > 0.5:
            continue
        h = rnd.uniform(0.35, 0.7)
        cyl(0.025, 0.12, (x, y, z + 0.05), BARK, verts=5)
        cyl(h * 0.32, h, (x, y, z + 0.1 + h / 2), rnd.choice((PINE, PINE2)), verts=7, r2=0.01)
    for i in range(70):
        x = rnd.choice((-1, 1)) * rnd.uniform(0.9, 1.6)
        y = rnd.uniform(-14, 16)
        ball(rnd.uniform(0.08, 0.25), (x, y, tz(x, y) + 0.03), BOULD, seg=7, squash=0.6)


def himalaya(seed=4):
    rnd = random.Random(seed)
    for i in range(14):
        x = -45 + i * 7 + rnd.uniform(-2, 2)
        y = 38 + rnd.uniform(0, 14)
        h = rnd.uniform(9, 15)
        r = rnd.uniform(6, 9)
        cyl(r, h, (x, y, h / 2 - 1), MTN, verts=rnd.choice((6, 7, 8)), r2=0.3, rot=(0, 0, rnd.uniform(0, 1)))
        ch = h * 0.38
        cyl(r * 0.38 + 0.05, ch, (x, y, h - 1 - ch / 2 + 0.02), SNOW, verts=rnd.choice((6, 7, 8)), r2=0.3 * 1.02, rot=(0, 0, rnd.uniform(0, 1)))


def arch_pts():
    zs = tz(SPAN_L, 0) + 0.15
    return zs


def chord(x, upper, zs):
    u = (x / SPAN_L) ** 2
    if upper:
        return zs + 0.75 + (DECK_Z - 0.32 - zs - 0.75) * (1 - u)
    return zs + (DECK_Z - 0.68 - zs) * (1 - u)


def rib_y(x):
    return 0.32 + 0.5 * (x / SPAN_L) ** 2


def arch(M=24, show=None, highlight=None):
    """Two splayed truss ribs. Returns list of segment groups (index 0 = at the springings)."""
    zs = arch_pts()
    xs = [-SPAN_L + 2 * SPAN_L * i / M for i in range(M + 1)]
    segs = [[] for _ in range(M)]
    for i in range(M):
        xa, xb = xs[i], xs[i + 1]
        g = segs[i]
        for s in (-1, 1):
            ya, yb = s * rib_y(xa), s * rib_y(xb)
            la, lb = (xa, ya, chord(xa, False, zs)), (xb, yb, chord(xb, False, zs))
            ua, ub = (xa, ya, chord(xa, True, zs)), (xb, yb, chord(xb, True, zs))
            g.append(beam(la, lb, 0.1, ARCHM, 0.12))
            g.append(beam(ua, ub, 0.08, ARCHM, 0.1))
            g.append(beam(la, ua, 0.05, ARCHM))
            g.append(beam(la, ub, 0.04, ARCHM) if i < M // 2 else beam(ua, lb, 0.04, ARCHM))
        # cross bracing between ribs
        xm = (xa + xb) / 2
        for upper in (False, True):
            z = chord(xa, upper, zs)
            g.append(beam((xa, -rib_y(xa), z), (xa, rib_y(xa), z), 0.03, ARCHM))
        g.append(beam((xa, -rib_y(xa), chord(xa, False, zs)), (xb, rib_y(xb), chord(xb, False, zs)), 0.022, ARCHM))
    # concrete foundations at the springings
    for s in (-1, 1):
        f = box((0.9, 2.2, 0.6), (s * (SPAN_L + 0.25), 0, zs - 0.05), FOUND, bevel=0.04)
        segs[0 if s < 0 else M - 1].append(f) if show else None
    return segs, xs, zs


def deck(x0=-13.5, x1=13.5):
    objs = []
    L = x1 - x0
    objs.append(box((L, 0.62, 0.16), ((x0 + x1) / 2, 0, DECK_Z - 0.08), DECKM, bevel=0.02))
    objs.append(box((L, 0.5, 0.03), ((x0 + x1) / 2, 0, DECK_Z + 0.01), mat("ballast_c", "#7A746A", noise=("#5E5950", 40))))
    for y in (-0.08, 0.08):
        objs.append(box((L, 0.02, 0.025), ((x0 + x1) / 2, y, DECK_Z + 0.04), RAILM))
    for y in (-0.3, 0.3):
        objs.append(box((L, 0.015, 0.06), ((x0 + x1) / 2, y, DECK_Z + 0.04), PIERM))
    return objs


def arch_posts(zs):
    objs = []
    x = -SPAN_L + 0.6
    while x < SPAN_L - 0.3:
        zt = chord(x, True, zs)
        h = DECK_Z - 0.16 - zt
        if h > 0.05:
            for s in (-1, 1):
                objs.append(box((0.06, 0.06, h), (x, s * min(rib_y(x), 0.26), zt + h / 2), PIERM))
            objs.append(beam((x, -0.26, DECK_Z - 0.2), (x, 0.26, DECK_Z - 0.2), 0.04, PIERM))
        x += 0.78
    return objs


def approach_piers():
    piers = {}
    for s in (-1, 1):
        for k in range(8):
            x = s * (SPAN_L + 0.75 + k * 1.05)
            zb = min(tz(x, -0.25), tz(x, 0.25)) - 0.1
            h = DECK_Z - 0.16 - zb
            if h < 0.15:
                continue
            g = []
            w = 0.14 + 0.03 * h ** 0.5
            for y in (-0.2, 0.2):
                g.append(box((w, w * 1.2, h), (x, y, zb + h / 2), PIERM, bevel=0.015))
            z = zb + 0.9
            while z < DECK_Z - 0.4:
                g.append(beam((x, -0.2, z), (x, 0.2, z), 0.04, PIERM))
                z += 0.9
            g.append(box((0.45, 0.75, 0.25), (x, 0, zb + 0.05), FOUND, bevel=0.03))
            piers[(s, k)] = g
    return piers


def train(x0, x1, f0, f1, n=6, y=0.0):
    T = empty((x0, y, DECK_Z + 0.06))
    for i in range(n):
        x = -i * 0.62
        c = box((0.58, 0.15, 0.17), (x, 0, 0.1), TRAINW, bevel=0.03)
        c.parent = T
        st = box((0.585, 0.155, 0.03), (x, 0, 0.06), TRAINB)
        st.parent = T
        wn = box((0.5, 0.156, 0.045), (x, 0, 0.13), TRAINWIN)
        wn.parent = T
    nose = cyl(0.075, 0.18, (0.33, 0, 0.1), TRAINW, rot=(0, math.radians(90), 0), verts=16, r2=0.03)
    nose.parent = T
    key(T, "location", f0, (x0, y, DECK_Z + 0.06))
    key(T, "location", f1, (x1, y, DECK_Z + 0.06))
    return T


def bridge_all():
    segs, xs, zs = arch()
    deck()
    arch_posts(zs)
    piers = approach_piers()
    for s in (-1, 1):
        box((0.9, 2.2, 0.6), (s * (SPAN_L + 0.25), 0, zs - 0.05), FOUND, bevel=0.04)
    return segs, piers, zs


def eiffel(loc, h=6.6):
    E = empty(loc)
    parts = [cyl(1.1, h * 0.25, (0, 0, h * 0.125), GHOST, verts=4, r2=0.62),
             cyl(0.6, h * 0.35, (0, 0, h * 0.25 + h * 0.175), GHOST, verts=4, r2=0.22),
             cyl(0.22, h * 0.4, (0, 0, h * 0.6 + h * 0.2), GHOST, verts=4, r2=0.02),
             box((1.5, 1.5, 0.08), (0, 0, h * 0.25), GHOST), box((0.85, 0.85, 0.06), (0, 0, h * 0.6), GHOST)]
    for p in parts:
        p.rotation_euler.z = math.radians(45) if p.type == "MESH" and len(p.data.vertices) < 20 and p.dimensions.z > 0.1 else 0
        p.parent = E
    return E


def scene_base(light=True):
    sunset(strength=0.95, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(62), 0, math.radians(-35))
    terrain()
    himalaya()
    pines()


def shot_gorge():
    scene_base()
    bridge_all()
    train(-16, 16, 1, N, n=7)
    zr = -7.05
    line = box((0.03, 0.03, DECK_Z - zr), (0.85, -1.2, (DECK_Z + zr) / 2), YEARB)
    pop_in(line, 110, 14)
    t = text3d("359 m", (2.2, -1.3, -3.2), size=0.6, m=YEARB)
    pop_in(t, 125, 8)
    E = eiffel((-0.3, -2.6, zr))
    pop_in(E, 215, 10)
    camera((1.3, -8.6, -5.0), (0.0, 0.0, -2.3), lens=16,
           moves=[(1.0, (0.9, -7.4, -4.4), (0.0, 0.0, -1.9))])


def winds(n=40, seed=7, f0=1, x=(-7, 7), z=(-5.5, 2.0), speed=30):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        xx, zz = rnd.uniform(*x), rnd.uniform(*z)
        st = box((0.04, rnd.uniform(1.2, 2.4), 0.04), (xx, -12, zz), WINDM)
        t0 = f0 + rnd.randint(0, speed)
        key(st, "location", 1, (xx, -12, zz), ease=False)
        while t0 < N + speed:
            key(st, "location", t0, (xx, -12, zz), ease=False)
            key(st, "location", t0 + speed, (xx, 12, zz + 0.4), ease=False)
            t0 += speed + 1
        out.append(st)
    return out


def shot_build():
    m1 = MARKS[1]
    scene_base()
    M = 24
    segs, xs, zs = arch(M)
    deck(-13.5, -SPAN_L - 0.2)
    deck(SPAN_L + 0.2, 13.5)
    approach_piers()
    for s in (-1, 1):
        box((0.9, 2.2, 0.6), (s * (SPAN_L + 0.25), 0, zs - 0.05), FOUND, bevel=0.04)
    # no supports possible from the river: a ghost tower rises and fades
    gh = box((0.6, 0.6, 7.6), (0, 0, -7.05 + 3.8), GHOST)
    key(gh, "scale", 1, (0.6, 0.6, 0.0))
    key(gh, "location", 1, (0, 0, -7.05))
    key(gh, "scale", 30, (0.6, 0.6, 0.0))
    key(gh, "location", 30, (0, 0, -7.05))
    key(gh, "scale", 80, (0.6, 0.6, 7.6))
    key(gh, "location", 80, (0, 0, -7.05 + 3.8))
    key(gh, "scale", 110, (0.6, 0.6, 7.6))
    key(gh, "scale", 125, (0.0, 0.0, 7.6))
    # cable crane: two pylons on the rims, a cable across the gorge
    for s in (-1, 1):
        px = s * 10.5
        zb = tz(px, 0)
        for y in (-0.5, 0.5):
            beam((px, y * 1.6, zb), (px, y * 0.3, zb + 5.2), 0.12, CRANEM)
        beam((px, -0.15, zb + 5.2), (px, 0.15, zb + 5.2), 0.14, CRANEM)
        beam((px, 0, zb + 5.2), (px + s * 3, 0, zb), 0.03, CABLEM)
    ctop = tz(10.5, 0) + 5.2
    cl = curve_tube([(-10.5, 0, ctop), (0, 0, ctop - 1.2), (10.5, 0, ctop)], 0.02, CABLEM)
    sag = lambda x: ctop - 1.2 * (1 - (x / 10.5) ** 2)
    T = empty((-10, 0, sag(-10)))
    tr = box((0.35, 0.2, 0.15), (0, 0, -0.1), CRANEM, bevel=0.02)
    tr.parent = T
    hk = box((0.015, 0.015, 1.2), (0, 0, -0.75), CABLEM)
    hk.parent = T
    pc = box((0.6, 0.5, 0.18), (0, 0, -1.4), ARCHM, bevel=0.02)
    pc.parent = T
    t0, step = 150, 22
    for j in range(M // 2):
        f = t0 + j * step
        for i in (j, M - 1 - j):
            for o in segs[i]:
                show_at(o, f)
        side = -1 if j % 2 == 0 else 1
        xt = side * abs(xs[j + 1] if side < 0 else xs[M - 1 - j])
        xa = side * 10.2
        key(T, "location", f - step + 1, (xa, 0, sag(xa)), ease=False)
        key(T, "location", f, (xt, 0, sag(xt)))
        if j in (3, 6, 9):
            for s in (-1, 1):
                xx = s * abs(xs[j + 1] - 0 if s < 0 else xs[M - 1 - j])
                xx = -abs(xs[j + 1]) if s < 0 else abs(xs[j + 1])
                zz = chord(xx, True, zs)
                for y in (-1, 1):
                    st = beam((xx, y * rib_y(xx), zz), (s * (SPAN_L + 1.0), y * 0.3, DECK_Z + 0.9), 0.012, CABLEM)
                    show_at(st, f)
                    hide_at(st, t0 + M // 2 * step + 50) if False else None
    for s in (-1, 1):
        tw = box((0.12, 0.6, 0.9), (s * (SPAN_L + 1.0), 0, DECK_Z + 0.45), CRANEM)
    fc = t0 + (M // 2 - 1) * step
    key(T, "location", fc + 30, (10.2, 0, sag(10.2)))
    glow = ball(0.35, (0, 0, chord(0, False, zs) + 0.15), GLOWC, seg=16)
    pop_in(glow, fc + 2, 6)
    pop_out(glow, fc + 22, 8)
    mid = deck(-SPAN_L - 0.2, SPAN_L + 0.2) + arch_posts(zs)
    for o in mid:
        show_at(o, fc + 30)
    camera((1.6, -6.5, 2.0), (0.0, 0.0, -5.0), lens=18,
           moves=[(m1 / N, (2.6, -8.5, 1.8), (0.0, 0.0, -4.0)), ((m1 + 30) / N, (3.6, -11.5, 0.2), (0.0, 0.0, -1.0)), (1.0, (3.0, -10.5, -0.2), (0.0, 0.0, -1.1))])


def shot_wind():
    m1 = MARKS[1]
    scene_base()
    w = bpy.context.scene.world.node_tree
    w.nodes["Background"].inputs["Strength"].default_value = 0.7
    segs, piers, zs = bridge_all()
    winds(46)
    t = text3d("266 km/h", (-0.6, -6.5, -0.2), size=0.6, m=YEARB, rot=(math.radians(90), 0, math.radians(15)))
    pop_in(t, 40, 8)
    pop_out(t, m1 - 8, 6)
    # close-up cut-away of a chord box: steel shell, concrete core filling up
    i0 = 17
    hide = [segs[i0][0], segs[i0 + 1][0]]
    for o in hide:
        hide_at(o, m1)
    xa_, xb_ = -SPAN_L + 2 * SPAN_L * i0 / 24, -SPAN_L + 2 * SPAN_L * (i0 + 2) / 24
    pa = Vector((xa_, -rib_y(xa_), chord(xa_, False, zs)))
    pb = Vector((xb_, -rib_y(xb_), chord(xb_, False, zs)))
    mid = (pa + pb) / 2
    xc, yc, zc = mid
    C = empty(tuple(mid))
    d = pb - pa
    C.rotation_euler = d.to_track_quat("X", "Z").to_euler()
    L = d.length
    q = 0.2
    SHM = mat("shell_c", "#9FC4E0", rough=0.3, metal=0.6)
    sh = [box((L, q, 0.02), (0, 0, -q / 2), SHM), box((L, q, 0.02), (0, 0, q / 2), SHM),
          box((L, 0.02, q), (0, q / 2, 0), SHM), box((0.02, q, q), (L / 2, 0, 0), SHM)]
    core = box((L - 0.03, q - 0.03, q - 0.03), (0, 0, 0), mat("core_c", "#7D776C", rough=0.95, noise=("#5F5A52", 60)))
    for o in sh + [core]:
        o.parent = C
    for o in sh:
        show_at(o, m1)
    key(core, "scale", 1, (L - 0.03, q - 0.03, 0.0))
    key(core, "scale", m1 + 25, (L - 0.03, q - 0.03, 0.0))
    key(core, "scale", m1 + 75, (L - 0.03, q - 0.03, q - 0.03))
    show_at(core, m1 + 25)
    near = winds(26, seed=9, f0=m1, x=(xc - 1.2, xc + 1.2), z=(zc - 0.6, zc + 0.9), speed=22)
    for o in near:
        o.scale = (0.015, 0.7, 0.015)
        show_at(o, m1)
    # wind sensor on the deck and a signal that stops the train
    xa = -SPAN_L - 1.0
    pole = cyl(0.02, 0.8, (xa, -0.34, DECK_Z + 0.4), STEELB, verts=8)
    A = empty((xa, -0.34, DECK_Z + 0.82))
    for k in range(3):
        a = k * math.tau / 3
        arm = beam((0, 0, 0), (0.16 * math.cos(a), 0.16 * math.sin(a), 0), 0.012, STEELB)
        arm.parent = A
        cup = ball(0.045, (0.16 * math.cos(a), 0.16 * math.sin(a), 0), STEELB, seg=10)
        cup.parent = A
    spin(A, 2, 30)
    xs_ = -SPAN_L - 2.4
    sp = cyl(0.025, 0.7, (xs_, -0.4, DECK_Z + 0.35), STEELB, verts=8)
    gl = ball(0.06, (xs_, -0.45, DECK_Z + 0.66), GREENL, seg=12)
    rl = ball(0.06, (xs_, -0.45, DECK_Z + 0.66), REDL, seg=12)
    fs = m1 + 230
    hide_at(gl, fs)
    show_at(rl, fs)
    T = train(-17, -7.7, m1 + 180, fs + 60, n=6)
    camera((4.5, -14.5, -1.0), (0.0, 0.0, -1.2), lens=18,
           moves=[(m1 / N, (4.0, -13.5, -0.6), (0.0, 0.0, -1.0)),
                  ((m1 + 30) / N, (xc - 0.3, yc - 1.9, zc - 0.25), (xc, yc, zc + 0.15)),
                  ((m1 + 180) / N, (xc - 0.5, yc - 1.7, zc - 0.2), (xc, yc, zc + 0.15)),
                  ((m1 + 215) / N, (xa + 0.9, -1.9, DECK_Z + 0.95), (xa - 0.9, -0.2, DECK_Z + 0.6)),
                  (1.0, (xa + 0.7, -1.7, DECK_Z + 0.9), (xa - 1.1, -0.2, DECK_Z + 0.6))])


def shot_blast():
    m1 = MARKS[1]
    scene_base()
    segs, piers, zs = bridge_all()
    # blast-resistant steel: the piers glow cyan briefly
    for (s, k), g in piers.items():
        if s == 1 and k < 4:
            for o in g[:2]:
                gl = box(tuple(d * 1.04 for d in o.dimensions), tuple(o.location), GLOWC)
                show_at(gl, 60 + k * 6)
                hide_at(gl, 120)
    # one pier is lost: flash, then it turns to a ghost and the bridge still stands
    lost = piers[(1, 1)]
    xl = lost[0].location.x
    fl = ball(0.7, (xl, 0, lost[0].location.z), FLASH, seg=16)
    pop_in(fl, 150, 4)
    pop_out(fl, 160, 8)
    for o in lost:
        g = box(tuple(o.dimensions), tuple(o.location), GHOST)
        show_at(g, 156)
        hide_at(o, 156)
    ok = box((27, 0.66, 0.02), (0, 0, DECK_Z - 0.17), GREENL)
    show_at(ok, 205)
    hide_at(ok, 250)
    train(-12, 9.5, 200, N, n=7)
    camera((8.6, -6.0, 2.8), (6.0, 0.0, -0.3), lens=18,
           moves=[(140 / N, (8.4, -5.8, 2.7), (6.0, 0.0, -0.2)), (1.0, (5.2, -9.5, 2.4), (1.5, 0.0, -0.6))])
