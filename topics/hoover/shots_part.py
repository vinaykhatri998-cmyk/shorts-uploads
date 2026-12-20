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


# ---------------------------------------------------------------- Hoover Dam (1 unit = 40 m)
from mathutils import noise as mnoise

ROCKH = mat("rock_h", "#A8653E", rough=0.9, noise=("#8A4E2E", 5))
ROCKH2 = mat("rock2_h", "#C08A5A", rough=0.9, noise=("#A87446", 7))
MESA = mat("mesa_h", "#C9A272", rough=0.95, noise=("#B58C5C", 4))
BED = mat("bed_h", "#7A5A3E", rough=0.95)
CONH = mat("con_h", "#D8D2C4", rough=0.7, noise=("#C4BDAE", 25))
CONH2 = mat("con2_h", "#C2BBAB", rough=0.7, noise=("#ADA696", 25))
LAKE = flowing("lake_h", "#2F7F9E", "#4E9DBA", scale=2.0, speed=(0.3, 0.2, 0))
RIVER = flowing("river_h", "#3E8FA8", "#7FC2D2", scale=3.0, speed=(0, -2.0, 0))
TUNM = mat("tun_h", "#5A4A3E", rough=0.9)
TUNG = mat("tung_h", "#3A2A20", rough=0.6, alpha=0.45)
TUNG.shadow_method = "NONE"
WFLOW = mat("wflow_h", "#7FD8FF", emit=2.2, alpha=0.9)
WFLOW.shadow_method = "NONE"
HOTH = mat("hot_h", "#FF6A1A", emit=3.0, alpha=0.75)
HOTH.shadow_method = "NONE"
COLDP = mat("coldp_h", "#C9CED4", rough=0.25, metal=0.9)
ICEW = mat("icew_h", "#9FE8FF", emit=3.0)
ICEW.shadow_method = "NONE"
CRACK = mat("crack_h", "#1A1410", rough=1.0)
PUSH = mat("push_h", "#4FD8FF", emit=3.0)
PUSH.shadow_method = "NONE"
FORCE = mat("force_h", "#FFC23A", emit=4.0)
FORCE.shadow_method = "NONE"
ROADH = mat("road_h", "#4A4C50", rough=0.7)
COFF = mat("coff_h", "#9A7A56", rough=0.95, noise=("#80644A", 8))

H_DAM = 5.5
CANYON_TOP = 6.4


def tz(x, y):
    a = abs(x)
    if a < 1.0:
        z = -0.25
    else:
        z = CANYON_TOP * min(1.0, ((a - 1.0) / 2.6)) ** 0.75
    n = mnoise.noise(Vector((x * 0.5, y * 0.5, 2.0))) * 0.35 + mnoise.noise(Vector((x * 1.6, y * 1.6, 5.0))) * 0.12
    damp = min(1.0, max(0.0, (a - 1.0) / 0.8))
    return z + n * damp


def wall_half_width(z):
    """canyon half-width at height z (inverse of tz without noise)"""
    return 1.0 + 2.6 * (max(0.0, z) / CANYON_TOP) ** (1 / 0.75)


def canyon(x0=-26, x1=26, y0=-30, y1=50, step=0.25):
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
            zm = sum(zs) / 4
            if zm < 0:
                mats.append(3)
            elif zm > CANYON_TOP - 0.4 and dz < step * 0.8:
                mats.append(2)
            elif int(zm * 2.2) % 3 == 0:
                mats.append(1)
            else:
                mats.append(0)
    me = bpy.data.meshes.new("canyon")
    me.from_pydata(verts, [], faces)
    for m in (ROCKH, ROCKH2, MESA, BED):
        me.materials.append(m)
    for p, mi in zip(me.polygons, mats):
        p.material_index = mi
        p.use_smooth = True
    o = bpy.data.objects.new("canyon", me)
    bpy.context.collection.objects.link(o)
    return o


def y_up(x):
    return 0.9 * (1 - (x / 4.2) ** 2)


def thick(z):
    return 0.35 + 4.6 * (1 - z / H_DAM) ** 1.6


