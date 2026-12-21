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


# ---------------------------------------------------------------- Rockets (new story style: fail first, analogy, fast cuts, labels)
GRASSR = mat("grass_r", "#7E9A56", rough=0.95, noise=("#6A8648", 4))
DIRT = mat("dirt_r", "#A88A62", rough=0.95, noise=("#94764E", 6))
SNOWR = mat("snow_r", "#F2F5F8", rough=0.6, noise=("#E2E6EA", 5))
CONCR = mat("conc_r", "#B9B4AA", rough=0.8, noise=("#A8A398", 20))
SEA = flowing("sea_r", "#2B6E96", "#4F94BA", scale=1.5, speed=(0.4, 0.2, 0))
BODYW = mat("body_r", "#F2F2EE", rough=0.35)
BODYB = mat("bodyb_r", "#2C2F33", rough=0.4, metal=0.4)
SOOT = mat("soot_r", "#5A5650", rough=0.8, noise=("#3E3A36", 10))
FLAME = mat("flame_r", "#FF8A2A", emit=8.0, alpha=0.9)
FLAME.shadow_method = "NONE"
FCORE = mat("fcore_r", "#FFF2C8", emit=14.0)
FCORE.shadow_method = "NONE"
SMK = mat("smk_r", "#D8D6D2", rough=1.0, alpha=0.75)
SMK.shadow_method = "NONE"
AIRJ = mat("airj_r", "#BFF3FF", emit=2.4, alpha=0.85)
AIRJ.shadow_method = "NONE"
BALL = mat("balloon_r", "#E8352C", rough=0.25, spec=0.6)
BAMBOO = mat("bamboo_r", "#C9A45A", rough=0.6, noise=("#B08A44", 12))
PAPERR = mat("paper_r", "#B8282A", rough=0.7)
FEATH = mat("feath_r", "#F2EEE4", rough=0.9)
SPARKR = mat("spark_r", "#FFD27A", emit=10.0)
SPARKR.shadow_method = "NONE"
FLASHR = mat("flash_r", "#FFE7A0", emit=16.0, alpha=0.85)
FLASHR.shadow_method = "NONE"
LOXB = mat("lox_r", "#6FC3FF", emit=1.2, alpha=0.8)
LOXB.shadow_method = "NONE"
FUELR = mat("fuel_r", "#FF6A3C", emit=1.2, alpha=0.8)
FUELR.shadow_method = "NONE"
TANKG = mat("tankg_r", "#CFEFFF", alpha=0.25, rough=0.1)
TANKG.shadow_method = "NONE"
PIPER = mat("pipe_r", "#B8BEC4", rough=0.3, metal=0.9)
STOVE = mat("stove_r", "#2C2F33", rough=0.4, metal=0.6)
BLUEF = mat("bluef_r", "#4FA8FF", emit=6.0, alpha=0.85)
BLUEF.shadow_method = "NONE"
LBAD = mat("lbad_r", "#FF4A3A", emit=3.0)
LGOOD = mat("lgood_r", "#FFD24A", emit=3.0)
SUIT = [mat("suit%d_r" % i, c, rough=0.5) for i, c in enumerate(("#8A4A2A", "#2E5EAA", "#4A6A3A"))]
TREER = mat("tree_r", "#3E6A36", rough=0.9)


def cuts(spec):
    """Hard camera cuts. spec: [(frame, loc, target, lens, loc_end, target_end)] - each camera drifts until the next cut."""
    sc = bpy.context.scene
    cams = []
    for i, (f, l, t, lens, l2, t2) in enumerate(spec):
        f1 = spec[i + 1][0] - 1 if i + 1 < len(spec) else N
        cam, tg = camera(l, t, lens)
        key(cam, "location", max(1, f), l)
        key(cam, "location", f1, l2 or l)
        key(tg, "location", max(1, f), t)
        key(tg, "location", f1, t2 or t)
        m = sc.timeline_markers.new("cut%d" % i, frame=max(1, f))
        m.camera = cam
        cams.append((f, f1, cam, lens))
    sc.camera = cams[0][2]
    return cams


def label(cams, text, f0, f1, bad=False, size=0.42):
    """Keyword label pinned near the top of whichever camera is live at f0."""
    cam = [c for c in cams if c[0] <= f0 <= c[1]][-1]
    dist = 5.0
    half = dist * 19.85 / cam[3]
    t = text3d(text, (0, half * 0.5, -dist), size=size * half / 3.5, m=LBAD if bad else LGOOD, rot=(0, 0, 0), extrude=0.03)
    t.parent = cam[2]
    pop_in(t, f0, 6)
    pop_out(t, min(f1, cam[1] - 1), 5)
    return t


