# ---------------------------------------------------------------- Lighthouses shots (detailed style)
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


# ---------------------------------------------------------------- Lighthouses
from mathutils import noise as mnoise


def stone(name, c1, c2, mortar, scale=(6, 6, 12)):
    m = facade(name, glass=c1, frame=mortar, scale=scale)
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Metallic"].default_value = 0.0
    p.inputs["Roughness"].default_value = 0.85
    br = [n for n in m.node_tree.nodes if n.type == "TEX_BRICK"][0]
    br.inputs["Color2"].default_value = lin(c2)
    br.offset = 0.5
    return m


STONEW = stone("stonew", "#D9CBB0", "#C6B697", "#9C907A")
STONEW2 = stone("stonew2", "#CDBE9F", "#BBAA88", "#8E8270", scale=(8, 8, 14))
WHITE = mat("white_l", "#EDEDE8", rough=0.6)
REDB = mat("redb_l", "#B8322C", rough=0.5)
GRASSL = mat("grass_l", "#4E7040", rough=0.95, noise=("#3F5E34", 4))
CLIFF = mat("cliff_l", "#6F6A62", rough=0.85, noise=("#58544D", 6))
HULL = mat("hull_l", "#5A3A22", rough=0.7, noise=("#4A2E1A", 12))
SAIL = mat("sail_l", "#E8DDC6", rough=0.9)
BRASS = mat("brass_l", "#C9A04A", rough=0.3, metal=1.0)
LENSG = mat("lensg_l", "#CFEFFF", rough=0.03, alpha=0.35, emit=0.15)
LENSG.shadow_method = "NONE"
GLASSL = mat("glassl_l", "#DDF2FF", rough=0.05, alpha=0.12)
GLASSL.shadow_method = "NONE"
FLAMEL = mat("flame_l", "#FFB347", emit=10.0)
FLAMEL.shadow_method = "NONE"
RAY = mat("ray_l", "#FFE29A", emit=5.0, alpha=0.7)
RAY.shadow_method = "NONE"
RAYW = mat("rayw_l", "#FFE29A", emit=1.5, alpha=0.25)
RAYW.shadow_method = "NONE"
CONE = mat("cone_l", "#FFF1C4", emit=1.6, alpha=0.18)
CONE.shadow_method = "NONE"
MERC = mat("merc_l", "#E6EAEE", rough=0.05, metal=1.0)
WINL = mat("winl_l", "#FFC870", emit=4.0)
WINL.shadow_method = "NONE"
FOG = mat("fog_l", "#AEB9C6", alpha=0.25)
FOG.shadow_method = "NONE"