def dam_mesh(h=H_DAM, nu=40, nz=24, m=CONH):
    """Arch-gravity dam: upstream face curves toward +y; downstream face slopes out at the base."""
    verts, faces = [], []
    def ring(z):
        hw = wall_half_width(z) + 0.35
        up = [(-hw + 2 * hw * i / nu, 0, z) for i in range(nu + 1)]
        up = [(x, y_up(x), z) for x, _, _ in up]
        dn = [(x, y - thick(z), z) for x, y, _ in up]
        return up, dn
    rows = []
    for k in range(nz + 1):
        z = -0.3 + (h + 0.3) * k / nz
        up, dn = ring(z)
        base = len(verts)
        verts += up + dn
        rows.append(base)
    L = nu + 1
    for k in range(nz):
        a, b = rows[k], rows[k + 1]
        for i in range(nu):
            faces.append((a + i, a + i + 1, b + i + 1, b + i))
            faces.append((a + L + i + 1, a + L + i, b + L + i, b + L + i + 1))
    t = rows[-1]
    for i in range(nu):
        faces.append((t + i, t + i + 1, t + L + i + 1, t + L + i))
    me = bpy.data.meshes.new("dam")
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("dam", me)
    bpy.context.collection.objects.link(o)
    return o


def dam_details():
    # crest road, parapets, intake towers, power house
    hw = wall_half_width(H_DAM) + 0.3
    pts = [(-hw + 2 * hw * i / 30, 0, 0) for i in range(31)]
    pts = [(x, y_up(x) - 0.17, H_DAM + 0.03) for x, _, _ in pts]
    curve_tube(pts, 0.08, ROADH)
    for s in (-1, 1):
        for x in (1.4, 2.4):
            xx = s * x
            yy = y_up(xx) + 1.2 if False else 1.6 + 0.2 * x
            cyl(0.22, H_DAM + 0.8, (xx, yy, (H_DAM + 0.8) / 2 - 0.2), CONH2, verts=20)
            cyl(0.27, 0.4, (xx, yy, H_DAM + 0.6), CONH, verts=20)
    for s in (-1, 1):
        box((1.0, 0.9, 1.0), (s * 1.0, -4.6, 0.3), CONH2, bevel=0.05)
    box((1.0, 0.5, 0.6), (0, -4.8, 0.1), CONH2, bevel=0.05)


def lake(z=H_DAM - 0.4):
    return box((60, 50, 0.05), (0, 26 + 0.0, z), LAKE)


def river(y0=-30, y1=0, z=-0.1, w=2.1):
    return box((w, y1 - y0, 0.05), (0, (y0 + y1) / 2, z), RIVER)


def day(strength=1.0):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#F0DCC0")
    ramp.color_ramp.elements[1].color = lin("#5A8CC4")
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(48), 0, math.radians(-40))
    s.data.energy = 3.8


def shot_dam():
    day()
    canyon()
    dam_mesh()
    dam_details()
    lake()
    river(y0=-30, y1=-4.0)
    spill = box((0.8, 0.5, 0.05), (0, -5.0, 0.0), WFLOW)
    t = text3d("221 m", (0.0, -1.0, 7.3), size=0.9, m=YEARB, rot=(math.radians(80), 0, math.radians(8)), extrude=0.12)
    pop_in(t, 136, 8)
    camera((2.0, -15.0, 9.5), (0.0, -1.0, 3.0), lens=26, moves=[(1.0, (1.2, -11.5, 7.8), (0.0, -0.5, 3.2))])


def fade(m, f0, f1, v0, v1):
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    inp.default_value = v0
    inp.keyframe_insert("default_value", frame=f0)
    inp.default_value = v1
    inp.keyframe_insert("default_value", frame=f1)


