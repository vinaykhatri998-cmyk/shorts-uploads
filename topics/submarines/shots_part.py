# ---------------------------------------------------------------- Submarines shots (detailed style)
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


# ---------------------------------------------------------------- Submarines
from mathutils import noise as mnoise

PLANKS = facade("plank_s", glass="#7A5232", frame="#4A2E18", scale=(1, 1, 8))
PLANKS.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.0
PLANKS.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
LEATHER = mat("leather_s", "#4A3020", rough=0.6, noise=("#3A2416", 12))
HULLS = mat("hull_s", "#2E343C", rough=0.45, metal=0.5)
HULLG = mat("hullg_s", "#5E6A70", rough=0.5, metal=0.4)
XRAYS = mat("xray_s", "#9FD3E6", alpha=0.22, rough=0.1)
XRAYS.shadow_method = "NONE"
TANKW = mat("tankw_s", "#2F7FB8", rough=0.2, alpha=0.85)
BUB = mat("bub_s", "#E8F6FF", rough=0.1, alpha=0.6, emit=0.4)
BUB.shadow_method = "NONE"
ROCKB = mat("rockb_s", "#6E7177", rough=0.8, noise=("#5E6167", 6))
SANDS = mat("sand_s", "#7E745A", rough=0.95, noise=("#6A6048", 6))
WEED = mat("weed_s", "#3E6E3A", rough=0.9)
CELL = mat("cell_s", "#3A3F46", rough=0.5)
CHG = mat("chg_s", "#3DFF7A", emit=3.0)
CHG.shadow_method = "NONE"
LOWC = mat("low_s", "#FF3B30", emit=3.0)
LOWC.shadow_method = "NONE"
CORE = mat("core_s", "#4FD8FF", emit=8.0)
CORE.shadow_method = "NONE"
SMOKE = mat("smoke_s", "#6E737A", rough=1.0, alpha=0.6)
SMOKE.shadow_method = "NONE"
SURF = flowing("surf_s", "#5FA9D6", "#9CCDEB", scale=1.5, speed=(0.6, 0.2, 0))
SEAS = flowing("seas_s", "#2B6E96", "#4F94BA", scale=2.0, speed=(0.6, 0.2, 0))
RAYS = mat("rays_s", "#CFEFFF", emit=0.5, alpha=0.05)
RAYS.shadow_method = "NONE"


def underwater(top="#1E6E9A", bottom="#0A2A44", strength=0.8, murky=False):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    if murky:
        top, bottom = "#4E6E4A", "#1E2E1A"
    ramp.color_ramp.elements[0].color = lin(bottom)
    ramp.color_ramp.elements[1].color = lin(top)
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(20), 0, math.radians(-20))
    s.data.energy = 2.5
    s.data.color = (0.7, 0.9, 1.0) if not murky else (0.85, 0.95, 0.7)
    sc = bpy.context.scene
    sc.eevee.use_volumetric_lights = False


def seabed(z=-6.0, seed=1, m=SANDS):
    step = 0.4
    verts, faces = [], []
    nx = 100
    for j in range(nx):
        for i in range(nx):
            x, y = -20 + i * step, -10 + j * step
            verts.append((x, y, z + mnoise.noise(Vector((x * 0.15, y * 0.15, seed))) * 1.2))
    for j in range(nx - 1):
        for i in range(nx - 1):
            a = j * nx + i
            faces.append((a, a + 1, a + nx + 1, a + nx))
    me = bpy.data.meshes.new("bed")
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("bed", me)
    bpy.context.collection.objects.link(o)
    rnd = random.Random(seed)
    for i in range(60):
        x, y = rnd.uniform(-12, 12), rnd.uniform(-2, 20)
        zz = z + mnoise.noise(Vector((x * 0.15, y * 0.15, seed))) * 1.2
        h = rnd.uniform(0.4, 1.4)
        cyl(0.04, h, (x, y, zz + h / 2), WEED, verts=5, r2=0.0)
    for i in range(20):
        x, y = rnd.uniform(-12, 12), rnd.uniform(-2, 20)
        zz = z + mnoise.noise(Vector((x * 0.15, y * 0.15, seed))) * 1.2
        ball(rnd.uniform(0.2, 0.6), (x, y, zz), ROCKB, seg=7, squash=0.6)


def light_rays(n=8, seed=2, z=4.0):
    rnd = random.Random(seed)
    for i in range(n):
        r = cyl(rnd.uniform(0.3, 0.8), 14, (rnd.uniform(-8, 8), rnd.uniform(2, 14), z - 7), RAYS, verts=12, r2=rnd.uniform(1.0, 2.0))
        r.rotation_euler = (math.radians(rnd.uniform(-10, 10)), math.radians(rnd.uniform(10, 25)), 0)