def puffs(src, f0, f1, every=2, m=SMK, r=(0.2, 0.45), drift=(0, 0, 1.2), spread=0.4, life=36, seed=0):
    rnd = random.Random(seed)
    f = f0
    while f < f1:
        x, y, z = src(f) if callable(src) else src
        b = ball(rnd.uniform(*r), (x, y, z), m, seg=10)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f, (0, 0, 0))
        key(b, "scale", f + 3, (1, 1, 1))
        key(b, "location", f, (x, y, z))
        key(b, "location", f + life, (x + drift[0] + rnd.uniform(-spread, spread), y + drift[1] + rnd.uniform(-spread, spread), z + drift[2]))
        key(b, "scale", f + life - 6, (2.2, 2.2, 2.2))
        key(b, "scale", f + life, (0, 0, 0))
        f += every


def flame(parent, z, r=0.25, L=1.2, f0=1, f1=None, flicker=True, down=True):
    f1 = f1 or N
    F = empty((0, 0, z))
    F.parent = parent
    F.location = (0, 0, z)
    o = cyl(r, L, (0, 0, -L / 2 if down else L / 2), FLAME, verts=16, r2=0.02)
    o.parent = F
    o.location = (0, 0, -L / 2 if down else L / 2)
    if not down:
        o.rotation_euler = (math.pi, 0, 0)
    c = cyl(r * 0.5, L * 0.55, (0, 0, 0), FCORE, verts=12, r2=0.01)
    c.parent = F
    c.location = (0, 0, -L * 0.27 if down else L * 0.27)
    if not down:
        c.rotation_euler = (math.pi, 0, 0)
    key(F, "scale", 1, (0, 0, 0))
    key(F, "scale", max(1, f0 - 1), (0, 0, 0))
    k = 0
    f = f0
    while f < f1:
        s = 1.0 + (0.12 if k % 2 else -0.08) if flicker else 1.0
        key(F, "scale", f, (1, 1, s))
        f += 3
        k += 1
    key(F, "scale", f1, (1, 1, 1))
    key(F, "scale", f1 + 3, (0, 0, 0))
    return F


def rocket(h=4.0, r=0.3, stages=1, fins=True, legs=False, gridfins=False):
    """Modern rocket along +z, base at origin. Returns (group, [stage groups bottom->top])."""
    R = empty((0, 0, 0))
    st = []
    z = 0.0
    for s in range(stages):
        hs = h * (0.62 if (stages > 1 and s == 0) else (0.38 if stages > 1 else 1.0))
        S = empty((0, 0, z))
        S.parent = R
        S.location = (0, 0, z)
        b = cyl(r, hs, (0, 0, hs / 2), BODYW, verts=32)
        b.parent = S
        b.location = (0, 0, hs / 2)
        band = cyl(r * 1.01, 0.08, (0, 0, hs - 0.1), BODYB, verts=32)
        band.parent = S
        band.location = (0, 0, hs - 0.1)
        if s == 0:
            n = cyl(r * 0.6, 0.3, (0, 0, -0.1), SOOT, verts=20, r2=r * 0.9)
            n.parent = S
            n.location = (0, 0, -0.1)
            if fins:
                for k in range(4):
                    a = k * math.pi / 2
                    fn = box((0.04, 0.4, 0.6), (math.cos(a) * (r + 0.15), math.sin(a) * (r + 0.15), 0.3), BODYB)
                    fn.rotation_euler = (0, 0, a + math.pi / 2)
                    fn.parent = S
                    fn.location = (math.cos(a) * (r + 0.15), math.sin(a) * (r + 0.15), 0.3)
            if gridfins:
                for k in range(4):
                    a = k * math.pi / 2 + math.pi / 4
                    g = box((0.35, 0.05, 0.3), (math.cos(a) * (r + 0.17), math.sin(a) * (r + 0.17), hs - 0.35), BODYB)
                    g.rotation_euler = (0, 0, a + math.pi / 2)
                    g.parent = S
                    g.location = (math.cos(a) * (r + 0.17), math.sin(a) * (r + 0.17), hs - 0.35)
        if s == stages - 1:
            cone = cyl(r, r * 3.2, (0, 0, hs + r * 1.6), BODYW, verts=32, r2=0.02)
            cone.parent = S
            cone.location = (0, 0, hs + r * 1.6)
        st.append(S)
        z += hs
    return R, st


def sky_day(strength=1.0, top="#4F8CC9", bottom="#DCEAF4"):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin(bottom)
    ramp.color_ramp.elements[1].color = lin(top)
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(45), 0, math.radians(-35))
    s.data.energy = 3.8