def blast(loc, f, n=10, seed=0):
    rnd = random.Random(seed)
    fl = mat("flash_h", "#FFC870", emit=10.0, alpha=0.85)
    fl.shadow_method = "NONE"
    dust = mat("dust_h", "#C9A27A", rough=1.0, alpha=0.7)
    dust.shadow_method = "NONE"
    for i in range(n):
        x, y, z = loc[0] + rnd.uniform(-0.3, 0.3), loc[1] + rnd.uniform(-6, 6), loc[2]
        b = ball(0.35, (x, y, z), fl, seg=10)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f + i, (0, 0, 0))
        key(b, "scale", f + i + 3, (1.4, 1.4, 1.4))
        key(b, "scale", f + i + 8, (0, 0, 0))
        d = ball(0.5, (x, y, z), dust, seg=10)
        key(d, "scale", 1, (0, 0, 0))
        key(d, "scale", f + i + 2, (0, 0, 0))
        key(d, "location", f + i + 2, (x, y, z))
        key(d, "scale", f + i + 30, (2.2, 2.2, 2.2))
        key(d, "location", f + i + 30, (x, y, z + 2.0))
        key(d, "scale", f + i + 40, (0, 0, 0))


def shot_divert():
    day()
    fb, fs, fd = 132, 221, 255
    c0 = canyon(step=0.3)
    c1 = canyon(step=0.3)
    TUN = [(-2.25, 0.55), (-1.6, 0.35), (1.6, 0.35), (2.25, 0.55)]
    ghostm = mat("ghostrock_h", "#A8603A", rough=0.9, alpha=0.62)
    ghostm.shadow_method = "NONE"
    for sx in (-1, 1):
        cb = box((1.7, 16, 12), (sx * 1.95, 0, 6.6), None)
        cut(c1, cb)
        g = canyon(x0=sx * 1.1 if sx > 0 else -2.8, x1=2.8 if sx > 0 else -1.1, y0=-8, y1=8, step=0.3)
        g.data.materials.clear()
        g.data.materials.append(ghostm)
        show_at(g, fb + 6)
        fl = box((1.7, 16, 0.1), (sx * 1.95, 0, -0.02), mat("cutfloor_h", "#5A3220", rough=0.95))
        show_at(fl, fb + 6)
    hide_at(c0, fb + 6)
    show_at(c1, fb + 6)
    for x, z in TUN:
        t = cyl(0.3, 16, (x, 0, z), TUNM, verts=24, rot=(math.radians(90), 0, 0))
        cut(t, box((0.8, 17, 1.0), (x, 0, z + 0.5), None))
        show_at(t, fb + 6)
        portal = torus(0.32, 0.07, (x, 8.0, z), CONH2, rot=(math.radians(90), 0, 0))
        show_at(portal, fb + 6)
        portal2 = torus(0.32, 0.07, (x, -8.0, z), CONH2, rot=(math.radians(90), 0, 0))
        show_at(portal2, fb + 6)
        stream([(x, 9.5, z - 0.1), (x, 8.0, z - 0.1), (x, 0.0, z - 0.12), (x, -8.0, z - 0.1), (x, -9.5, -0.05)], 40, WFLOW, t0=fs + 6, every=2, travel=36, r=0.2)
    for sx in (-1, 1):
        blast((sx * 1.95, 0, 1.4), fb, n=12, seed=3 + sx)
    up = river(y0=5.0, y1=50.0)
    site = river(y0=-5.0, y1=5.0)
    dn = river(y0=-30.0, y1=-5.0)
    key(site, "scale", 1, (1, 1, 1))
    key(site, "scale", fd, (1, 1, 1))
    key(site, "location", fd, (0, 0, -0.1))
    key(site, "scale", fd + 30, (0.2, 1, 1))
    key(site, "location", fd + 30, (0, 0, -0.24))
    for y in (5.0, -5.0):
        cf = box((2.6, 0.9, 1.1), (0, y, 0.3), COFF, bevel=0.15)
        key(cf, "scale", 1, (1, 1, 0))
        key(cf, "scale", fs, (1, 1, 0))
        key(cf, "scale", fs + 18, (1, 1, 1))
    rnd = random.Random(4)
    for i in range(10):
        xx, yy = rnd.uniform(-0.6, 0.6), rnd.uniform(-3.5, 3.5)
        ball(0.12, (xx, yy, -0.2), mat("bould_h", "#7A6A5A"), seg=7, squash=0.6)
    camera((0.9, -13.5, 12.5), (0.0, 0.5, 0.6), lens=28,
           moves=[((fb - 10) / N, (0.9, -12.5, 12.0), (0.0, 0.5, 0.6)), (fs / N, (0.8, -11.0, 11.0), (0.0, 1.0, 0.4)), (1.0, (0.7, -10.0, 10.0), (0.0, 0.5, 0.2))])