def plankton(n=120, seed=3):
    rnd = random.Random(seed)
    m = mat("pl_s", "#E8F6FF", emit=0.6, alpha=0.5)
    m.shadow_method = "NONE"
    for i in range(n):
        b = ball(rnd.uniform(0.01, 0.03), (rnd.uniform(-6, 6), rnd.uniform(-4, 10), rnd.uniform(-5, 3)), m, seg=4)
        key(b, "location", 1, tuple(b.location))
        key(b, "location", N, (b.location.x + rnd.uniform(-0.5, 0.5), b.location.y, b.location.z + rnd.uniform(0.2, 0.6)))


def bubbles(src, n, f0, f1, rise=3.0, seed=4, spread=0.3, r=(0.03, 0.08)):
    rnd = random.Random(seed)
    for i in range(n):
        s = rnd.randint(f0, max(f0, f1 - 20))
        b = ball(rnd.uniform(*r), src, BUB, seg=8)
        x, y, z = src
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", s, (0, 0, 0))
        key(b, "scale", s + 3, (1, 1, 1))
        key(b, "location", s, (x + rnd.uniform(-spread, spread), y + rnd.uniform(-spread, spread), z))
        key(b, "location", s + 40, (x + rnd.uniform(-spread, spread) * 2, y, z + rise))
        key(b, "scale", s + 40, (1, 1, 1))
        key(b, "scale", s + 42, (0, 0, 0))


def capsule(L, R, m, loc=(0, 0, 0)):
    """Hull along x: cylinder with rounded ends."""
    P = empty(loc)
    c = cyl(R, L, (0, 0, 0), m, verts=40, rot=(0, math.radians(90), 0))
    c.parent = P
    for s in (-1, 1):
        e = ball(R, (s * L / 2, 0, 0), m, seg=32)
        e.scale = (2.2 if s > 0 else 1.2, 1, 1)
        e.parent = P
    return P


def sub(loc, L=6.0, R=0.6, m=HULLS, xray=False, sail=True):
    S = empty(loc)
    hull = capsule(L, R, XRAYS if xray else m)
    hull.parent = S
    if sail:
        sl = box((1.0, 0.28, 0.7), (-0.6, 0, R + 0.3), m, bevel=0.1)
        sl.parent = S
        for s in (-1, 1):
            pl = box((0.35, 0.5, 0.04), (-0.5, s * 0.35, R + 0.35), m)
            pl.parent = S
    for s in (-1, 1):
        f = box((0.5, 0.04, 0.7), (-L / 2 - 0.9, 0, 0), m)
        f.parent = S
        g = box((0.5, 0.9, 0.04), (-L / 2 - 0.9, 0, 0), m)
        g.parent = S
    prop = empty((-L / 2 - 1.35, 0, 0))
    prop.parent = S
    for k in range(5):
        bl = box((0.04, 0.12, 0.45), (0, 0, 0.22), mat("prop_s", "#B08A4A", metal=0.9, rough=0.3), rot=(0, 0, 0))
        A = empty((0, 0, 0))
        A.parent = prop
        A.rotation_euler = (k * math.tau / 5, 0, 0)
        bl.parent = A
    spin(prop, 0, N / 10)
    return S


def shot_drebbel():
    underwater(murky=True, strength=0.7)
    seabed(z=-3.0, m=mat("mud_s", "#5E5236", rough=0.95, noise=("#4A402A", 6)))
    surf = box((60, 60, 0.02), (0, 10, 2.0), mat("surfm_s", "#9CB98A", alpha=0.6, emit=0.4))
    light_rays(4, z=2.0)
    plankton(160)
    B = empty((0, 0, 0))
    hull = ball(1.0, (0, 0, 0), PLANKS, seg=32)
    hull.scale = (2.4, 0.9, 0.7)
    hull.parent = B
    top = ball(1.0, (0, 0, 0.15), LEATHER, seg=32)
    top.scale = (2.3, 0.88, 0.62)
    top.parent = B
    for x in (-1.6, -0.8, 0.0, 0.8, 1.6):
        rib = torus(0.75, 0.03, (x, 0, 0.05), WOODW if "WOODW" in globals() else mat("rib_s", "#5A3A22"), rot=(0, math.radians(90), 0))
        rib.scale = (1.0, 1.1, 0.85)
        rib.parent = B
    win = cyl(0.12, 0.1, (0.6, 0, 0.62), mat("glass_s", "#CFEFFF", emit=0.5, alpha=0.7), verts=16)
    win.parent = B
    for k, x in enumerate((-1.2, -0.4, 0.4, 1.2)):
        for s in (-1, 1):
            O = empty((x, s * 0.8, 0))
            O.parent = B
            oar = box((0.06, 0.06, 1.6), (0, s * 0.6, -0.4), mat("oar_s", "#8A6A44"), rot=(s * math.radians(50), 0, 0))
            oar.parent = O
            bl = box((0.25, 0.03, 0.4), (0, s * 1.15, -1.0), mat("oar_s", "#8A6A44"), rot=(s * math.radians(50), 0, 0))
            bl.parent = O
            f = 1 + k * 2
            while f < N:
                key(O, "rotation_euler", f, (0, math.radians(25), 0))
                key(O, "rotation_euler", f + 18, (0, math.radians(-25), 0))
                f += 36
    key(B, "location", 1, (-1.5, 0, 0))
    key(B, "location", N, (1.5, 0, -0.2))
    bubbles((0.6, 0, 0.7), 30, 1, N, rise=2.0, spread=0.6)
    t = text3d("1620", (-1.2, -0.9, 1.4), size=0.5, m=YEARB)
    pop_in(t, 20, 8)
    camera((3.2, -5.0, 0.6), (0.0, 0.0, 0.2), lens=22, moves=[(1.0, (4.0, -4.4, 0.8), (1.2, 0.0, 0.0))])