def field(m=GRASSR, trees=200, seed=1, size=200):
    box((size, size, 0.02), (0, 0, -0.01), m)
    rnd = random.Random(seed)
    tv, tf = [], []
    for i in range(trees):
        x, y = rnd.uniform(-60, 60), rnd.uniform(8, 80)
        h = rnd.uniform(1.0, 2.4)
        n0 = len(tv)
        tv += [(x - h * 0.4, y, 0), (x + h * 0.4, y - h * 0.3, 0), (x + h * 0.1, y + h * 0.4, 0), (x, y, h * 1.6)]
        tf += [(n0, n0 + 1, n0 + 3), (n0 + 1, n0 + 2, n0 + 3), (n0 + 2, n0, n0 + 3)]
    me = bpy.data.meshes.new("trees")
    me.from_pydata(tv, [], tf)
    me.materials.append(TREER)
    o = bpy.data.objects.new("trees", me)
    bpy.context.collection.objects.link(o)


def along(o, pts, f0, f1, roll=0.0):
    """Move o through pts between f0 and f1, nose (+z) pointing along the path."""
    n = len(pts) - 1
    for i, p in enumerate(pts):
        f = f0 + round((f1 - f0) * i / n)
        q = Vector(pts[min(i + 1, n)]) - Vector(pts[max(i - 1, 0)])
        key(o, "location", f, p)
        e = q.to_track_quat("Z", "Y").to_euler()
        e.z += roll * i
        key(o, "rotation_euler", f, tuple(e))


def shot_balloon():
    sky_day()
    field()
    fs, fb, fr = 45, 99, 140
    B = empty((-3.0, 0, 1.6))
    bl = ball(0.45, (0, 0, 0), BALL, seg=32)
    bl.scale = (1.25, 1, 1)
    bl.parent = B
    kn = cyl(0.08, 0.2, (-0.6, 0, 0), BALL, verts=12, r2=0.03, rot=(0, math.radians(90), 0))
    kn.parent = B
    pts = [(-3.0 + 0.09 * i, 0.25 * math.sin(i * 0.5), 1.6 + 0.2 * math.sin(i * 0.3)) for i in range(0, 140)]
    for i, p in enumerate(pts):
        if i % 6 == 0:
            key(B, "location", fs + i, p)
    key(B, "location", 1, pts[0])
    key(B, "scale", fs, (1, 1, 1))
    key(B, "scale", fs + 140, (0.6, 0.6, 0.6))
    # air rushing out of the back
    for i in range(140):
        f = fs + i
        k = min(len(pts) - 1, f - fs)
        x, y, z = pts[k]
        b = ball(0.035, (x - 0.7, y, z), AIRJ, seg=8)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f, (0, 0, 0))
        key(b, "scale", f + 1, (1, 1, 1))
        key(b, "location", f, (x - 0.7, y, z))
        key(b, "location", f + 14, (x - 2.2, y + random.Random(i).uniform(-0.3, 0.3), z + random.Random(i + 9).uniform(-0.3, 0.3)))
        key(b, "scale", f + 14, (0, 0, 0))
    # same idea: a rocket lifting off, exhaust down, rocket up
    R, st = rocket(h=3.0, r=0.22)
    R.location = (40.0, 0, 0)
    key(R, "location", fr + 10, (40.0, 0, 0.3))
    key(R, "location", N, (40.0, 0, 3.0))
    flame(R, -0.2, r=0.22, L=2.4, f0=fr + 4)
    puffs((40.0, 0, 0.2), fr + 4, N, every=2, drift=(0, 0, 0.6), spread=1.6, seed=2)
    box((3, 3, 0.2), (40, 0, -0.05), CONCR)
    cams = cuts([(1, (-2.0, -2.8, 1.9), (-3.0, 0, 1.6), 35, (-1.8, -2.8, 1.9), (-2.8, 0, 1.6)),
                 (fs, (-1.0, -6.0, 2.2), (-3.0, 0, 1.6), 30, (1.5, -6.0, 2.2), (1.0, 0, 1.6)),
                 (fb - 8, (pts[60][0] - 3.2, -1.2, 1.9), (pts[60][0], 0, 1.6), 32, (pts[95][0] - 3.2, -1.2, 1.9), (pts[95][0], 0, 1.6)),
                 (fr, (43.5, -6.0, 1.2), (40.0, 0, 2.0), 26, (43.5, -6.0, 2.4), (40.0, 0, 3.4))])
    label(cams, "AIR OUT BACK", fb, fr - 2)
    label(cams, "SAME PUSH", fr + 12, N)