def shot_cool():
    day()
    c = canyon(step=0.3)
    c.scale = (2.4, 1, 1)
    fc, fr, fp, fw = 186, 231, 316, 332
    # one-piece pour: hot, then cracks
    W, D, Hh = 3.6, 2.4, 2.0
    mono = box((W, D, Hh), (0, 0, Hh / 2 - 0.2), CONH, bevel=0.05)
    hotm = mat("hotm_h", "#FF3A00", emit=6.0, alpha=0.6)
    hotm.shadow_method = "NONE"
    glow = box((W + 0.04, D + 0.04, Hh + 0.04), (0, 0, Hh / 2 - 0.2), hotm)
    fade(hotm, 30, 60, 0.0, 6.0)
    rnd = random.Random(2)
    cracks = []
    for i in range(9):
        x0, z0 = rnd.uniform(-1.4, 1.4), rnd.uniform(0.2, 1.6)
        pts = [(x0, -D / 2 - 0.02, z0)]
        for k in range(4):
            x0 += rnd.uniform(-0.25, 0.25)
            z0 -= rnd.uniform(0.1, 0.3)
            pts.append((x0, -D / 2 - 0.02, z0))
        cr = curve_tube(pts, 0.025, CRACK)
        key(cr, "scale", 1, (0, 0, 0))
        key(cr, "scale", fc + i * 3, (0, 0, 0))
        key(cr, "scale", fc + i * 3 + 4, (1, 1, 1))
        cracks.append(cr)
    for cr in cracks:
        pts = cr
    for o in [mono, glow] + cracks:
        hide_at(o, fr)
    t = text3d("125 years", (0, -1.6, 2.6), size=0.55, m=YEARB, rot=(math.radians(80), 0, math.radians(20)), extrude=0.08)
    pop_in(t, 139, 8)
    pop_out(t, fr - 6, 6)
    # columns of blocks, built in lifts, with cooling pipes between lifts
    nx, ny, nz = 4, 3, 4
    bw, bd, bh, gap = 0.86, 0.76, 0.42, 0.12
    hotb = mat("hotb_h", "#FF3A00", emit=5.0, alpha=0.55)
    hotb.shadow_method = "NONE"
    fade(hotb, fr, fr + 10, 0.0, 5.0)
    fade(hotb, fw + 5, fw + 50, 5.0, 0.0)
    for k in range(nz):
        z = k * (bh + gap) - 0.2 + bh / 2
        f0 = fr + 6 + k * 14
        for i in range(nx):
            for j in range(ny):
                x = -1.5 * (bw + 0.04) + i * (bw + 0.04)
                y = -1.0 * (bd + 0.04) + j * (bd + 0.04)
                b = box((bw, bd, bh), (x + 0.0, y, z), CONH if (i + j + k) % 2 else CONH2, bevel=0.03)
                pop_in(b, f0 + i * 2, 6)
                g = box((bw + 0.02, bd + 0.02, bh + 0.02), (x, y, z), hotb)
                pop_in(g, f0 + i * 2, 6)
                pop_out(g, fw + 40 + i * 3 + k * 2, 10)
        # serpentine cooling pipe on top of this lift
        zz = z + bh / 2 + gap / 2
        pts = []
        xs = [-1.9, 1.9]
        for r in range(6):
            yy = -1.2 + r * 0.48
            a, b2 = (xs if r % 2 == 0 else xs[::-1])
            pts += [(a, yy, zz), (b2, yy, zz)]
        pts = [(-2.6, -1.2, zz)] + pts + [(2.6 if len(pts) % 4 else -2.6, 1.2, zz)]
        pipe = curve_tube(pts, 0.045, COLDP)
        pop_in(pipe, fp - 6 + k * 3, 6)
        # cold water flowing through
        dense = []
        for q in range(len(pts) - 1):
            for u in range(4):
                p0, p1 = Vector(pts[q]), Vector(pts[q + 1])
                dense.append(tuple(p0 + (p1 - p0) * (u / 4)))
        dense.append(pts[-1])
        stream(dense, 12, ICEW, t0=fw + k * 2, every=6, travel=60, r=0.06)
    camera((4.4, -6.2, 4.2), (0.0, 0.0, 0.9), lens=28,
           moves=[(fc / N, (3.6, -5.2, 3.0), (0.0, -0.6, 0.8)), ((fr + 20) / N, (4.6, -6.4, 4.4), (0.0, 0.0, 1.0)),
                  ((fw + 10) / N, (3.4, -4.2, 2.6), (0.0, 0.0, 1.2)), (1.0, (3.8, -4.8, 3.4), (0.0, 0.0, 1.0))])