def shot_ballast():
    underwater()
    seabed(z=-6.0)
    light_rays(4, z=4.0)
    plankton(120)
    S = sub((0, 0, 0), L=6.0, R=0.6, xray=True)
    # ballast tanks low along both sides, water level animated
    fs, fr = int(N * 0.25), int(N * 0.62)
    tanks = []
    for s in (-1, 1):
        for x in (-1.8, 1.8):
            shell = box((1.6, 0.36, 0.5), (x, s * 0.28, -0.25), mat("tank_s", "#C9CED4", alpha=0.35), bevel=0.05)
            shell.parent = S
            w = box((1.55, 0.32, 0.46), (x, s * 0.28, -0.25), TANKW)
            w.parent = S
            key(w, "scale", 1, (1.55, 0.32, 0.02))
            key(w, "location", 1, (x, s * 0.28, -0.48))
            key(w, "scale", fs, (1.55, 0.32, 0.02))
            key(w, "location", fs, (x, s * 0.28, -0.48))
            key(w, "scale", fs + 60, (1.55, 0.32, 0.46))
            key(w, "location", fs + 60, (x, s * 0.28, -0.25))
            key(w, "scale", fr, (1.55, 0.32, 0.46))
            key(w, "location", fr, (x, s * 0.28, -0.25))
            key(w, "scale", fr + 60, (1.55, 0.32, 0.02))
            key(w, "location", fr + 60, (x, s * 0.28, -0.48))
    # inner pressure hull and crew deck, visible through the xray skin
    inner = capsule(4.6, 0.38, HULLG)
    inner.parent = S
    # air tanks blow into the ballast when rising
    for x in (-1.8, 1.8):
        a = cyl(0.12, 0.8, (x, 0, 0.35), mat("air_s", "#F2C14E", metal=0.6, rough=0.3), verts=16, rot=(0, math.radians(90), 0))
        a.parent = S
    key(S, "location", 1, (0, 0, 0.8))
    key(S, "location", fs + 20, (0, 0, 0.8))
    key(S, "location", fr, (0, 0, -2.4))
    key(S, "location", N, (0, 0, 0.6))
    bubbles((0, 0, 1.5), 50, fr + 5, fr + 60, rise=4, spread=2.2)
    stream_m = FRICT
    camera((4.2, -6.2, 0.6), (0.0, 0.0, -0.4), lens=22, moves=[(fs / N, (4.0, -6.0, 0.8), (0.0, 0.0, 0.4)), (fr / N, (3.8, -5.8, -1.0), (0.0, 0.0, -2.0)), (1.0, (4.0, -6.0, 0.6), (0.0, 0.0, 0.2))])