def fire_arrow():
    A = empty((0, 0, 0))
    s = cyl(0.025, 1.6, (0, 0, 0), BAMBOO, verts=8)
    s.parent = A
    tip = cyl(0.05, 0.14, (0, 0, 0.86), mat("iron_r", "#4A4C50", metal=0.8), verts=8, r2=0.0)
    tip.parent = A
    tube = cyl(0.07, 0.36, (0.07, 0, 0.45), PAPERR, verts=16)
    tube.parent = A
    for k in range(3):
        a = k * math.tau / 3
        fe = box((0.01, 0.12, 0.26), (math.cos(a) * 0.05, math.sin(a) * 0.05, -0.68), FEATH)
        fe.rotation_euler = (0, 0, a)
        fe.parent = A
    return A


def sparks_from(o_path, f0, f1, seed=0, n_per=2):
    rnd = random.Random(seed)
    for f in range(f0, f1, 2):
        p = o_path(f)
        for k in range(n_per):
            b = ball(0.025, p, SPARKR, seg=6)
            key(b, "scale", 1, (0, 0, 0))
            key(b, "scale", f, (0, 0, 0))
            key(b, "scale", f + 1, (1, 1, 1))
            key(b, "location", f, p)
            key(b, "location", f + 10, (p[0] + rnd.uniform(-0.4, 0.4), p[1] + rnd.uniform(-0.4, 0.4), p[2] - rnd.uniform(0.1, 0.5)))
            key(b, "scale", f + 10, (0, 0, 0))


def shot_arrow():
    sky_day(top="#6E8EB8", bottom="#F2D8B0")
    field(m=DIRT, trees=120, seed=3)
    f1200, ftube, fall, ffire, fwild = 15, 46, 133, 196, 248
    # a wall and a straw target the arrows will miss
    for i in range(10):
        box((1.0, 0.5, 1.2), (-4.5 + i * 1.02, 14, 0.6), mat("wall_r", "#B8A88A", noise=("#A09070", 8)), bevel=0.04)
    tg = cyl(1.0, 0.25, (3.0, 9.0, 1.4), mat("straw_r", "#D6B46A", noise=("#B8964E", 10)), verts=32, rot=(math.radians(90), 0, 0))
    torus(0.6, 0.05, (3.0, 8.87, 1.4), LBAD, rot=(math.radians(90), 0, 0))
    stand = box((0.1, 0.1, 1.4), (3.0, 9.2, 0.7), BAMBOO)
    # close-up arrow on a rack
    A0 = fire_arrow()
    A0.location = (0, 0, 1.2)
    A0.rotation_euler = (0, math.radians(80), 0)
    t = text3d("1200s", (-0.5, 0.6, 2.3), size=0.45, m=YEARB, rot=(math.radians(90), 0, 0), extrude=0.06)
    pop_in(t, f1200, 6)
    pop_out(t, fall - 20, 6)
    # firecracker: everything burns at once
    FC = empty((20, 0, 0.3))
    fc = cyl(0.12, 0.5, (0, 0, 0), PAPERR, verts=20)
    fc.parent = FC
    fuse = cyl(0.01, 0.2, (0, 0, 0.35), mat("fuse_r", "#5A3A22"), verts=6)
    fuse.parent = FC
    pop_out(fc, ffire + 16, 2)
    fl = ball(0.6, (20, 0, 0.3), FLASHR, seg=16)
    key(fl, "scale", 1, (0, 0, 0))
    key(fl, "scale", ffire + 16, (0, 0, 0))
    key(fl, "scale", ffire + 20, (1.8, 1.8, 1.8))
    key(fl, "scale", ffire + 30, (0, 0, 0))
    rnd = random.Random(5)
    for i in range(30):
        d = ball(0.05, (20, 0, 0.3), PAPERR, seg=6)
        key(d, "scale", 1, (0, 0, 0))
        key(d, "scale", ffire + 16, (0, 0, 0))
        key(d, "scale", ffire + 17, (1, 1, 1))
        key(d, "location", ffire + 16, (20, 0, 0.3))
        key(d, "location", ffire + 40, (20 + rnd.uniform(-2, 2), rnd.uniform(-2, 2), rnd.uniform(0.0, 2.5)))
    puffs((20, 0, 0.4), ffire + 18, ffire + 30, every=2, spread=1.2, seed=7)
    sparks_from(lambda f: (20, 0, 0.6 - 0.2 * (f - ffire) / 16), ffire, ffire + 16, seed=3, n_per=1)
    # three arrows flying wherever they like
    paths = []
    for k in range(3):
        rr = random.Random(10 + k)
        pts = []
        x, y, z = -1.5 + k * 0.6, -1.0, 1.0
        vx, vy, vz = rr.uniform(-0.05, 0.08), 0.22, 0.1
        for i in range(40):
            vx += rr.uniform(-0.05, 0.05)
            vz += rr.uniform(-0.05, 0.035)
            vy += rr.uniform(-0.03, 0.02)
            x, y, z = x + vx, y + vy, max(0.05, z + vz)
            pts.append((x, y, z))
        paths.append(pts)
        A = fire_arrow()
        show_at_list = [A] + list(A.children)
        along(A, pts, fwild, fwild + 70)
        for o in A.children:
            show_at(o, fwild)
        sparks_from(lambda f, p=pts: p[min(39, max(0, int((f - fwild) / 70 * 39)))], fwild, fwild + 68, seed=k, n_per=1)
    cams = cuts([(1, (1.4, -2.4, 1.6), (0.0, 0, 1.2), 32, (1.2, -2.2, 1.5), (0.1, 0, 1.2)),
                 (ftube, (0.9, -0.9, 1.35), (0.06, 0, 1.25), 40, (0.8, -0.8, 1.3), (0.06, 0, 1.25)),
                 (fall - 10, (21.4, -2.0, 0.8), (20.0, 0, 0.4), 32, (21.6, -2.2, 1.0), (20.0, 0, 0.6)),
                 (fwild - 4, (-1.0, -5.5, 2.6), (0.5, 3.0, 1.3), 26, (0.0, -5.0, 3.0), (1.5, 5.0, 1.0))])
    label(cams, "ALL AT ONCE", ffire + 14, fwild - 6, bad=True)
    label(cams, "NO CONTROL", fwild + 36, N, bad=True)