def sea(dark=True, R=160):
    m = flowing("sea_l", "#1C3550" if dark else "#2D6E95", "#2E5577" if dark else "#4F94BA", scale=2.0, speed=(0.6, 0.4, 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R, location=(0, 0, -R), segments=128, ring_count=64)
    o = bpy.context.object
    bpy.ops.object.shade_smooth()
    finish(o, m)
    return o


def headland(cx=0, cy=0, r=6.0, h=2.2, seed=0, step=0.22):
    def hz(x, y):
        d = math.hypot((x - cx) / r, (y - cy) / (r * 0.8))
        base = h * max(0.0, 1 - d ** 3) - 0.6 * min(1, d)
        n = mnoise.noise(Vector((x * 0.6 + seed, y * 0.6, 3.0))) * 0.35
        return base + n
    x0, x1, y0, y1 = cx - r * 1.2, cx + r * 1.2, cy - r, cy + r
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    verts, faces, mats = [], [], []
    for j in range(ny):
        for i in range(nx):
            x, y = x0 + i * step, y0 + j * step
            verts.append((x, y, hz(x, y)))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            q = (a, a + 1, a + nx + 1, a + nx)
            faces.append(q)
            zs = [verts[k][2] for k in q]
            mats.append(1 if max(zs) - min(zs) > step * 0.8 or max(zs) < 0.25 else 0)
    me = bpy.data.meshes.new("land")
    me.from_pydata(verts, [], faces)
    me.materials.append(GRASSL)
    me.materials.append(CLIFF)
    for p, mi in zip(me.polygons, mats):
        p.material_index = mi
        p.use_smooth = True
    o = bpy.data.objects.new("land", me)
    bpy.context.collection.objects.link(o)
    return hz


def sea_rocks(n=14, seed=3, area=((-6, 6), (-6, 0))):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(*area[0]), rnd.uniform(*area[1])
        r = rnd.uniform(0.2, 0.6)
        b = ball(r, (x, y, -0.05), CLIFF, seg=6, squash=rnd.uniform(0.6, 1.2))
        b.rotation_euler = (rnd.uniform(0, 1), rnd.uniform(0, 1), rnd.uniform(0, 3))


def ship(loc, s=1.0, rot=0.0, lit=True):
    S = empty(loc)
    S.rotation_euler.z = rot
    parts = [box((1.6 * s, 0.5 * s, 0.32 * s), (0, 0, 0.08 * s), HULL, bevel=0.04 * s),
             cyl(0.25 * s, 0.32 * s, (0.8 * s, 0, 0.08 * s), HULL, verts=3, rot=(0, 0, 0)),
             box((0.5 * s, 0.36 * s, 0.22 * s), (-0.45 * s, 0, 0.35 * s), HULL, bevel=0.02 * s),
             cyl(0.025 * s, 1.6 * s, (0.1 * s, 0, 1.0 * s), HULL, verts=8)]
    sl = box((0.03 * s, 0.9 * s, 1.0 * s), (0.1 * s, 0, 1.05 * s), SAIL)
    sl.rotation_euler.z = math.radians(80)
    parts.append(sl)
    if lit:
        parts.append(box((0.3 * s, 0.37 * s, 0.06 * s), (-0.45 * s, 0, 0.38 * s), WINL))
    for p in parts:
        p.parent = S
    return S


def fire(loc, s=1.0, seed=0, energy=60):
    o = cyl(0.12 * s, 0.4 * s, (loc[0], loc[1], loc[2] + 0.2 * s), FLAMEL, r2=0.0, verts=12)
    rnd = random.Random(seed)
    for fr in range(1, N + 1, 3):
        o.scale = (rnd.uniform(0.85, 1.15), rnd.uniform(0.85, 1.15), rnd.uniform(0.8, 1.25))
        o.keyframe_insert("scale", frame=fr)
    for k in range(6):
        a = k * math.tau / 6
        lg = box((0.05 * s, 0.4 * s, 0.05 * s), (loc[0] + 0.1 * s * math.cos(a), loc[1] + 0.1 * s * math.sin(a), loc[2] + 0.03 * s), HULL, rot=(0, 0, a + 1.57))
    point_light((loc[0], loc[1], loc[2] + 0.4 * s), energy, radius=0.2, seed=seed)
    return o


def ray(p1, p2, m=RAY, t=0.025):
    return beam(p1, p2, t, m)


def nightsky():
    night(strength=0.7, top="#0B1430", bottom="#2B3D5E", sun=0.25)
    rnd = random.Random(1)
    st = mat("star_l", "#FFFFFF", emit=6.0)
    for i in range(140):
        a, e = rnd.uniform(0.3, 2.8), rnd.uniform(0.15, 1.2)
        R = 150
        ball(rnd.uniform(0.12, 0.3), (R * math.cos(a) * math.cos(e), R * math.sin(a) * math.cos(e), R * math.sin(e)), st, seg=4)


def pharos(loc=(0, 0, 0), s=1.0):
    P = empty(loc)
    parts = [box((2.0 * s, 2.0 * s, 0.4 * s), (0, 0, 0.2 * s), STONEW2, bevel=0.04),
             cyl(0.85 * s, 3.2 * s, (0, 0, 0.4 * s + 1.6 * s), STONEW, verts=4, r2=0.72 * s, smooth=False),
             box((1.3 * s, 1.3 * s, 0.14 * s), (0, 0, 3.67 * s), STONEW2, bevel=0.03),
             cyl(0.5 * s, 1.6 * s, (0, 0, 3.74 * s + 0.8 * s), STONEW, verts=8, r2=0.44 * s, smooth=False),
             cyl(0.55 * s, 0.1 * s, (0, 0, 5.39 * s), STONEW2, verts=8),
             cyl(0.3 * s, 0.8 * s, (0, 0, 5.44 * s + 0.4 * s), STONEW, verts=24, r2=0.27 * s),
             cyl(0.38 * s, 0.08 * s, (0, 0, 6.28 * s), STONEW2, verts=24)]
    parts[1].rotation_euler.z = math.radians(45)
    for p in parts:
        p.parent = P
    return P, 6.32 * s


def lighthouse(loc=(0, 0, 0), s=1.0):
    L = empty(loc)
    parts = []
    h = 4.0 * s
    nb = 5
    for i in range(nb):
        m = WHITE if i % 2 == 0 else REDB
        z0 = h * i / nb
        r0 = 0.6 * s - 0.18 * s * i / nb
        r1 = 0.6 * s - 0.18 * s * (i + 1) / nb
        parts.append(cyl(r0, h / nb, (0, 0, z0 + h / nb / 2), m, verts=40, r2=r1))
    parts.append(cyl(0.6 * s, 0.08 * s, (0, 0, h + 0.04 * s), mat("gal_l", "#2A2D31", rough=0.5), verts=40))
    for k in range(16):
        a = k * math.tau / 16
        parts.append(cyl(0.008 * s, 0.22 * s, (0.56 * s * math.cos(a), 0.56 * s * math.sin(a), h + 0.19 * s), BRASS, verts=6))
    parts.append(cyl(0.34 * s, 0.6 * s, (0, 0, h + 0.38 * s), GLASSL, verts=24))
    for k in range(8):
        a = k * math.tau / 8
        parts.append(cyl(0.012 * s, 0.6 * s, (0.34 * s * math.cos(a), 0.34 * s * math.sin(a), h + 0.38 * s), mat("frm_l", "#2A2D31"), verts=6))
    parts.append(cyl(0.38 * s, 0.25 * s, (0, 0, h + 0.8 * s), REDB, verts=24, r2=0.05 * s))
    for p in parts:
        p.parent = L
    return L, h + 0.38 * s


def beehive(loc, s=1.0, show_from=None, step=6):
    """Fresnel lens: central belt of glass rings plus prism rings above and below, brass frame."""
    B = empty(loc)
    rings = []
    for k in range(-6, 7):
        z = k * 0.09 * s
        r = 0.55 * s * math.cos(min(1.2, abs(k) * 0.16))
        t = torus(r, 0.04 * s, (0, 0, z), LENSG)
        t.parent = B
        rings.append((abs(k), t))
    for k in range(8):
        a = k * math.tau / 8
        f = cyl(0.012 * s, 1.2 * s, (0.6 * s * math.cos(a), 0.6 * s * math.sin(a), 0), BRASS, verts=6)
        f.parent = B
    for z in (-0.6 * s, 0.6 * s):
        rg = torus(0.42 * s, 0.025 * s, (0, 0, z), BRASS)
        rg.parent = B
    if show_from is not None:
        for d, t in rings:
            pop_in(t, show_from + d * step, 6)
    return B


def shot_night():
    nightsky()
    sea()
    hz = headland(cx=-1.5, cy=4.0, r=5.0, h=2.0)
    sea_rocks(18, area=((-3.5, 4.5), (-2.5, 1.2)))
    S = ship((5.5, -2.0, 0.05), s=1.1, rot=math.radians(160))
    key(S, "location", 1, (4.5, -2.6, 0.05))
    key(S, "location", 150, (1.8, -1.2, 0.05))
    rnd = random.Random(2)
    f = 1
    while f < N:
        key(S, "rotation_euler", f, (rnd.uniform(-0.06, 0.06), rnd.uniform(-0.05, 0.05), math.radians(160)))
        f += 20
    fire((-1.5, 4.0, hz(-1.5, 4.0)), s=1.2, energy=120)
    for i in range(12):
        fg = ball(rnd.uniform(1.5, 2.5), (rnd.uniform(-5, 6), rnd.uniform(0, 4), rnd.uniform(0.3, 0.8)), FOG, seg=16, squash=0.3)
        pop_in(fg, 180 + i * 6, 30)
        key(fg, "location", N, (fg.location.x + 1.5, fg.location.y, fg.location.z))
    camera((2.6, -5.6, 1.1), (0.6, 0.6, 0.9), lens=20, moves=[(1.0, (2.0, -5.0, 1.5), (0.0, 1.5, 1.0))])


def shot_pharos():
    sunset(strength=0.5, sun_e=1.0)
    night(strength=0.3, top="#1A2550", bottom="#E08A5A", sun=0.4)
    sea()
    hz = headland(cx=0, cy=1.0, r=4.0, h=0.8)
    P, top = pharos((0, 1.0, hz(0, 1.0) - 0.05), s=1.0)
    key(P, "location", 1, (0, 1.0, hz(0, 1.0) - 6.5))
    key(P, "location", 50, (0, 1.0, hz(0, 1.0) - 0.05))
    z = hz(0, 1.0) + top
    fire((0, 1.0, z), s=0.9, energy=200)
    for d, (sx, sy) in enumerate(((14, -30), (-10, -38), (4, -45))):
        ship((sx, sy, 0.0), s=1.6, rot=math.radians(90 + d * 20))
    for k, (sx, sy) in enumerate(((14, -30), (-10, -38), (4, -45))):
        r = ray((0, 1.0, z + 0.3), (sx, sy, 1.0), m=RAY, t=0.05)
        show_at(r, 70 + k * 12)
    camera((5.0, -9.0, 1.2), (0.0, 1.0, 3.3), lens=20, moves=[(1.0, (6.0, -10.5, 5.5), (0.0, 0.0, 3.8))])


def lamp(loc, s=1.0):
    x, y, z = loc
    cyl(0.18 * s, 0.25 * s, (x, y, z + 0.125 * s), BRASS, verts=24, r2=0.12 * s)
    cyl(0.06 * s, 0.12 * s, (x, y, z + 0.31 * s), BRASS, verts=16)
    cyl(0.09 * s, 0.45 * s, (x, y, z + 0.6 * s), GLASSL, verts=24, r2=0.07 * s)
    fl = cyl(0.045 * s, 0.18 * s, (x, y, z + 0.46 * s), FLAMEL, verts=12, r2=0.0)
    point_light((x, y, z + 0.5 * s), 30 * s, radius=0.05, seed=4)
    return (x, y, z + 0.47 * s)


def shot_lamp():
    m1 = int(N * 0.55)
    night(strength=0.15, top="#0B1430", bottom="#1B2640", sun=0.1)
    # lantern room: stone floor, curved glass wall with frames behind
    cyl(2.2, 0.2, (0, 0, -0.1), STONEW2, verts=48)
    for k in range(10):
        a = math.radians(20 + k * 14)
        cyl(0.02, 2.4, (2.0 * math.cos(a), 2.0 * math.sin(a), 1.2), mat("frm2_l", "#2A2D31"), verts=6)
    c = lamp((0, 0.2, 0), s=1.6)
    rnd = random.Random(5)
    rays = []
    for i in range(46):
        th = math.acos(rnd.uniform(-1, 1))
        ph = rnd.uniform(0, math.tau)
        d = Vector((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
        r = ray(c, tuple(Vector(c) + d * 2.4), m=RAY if abs(d.z) < 0.25 else RAYW, t=0.018)
        pop_in(r, 10 + i, 10)
        rays.append((d, r))
    # mirror bowl behind the lamp
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.75, location=(0, 0.2 + 0.25, 0.75), segments=40, ring_count=20)
    bowl = bpy.context.object
    bpy.ops.object.shade_smooth()
    finish(bowl, mat("mirror_l", "#E8ECEF", rough=0.2, metal=0.6, emit=0.35))
    ct = box((2, 2, 2), (0, 0.2 + 0.25 - 1.0 - 0.25, 0.75), None)
    cut(bowl, ct)
    show_at(bowl, m1)
    for d, r in rays:
        if d.y > 0.2:
            hide_at(r, m1)
    for i in range(10):
        a = rnd.uniform(-0.35, 0.35)
        b = rnd.uniform(-0.2, 0.2)
        r = ray(c, (c[0] + 2.4 * math.sin(a), c[1] - 2.4, c[2] + 2.4 * b), m=RAY, t=0.02)
        show_at(r, m1 + 6 + i * 2)
    camera((1.9, -2.6, 1.6), (0.0, 0.2, 0.8), lens=22, moves=[(m1 / N, (1.6, -2.3, 1.5), (0.0, 0.2, 0.8)), (1.0, (0.9, -2.8, 1.2), (0.0, 0.2, 0.8))])


def shot_fresnel():
    night(strength=0.15, top="#0B1430", bottom="#1B2640", sun=0.1)
    cyl(2.2, 0.2, (0, 0, -0.1), STONEW2, verts=48)
    cyl(0.5, 0.6, (0, 0, 0.3), BRASS, verts=32, r2=0.4)
    c = lamp((0, 0, 0.6), s=0.9)
    cz = 1.3
    B = beehive((0, 0, cz), s=1.4, show_from=15, step=7)
    # rays: from the lamp to each ring, then straight out
    f0 = 120
    for k in range(-5, 6):
        z = cz + k * 0.126
        r_ring = 0.77 * math.cos(min(1.2, abs(k) * 0.16))
        for a in (-0.25, 0.0, 0.25):
            p_in = (r_ring * math.sin(a), -r_ring * math.cos(a), z)
            r1 = ray((0, 0, c[2]), p_in, m=RAY, t=0.012)
            r2 = ray(p_in, (p_in[0], -5.0, z), m=RAY, t=0.02)
            pop_in(r1, f0 + abs(k) * 4, 6)
            pop_in(r2, f0 + 10 + abs(k) * 4, 10)
    cone = cyl(0.8, 9.0, (0, -5.4, cz), CONE, verts=32, r2=1.4, rot=(math.radians(90), 0, 0))
    pop_in(cone, 230, 20)
    t = text3d("30 km", (1.2, -1.6, 2.4), size=0.4, m=YEARB)
    pop_in(t, 280, 8)
    camera((2.4, -2.8, 1.9), (0.0, 0.0, 1.3), lens=22, moves=[(0.5, (1.9, -2.5, 1.6), (0.0, 0.0, 1.3)), (1.0, (2.8, -4.2, 2.0), (0.0, -0.8, 1.4))])


def shot_beam():
    m1 = MARKS[1]
    nightsky()
    sea()
    hz = headland(cx=0, cy=1.5, r=5.0, h=1.2, seed=2)
    sea_rocks(12, area=((-4, 4), (-4, -1.5)))
    base = hz(0, 1.5) - 0.05
    L, lz = lighthouse((0, 1.5, base), s=1.0)
    lz += base
    R = empty((0, 1.5, lz))
    for a in (0, math.pi):
        cn = cyl(0.05, 14.0, (0, 0, 0), CONE, verts=24, r2=1.6)
        cn.parent = R
        cn.rotation_euler = (math.radians(90), 0, a)
        cn.location = (7.0 * math.sin(a), -7.0 * math.cos(a), 0)
    lens = beehive((0, 1.5, lz), s=0.32)
    gl = ball(0.12, (0, 1.5, lz), mat("core_l", "#FFF4D0", emit=20.0), seg=12)
    spin(R, 2, 3.0)
    spin(lens, 2, 3.0)
    trough = torus(0.2, 0.05, (0, 1.5, lz - 0.22), MERC)
    S = ship((7, -4, 0.05), s=0.8, rot=math.radians(170))
    key(S, "location", 1, (7, -4, 0.05))
    key(S, "location", N, (3, -2.4, 0.05))
    camera((0.9, 0.3, lz + 0.25), (0, 1.5, lz - 0.1), lens=20,
           moves=[(0.25, (0.8, 0.4, lz + 0.2), (0, 1.5, lz - 0.1)), (0.55, (3.8, -5.6, 2.2), (0.0, 1.5, 2.8)), (1.0, (4.4, -6.6, 2.4), (0.0, 1.2, 2.8))])