def shot_battery():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    sea = box((120, 120, 0.02), (0, 20, 0.0), SEAS)
    under = box((120, 120, 8), (0, 20, -4.04), mat("deep_s", "#1E5E86", emit=0.5, rough=0.3))
    plankton(100, seed=8)
    show_at(under, int(N * 0.45) + 30)
    S = sub((0, 0, 0.4), L=6.0, R=0.6, xray=True)
    eng = box((0.9, 0.5, 0.45), (-1.6, 0, -0.05), mat("eng_s", "#8A8F96", metal=0.6, rough=0.4), bevel=0.04)
    eng.parent = S
    fd, fu = int(N * 0.45), int(N * 0.85)
    for i in range(12):
        x = 0.0 + (i % 6) * 0.3 - 0.4
        y = -0.12 if i < 6 else 0.12
        c = box((0.26, 0.22, 0.36), (x, y, -0.05), CELL, bevel=0.02)
        c.parent = S
        g = box((0.2, 0.23, 0.3), (x, y, -0.05), CHG)
        g.parent = S
        r = box((0.2, 0.23, 0.3), (x, y, -0.05), LOWC)
        r.parent = S
        key(g, "scale", 1, (0.2, 0.23, 0.02))
        key(g, "scale", 20, (0.2, 0.23, 0.02))
        key(g, "scale", fd - 20, (0.2, 0.23, 0.3))
        key(g, "scale", fu - 20, (0.2, 0.23, 0.03))
        hide_at(g, fu - 15)
        show_at(r, fu - 15)
        key(r, "scale", fu - 15, (0.2, 0.23, 0.03))
    # diesel exhaust while charging on the surface
    rnd = random.Random(2)
    for i in range(24):
        p = ball(rnd.uniform(0.12, 0.25), (-0.6, 0, 1.3), SMOKE, seg=10)
        f = 10 + i * 6
        key(p, "scale", 1, (0, 0, 0))
        key(p, "scale", f, (0, 0, 0))
        key(p, "scale", f + 4, (1, 1, 1))
        key(p, "location", f, (-0.6, 0, 1.3))
        key(p, "location", f + 40, (-2.0, 0.6, 2.6))
        key(p, "scale", f + 40, (2.2, 2.2, 2.2))
        key(p, "scale", f + 42, (0, 0, 0))
        hide_at(p, fd)
    key(S, "location", 1, (0, 0, 0.4))
    key(S, "location", fd, (0.5, 0, 0.4))
    key(S, "location", fd + 50, (1.5, 0, -1.8))
    key(S, "location", fu - 10, (2.5, 0, -1.8))
    key(S, "location", N, (3.0, 0, 0.25))
    camera((1.6, -3.6, 1.2), (0.0, 0.0, 0.1), lens=22, moves=[(fd / N, (2.0, -3.8, 1.1), (0.5, 0.0, 0.1)), ((fd + 30) / N, (4.4, -6.2, -1.0), (1.5, 0.0, -1.6)), ((fu - 20) / N, (5.0, -6.2, -1.0), (2.5, 0.0, -1.6)), (1.0, (5.2, -6.6, 1.4), (3.0, 0.0, 0.0))])


def shot_nuclear():
    underwater(top="#155A80", bottom="#06182A", strength=0.6)
    seabed(z=-7.0, seed=4)
    light_rays(4, z=5.0)
    plankton(160, seed=5)
    S = sub((0, 0, 0), L=9.0, R=0.85, m=HULLS)
    for x in (-2.2, -1.2, 2.5):
        pass
    # cut-away window: reactor core and oxygen machines
    X = empty((0, 0, 0))
    X.parent = S
    hull_c = [o for o in S.children if o.type == "EMPTY"][0].children[0]
    cutter = box((3.4, 1.0, 1.3), (-1.2, -0.95, 0.0), None)
    cut(hull_c, cutter)
    cutter.parent = S
    back = cyl(0.8, 3.4, (-1.2, 0.05, 0.0), mat("int_s", "#1A222C", rough=0.8), verts=32, rot=(0, math.radians(90), 0))
    back.parent = S
    floor = box((3.4, 1.2, 0.04), (-1.2, -0.2, -0.45), mat("floor_s", "#5E6A70"))
    floor.parent = S
    core = cyl(0.25, 0.7, (-2.0, -0.6, 0.0), CORE, verts=24)
    core.parent = S
    shield = torus(0.38, 0.05, (-2.0, -0.6, 0.0), mat("shield_s", "#C9A04A", metal=0.9, rough=0.3))
    shield.parent = S
    for k in range(3):
        o2 = cyl(0.12, 0.6, (-0.8 + k * 0.4, -0.6, 0.0), mat("o2_s", "#C9CED4", metal=0.6), verts=16)
        o2.parent = S
    pr = point_light((-2.0, -1.2, 0.0), 40, color=(0.3, 0.85, 1.0), radius=0.3, flicker=False)
    pr.parent = S
    key(S, "location", 1, (-2.0, 0, 0))
    key(S, "location", N, (3.0, 0, -0.3))
    fo = int(N * 0.55)
    bub = []
    rnd = random.Random(6)
    for i in range(30):
        b = ball(0.035, (-0.4 + rnd.uniform(-0.4, 0.4), -0.62, -0.3 + rnd.uniform(0, 0.6)), BUB, seg=8)
        b.parent = S
        pop_in(b, fo + i * 3, 4)
    camera((2.0, -6.5, 0.6), (-0.5, 0.0, 0.0), lens=20, moves=[(0.4, (1.0, -4.2, 0.4), (-1.5, 0.0, 0.0)), (0.75, (2.6, -4.0, 0.3), (0.5, 0.0, 0.0)), (1.0, (6.0, -8.0, 1.4), (2.0, 0.0, -0.3))])