def goddard():
    G = empty((0, 0, 0))
    def p(o):
        o.parent = G
        return o
    for s in (-1, 1):
        p(beam((s * 0.35, 0, 0), (s * 0.3, 0, 3.0), 0.03, PIPER))
        p(beam((0, s * 0.35, 0), (0, s * 0.3, 3.0), 0.03, PIPER))
    lox = p(cyl(0.16, 0.7, (-0.12, 0, 0.6), TANKG, verts=20))
    fu = p(cyl(0.16, 0.7, (0.12, 0, 0.6), TANKG, verts=20))
    lq1 = p(cyl(0.15, 0.68, (-0.12, 0, 0.6), LOXB, verts=20))
    lq2 = p(cyl(0.15, 0.68, (0.12, 0, 0.6), FUELR, verts=20))
    ch = p(cyl(0.12, 0.3, (0, 0, 3.0), PIPER, verts=20))
    nz = p(cyl(0.05, 0.25, (0, 0, 2.72), PIPER, verts=16, r2=0.12))
    for sx, m in ((-0.12, LOXB), (0.12, FUELR)):
        p(beam((sx, 0, 0.95), (sx * 0.4, 0, 2.85), 0.015, PIPER))
    return G, lq1, lq2


def shot_liquid():
    sky_day(top="#7E9EC8", bottom="#EEF2F6")
    field(m=SNOWR, trees=160, seed=5)
    f26, fpump, fst, fctl = 13, 59, 159, 223
    G, l1, l2 = goddard()
    t = text3d("1926", (-0.9, 0.0, 2.6), size=0.45, m=YEARB, rot=(math.radians(90), 0, math.radians(20)), extrude=0.06)
    pop_in(t, f26, 6)
    pop_out(t, fpump - 6, 6)
    for o, sx in ((l1, -0.12), (l2, 0.12)):
        key(o, "scale", fpump, (1, 1, 1))
        key(o, "location", fpump, (sx, 0, 0.6))
        key(o, "scale", N, (1, 1, 0.45))
        key(o, "location", N, (sx, 0, 0.6 - 0.68 * 0.275))
    stream([(-0.12, 0, 0.95), (-0.05, 0, 2.85)], 40, LOXB, t0=fpump, every=3, travel=24, r=0.03)
    stream([(0.12, 0, 0.95), (0.05, 0, 2.85)], 40, FUELR, t0=fpump + 1, every=3, travel=24, r=0.03)
    # steady flame pointing down from the motor on top, size set by the valve
    F = flame(G, 2.6, r=0.1, L=0.9, f0=fpump + 20)
    key(F, "scale", fctl, (1, 1, 1))
    key(F, "scale", fctl + 25, (1.6, 1.6, 1.8))
    key(F, "scale", fctl + 45, (0.7, 0.7, 0.7))
    key(F, "scale", fctl + 65, (1.4, 1.4, 1.6))
    wheel = torus(0.12, 0.02, (0.4, -0.2, 1.4), mat("valve_r", "#C8463A"), rot=(math.radians(90), 0, 0))
    wheel.parent = G
    key(wheel, "rotation_euler", fctl, (math.radians(90), 0, 0))
    key(wheel, "rotation_euler", N, (math.radians(90), math.radians(540), 0))
    key(G, "location", fctl + 50, (0, 0, 0))
    key(G, "location", N, (0, 0, 0.8))
    # gas stove: the everyday version of a controlled flame
    S = empty((30, 0, 0))
    top = box((2.0, 1.4, 0.8), (0, 0, 0.4), STOVE, bevel=0.04)
    top.parent = S
    burner = torus(0.3, 0.05, (0, 0, 0.85), PIPER)
    burner.parent = S
    knob = cyl(0.09, 0.08, (0.6, -0.72, 0.6), PIPER, verts=16, rot=(math.radians(90), 0, 0))
    knob.parent = S
    key(knob, "rotation_euler", fst, (math.radians(90), 0, 0))
    key(knob, "rotation_euler", fst + 40, (math.radians(90), math.radians(120), 0))
    for k in range(16):
        a = k * math.tau / 16
        fl = cyl(0.03, 0.12, (math.cos(a) * 0.3, math.sin(a) * 0.3, 0.92), BLUEF, verts=8, r2=0.0)
        fl.parent = S
        key(fl, "scale", fst, (0.5, 0.5, 0.3))
        key(fl, "scale", fst + 40, (1.4, 1.4, 2.6))
    cams = cuts([(1, (1.7, -2.7, 1.7), (0, 0, 1.6), 26, (1.5, -2.4, 1.9), (0, 0, 1.7)),
                 (fpump, (0.7, -1.1, 1.0), (0, 0, 1.0), 32, (0.7, -1.0, 2.4), (0, 0, 2.4)),
                 (fpump + 50, (1.0, -1.4, 2.5), (0, 0, 2.6), 30, None, None),
                 (fst - 6, (31.0, -1.6, 1.6), (30.0, 0, 0.9), 32, (30.8, -1.4, 1.5), (30.0, 0, 0.9)),
                 (fctl - 6, (1.6, -2.6, 2.0), (0, 0, 2.0), 26, (1.8, -2.9, 2.6), (0, 0, 2.6))])
    label(cams, "LIQUID FUEL", fpump + 4, fpump + 48)
    label(cams, "CONTROLLED", fctl + 10, N)