def arrow(loc, d, L, m, r=0.08):
    """arrow from loc along unit vector d."""
    a = Vector(loc)
    dv = Vector(d).normalized()
    s = beam(tuple(a), tuple(a + dv * L * 0.7), r * 2, m)
    tip = cyl(r * 2.6, L * 0.3, tuple(a + dv * L * 0.85), m, verts=12, r2=0.0)
    tip.rotation_euler = dv.to_track_quat("Z", "Y").to_euler()
    return s, tip


def shot_arch():
    day()
    canyon()
    dam_mesh()
    dam_details()
    lk = lake()
    lk.data.materials[0] = mat("lakeg_h", "#2F7F9E", rough=0.2, alpha=0.5)
    river(y0=-30, y1=-4.0)
    fp, ft, fc = 15, 134, 204
    arrows = []
    for i in range(7):
        x = -2.4 + i * 0.8
        for z in (1.6, 3.4):
            s, tip = arrow((x, y_up(x) + 2.2, z), (0, -1, 0), 1.8, PUSH)
            for o in (s, tip):
                pop_in(o, fp + i * 3, 8)
                key(o, "location", fp + i * 3 + 8, tuple(o.location))
                key(o, "location", fp + 50, (o.location.x, o.location.y - 0.4, o.location.z))
                arrows.append(o)
    for o in arrows:
        pop_out(o, fc - 20, 8)
    t = text3d("200 m", (0.0, -4.6, 0.9), size=0.6, m=YEARB, rot=(math.radians(75), 0, 0), extrude=0.1)
    pop_in(t, ft, 8)
    pop_out(t, fc - 12, 6)
    # the push follows the arch into both canyon walls
    for z in (H_DAM + 0.22,):
        hw = wall_half_width(H_DAM) + 0.3
        for s in (-1, 1):
            pts = [(s * hw * k / 12, y_up(s * hw * k / 12) - 0.17, z) for k in range(13)]
            pts.append((s * (hw + 1.2), 0.0, z))
            stream(pts, 30, FORCE, t0=fc, every=4, travel=40, r=0.12)
    glow = []
    for s in (-1, 1):
        for z in (H_DAM,):
            g = ball(1.1, (s * (wall_half_width(z) + 1.0), 0.0, z), mat("rockglow_h", "#FFC23A", emit=2.0, alpha=0.4), seg=16)
            g.data.materials[0].shadow_method = "NONE"
            pop_in(g, 243 + int(z), 10)
    camera((4.0, 13.0, 13.0), (0.0, 0.0, 3.0), lens=26,
           moves=[(90 / N, (4.5, 11.0, 11.0), (0.0, 0.5, 3.0)), ((ft - 4) / N, (0.6, -11.0, 1.4), (0.0, -2.5, 2.4)),
                  ((fc - 16) / N, (0.5, -10.0, 1.3), (0.0, -2.5, 2.4)), ((fc + 20) / N, (1.5, -2.0, 17.0), (0.0, 0.0, 3.0)),
                  (1.0, (1.2, -2.6, 16.0), (0.0, 0.0, 3.0))])