def space_sky(strength=0.6):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#6FA8DC")
    ramp.color_ramp.elements[1].color = lin("#05081A")
    ramp.color_ramp.elements[1].position = 0.55
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(60), 0, math.radians(-40))
    s.data.energy = 4.0


def vis(o, f_on, f_off):
    for f, h in ((1, True), (f_on - 1, True), (f_on, False), (f_off - 1, False), (f_off, True)):
        o.hide_render = h
        o.keyframe_insert("hide_render", frame=max(1, f))


def suitcase(m, s=0.4):
    C = empty((0, 0, 0))
    b = box((s, s * 0.35, s * 0.75), (0, 0, 0), m, bevel=0.03)
    b.parent = C
    h = torus(s * 0.15, s * 0.03, (0, 0, s * 0.45), mat("handle_r", "#2C2F33"), rot=(math.radians(90), 0, 0))
    h.parent = C
    return C


def shot_stages():
    sky_day()
    field(trees=120, seed=7)
    fheavy, fst, fdrop, flug, ffast = 78, 117, 216, 241, 282
    pad = box((4, 4, 0.25), (0, 0, 0.12), CONCR)
    tower = box((0.3, 0.3, 6.0), (-1.2, 0.3, 3.0), mat("tow_r", "#C8463A", metal=0.3))
    # the problem: one big heavy rocket barely lifts and sinks back
    R, st = rocket(h=5.0, r=0.4, stages=1)
    R.location = (0, 0, 0.25)
    flame(R, -0.25, r=0.35, L=2.2, f0=10, f1=fst - 20)
    key(R, "location", 20, (0, 0, 0.25))
    key(R, "location", 70, (0, 0, 1.0))
    key(R, "location", 100, (0, 0, 0.6))
    key(R, "rotation_euler", 80, (0, 0, 0))
    key(R, "rotation_euler", fst - 10, (0, math.radians(14), 0))
    puffs((0, 0, 0.4), 10, fst - 20, every=2, drift=(0, 0, 0.5), spread=2.0, seed=4)
    # high above: a two-stage rocket drops its empty first stage
    Z0 = 80.0
    sky = box((400, 400, 0.1), (0, 60, Z0 - 40), mat("cloudsea_r", "#F2F4F8", rough=1.0, noise=("#DCE2EA", 4)))
    show_at(sky, fst)
    R2, st2 = rocket(h=5.0, r=0.4, stages=2)
    R2.location = (0, 0, Z0)
    for o in [R2] + list(R2.children_recursive):
        if o.type != "EMPTY":
            show_at(o, fst)
    lower, upper = st2
    F1 = flame(lower, -0.25, r=0.35, L=2.4, f0=fst, f1=fdrop)
    F2 = flame(upper, -0.05, r=0.25, L=1.8, f0=fdrop + 14)
    key(R2, "location", fst, (0, 0, Z0))
    key(R2, "location", fdrop, (0, 0, Z0 + 3.0))
    key(R2, "location", N, (0, 0, Z0 + 12.0))
    # separation: lower stage falls away and tumbles
    key(lower, "location", fdrop, (0, 0, 0))
    key(lower, "location", fdrop + 60, (0.6, 0, -6.0))
    key(lower, "rotation_euler", fdrop, (0, 0, 0))
    key(lower, "rotation_euler", fdrop + 60, (0, math.radians(70), 0))
    key(lower, "location", N, (1.5, 0, -20.0))
    up_z = upper.location.z
    key(upper, "location", fdrop, (0, 0, up_z))
    key(upper, "location", N, (0, 0, up_z + 6.0))
    puffs(lambda f: (0, 0, Z0 + 3.0 + up_z - 0.1), fdrop, fdrop + 8, every=1, m=SMK, r=(0.1, 0.25), drift=(0, 0, -0.2), spread=1.0, life=20, seed=9)
    # luggage tumbling off with it: the dead weight
    rnd = random.Random(2)
    for i in range(6):
        c = suitcase(SUIT[i % 3])
        x0, z0 = rnd.uniform(-0.6, 0.6), Z0 + 3.0 + rnd.uniform(0.5, 2.5)
        key(c, "location", 1, (x0, -0.8, z0))
        key(c, "location", flug - 4, (x0, -0.8, z0))
        key(c, "location", flug + 50, (x0 * 3, -1.4, z0 - 8.0))
        key(c, "rotation_euler", flug - 4, (0, 0, 0))
        key(c, "rotation_euler", flug + 50, (rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0))
        for o in c.children:
            vis(o, flug - 4, ffast)
    cams = cuts([(1, (5.0, -9.0, 2.4), (0, 0, 2.8), 24, (4.6, -8.4, 2.6), (0, 0, 3.0)),
                 (fheavy - 8, (3.4, -5.0, 1.4), (0, 0, 2.2), 26, (3.2, -4.8, 1.3), (0, 0, 2.0)),
                 (fst, (4.0, -8.0, Z0 + 1.0), (0, 0, Z0 + 3.0), 26, (4.0, -8.0, Z0 + 3.0), (0, 0, Z0 + 5.0)),
                 (fdrop - 4, (2.4, -5.0, Z0 + 4.0), (0, 0, Z0 + 4.0), 28, (2.4, -5.4, Z0 + 2.0), (0, 0, Z0 + 1.0)),
                 (flug - 6, (2.2, -6.4, Z0 + 3.4), (0, 0, Z0 + 2.4), 26, (2.0, -6.0, Z0 + 0.5), (0, 0, Z0 + 0.0)),
                 (ffast, (3.0, -7.0, Z0 + 6.0), (0, 0, Z0 + 9.0), 24, (3.0, -7.0, Z0 + 12.0), (0, 0, Z0 + 15.0))])
    label(cams, "TOO HEAVY", fheavy, fst - 2, bad=True)
    label(cams, "DROP THE WEIGHT", flug, ffast - 2)


def shot_landing():
    sky_day(top="#5A8CC4", bottom="#EAF2F8")
    fthrow, ftoday, fflip, ffire, fland = 35, 95, 126, 152, 205
    sea = box((400, 400, 0.05), (0, 0, 0.0), SEA)
    # the problem: a used booster falls into the sea and is lost
    B0, st0 = rocket(h=5.0, r=0.4, stages=1, fins=False)
    key(B0, "location", 1, (0, 30, 9.0))
    key(B0, "rotation_euler", 1, (0, math.radians(160), 0))
    key(B0, "location", 50, (0, 30, 1.0))
    key(B0, "rotation_euler", 50, (0, math.radians(110), 0))
    key(B0, "location", 80, (0, 30, -1.6))
    key(B0, "rotation_euler", 80, (0, math.radians(95), 0))
    rnd = random.Random(3)
    splash = mat("splash_r", "#F2FAFF", rough=0.6, alpha=0.85)
    for i in range(40):
        d = ball(rnd.uniform(0.15, 0.4), (0, 30, 0.2), splash, seg=8)
        key(d, "scale", 1, (0, 0, 0))
        key(d, "scale", 48, (0, 0, 0))
        key(d, "scale", 50, (1, 1, 1))
        key(d, "location", 48, (rnd.uniform(-1.5, 1.5), 30 + rnd.uniform(-1, 1), 0.2))
        key(d, "location", 70, (rnd.uniform(-3, 3), 30 + rnd.uniform(-2, 2), rnd.uniform(1.5, 4.0)))
        key(d, "location", 90, (rnd.uniform(-3.5, 3.5), 30 + rnd.uniform(-2, 2), 0.0))
        key(d, "scale", 92, (0, 0, 0))
    hide_all(B0, ftoday)
    # landing pad on a drone ship
    ship = box((10, 6, 0.8), (0, 0, 0.1), mat("ship_r", "#2C2F33", metal=0.4))
    deck = box((9.6, 5.6, 0.05), (0, 0, 0.52), CONCR)
    ring = torus(1.6, 0.07, (0, 0, 0.56), LGOOD)
    for a in (45, -45):
        x = box((3.4, 0.14, 0.02), (0, 0, 0.56), LGOOD)
        x.rotation_euler = (0, 0, math.radians(a))
    # booster: flips, fires, legs out, touches down
    B, st = rocket(h=5.0, r=0.4, stages=1, fins=False, gridfins=True)
    S = st[0]
    legs = []
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        H = empty((math.cos(a) * 0.4, math.sin(a) * 0.4, 0.8))
        H.parent = S
        L = beam((0, 0, 0), (0, 0, -1.3), 0.08, BODYB)
        L.parent = H
        foot = box((0.28, 0.28, 0.06), (0, 0, -1.3), BODYB)
        foot.parent = H
        ax = Vector((-math.sin(a), math.cos(a), 0))
        key(H, "rotation_euler", 1, tuple(Matrix.Rotation(math.radians(-10), 3, ax).to_euler()))
        key(H, "rotation_euler", fland - 30, tuple(Matrix.Rotation(math.radians(-10), 3, ax).to_euler()))
        key(H, "rotation_euler", fland - 15, tuple(Matrix.Rotation(math.radians(35), 3, ax).to_euler()))
        legs.append(H)
    key(B, "location", 1, (0, 0, 40.0))
    key(B, "location", ftoday, (2.0, 0, 34.0))
    key(B, "rotation_euler", ftoday, (0, math.radians(-100), 0))
    key(B, "rotation_euler", fflip, (0, math.radians(-100), 0))
    key(B, "location", fflip, (1.6, 0, 28.0))
    key(B, "rotation_euler", ffire - 6, (0, 0, 0))
    key(B, "location", ffire, (0.6, 0, 18.0))
    key(B, "location", fland - 20, (0.1, 0, 2.6))
    key(B, "location", fland, (0, 0, 0.92))
    key(B, "location", N, (0, 0, 0.92))
    for o in [B] + list(B.children_recursive):
        if o.type != "EMPTY":
            show_at(o, ftoday)
    flame(S, -0.25, r=0.3, L=2.6, f0=ffire, f1=fland)
    puffs((0, 0, 0.7), fland - 12, fland + 30, every=1, m=SMK, r=(0.3, 0.6), drift=(0, 0, 0.4), spread=3.0, life=40, seed=5)
    cams = cuts([(1, (5.0, 22.0, 3.0), (0, 30, 3.0), 26, (5.0, 22.5, 1.6), (0, 30, 1.0)),
                 (ftoday, (6.0, -8.0, 32.0), (2.0, 0, 33.0), 26, (5.0, -8.0, 28.0), (1.6, 0, 28.5)),
                 (ffire - 4, (4.0, -6.0, 18.0), (0.6, 0, 20.0), 26, (4.0, -7.0, 4.0), (0.1, 0, 5.0)),
                 (fland - 26, (2.6, -4.0, 1.2), (0, 0, 1.6), 26, (2.4, -3.8, 1.2), (0, 0, 1.8)),
                 (fland + 30, (7.0, -11.0, 3.8), (0, 0, 3.2), 26, (8.0, -13.0, 4.6), (0, 0, 3.4))])
    label(cams, "THROWN AWAY", 52, ftoday - 3, bad=True)
    label(cams, "LAND AGAIN", fland + 32, N)


def hide_all(o, f):
    for x in [o] + list(o.children_recursive):
        if x.type != "EMPTY":
            hide_at(x, f)
