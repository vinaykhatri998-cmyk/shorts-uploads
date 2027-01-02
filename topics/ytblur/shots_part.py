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


LDIST = 0.45


def label(cams, text, f0, f1, bad=False, size=0.42):
    """Keyword label pinned near the top of whichever camera is live at f0."""
    cam = [c for c in cams if c[0] <= f0 <= c[1]][-1]
    dist = LDIST
    half = dist * 19.85 / cam[3]
    t = text3d(text, (0, half * 0.5, -dist), size=size * half / 3.5, m=LBAD if bad else LGOOD, rot=(0, 0, 0), extrude=0.03 * dist / 5.0)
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


# ---------------------------------------------------------------- Atal Tunnel (story style: fail first, analogy, cuts, labels)
import bmesh
from mathutils import Euler, noise as mnoise
ROCKA = mat("rock_a", "#857F76", rough=0.9, noise=("#6C665E", 6))
ROCKB = mat("rock_b2", "#6E6860", rough=0.9, noise=("#58524B", 9))
ROCKC = mat("rock_c", "#9A948A", rough=0.9, noise=("#827C72", 7))
FAULTM = mat("fault_a", "#4A433C", rough=0.95, noise=("#3A342E", 14))
SNOWA = mat("snow_a", "#F4F7FA", rough=0.55, noise=("#E1E7EE", 4))
SNOWF = mat("snowf_a", "#FFFFFF", emit=0.6)
SNOWF.shadow_method = "NONE"
SHOTC = mat("shotc_a", "#ABA8A1", rough=0.85, noise=("#9A978F", 25))
SPRAYM = mat("spray_a", "#C9C6BE", emit=0.8, alpha=0.9)
SPRAYM.shadow_method = "NONE"
GHOSTM = mat("ghost_a", "#9FBAD6", alpha=0.38, rough=0.4)
GHOSTR = mat("ghostr_a", "#9A948A", alpha=0.3, rough=0.6)
TUNG = mat("tung_a", "#FFC94A", emit=5.0)
TUNG.shadow_method = "NONE"
OLDR = mat("oldr_a", "#FF4A3A", emit=3.0)
OLDR.shadow_method = "NONE"
WATERA = mat("water_a", "#6FC3FF", emit=1.4, alpha=0.85)
WATERA.shadow_method = "NONE"
WPOOL = mat("wpool_a", "#3F86BC", rough=0.1, alpha=0.8)
GROUTM = mat("grout_a", "#E8E2D2", emit=1.5)
GROUTM.shadow_method = "NONE"
BOLTM = mat("bolt_a", "#C9CED4", rough=0.25, metal=0.9)
BOLTG = mat("boltg_a", "#FFD24A", rough=0.3, metal=0.5)
RINGG = mat("ring_a", "#FFD24A", emit=3.5, alpha=0.7)
RINGG.shadow_method = "NONE"
BISC = mat("bisc_a", "#D9A55A", rough=0.8, noise=("#C08A44", 18))
TABLE = mat("table_a", "#8A5A34", rough=0.6, noise=("#6E4626", 10))
CARS = [mat("car%d_a" % i, c, rough=0.3, metal=0.3) for i, c in enumerate(("#C8302C", "#2E5EAA", "#E8E4DA"))]
TYRE = mat("tyre_a", "#1E1F22", rough=0.7)
WIN = mat("win_a", "#24303C", rough=0.1, metal=0.5)
HEADL = mat("headl_a", "#FFF2C8", emit=8.0)
HEADL.shadow_method = "NONE"
DARKA = mat("dark_a", "#08090B", rough=1.0)
SIGNG = mat("sign_a", "#1F6B3A", rough=0.5)
WHITEA = mat("white_a", "#F2F2EE", rough=0.5)
COPPER = mat("copper_a", "#B87333", rough=0.3, metal=0.9)
DUSTA = mat("dust_a", "#8A7A62", rough=1.0, alpha=0.6)
DUSTA.shadow_method = "NONE"
TILEA = mat("tile_a", "#E6E2DA", rough=0.3, noise=("#D6D2CA", 40))


def mesh_obj(name, verts, faces, mats, mi=None, smooth=False, recalc=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for m in mats:
        me.materials.append(m)
    if mi:
        for p, k in zip(me.polygons, mi):
            p.material_index = k
    if recalc:
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
    for p in me.polygons:
        p.use_smooth = smooth
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o


CUBE_F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]


def cube_verts(c, s, r):
    R = Euler(r).to_matrix()
    out = []
    for dx in (-1, 1):
        for dy in (-1, 1):
            for dz in (-1, 1):
                out.append(tuple(Vector(c) + R @ Vector((dx * s[0] / 2, dy * s[1] / 2, dz * s[2] / 2))))
    return out


def rubble(cubes, mats, name="rubble"):
    """cubes: [(center, size, rot, mat_index)] -> ONE mesh."""
    v, f, mi = [], [], []
    for c, s, r, k in cubes:
        n0 = len(v)
        v += cube_verts(c, s, r)
        for q in CUBE_F:
            f.append(tuple(n0 + i for i in q))
            mi.append(k)
    return mesh_obj(name, v, f, mats, mi)


def rock_piece(c, s, r, m):
    o = mesh_obj("piece", [tuple(Vector(p) - Vector(c)) for p in cube_verts(c, s, r)], CUBE_F, [m])
    o.location = c
    return o


def gen_cubes(x0, x1, y0, y1, z0, z1, step=0.9, seed=1, keep=None, nm=3):
    rnd = random.Random(seed)
    out = []
    x = x0
    while x <= x1:
        y = y0
        while y <= y1:
            z = z0
            while z <= z1:
                c = (x + rnd.uniform(-0.25, 0.25) * step, y + rnd.uniform(-0.25, 0.25) * step, z + rnd.uniform(-0.25, 0.25) * step)
                s = tuple(rnd.uniform(0.85, 1.35) * step for _ in range(3))
                r = tuple(math.radians(rnd.uniform(-22, 22)) for _ in range(3))
                if keep is None or keep(c):
                    out.append((c, s, r, rnd.randrange(nm)))
                z += step
            y += step
        x += step
    return out


def in_void(c, r=2.0, zc=2.0, m=0.45, ymax=1e9, ymin=-1e9):
    x, y, z = c
    if y > ymax or y < ymin or z < -0.35:
        return False
    R = r + m
    return (abs(x) < R and z < zc) or (x * x + (z - zc) ** 2 < R * R)


def arch_shell(y0, y1, r0=1.95, r1=2.12, zc=2.0, m=SHOTC, seg=20):
    v, f = [], []
    prof = [(-r0, 0.0), (-r1, 0.0)]
    pin, pout = [(-r0, 0.0)], [(-r1, 0.0)]
    for i in range(seg + 1):
        a = math.pi - math.pi * i / seg
        pin.append((r0 * math.cos(a), zc + r0 * math.sin(a)))
        pout.append((r1 * math.cos(a), zc + r1 * math.sin(a)))
    pin.append((r0, 0.0))
    pout.append((r1, 0.0))
    n = len(pin)
    for y in (y0, y1):
        for p in pin:
            v.append((p[0], y, p[1]))
        for p in pout:
            v.append((p[0], y, p[1]))
    A, B = 0, 2 * n          # y0 ring start, y1 ring start; inner = +0, outer = +n
    for i in range(n - 1):
        f.append((A + i, A + i + 1, B + i + 1, B + i))                  # inner surface
        f.append((A + n + i, B + n + i, B + n + i + 1, A + n + i + 1))  # outer surface
        f.append((A + i, A + n + i, A + n + i + 1, A + i + 1))          # end cap y0
        f.append((B + i, B + i + 1, B + n + i + 1, B + n + i))          # end cap y1
    return mesh_obj("shell", v, f, [m], smooth=False)


def terrain(name, fn, x0, x1, y0, y1, step, snow=0.0, steep=0.7, mats=None):
    mats = mats or [ROCKA, SNOWA, GRASSR]
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    v, f, mi = [], [], []
    for j in range(ny):
        for i in range(nx):
            x, y = x0 + i * step, y0 + j * step
            v.append((x, y, fn(x, y)))
    for j in range(ny - 1):
        for i in range(nx - 1):
            a = j * nx + i
            q = (a, a + 1, a + nx + 1, a + nx)
            f.append(q)
            zs = [v[k][2] for k in q]
            dz = (max(zs) - min(zs)) / step
            mi.append(0 if dz > steep * 1.6 else (1 if sum(zs) / 4 >= snow else 2))
    o = mesh_obj(name, v, f, mats, mi, smooth=True, recalc=False)
    return o


def nz(x, y, s=0.15, a=1.0, seed=0.0):
    return a * mnoise.noise(Vector((x * s, y * s, seed)))


def car(loc, m, rotz=0.0, s=1.0, lights=True):
    C = empty(loc)
    C.rotation_euler = (0, 0, rotz)
    parts = [box((2.0 * s, 0.95 * s, 0.45 * s), (0, 0, 0.42 * s), m, bevel=0.06 * s),
             box((1.05 * s, 0.86 * s, 0.4 * s), (-0.15 * s, 0, 0.84 * s), m, bevel=0.08 * s),
             box((1.0 * s, 0.88 * s, 0.3 * s), (-0.15 * s, 0, 0.84 * s), WIN)]
    for dx in (-0.62, 0.62):
        for dy in (-0.45, 0.45):
            parts.append(cyl(0.2 * s, 0.16 * s, (dx * s, dy * s, 0.2 * s), TYRE, rot=(math.radians(90), 0, 0), verts=20))
    if lights:
        for dy in (-0.3, 0.3):
            parts.append(box((0.04, 0.2 * s, 0.1 * s), (1.0 * s, dy * s, 0.5 * s), HEADL))
    for p in parts:
        p.parent = C
    return C


def snowfall(cx, cy, cz, w, d, h, n, seed=0, life=80, drift=(0.8, 0.3)):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = cx + rnd.uniform(-w / 2, w / 2), cy + rnd.uniform(-d / 2, d / 2)
        b = ball(rnd.uniform(0.02, 0.05), (x, y, cz + h), SNOWF, seg=6)
        s0 = rnd.randint(1, life)
        key(b, "location", s0, (x, y, cz + h))
        key(b, "location", s0 + life, (x + drift[0], y + drift[1], cz))
        for fc in b.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"
            fc.modifiers.new("CYCLES")


def rod(p1, d, L, r, m):
    """Rod from p1 along unit dir d, grows with pivot scale z."""
    P = empty(p1)
    P.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    c = cyl(r, L, (0, 0, 0), m, verts=10)
    c.parent = P
    c.location = (0, 0, L / 2)
    return P


def grow(P, f0, f1):
    key(P, "scale", 1, (1, 1, 0.001))
    key(P, "scale", f0, (1, 1, 0.001))
    key(P, "scale", f1, (1, 1, 1))


def tunnel_lights(y0, y1, every=2.5, z=3.6, energy=60):
    y = y0
    while y <= y1:
        L = point_light((0, y, z), energy, (1.0, 0.88, 0.7), radius=0.3, flicker=False)
        L.data.use_shadow = False
        y += every


# ---- shot 1: snow buries the pass, the valley is cut off
def pass_z(x, y):
    if y > 3:
        z = (y - 3) * 0.75 + nz(x, y, 0.12, 2.5) + 2.5 * max(0, math.sin(x * 0.09 + 1)) * min(1, (y - 3) / 8)
    elif y < -3:
        z = -(-y - 3) * 0.5 + nz(x, y, 0.2, 0.6)
    else:
        z = 0.0
    if x > 12:
        z -= min(3.0, (x - 12) * 0.35) * (1 if abs(y) <= 3 else 0.7)
    return z


def shot_snow():
    sky_day(0.9, top="#7F9DBA", bottom="#E4EAF0")
    sun_obj().data.energy = 2.6
    terrain("pass", pass_z, -40, 45, -20, 40, 0.6, snow=-99, steep=1.2)
    rz = lambda x: pass_z(x, 0) + 0.03
    v, f = [], []
    for i in range(0, 141):
        x = -40 + i * 0.6
        v += [(x, -1.6, rz(x)), (x, 1.6, rz(x))]
        if i:
            f.append((2 * i - 2, 2 * i, 2 * i + 1, 2 * i - 1))
    mesh_obj("road", v, f, [ROAD], recalc=False)
    for x in range(-30, 12, 3):
        if -5 < x < 5:
            continue
        for yy in (-1.85, 1.85):
            box((0.1, 0.1, 0.9), (x, yy, rz(x) + 0.45), YELLOW)
            box((0.105, 0.105, 0.18), (x, yy, rz(x) + 0.75), BODYB)
    # sign
    box((0.1, 0.1, 2.2), (-3.2, 2.5, 1.1), STEELB)
    box((0.08, 2.4, 1.0), (-3.2, 2.5, 2.4), SIGNG)
    t = text3d("ROHTANG PASS", (-3.14, 2.5, 2.6), size=0.32, m=WHITEA, rot=(math.radians(90), 0, math.radians(90)))
    t2 = text3d("3978 m", (-3.14, 2.5, 2.2), size=0.26, m=WHITEA, rot=(math.radians(90), 0, math.radians(90)))
    C = car((-6.0, -0.6, 0.0), CARS[0])
    key(C, "location", 1, (-9.0, -0.6, 0.0))
    key(C, "location", 70, (-1.0, -0.6, 0.0))
    # snow piling up over the road and the car
    S = box((50, 7.0, 1.0), (-14, 0, -0.55), SNOWA, bevel=0.2)
    key(S, "location", 1, (-14, 0, -0.55))
    key(S, "location", 40, (-14, 0, -0.5))
    key(S, "location", 150, (-14, 0, 0.25))
    for k in range(5):
        box((0.3, 0.3, 1.0), (12.8, -1.6 + k * 0.8, pass_z(12.8, 0) + 0.5), WHITEA)
    box((0.2, 4.0, 0.35), (12.6, 0, pass_z(12.8, 0) + 0.85), LBAD)
    box((0.21, 4.0, 0.12), (12.6, 0, pass_z(12.8, 0) + 0.85), WHITEA)
    drift_ = ball(1.0, (10.5, 0, 0), SNOWA, seg=24)
    drift_.scale = (2.0, 4.0, 2.6)
    pop_in(drift_, 120, 14, final=(2.0, 4.0, 2.6))
    # village cut off beyond the pass
    for i, (hx, hy) in enumerate([(20, -5), (22.5, -6.5), (25, -4.5), (21, -8.5), (27, -7), (24, -9.5)]):
        z = pass_z(hx, hy)
        H = empty((hx, hy, z))
        for o in (box((1.4, 1.2, 1.0), (0, 0, 0.5), BLDG[i % 4], bevel=0.03), prism(1.6, 1.4, 0.7, (0, 0, 1.0), SNOWA)):
            o.parent = H
    snowfall(-4, 0, -0.5, 18, 10, 6, 260, seed=1)
    snowfall(18, -4, -3, 16, 12, 8, 120, seed=2)
    cams = cuts([(1, (-13.0, -9.0, 3.2), (-3.0, 3.0, 2.0), 24, (-12.0, -8.4, 3.0), (-2.5, 3.0, 2.0)),
                 (56, (3.4, -2.4, 1.1), (-1.0, -0.6, 0.6), 30, (3.2, -2.3, 1.3), (-1.0, -0.6, 0.7)),
                 (134, (29.0, -9.0, 2.5), (10.0, 0.5, 1.0), 26, (30.0, -9.5, 3.0), (10.0, 0.5, 1.0))])
    label(cams, "SNOW", 27, 54, bad=True)
    label(cams, "CUT OFF", 156, N, bad=True)


# ---- shot 2: x-ray of the mountain, the old pass road over the top vs the tunnel through the base
def mtn_z(x, y):
    return 12.0 * math.exp(-(x / 13.0) ** 2) * math.exp(-(y / 16.0) ** 2) + nz(x, y, 0.2, 1.0) * min(1.0, 0.2 + abs(x) / 10) + 0.3


def shot_mountain():
    sky_day(1.0, top="#3F78B8", bottom="#D6E4F0")
    # cut-away mountain: back half opaque, a rock section face at y = 0 shows the tunnel inside
    terrain("mtn", mtn_z, -32, 32, 0, 16, 0.5, snow=-99, steep=1.3)
    terrain("far", lambda x, y: 1 + (y - 30) * 0.45 + nz(x, y, 0.1, 3.0, 4.0), -80, 80, 30, 70, 1.0, snow=-99, steep=1.2)
    v, f = [], []
    xs = [-32 + 0.5 * i for i in range(129)]
    for i, x in enumerate(xs):
        v += [(x, 0.0, -0.5), (x, 0.0, mtn_z(x, 0.0))]
        if i:
            f.append((2 * i - 2, 2 * i, 2 * i + 1, 2 * i - 1))
    mesh_obj("section", v, f, [ROCKB], recalc=False)
    for k in range(1, 5):
        zz = k * 2.2
        pts = [(x, -0.02, min(zz, mtn_z(x, 0) - 0.1)) for x in xs if mtn_z(x, 0) > zz + 0.2]
        if len(pts) > 2:
            curve_tube([(pts[0][0], -0.02, zz), (pts[-1][0], -0.02, zz)], 0.03, ROCKA)
    box((160, 60, 0.1), (0, -30, 0.25), DIRT)
    pts = []
    for i in range(26):
        t = i / 25
        x = -18 + 36 * t
        y = 4.0 + 2.6 * math.sin(t * math.pi * 7)
        pts.append((x, y, mtn_z(x, y) + 0.2))
    curve_tube(pts, 0.16, OLDR)
    P = empty((-15.0, 0, 0.9))
    tb = cyl(0.45, 30.0, (0, 0, 0), TUNG, rot=(0, math.radians(90), 0), verts=24)
    tb.parent = P
    tb.location = (15.0, 0, 0)
    key(P, "scale", 1, (0.001, 1, 1))
    key(P, "scale", 28, (0.001, 1, 1))
    key(P, "scale", 70, (1, 1, 1))
    for xx in (-15.0, 15.0):
        box((0.6, 1.8, 1.6), (xx, 0.4, 0.9), CONCR, bevel=0.05)
    cams = cuts([(1, (0.0, -32.0, 4.0), (0.0, 0.0, 5.5), 26, (3.0, -30.5, 3.8), (1.0, 0.0, 5.2)),
                 (84, (-24.0, -14.0, 3.0), (-4.0, 2.0, 3.0), 30, (-22.0, -13.0, 2.6), (-3.0, 2.0, 2.8))])
    label(cams, "9 KM", 55, 83)
    label(cams, "UNDER, NOT OVER", 88, N)


# ---- shot 3: broken rock, crushed biscuits, the roof caves in
def shot_rock():
    sky_day(0.8)
    # cut 1 + 3 rock mass with a tunnel, seen from the front (y < 0)
    falling = []
    def keep(c):
        if in_void(c, ymax=9):
            return False
        x, y, z = c
        if abs(x) < 2.6 and 3.6 < z < 6.2 and 0.2 < y < 4.5:
            falling.append(c)
            return False
        return True
    cubes = gen_cubes(-8, 8, 0.3, 10, -1.2, 8.5, step=0.75, seed=3, keep=keep)
    rubble(cubes, [ROCKA, ROCKB, ROCKC])
    box((6, 12, 0.2), (0, 4, -0.1), DIRT)
    box((40, 30, 0.2), (0, -15, -0.6), DIRT)
    rnd = random.Random(7)
    pieces = []
    for c in falling:
        s = tuple(rnd.uniform(0.8, 1.2) * 0.75 for _ in range(3))
        r = tuple(math.radians(rnd.uniform(-22, 22)) for _ in range(3))
        o = rock_piece(c, s, r, [ROCKA, ROCKB, ROCKC][rnd.randrange(3)])
        f0 = 140 + rnd.randint(0, 14)
        key(o, "location", f0, c)
        land = (c[0] * 0.8 + rnd.uniform(-0.5, 0.5), c[1] + rnd.uniform(-0.5, 0.8), rnd.uniform(0.3, 1.2))
        key(o, "location", f0 + 12, land)
        key(o, "rotation_euler", f0, r)
        key(o, "rotation_euler", f0 + 12, tuple(a + rnd.uniform(-1.2, 1.2) for a in r))
        pieces.append(o)
    puffs((0, 1.5, 1.0), 150, N, every=2, m=DUSTA, r=(0.4, 0.9), drift=(0, -2.5, 1.0), spread=2.0, life=36, seed=4)
    # digger pushing deep
    D = empty((0, 6.0, 0))
    for o in (box((1.6, 2.2, 1.0), (0, 0, 0.7), YELLOW, bevel=0.05), box((1.0, 1.0, 0.8), (0, -0.4, 1.6), YELLOW, bevel=0.05),
              box((1.8, 2.4, 0.4), (0, 0, 0.2), BODYB), beam((0, 1.0, 1.2), (0, 2.2, 2.4), 0.25, YELLOW)):
        o.parent = D
    key(D, "location", 1, (0, -8.0, 0))
    key(D, "location", 92, (0, -3.0, 0))
    key(D, "location", 138, (0, 7.5, 0))
    tunnel_lights(0.5, 9, every=3, z=3.4, energy=40)
    point_light((0, -3, 3.5), 200, (1.0, 0.95, 0.85), radius=1.0, flicker=False)
    # cut 2: crushed biscuits on a table, far away
    BX = 60.0
    box((6, 4, 0.3), (BX, 0, -0.15), TABLE, bevel=0.04)
    rnd = random.Random(11)
    for k in range(6):
        z = 0.05 + k * 0.105
        a0 = rnd.uniform(0, 6.28)
        cutsA = sorted(rnd.uniform(0, 6.28) for _ in range(3))
        for q in range(3):
            a, b = cutsA[q], cutsA[(q + 1) % 3] + (6.28 if q == 2 else 0)
            v = [(BX, 0, z - 0.045), (BX, 0, z + 0.045)]
            ff = []
            steps = 8
            for s_ in range(steps + 1):
                t = a + (b - a) * s_ / steps
                v += [(BX + 0.55 * math.cos(t), 0.55 * math.sin(t), z - 0.045), (BX + 0.55 * math.cos(t), 0.55 * math.sin(t), z + 0.045)]
            for s_ in range(steps):
                i0 = 2 + 2 * s_
                ff += [(0, i0 + 2, i0), (1, i0 + 1, i0 + 3), (i0, i0 + 2, i0 + 3, i0 + 1)]
            ff += [(0, 2, 3, 1), (0, 1, 2 * steps + 3, 2 * steps + 2)]
            cen = Vector((BX, 0, z))
            o = mesh_obj("bisc", [tuple(Vector(p) - cen) for p in v], ff, [BISC])
            o.location = cen
            mid = (a + b) / 2
            off = Vector((math.cos(mid), math.sin(mid), 0)) * rnd.uniform(0.02, 0.06)
            o.location = cen + off
            o.rotation_euler = (rnd.uniform(-0.06, 0.06), rnd.uniform(-0.06, 0.06), rnd.uniform(-0.05, 0.05))
            if k >= 3:
                key(o, "location", 66 + (5 - k) * 3, cen + off)
                slide = Vector((math.cos(mid), math.sin(mid), 0)) * rnd.uniform(0.35, 0.7)
                key(o, "location", 80 + (5 - k) * 3, (cen.x + slide.x, cen.y + slide.y, 0.05 + rnd.uniform(0, 0.12)))
                key(o, "rotation_euler", 66 + (5 - k) * 3, tuple(o.rotation_euler))
                key(o, "rotation_euler", 80 + (5 - k) * 3, (rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.5), rnd.uniform(-1, 1)))
    F = cyl(0.15, 1.0, (BX, 0, 1.6), mat("skin_a", "#D9A07A", rough=0.6), verts=16, rot=(0, math.radians(-20), 0))
    tip = ball(0.15, (0, 0, -0.5), F.data.materials[0], seg=16)
    tip.parent = F
    key(F, "location", 50, (BX + 0.1, 0, 1.6))
    key(F, "location", 66, (BX + 0.1, 0, 1.2))
    key(F, "location", 80, (BX + 0.1, 0, 1.15))
    point_light((BX - 1, -2, 3), 300, (1.0, 0.92, 0.8), radius=1.0, flicker=False)
    cams = cuts([(1, (1.6, -3.2, 5.2), (-0.5, 1.5, 4.6), 30, (1.2, -3.0, 5.0), (-0.7, 1.5, 4.6)),
                 (38, (BX + 1.9, -2.4, 1.3), (BX, 0, 0.35), 32, (BX + 1.7, -2.2, 1.4), (BX, 0, 0.3)),
                 (92, (6.0, -10.0, 3.2), (0, 2.0, 2.6), 26, (5.5, -9.5, 3.0), (0, 2.0, 2.4))])
    label(cams, "BROKEN ROCK", 20, 37, bad=True)
    label(cams, "ROOF CAVES IN", 146, N, bad=True)


# ---- shot 4: blast a little, spray concrete, bolt it (NATM)
YF0, YF1 = 6.0, 8.6


def natm_rock(seed=5, ghost_front=False):
    """Rock around a tunnel open to y=YF1 (front slab y<2.4 kept separate)."""
    blast = []
    def keep(c):
        x, y, z = c
        if in_void(c, ymax=YF0):
            return False
        if YF0 < y <= YF1 and in_void(c, m=0.2):
            blast.append(c)
            return False
        return True
    cubes = gen_cubes(-8, 8, -0.2, 14, -1.2, 8.5, step=0.95, seed=seed, keep=keep)
    front = [c for c in cubes if c[0][1] < 2.4]
    back = [c for c in cubes if c[0][1] >= 2.4]
    Fr = rubble(front, [ROCKA, ROCKB, ROCKC], "front")
    rubble(back, [ROCKA, ROCKB, ROCKC], "back")
    G = rubble(front, [GHOSTR, GHOSTR, GHOSTR], "front_ghost")
    box((5.2, 30, 0.2), (0, 6, -0.1), DIRT)
    return Fr, G, blast


def shot_natm():
    sky_day(0.6)
    Fr, G, blast = natm_rock()
    rnd = random.Random(9)
    fb = 18
    for c in blast:
        s = tuple(rnd.uniform(0.85, 1.25) * 0.95 for _ in range(3))
        r = tuple(math.radians(rnd.uniform(-22, 22)) for _ in range(3))
        o = rock_piece(c, s, r, [ROCKA, ROCKB, ROCKC][rnd.randrange(3)])
        key(o, "location", fb, c)
        key(o, "location", fb + 10, (c[0] * 1.3, c[1] - rnd.uniform(1.5, 3.5), max(0.3, c[2] - 1.5)))
        key(o, "scale", fb + 8, (1, 1, 1))
        key(o, "scale", fb + 14, (0, 0, 0))
    fl = ball(1.6, (0, YF0 + 0.8, 2.0), FLASHR, seg=16)
    key(fl, "scale", 1, (0, 0, 0))
    key(fl, "scale", fb - 1, (0, 0, 0))
    key(fl, "scale", fb + 2, (1.2, 1.2, 1.2))
    key(fl, "scale", fb + 8, (0, 0, 0))
    puffs((0, YF0 + 0.5, 1.6), fb, 60, every=3, m=DUSTA, r=(0.3, 0.6), drift=(0, -2.2, 0.8), spread=2.0, life=30, seed=3)
    # spray robot and lining in rings along y
    shells = []
    for i in range(10):
        y0 = -0.2 + i * (YF1 - 0.4 + 0.2) / 10
        y1 = y0 + (YF1 - 0.4 + 0.2) / 10
        sh = arch_shell(y0, y1)
        shells.append(sh)
    fs0 = 86
    order = list(range(9, -1, -1))
    for n_, i in enumerate(order):
        f = fs0 + n_ * 7
        pop_in(shells[i], f, 5)
    R = empty((1.0, 4.0, 0))
    for o in (box((1.2, 2.0, 0.8), (0, 0, 0.55), YELLOW, bevel=0.05), box((1.4, 2.2, 0.3), (0, 0, 0.15), BODYB)):
        o.parent = R
    arm = empty((0, 0, 1.0))
    arm.parent = R
    a1 = beam((0, 0, 0), (-0.9, 1.6, 1.6), 0.18, YELLOW)
    a1.parent = arm
    noz = cyl(0.09, 0.4, (-0.9, 1.6, 1.6), PIPER, verts=12)
    noz.parent = arm
    key(R, "location", 80, (1.0, YF1 - 2.0, 0))
    key(R, "location", 156, (1.0, 1.0, 0))
    for n_, i in enumerate(order):
        f = fs0 + n_ * 7
        yc = -0.2 + (i + 0.5) * (YF1 - 0.2) / 10
        for k in range(5):
            a = math.radians(20 + 35 * k)
            tgt = (1.95 * math.cos(a) * (-1 if k % 2 else 1), yc, 2.0 + 1.95 * math.sin(a))
            stream([(0.1, yc - 0.6, 2.6), tgt], 2, SPRAYM, t0=f - 4 + k, every=3, travel=6, r=0.07, t1=f + 8)
    # bolts radiating into the rock at y = 1.2 (seen through the ghost front slab)
    bolts = []
    angs = [0, 25, 50, 75, 90, 105, 130, 155, 180]
    fbolt = 176
    for yb in (1.2, 3.4, 5.6):
        for j, ad in enumerate(angs):
            a = math.radians(ad)
            d = Vector((math.cos(a), 0, math.sin(a)))
            p1 = Vector((0, yb, 2.0)) + d * 2.05
            P = rod(tuple(p1), d, 2.6, 0.05, BOLTG)
            grow(P, fbolt + j * 3, fbolt + j * 3 + 10)
            pl = box((0.3, 0.3, 0.05), (0, 0, 0), BOLTM)
            pl.parent = P
            pl.location = (0, 0, 0.02)
            bolts.append(P)
        for side in (-1, 1):
            for zw in (0.7,):
                d = Vector((side, 0, 0))
                P = rod((side * 2.05, yb, zw), d, 2.6, 0.05, BOLTG)
                grow(P, fbolt + 30, fbolt + 40)
    glow_ramp(BOLTG, 226, 236, 3.0)
    # rock "holds itself": a glowing ring in the rock around the tunnel
    ring = torus(3.3, 0.09, (0, 1.2, 2.0), RINGG, rot=(math.radians(90), 0, 0))
    pop_in(ring, 262, 10)
    hide_at(Fr, 170)
    vis(G, 170, N + 5)
    tunnel_lights(0.5, 9, every=2.5, z=3.4, energy=40)
    point_light((1.0, YF0 - 1.0, 2.0), 80, (1.0, 0.85, 0.6), radius=0.5, flicker=False)
    point_light((0, -6, 3), 250, (1.0, 0.95, 0.85), radius=1.0, flicker=False)
    cams = cuts([(1, (1.3, 0.6, 1.8), (0, YF0 + 2, 2.0), 22, (1.1, 1.2, 1.8), (0, YF0 + 2, 2.0)),
                 (80, (1.3, 1.4, 1.0), (-0.8, 6.5, 3.2), 20, (1.2, 1.8, 1.0), (-0.8, 6.5, 3.2)),
                 (170, (0.0, -8.5, 2.6), (0, 1.2, 2.4), 28, (0.0, -8.0, 2.6), (0, 1.2, 2.4))])
    label(cams, "FEW METERS", 42, 79)
    label(cams, "SPRAY CONCRETE", 92, 169)
    label(cams, "STEEL BOLTS", 186, 222)
    label(cams, "PINNED TOGETHER", 230, N)


# ---- shot 5: icy water bursts in at a fault, a burst pipe, pumps and grout
def shot_water():
    sky_day(0.6)
    def keep(c):
        return not in_void(c, ymax=11.5)
    cubes = gen_cubes(-7, 7, -0.2, 14, -1.2, 7.5, step=0.95, seed=8, keep=keep)
    cubes = [(c, s, r, 3 if 6.0 < c[1] < 8.6 else k) for c, s, r, k in cubes]
    rubble(cubes, [ROCKA, ROCKB, ROCKC, FAULTM])
    box((5.2, 30, 0.2), (0, 6, -0.1), DIRT)
    arch_shell(-0.2, 5.8)
    arch_shell(8.8, 11.4)
    srcs = [(-1.6, 6.6, 3.3), (1.2, 7.2, 3.8), (-1.9, 7.8, 1.8), (1.9, 6.9, 2.4), (0.3, 8.0, 3.95), (-0.9, 6.4, 3.7), (1.7, 8.2, 3.0)]
    fburst, fstop = 50, 158
    cracks = []
    for i, (x, y, z) in enumerate(srcs):
        cr = box((0.5, 0.08, 0.08), (x * 0.98, y, z * 0.99), WATERA, rot=(0, 0, random.Random(i).uniform(0, 3)))
        vis(cr, fburst - 4, fstop)
        cracks.append(cr)
        gp = box((0.55, 0.12, 0.12), (x * 0.97, y, z * 0.985), GROUTM, rot=(0, 0, random.Random(i).uniform(0, 3)))
        pop_in(gp, fstop - 6 + i, 5)
        inward = Vector((-x, 0, 2.0 - z)).normalized()
        p0 = Vector((x, y, z))
        path = [tuple(p0), tuple(p0 + inward * 0.6 + Vector((0, -0.2, 0))), tuple(p0 + inward * 1.0 + Vector((0, -0.4, -z * 0.5))), (p0.x * 0.5, y - 0.6, 0.2)]
        stream(path, 60, WATERA, t0=fburst + i, every=1, travel=16, r=0.11, t1=fstop)
    pool = box((3.9, 12, 0.5), (0, 5.0, -0.3), WPOOL)
    key(pool, "location", 1, (0, 5.0, -0.3))
    key(pool, "location", fburst + 4, (0, 5.0, -0.3))
    key(pool, "location", 112, (0, 5.0, 0.05))
    key(pool, "location", 125, (0, 5.0, 0.05))
    key(pool, "location", 165, (0, 5.0, -0.3))
    # pumps and hoses
    for x in (-1.2, 1.2):
        P = box((0.7, 0.9, 0.6), (x, 3.2, 0.3), YELLOW, bevel=0.04)
        curve_tube([(x, 3.6, 0.4), (x * 1.1, 5.0, 0.05), (x, 6.5, 0.05)], 0.07, BODYB)
        curve_tube([(x, 2.8, 0.4), (x * 1.3, 1.0, 0.2), (x * 1.5, -2.0, 0.2)], 0.07, BODYB)
        pop_in(P, 117, 6)
    # grout machine + pipes into the cracks
    GM = box((0.8, 1.2, 0.8), (1.4, 4.6, 0.4), mat("gm_a", "#3A6EA5", rough=0.5), bevel=0.04)
    pop_in(GM, 140, 6)
    for i, (x, y, z) in enumerate(srcs[:4]):
        t = curve_tube([(1.4, 4.6, 0.8), (x * 0.6, y - 0.6, z * 0.6), (x * 0.95, y, z * 0.97)], 0.04, GROUTM)
        vis(t, 145 + i * 2, N + 5)
    # burst-pipe close-up, far away
    PX = 60.0
    box((6, 0.2, 4), (PX, 0.4, 1.0), TILEA)
    cyl(0.12, 5.0, (PX, 0, 1.4), COPPER, rot=(0, math.radians(90), 0), verts=20)
    box((0.08, 0.2, 0.05), (PX, -0.09, 1.45), DARKA)
    for k in range(6):
        a = math.radians(-60 + 24 * k)
        path = [(PX, -0.1, 1.45), (PX + 0.4 * math.sin(a) - 0.3, -0.5, 1.6 + 0.3 * math.cos(a)), (PX + 0.9 * math.sin(a) - 0.6, -0.8, 0.9)]
        stream(path, 40, WATERA, t0=60 + k, every=1, travel=12, r=0.045, t1=N)
    point_light((PX - 1, -2.5, 2.5), 250, (1.0, 0.95, 0.85), radius=1.0, flicker=False)
    tunnel_lights(0.5, 12, every=2.5, z=3.4, energy=40)
    point_light((0, -6, 3), 200, (1.0, 0.95, 0.85), radius=1.0, flicker=False)
    cams = cuts([(1, (1.1, 1.0, 1.6), (-0.2, 7.5, 2.6), 22, (1.0, 1.8, 1.6), (-0.2, 7.5, 2.6)),
                 (76, (PX + 0.9, -1.9, 1.5), (PX, -0.5, 1.35), 30, (PX + 0.8, -1.8, 1.5), (PX, -0.5, 1.35)),
                 (116, (1.5, -1.2, 2.4), (-0.3, 6.5, 2.0), 22, (1.3, -0.6, 2.2), (-0.3, 6.5, 2.2))])
    label(cams, "WATER BURST", 56, 75, bad=True)
    label(cams, "SEALED", 164, N)


# ---- shot 6: avalanches at the entrance, the snow shed, then the drive
def av_z(x, y):
    side = (y - 2.4) * 1.05 if y > 2.4 else (-(-y - 2.9) * 0.9 if y < -2.9 else 0.0)
    ridge = x * 1.4 if x > 0.3 else 0.0
    z = max(side, ridge) + nz(x, y, 0.25, 0.4) * (0 if -2.9 <= y <= 2.4 and x < 0.3 else 1)
    return z


def av_balls(n, f0, path_fn, seed, settle=None):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = rnd.uniform(-9.0, -0.8)
        s0 = f0 + rnd.randint(0, 22)
        pts = path_fn(x, rnd)
        b = ball(rnd.uniform(0.25, 0.6), pts[0], SNOWA, seg=10)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", s0 - 1, (0, 0, 0))
        key(b, "scale", s0, (1, 1, 1))
        for q, p in enumerate(pts):
            key(b, "location", s0 + q * 9, p)
        out.append(b)
    puffs(lambda f: (rnd.uniform(-9, -1), 5.5, 4.0), f0, f0 + 40, every=1, m=SMK, r=(0.5, 1.1), drift=(0, -5, 0.5), spread=2.5, life=30, seed=seed + 1)
    return out


def shot_avalanche():
    sky_day(0.7, top="#4F86C4", bottom="#D8E4F0")
    sun_obj().data.energy = 2.8
    terrain("av", av_z, -40, 20, -25, 24, 0.5, snow=-99, steep=1.1, mats=[ROCKA, SNOWA, SNOWA])
    box((40, 5.0, 0.06), (-20, -0.25, 0.02), ROAD)
    # portal headwall with the tunnel mouth
    hw = box((1.0, 6.0, 5.0), (0.3, -0.25, 2.5), CONCR, bevel=0.05)
    cutter = cyl(1.9, 3.0, (0.3, -0.25, 1.6), rot=(0, math.radians(90), 0), verts=32)
    cut(hw, cutter)
    cutter2 = box((3.0, 3.8, 1.6), (0.3, -0.25, 0.8))
    cut(hw, cutter2)
    box((6.0, 3.6, 3.4), (3.5, -0.25, 1.7), DARKA)
    for k in range(4):
        ball(0.08, (1.2 + k * 1.2, -0.25, 3.0), LAMP, seg=8)
    t = text3d("ATAL TUNNEL", (-0.25, -0.25, 4.3), size=0.5, m=YEARB, rot=(math.radians(90), 0, math.radians(-90)))
    # first avalanche buries the road and a parked car
    Cb = car((-4.5, -1.0, 0.0), CARS[2], rotz=0, lights=False)
    hide_all(Cb, 80)
    def path1(x, rnd):
        y0 = rnd.uniform(12, 16)
        return [(x, y0, av_z(x, y0) + 0.5), (x, 7.0, av_z(x, 7.0) + 0.5), (x, 2.8, 0.9), (x + rnd.uniform(-0.5, 0.5), rnd.uniform(-2.0, 1.5), rnd.uniform(0.3, 1.2))]
    b1 = av_balls(170, 16, path1, seed=1)
    for b in b1:
        hide_at(b, 80)
    pile = ball(1.0, (-4.5, -0.3, 0.0), SNOWA, seg=24)
    pile.scale = (5.0, 3.0, 1.5)
    pop_in(pile, 50, 14, final=(5.0, 3.0, 1.5))
    hide_at(pile, 80)
    # snow shed: back wall against the slope, columns on the valley side, sloping roof
    shed = []
    for xx in [-9.0 + 1.5 * k for k in range(7)]:
        c = box((0.35, 0.35, 3.0), (xx, -2.55, 1.5), CONCR, bevel=0.03)
        pop_in(c, 84 + int((xx + 9) * 1.2), 6)
    wall = box((9.6, 0.5, 3.2), (-4.5, 2.25, 1.6), CONCR, bevel=0.03)
    pop_in(wall, 82, 8)
    roof = box((9.8, 5.6, 0.4), (-4.5, -0.15, 3.25), CONCR, bevel=0.04, rot=(math.radians(-7), 0, 0))
    pop_in(roof, 98, 8)
    fill = box((9.8, 2.0, 1.2), (-4.5, 3.4, 3.2), SNOWA, rot=(math.radians(-25), 0, 0))
    pop_in(fill, 104, 8)
    def path2(x, rnd):
        y0 = rnd.uniform(12, 16)
        return [(x, y0, av_z(x, y0) + 0.5), (x, 7.0, av_z(x, 7.0) + 0.5), (x, 2.6, 3.9), (x, -2.6, 3.4), (x + rnd.uniform(-0.4, 0.4), -6.5, av_z(x, -6.5) + 0.4)]
    b2 = av_balls(170, 136, path2, seed=2)
    for b in b2:
        hide_at(b, 209)
    # the drive: headlights out of the tunnel, under the shed
    C = car((1.0, -1.2, 0.0), CARS[0], rotz=math.pi)
    for o in [C] + list(C.children_recursive):
        if o.type != "EMPTY":
            show_at(o, 209)
    key(C, "location", 209, (2.5, -1.2, 0.0))
    key(C, "location", 300, (-10.0, -1.2, 0.0))
    key(C, "location", N, (-24.0, -1.2, 0.0))
    snowfall(-6, -2, 0, 22, 14, 9, 200, seed=5)
    cams = cuts([(1, (-15.0, -12.0, 4.0), (-3.0, 3.0, 3.0), 24, (-14.0, -11.0, 3.6), (-3.0, 2.0, 2.6)),
                 (50, (-8.5, -6.5, 1.6), (-4.0, 0.0, 1.0), 28, (-8.2, -6.2, 1.8), (-4.0, 0.0, 1.0)),
                 (80, (-17.0, -11.0, 6.0), (-4.0, 1.0, 2.4), 26, (-16.0, -10.0, 5.6), (-4.0, 1.0, 2.4)),
                 (136, (-15.0, -9.0, 2.2), (-4.0, 0.0, 3.0), 26, (-14.5, -8.6, 2.4), (-4.0, 0.0, 3.0)),
                 (209, (-13.0, 0.3, 1.1), (-3.0, -1.2, 1.0), 28, (-13.5, 0.4, 1.2), (-6.0, -1.2, 0.9)),
                 (300, (-20.0, -18.0, 9.0), (-2.0, 2.0, 3.0), 28, (-26.0, -24.0, 13.0), (-2.0, 2.0, 3.0))])
    label(cams, "AVALANCHE", 22, 49, bad=True)
    label(cams, "SNOW SHED", 108, 135)
    label(cams, "SLIDES OVER", 160, 208)
    label(cams, "10 MINUTES", 262, 299)
    label(cams, "ALL YEAR", 304, N)


# ---------------------------------------------------------------- Ploughs (story style)
SOILP = mat("soil_p", "#7A5634", rough=0.95, noise=("#64452A", 9))
SOILD = mat("soild_p", "#5A3E25", rough=0.95, noise=("#4A321D", 12))
SOILW = mat("soilw_p", "#8A6440", rough=0.95, noise=("#76543A", 14))
MUDP = mat("mud_p", "#4E3A28", rough=0.6, noise=("#3E2E1F", 20))
WEEDP = mat("weed_p", "#5E9A3A", rough=0.8)
OXP = mat("ox_p", "#8A5A3A", rough=0.8, noise=("#74482C", 10))
OXD = mat("oxd_p", "#3A2A20", rough=0.8)
HORN = mat("horn_p", "#E8DDC4", rough=0.5)
WOODP = mat("wood_p", "#9B6B3D", rough=0.7, noise=("#7E5530", 12))
IRONP = mat("iron_p", "#4A4440", rough=0.7, metal=0.6, noise=("#6A4A34", 15))
STEELP = mat("steel_p", "#E4E8EC", rough=0.08, metal=1.0)
TRAC = mat("trac_p", "#2E7D32", rough=0.35, metal=0.2)
TRACY = mat("tracy_p", "#F2C230", rough=0.4)
PANP = mat("pan_p", "#2A2C30", rough=0.35, metal=0.7)
CAKE = mat("cake_p", "#E0A85A", rough=0.6, noise=("#C88A3E", 8))
SHIRT = mat("shirt_p", "#B5543C", rough=0.8)
SKIN = mat("skin_p", "#C68A60", rough=0.6)


def ground_soil(w=40, d=30, x=0, y=0):
    field(trees=180)
    box((w, d, 0.06), (x, y, 0.0), SOILP)


def weeds(xr, yr, n, seed=1, h=(0.12, 0.25)):
    rnd = random.Random(seed)
    v, f = [], []
    for i in range(n):
        x, y = rnd.uniform(*xr), rnd.uniform(*yr)
        hh = rnd.uniform(*h)
        for k in range(3):
            a = rnd.uniform(0, 6.28)
            n0 = len(v)
            v += [(x - 0.02, y, 0.03), (x + 0.02, y, 0.03), (x + math.cos(a) * hh * 0.4, y + math.sin(a) * hh * 0.4, 0.03 + hh)]
            f.append((n0, n0 + 1, n0 + 2))
    return mesh_obj("weeds", v, f, [WEEDP], recalc=False)


def ox(loc, walk=(1, 0), step=10):
    O = empty(loc)
    parts = [box((1.9, 0.85, 0.85), (0, 0, 1.15), OXP, bevel=0.12), box((0.55, 0.5, 0.55), (1.15, 0, 1.35), OXP, bevel=0.1),
             box((0.3, 0.42, 0.25), (1.45, 0, 1.22), OXD, bevel=0.06)]
    for s in (-1, 1):
        parts.append(cyl(0.05, 0.5, (1.2, s * 0.38, 1.7), HORN, rot=(s * math.radians(-60), 0, 0), verts=8, r2=0.01))
    for o in parts:
        o.parent = O
    legs = []
    for lx in (-0.7, 0.7):
        for ly in (-0.3, 0.3):
            H = empty((lx, ly, 0.8))
            H.parent = O
            L = box((0.18, 0.18, 0.8), (0, 0, -0.4), OXP, bevel=0.03)
            L.parent = H
            hf = box((0.2, 0.2, 0.08), (0, 0, -0.8), OXD)
            hf.parent = H
            legs.append((H, 1 if (lx > 0) == (ly > 0) else -1))
    f0, f1 = walk
    if f1 > f0:
        f = f0
        sgn = 1
        while f <= f1:
            for H, ph in legs:
                key(H, "rotation_euler", f, (0, math.radians(18) * sgn * ph, 0))
            sgn = -sgn
            f += step
    return O


def mould_mesh(m, L=1.0, W=0.45, H=0.5, nu=10, nv=6):
    v, f = [], []
    for i in range(nu + 1):
        u = i / nu
        for j in range(nv + 1):
            t = j / nv
            x = -u * L
            y = W * u * (0.25 + t) ** 1.3
            z = t * H * (0.6 + 0.5 * u)
            v.append((x, y, z))
    for i in range(nu):
        for j in range(nv):
            a = i * (nv + 1) + j
            f.append((a, a + nv + 1, a + nv + 2, a + 1))
    return mesh_obj("mould", v, f, [m], smooth=True, recalc=False)


def plough(m=IRONP, board=True, handles=True, beam_len=2.2):
    P = empty((0, 0, 0))
    parts = []
    sh = mesh_obj("share", [(0.35, 0, 0.0), (-0.2, 0, 0.0), (-0.2, 0.3, 0.0), (-0.2, 0, 0.12)], [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)], [m])
    parts.append(sh)
    if board:
        mb = mould_mesh(m)
        mb.location = (-0.1, 0.0, 0.0)
        parts.append(mb)
    parts.append(box((1.2, 0.06, 0.18), (-0.55, -0.02, 0.1), m))
    parts.append(beam((-0.3, 0, 0.15), (beam_len, 0, 0.9), 0.09, WOODP))
    if handles:
        for s in (-1, 1):
            parts.append(beam((-0.6, 0, 0.2), (-1.6, s * 0.3, 1.1), 0.06, WOODP))
    for o in parts:
        o.parent = P
    return P


def slices(x0, x1, y, n, fx, m=SOILW, seed=1, flip=165, wy=0.55, weedy=True):
    """Soil strips along x that flip over to +y when fx(x) frame arrives."""
    rnd = random.Random(seed)
    out = []
    dx = (x1 - x0) / n
    for i in range(n):
        x = x0 + (i + 0.5) * dx
        Pv = empty((x, y + wy / 2, 0.0))
        s = box((dx * 0.98, wy, 0.2), (0, -wy / 2, 0.1), m, bevel=0.04)
        s.parent = Pv
        if weedy:
            for k in range(3):
                c = cyl(0.03, 0.18, (rnd.uniform(-dx / 3, dx / 3), -wy / 2 + rnd.uniform(-0.15, 0.15), 0.29), WEEDP, verts=6, r2=0.0)
                c.parent = Pv
        f = fx(x)
        key(Pv, "rotation_euler", 1, (0, 0, 0))
        key(Pv, "rotation_euler", max(1, f), (0, 0, 0))
        key(Pv, "rotation_euler", f + 10, (math.radians(flip), 0, 0))
        out.append(Pv)
    return out


def grow_strip(x0, x1, y, w, f0, f1, m=SOILD, h=0.07):
    P = empty((x0, y, 0.0))
    s = box((abs(x1 - x0), w, h), ((x1 - x0) / 2, 0, h / 2), m)
    s.parent = P
    key(P, "scale", 1, (0.001, 1, 1))
    key(P, "scale", max(1, f0), (0.001, 1, 1))
    key(P, "scale", f1, (1, 1, 1))
    return P


def shot_stick():
    sky_day(1.0)
    ground_soil()
    weeds((-12, 12), (-8, 10), 500, seed=2)
    pb = person(0, 0, 0.0, s=1.6, shirt=SHIRT)
    pb.rotation_euler = (0, math.radians(35), 0)
    Sk = empty((0.75, -0.6, 0.0))
    st = cyl(0.035, 1.6, (0, 0, 0.8), WOODP, verts=10, r2=0.015)
    st.parent = Sk
    holes = []
    pokes = [20, 45, 70, 92, 112, 132, 152, 172]
    for k, f in enumerate(pokes):
        x = 0.75 + 0.35 * k
        key(Sk, "location", f - 8, (x, -0.6, 0.25))
        key(Sk, "location", f, (x, -0.6, -0.12))
        key(Sk, "location", f + 6, (x, -0.6, 0.25))
        h = cyl(0.07, 0.02, (x, -0.6, 0.035), DARKA, verts=12)
        pop_in(h, f, 3)
        puffs((x, -0.6, 0.05), f, f + 4, every=1, m=DUSTA, r=(0.03, 0.06), drift=(0, 0, 0.25), spread=0.15, life=14, seed=k)
    key(pb, "location", 1, (0, 0, 0))
    key(pb, "location", N, (2.4, 0, 0))
    cams = cuts([(1, (2.8, -3.4, 1.4), (0.8, -0.2, 0.7), 30, (3.0, -3.4, 1.4), (1.1, -0.2, 0.7)),
                 (54, (1.9, -1.6, 0.3), (1.5, -0.6, 0.05), 40, (2.6, -1.6, 0.3), (2.2, -0.6, 0.05)),
                 (130, (14.0, -16.0, 9.0), (2.0, 2.0, 0.0), 30, (15.0, -17.0, 10.0), (2.0, 2.0, 0.0))])
    label(cams, "ONE HOLE", 104, 129, bad=True)
    label(cams, "TOO SLOW", 140, N, bad=True)


def shot_ard():
    sky_day(1.0)
    ground_soil()
    weeds((-12, 12), (-6, 10), 700, seed=3)
    X0, X1 = -6.0, 6.0
    O = ox((X0 + 2.6, 0, 0), walk=(1, N))
    key(O, "location", 1, (X0 + 2.6, 0, 0))
    key(O, "location", N, (X1 + 2.6, 0, 0))
    A = empty((X0, 0, 0))
    sh = cyl(0.05, 0.6, (0.15, 0, 0.05), WOODP, rot=(0, math.radians(70), 0), verts=8, r2=0.01)
    sh.parent = A
    bm = beam((0, 0, 0.15), (2.0, 0, 1.0), 0.09, WOODP)
    bm.parent = A
    hd = beam((0, 0, 0.15), (-0.7, 0, 1.0), 0.06, WOODP)
    hd.parent = A
    key(A, "location", 1, (X0, 0, 0))
    key(A, "location", N, (X1, 0, 0))
    for fc in O.animation_data.action.fcurves:
        if fc.data_path == "location":
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"
    linear(A)
    grow_strip(X0, X1, 0, 0.12, 1, N, m=SOILD, h=0.07)
    puffs(lambda f: (X0 + (X1 - X0) * f / N + 0.2, 0, 0.05), 1, N, every=2, m=DUSTA, r=(0.04, 0.09), drift=(-0.3, 0, 0.2), spread=0.15, life=16, seed=4)
    pf = lambda f: X0 + (X1 - X0) * f / N
    cams = cuts([(1, (pf(30) + 3.5, -5.0, 1.8), (pf(30), 0, 0.8), 30, (pf(90) + 3.5, -5.0, 1.8), (pf(90), 0, 0.8)),
                 (94, (pf(94) - 0.6, -1.4, 0.35), (pf(94) + 0.3, 0, 0.05), 35, (pf(165) - 0.6, -1.4, 0.35), (pf(165) + 0.3, 0, 0.05)),
                 (166, (pf(100) - 1.6, -0.9, 0.3), (pf(100) + 0.6, 0.1, 0.05), 32, (pf(100) - 1.3, -0.9, 0.32), (pf(100) + 0.8, 0.1, 0.05))])
    label(cams, "JUST A SCRATCH", 118, 165, bad=True)
    label(cams, "WEEDS STAY", 178, N, bad=True)


def shot_mould():
    sky_day(1.0)
    ground_soil()
    weeds((-12, 12), (0.6, 10), 500, seed=5)
    weeds((-12, 12), (-10, -0.4), 300, seed=6)
    X0, X1 = -5.0, 5.0
    P = plough(IRONP)
    pf = lambda f: X0 + (X1 - X0) * f / N
    key(P, "location", 1, (pf(1), 0, 0))
    key(P, "location", N, (pf(N), 0, 0))
    linear(P)
    frame_at = lambda x: int((x - X0) / (X1 - X0) * N) + 2
    slices(X0, X1, -0.05, 26, frame_at, seed=2)
    grow_strip(X0, X1, -0.3, 0.5, 1, N, m=SOILD, h=0.04)
    # pan + pancake + spatula, far away
    BX = 60.0
    box((4, 3, 0.3), (BX, 0, -0.15), mat("counter_p", "#D8D2C8", rough=0.4))
    cyl(0.9, 0.12, (BX, 0, 0.06), PANP, verts=40)
    beam((BX + 0.9, 0, 0.1), (BX + 2.0, 0, 0.2), 0.12, PANP)
    pk = empty((BX, 0, 0.16))
    c = cyl(0.62, 0.07, (0, 0, 0), CAKE, verts=32)
    c.parent = pk
    sp = empty((BX - 1.8, 0, 0.14))
    blade = box((0.6, 0.5, 0.02), (0.3, 0, 0), STEELP)
    blade.parent = sp
    hdl = beam((-0.0, 0, 0.0), (-1.0, 0, 0.3), 0.07, mat("hdl_p", "#222222"))
    hdl.parent = sp
    fsp = 100
    key(sp, "location", 88, (BX - 1.8, 0, 0.14))
    key(sp, "location", fsp, (BX - 0.6, 0, 0.13))
    key(sp, "location", fsp + 12, (BX - 0.4, 0, 0.6))
    key(sp, "rotation_euler", fsp, (0, 0, 0))
    key(sp, "rotation_euler", fsp + 12, (0, math.radians(-30), 0))
    key(pk, "location", fsp, (BX, 0, 0.16))
    key(pk, "location", fsp + 10, (BX + 0.1, 0, 0.9))
    key(pk, "location", fsp + 22, (BX + 0.15, 0, 0.16))
    key(pk, "rotation_euler", fsp, (0, 0, 0))
    key(pk, "rotation_euler", fsp + 22, (0, math.radians(180), 0))
    cams = cuts([(1, (pf(20) + 2.6, -2.6, 1.2), (pf(20), 0.1, 0.3), 30, (pf(85) + 2.6, -2.6, 1.2), (pf(85), 0.1, 0.3)),
                 (88, (BX + 1.4, -2.6, 1.6), (BX, 0, 0.3), 32, (BX + 1.3, -2.5, 1.6), (BX, 0, 0.35)),
                 (150, (pf(170) - 2.2, 2.6, 0.9), (pf(170), 0.2, 0.15), 30, (pf(240) - 2.2, 2.6, 0.9), (pf(240), 0.2, 0.15))])
    label(cams, "MOULDBOARD", 62, 87)
    label(cams, "LIKE A SPATULA", 110, 149)
    label(cams, "WEEDS BURIED", 208, N)


def shot_steel():
    sky_day(1.0)
    ground_soil()
    weeds((-12, 12), (0.6, 10), 400, seed=7)
    # iron plough clogging and stopping
    P = plough(IRONP)
    key(P, "location", 1, (-6.0, 0, 0))
    key(P, "location", 60, (-4.0, 0, 0))
    key(P, "location", 110, (-3.4, 0, 0))
    hide_all(P, 138)
    rnd = random.Random(3)
    for i in range(36):
        f = 20 + i * 2
        b = ball(rnd.uniform(0.06, 0.13), (rnd.uniform(-0.9, -0.1), rnd.uniform(0.05, 0.4), rnd.uniform(0.05, 0.45)), MUDP, seg=10)
        b.parent = P
        pop_in(b, f, 4)
    slices(-6.0, -3.4, -0.05, 7, lambda x: int((x + 6.0) / 2.6 * 100) + 2, m=MUDP, seed=3, flip=60)
    yr = text3d("1837", (0, 0, 0), size=0.5, m=YEARB, rot=(math.radians(90), 0, 0))
    # steel plough sliding through
    S = plough(STEELP)
    X0, X1, fs0 = 2.0, 12.0, 140
    key(S, "location", 1, (X0, 0, 0))
    key(S, "location", fs0, (X0, 0, 0))
    key(S, "location", N, (X1, 0, 0))
    linear(S)
    for o in [S] + list(S.children_recursive):
        if o.type != "EMPTY":
            show_at(o, fs0)
    fx = lambda x: fs0 + int((x - X0) / (X1 - X0) * (N - fs0)) + 2
    slices(X0, X1, -0.05, 24, fx, m=SOILW, seed=4)
    grow_strip(X0, X1, -0.3, 0.5, fs0, N, m=SOILD, h=0.04)
    cams = cuts([(1, (-2.6, -2.4, 0.9), (-4.4, 0.1, 0.3), 32, (-2.4, -2.2, 0.8), (-3.6, 0.1, 0.25)),
                 (130, (0.0, -3.0, 0.4), (0.0, 0.0, 0.4), 30, (0.0, -2.8, 0.4), (0.0, 0.0, 0.4)),
                 (156, (X0 + 2.6, -2.2, 0.9), (X0 + 0.8, 0.1, 0.25), 32, (X0 + 6.5, -2.2, 0.9), (X0 + 4.8, 0.1, 0.25)),
                 (250, (X0 + 8.5, -1.1, 0.5), (X0 + 7.0, 0.2, 0.2), 32, (X0 + 9.0, -1.1, 0.5), (X0 + 7.6, 0.2, 0.2))])
    yr.parent = cams[1][2]
    yr.location = (0, 0, -4)
    yr.rotation_euler = (0, 0, 0)
    pop_in(yr, 136, 6)
    label(cams, "CLOGGED", 88, 129, bad=True)
    label(cams, "POLISHED STEEL", 211, 249)
    label(cams, "SLIDES OFF", 262, N)


def tractor(m=TRAC):
    T = empty((0, 0, 0))
    parts = [box((2.2, 1.0, 0.8), (0.5, 0, 1.0), m, bevel=0.08), box((1.1, 1.2, 0.3), (-0.4, 0, 0.75), m, bevel=0.05),
             box((1.0, 1.1, 1.0), (-0.5, 0, 1.75), WIN, bevel=0.04), box((1.15, 1.25, 0.08), (-0.5, 0, 2.28), m),
             cyl(0.06, 0.8, (1.2, 0.35, 1.7), BODYB, verts=10)]
    for s in (-1, 1):
        parts.append(cyl(0.85, 0.5, (-0.6, s * 0.85, 0.85), TYRE, rot=(math.radians(90), 0, 0), verts=32))
        parts.append(cyl(0.45, 0.42, (-0.6, s * 1.11, 0.85), TRACY, rot=(math.radians(90), 0, 0), verts=24))
        parts.append(cyl(0.45, 0.3, (1.3, s * 0.6, 0.45), TYRE, rot=(math.radians(90), 0, 0), verts=24))
        parts.append(cyl(0.22, 0.32, (1.3, s * 0.62, 0.45), TRACY, rot=(math.radians(90), 0, 0), verts=16))
    for k in range(5):
        y = -1.1 + k * 0.55
        b = mould_mesh(STEELP, L=0.7, W=0.3, H=0.35)
        b.location = (-2.4 - k * 0.25, y, 0.0)
        parts.append(b)
        parts.append(beam((-2.2 - k * 0.25, y, 0.15), (-2.2 - k * 0.25, y, 0.6), 0.07, TRACY))
    parts.append(beam((-1.4, 0, 0.6), (-3.6, 0, 0.6), 0.12, TRACY))
    parts.append(beam((-3.4, -1.3, 0.6), (-2.2, 1.3, 0.6), 0.1, TRACY))
    for o in parts:
        o.parent = T
    return T


def shot_tractor():
    sky_day(1.0)
    ground_soil(w=60, d=40)
    weeds((-25, 25), (-15, 15), 900, seed=9)
    O = ox((-20, -4, 0))
    hd = [c for c in O.children if c.type == "MESH"]
    key(O, "rotation_euler", 1, (0, 0, 0))
    key(O, "rotation_euler", 40, (0, math.radians(6), 0))
    # tractor pulls 5 furrows at once
    T = tractor()
    X0, X1 = -10.0, 14.0
    key(T, "location", 60, (X0, 0, 0))
    key(T, "location", 226, (X1, 0, 0))
    linear(T)
    for k in range(5):
        grow_strip(X0 - 2.6, X1 - 2.6, -1.1 + k * 0.55 + 0.15, 0.42, 60, 226, m=SOILD if k % 2 else SOILW, h=0.08)
    puffs(lambda f: (X0 + (X1 - X0) * max(0, min(1, (f - 60) / 166)) - 3.0, 0, 0.1), 70, 226, every=2, m=DUSTA, r=(0.08, 0.2), drift=(-0.6, 0, 0.4), spread=0.8, life=20, seed=5)
    # time-lapse: the rest of the field turns striped
    for i in range(14):
        y = 2.0 + i * 1.1
        for sgn in (1, -1):
            yy = y * sgn if sgn > 0 else -y - 0.4
            grow_strip(-25, 25, yy, 1.0, 145 + i * 4 + (0 if sgn > 0 else 2), 160 + i * 4, m=SOILD if i % 2 else SOILW, h=0.07)
    s = sun_obj()
    key(s, "rotation_euler", 140, (math.radians(45), 0, math.radians(-35)))
    key(s, "rotation_euler", 226, (math.radians(75), 0, math.radians(-80)))
    tf = lambda f: X0 + (X1 - X0) * (f - 60) / 166
    cams = cuts([(1, (-17.0, -7.5, 1.6), (-20.0, -4.0, 1.2), 32, (-17.4, -7.3, 1.5), (-20.0, -4.0, 1.1)),
                 (66, (tf(70) + 4.0, -4.5, 1.8), (tf(70), 0, 0.8), 28, (tf(140) + 4.0, -4.5, 1.8), (tf(140), 0, 0.8)),
                 (141, (0.0, -30.0, 26.0), (0.0, 2.0, 0.0), 30, (0.0, -32.0, 28.0), (0.0, 2.0, 0.0)),
                 (226, (X1 + 5.0, -6.0, 1.4), (X1 - 2.0, 0, 1.0), 28, (X1 + 6.0, -7.0, 1.6), (X1 - 2.0, 0, 1.0))])
    label(cams, "TIRED", 48, 65, bad=True)
    label(cams, "MANY BLADES", 108, 140)
    label(cams, "WHOLE FIELD", 166, 196)
    label(cams, "ONE DAY", 198, 225)


# ---------------------------------------------------------------- Akashi Kaikyo (story style)
TOWK = mat("tow_k", "#B9C9C0", rough=0.45, metal=0.3)
TOWD = mat("towd_k", "#8FA39A", rough=0.5, metal=0.3)
CABK = mat("cab_k", "#D8DDE0", rough=0.3, metal=0.8)
SEAK = flowing("sea_k", "#24597A", "#3F7FA6", scale=1.6, speed=(0.6, 0.4, 0))
UWAT = mat("uwat_k", "#2F7FA8", alpha=0.28, rough=0.1)
SEABK = mat("seab_k", "#8A7A5E", rough=0.95, noise=("#6E604A", 10))
CURR = mat("curr_k", "#BFF3FF", emit=2.0, alpha=0.8)
CURR.shadow_method = "NONE"
CONCK = mat("conc_k", "#A9A69F", rough=0.85, noise=("#9A978F", 20))
HONEY = mat("honey_k", "#E8A21C", rough=0.15, alpha=0.9, emit=0.3)
GLASSK = mat("glass_k", "#D8F0FF", alpha=0.2, rough=0.05)
WINDK = mat("wind_k", "#DFF6FF", emit=1.8, alpha=0.8)
WINDK.shadow_method = "NONE"
LANDK = mat("land_k", "#6E8A4E", rough=0.95, noise=("#5A7640", 5))
CHAIRK = mat("chair_k", "#9B6B3D", rough=0.6, noise=("#7E5530", 12))
ROPEK = mat("rope_k", "#D8C08A", rough=0.9)
USURF = mat("usurf_k", "#6FB4DA", alpha=0.55, rough=0.1)
USURF.shadow_method = "NONE"
GHOSTK = mat("ghost_k", "#B9C9C0", alpha=0.25, rough=0.4)
MASSK = mat("mass_k", "#F2C230", rough=0.4, metal=0.3)
FENCE = mat("fence_k", "#C9A57A", rough=0.8, noise=("#B08A5A", 14))

SP = 16.0        # main span
TH = 6.5         # tower height
DZ = 1.7         # deck level


def cabz(x, half=SP / 2, side=7.0):
    low = DZ + 0.25
    u = abs(x) / half
    if u <= 1:
        return low + (TH - 0.2 - low) * u * u
    d = (abs(x) - half) / side
    return (TH - 0.2) - (TH - 0.2 - DZ) * min(1, d) ** 0.9


def k_tower(x, ghost=False):
    T = empty((x, 0, 0))
    m = GHOSTK if ghost else TOWK
    parts = []
    for y in (-0.7, 0.7):
        z = 0.0
        for w, h in ((0.5, 2.0), (0.44, 2.0), (0.38, 1.6), (0.33, 0.9)):
            parts.append(box((w, w * 1.15, h), (0, y, z + h / 2), m, bevel=0.03))
            z += h
    for z in (2.0, 4.0, 5.6, 6.4):
        parts.append(box((0.3, 1.4, 0.28), (0, 0, z), m, bevel=0.02))
    parts.append(box((2.2, 3.2, 0.8), (0, 0, -0.2), CONCK, bevel=0.06))
    for p in parts:
        p.parent = T
    return T


def k_cables(x_tow=SP / 2, side=7.0, susp=True):
    out = []
    for y in (-0.7, 0.7):
        xs = [-x_tow - side + i * 0.5 for i in range(int((2 * x_tow + 2 * side) / 0.5) + 1)]
        out.append(curve_tube([(x, y, cabz(x, x_tow, side)) for x in xs], 0.05, CABK))
        if susp:
            x = -x_tow - side + 0.4
            while x < x_tow + side - 0.4:
                h = cabz(x, x_tow, side) - DZ
                if h > 0.08 and abs(abs(x) - x_tow) > 0.2:
                    out.append(box((0.015, 0.015, h), (x, y, DZ + h / 2), CABK))
                x += 0.4
    return out


def truss_deck(x0, x1, y0=-0.75, y1=0.75, z=DZ, h=0.5, step=0.5, m=TOWD):
    out = []
    L = x1 - x0
    for y in (y0, y1):
        out.append(box((L, 0.06, 0.06), ((x0 + x1) / 2, y, z), m))
        out.append(box((L, 0.06, 0.06), ((x0 + x1) / 2, y, z - h), m))
        x = x0
        k = 0
        while x < x1 - 1e-6:
            out.append(beam((x, y, z - h), (x + step, y, z), 0.035, m) if k % 2 == 0 else beam((x, y, z), (x + step, y, z - h), 0.035, m))
            out.append(box((0.04, 0.04, h), (x, y, z - h / 2), m))
            x += step
            k += 1
    out.append(box((L, y1 - y0 + 0.1, 0.05), ((x0 + x1) / 2, 0, z + 0.03), ROAD))
    out.append(box((L, 0.04, 0.3), ((x0 + x1) / 2, 0, z - h - 0.15), m))
    return out


def k_coasts():
    def hz(x, y):
        a = abs(x)
        land = min(1.0, max(0.0, (a - SP / 2 - 5.0) / 3.0))
        n = nz(x, y, 0.12, 1.6, 2.0) + nz(x, y, 0.4, 0.3, 6.0)
        return land * (2.2 + n) - (1 - land) * 0.6
    terrain("coast", hz, -40, 40, -25, 30, 0.4, snow=99, steep=0.9, mats=[ROCKA, LANDK, LANDK])
    box((160, 160, 0.02), (0, 20, 0.0), SEAK)
    for s in (-1, 1):
        box((1.6, 2.2, 1.4), (s * (SP / 2 + 7.2), 0, DZ - 0.6), CONCK, bevel=0.05)


def full_bridge(deck=True):
    k_coasts()
    T = [k_tower(-SP / 2), k_tower(SP / 2)]
    C = k_cables()
    D = truss_deck(-SP / 2 - 7, SP / 2 + 7) if deck else []
    return T, C, D


def chair(x, rotz=0.0):
    C = empty((x, 0, 0))
    C.rotation_euler = (0, 0, rotz)
    parts = [box((0.5, 0.5, 0.05), (0, 0, 0.48), CHAIRK, bevel=0.01), box((0.05, 0.5, 0.55), (-0.23, 0, 0.78), CHAIRK, bevel=0.01)]
    for dx in (-0.22, 0.22):
        for dy in (-0.22, 0.22):
            parts.append(box((0.04, 0.04, 0.48), (dx, dy, 0.24), CHAIRK))
    for p in parts:
        p.parent = C
    return C


def shot_rope():
    sky_day(1.0)
    box((12, 12, 0.05), (0, 0, -0.025), mat("floor_k", "#C9B28E", rough=0.5, noise=("#B89F7A", 30)))
    box((12, 0.1, 5), (0, 3.0, 2.5), mat("wallk", "#E8E2D6", rough=0.8))
    chair(-1.1, math.pi)
    chair(1.1)
    nb = 34
    fpush = 112
    for i in range(nb):
        t = i / (nb - 1)
        x = -1.1 + 2.2 * t
        sag = 0.35 * (1 - (2 * t - 1) ** 2)
        z0 = 0.98 - sag
        b = ball(0.028, (x, 0, z0), ROPEK, seg=10)
        for f in range(1, 240, 3):
            if f < fpush:
                dy, dz = 0.0, 0.0
            else:
                tt = (f - fpush) / 30.0
                amp = 0.28 * math.exp(-tt * 0.25) * math.sin(math.pi * t)
                dy = amp * math.sin(tt * 2 * math.pi * 0.9)
                dz = abs(dy) * 0.25
            key(b, "location", f, (x, dy, z0 + dz))
    Fg = cyl(0.06, 0.4, (0.0, -0.6, 0.7), SKIN, rot=(math.radians(90), 0, 0), verts=12)
    key(Fg, "location", 96, (0.0, -0.8, 0.68))
    key(Fg, "location", fpush, (0.0, -0.2, 0.68))
    key(Fg, "location", fpush + 10, (0.0, -0.9, 0.68))
    # the real thing, far away
    BX = 200.0
    root = empty((BX, 0, 0))
    objs_before = set(bpy.data.objects)
    T, C, D = full_bridge()
    for o in set(bpy.data.objects) - objs_before - {root}:
        if o.parent is None:
            o.parent = root
    root.location = (BX, 0, 0)
    sea_root = root
    cams = cuts([(1, (2.4, -3.2, 1.5), (0, 0, 0.75), 30, (2.2, -3.0, 1.4), (0, 0, 0.75)),
                 (62, (0.4, -1.5, 0.75), (0, 0, 0.68), 32, (0.5, -1.6, 0.8), (0, 0, 0.68)),
                 (137, (BX - 4.0, -26.0, 8.0), (BX, 0, 3.0), 28, (BX + 2.0, -25.0, 7.0), (BX, 0, 3.0)),
                 (237, (BX + SP / 2 + 3.0, -5.0, 1.2), (BX + SP / 2 - 1.0, 0, 3.8), 26, (BX + SP / 2 + 2.6, -4.6, 1.3), (BX + SP / 2 - 1.0, 0, 4.0))])
    label(cams, "SAGS", 64, 100, bad=True)
    label(cams, "SWINGS", 120, 136, bad=True)
    label(cams, "2 KM", 168, 236)
    label(cams, "AKASHI KAIKYO", 262, N)


def shot_caisson():
    sky_day(1.2, top="#1F5F86", bottom="#3F86B0")
    sun_obj().data.energy = 4.5
    box((80, 60, 0.6), (0, 0, -6.3), SEABK)
    box((80, 60, 0.02), (0, 0, 0.0), USURF)
    for i in range(30):
        r = random.Random(i)
        ball(r.uniform(0.3, 0.9), (r.uniform(-14, 14), r.uniform(-4, 12), -6.0), ROCKB, seg=8, squash=0.5)
    for k in range(10):
        z = -0.6 - k * 0.55
        stream([(-14, 0.5 + (k % 3) * 0.6, z), (14, 0.5 + (k % 3) * 0.6, z + 0.1)], 40, CURR, t0=1 + k * 2, every=10, travel=40, r=0.05)
    # failure: concrete poured into the current is swept away
    rnd = random.Random(2)
    for i in range(70):
        f = 150 + i
        x0 = 0.0
        b = ball(rnd.uniform(0.06, 0.12), (x0, 1.0, 0.3), CONCK, seg=8)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f - 1, (0, 0, 0))
        key(b, "scale", f, (1, 1, 1))
        key(b, "location", f, (x0, 1.0, 0.0))
        key(b, "location", f + 12, (x0 + 1.0, 1.0 + rnd.uniform(-0.4, 0.4), -1.8))
        key(b, "location", f + 30, (x0 + rnd.uniform(4, 8), 1.0 + rnd.uniform(-1.5, 1.5), rnd.uniform(-4.5, -2.5)))
        key(b, "scale", f + 28, (1, 1, 1))
        key(b, "scale", f + 32, (0, 0, 0))
    pipe = cyl(0.12, 3.0, (0, 1.0, 1.4), PIPER, verts=12)
    vis(pipe, 140, 200)
    # steel caisson lowered, then filled
    Cs = empty((0, 1.5, 6.0))
    outer = cyl(2.2, 4.0, (0, 0, 2.0), STEELB, verts=48)
    inner = cyl(1.95, 4.4, (0, 0, 2.2), verts=48)
    cut(outer, inner)
    win = box((2.4, 2.6, 4.6), (0, -2.0, 2.0))
    cut(outer, win)
    outer.parent = Cs
    win.parent = Cs
    inner.parent = Cs
    key(Cs, "location", 1, (0, 1.5, 8.0))
    key(Cs, "location", 205, (0, 1.5, 3.0))
    key(Cs, "location", 262, (0, 1.5, -6.0))
    fill = empty((0, 1.5, -6.0))
    fc = cyl(1.94, 3.9, (0, 0, 1.95), CONCK, verts=48)
    fc.parent = fill
    key(fill, "scale", 1, (1, 1, 0.001))
    key(fill, "scale", 300, (1, 1, 0.001))
    key(fill, "scale", 380, (1, 1, 1))
    tr = cyl(0.12, 6.0, (0, 1.5, -1.0), PIPER, verts=12)
    vis(tr, 296, 384)
    # honey poured into a glass of water, far away
    HX = 80.0
    box((4, 3, 0.2), (HX, 0, -0.1), mat("counter_k", "#D8D2C8", rough=0.4))
    g = cyl(0.55, 1.4, (HX, 0, 0.7), GLASSK, verts=40)
    cyl(0.52, 1.0, (HX, 0, 0.5), UWAT, verts=40)
    hs = empty((HX, 0, 2.2))
    hcol = cyl(0.05, 2.0, (0, 0, -1.0), HONEY, verts=12)
    hcol.parent = hs
    key(hs, "scale", 1, (1, 1, 0.001))
    key(hs, "scale", 386, (1, 1, 0.001))
    key(hs, "scale", 398, (1, 1, 0.82))
    blob = ball(0.25, (HX, 0, 0.12), HONEY, seg=20, squash=0.5)
    pop_in(blob, 396, 20, final=(1.3, 1.3, 0.65))
    cams = cuts([(1, (0, -12.0, -2.6), (0, 2.0, -3.0), 28, (1.0, -12.0, -2.6), (0, 2.0, -3.0)),
                 (125, (2.5, -7.0, -2.0), (0.6, 1.0, -2.6), 30, (3.0, -7.0, -2.1), (1.5, 1.0, -2.8)),
                 (199, (0, -13.0, -0.5), (0, 1.5, -1.5), 28, (0, -13.5, -1.0), (0, 1.5, -2.5)),
                 (297, (2.6, -5.0, -0.4), (0, 1.5, -4.2), 28, (2.4, -4.6, -0.4), (0, 1.5, -3.8)),
                 (384, (HX + 1.4, -2.6, 1.2), (HX, 0, 0.7), 32, (HX + 1.3, -2.5, 1.1), (HX, 0, 0.6))])
    label(cams, "STRONG CURRENT", 64, 124, bad=True)
    label(cams, "WASHES AWAY", 174, 198, bad=True)
    label(cams, "STEEL CAN", 240, 296)
    label(cams, "STAYS TOGETHER", 336, 383)
    label(cams, "LIKE HONEY", 394, N)


def wind_streams(f0, f1, x0=-6, x1=6, z=(0.6, 2.6), through=None, seed=1, n=26):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1)
        zz = rnd.uniform(*z)
        if through is None:
            path = [(x, -8, zz), (x, -1.2, zz), (x, 0, zz + (0.9 if zz > 1.5 else -0.9)), (x, 8, zz + (1.4 if zz > 1.5 else -1.4))]
        else:
            path = [(x, -8, zz), (x, 8, zz + rnd.uniform(-0.15, 0.15))]
        stream(path, 30, WINDK, t0=f0 + rnd.randint(0, 10), every=8, travel=26, r=0.045, t1=f1)


def shot_wind():
    sky_day(0.8, top="#5A7088", bottom="#B8C4CE")
    box((80, 80, 0.02), (0, 0, -0.6), SEAK)
    # cut 1: a solid deck twisting
    S = empty((0, 0, 1.6))
    sd = box((12, 2.0, 0.3), (0, 0, 0), TOWK, bevel=0.03)
    sd.parent = S
    for f in range(1, 130, 4):
        amp = min(14, 1 + f * 0.12)
        key(S, "rotation_euler", f, (math.radians(amp * math.sin(f * 0.35)), 0, 0))
    hide_at(sd, 129)
    wind_streams(1, 128, seed=1)
    # cut 2: open truss deck at the same place, wind passes through
    TD = truss_deck(-6, 6, z=1.85, h=0.55)
    for o in TD:
        show_at(o, 129)
    wind_streams(129, 198, through=True, seed=2, z=(1.35, 1.8))
    # cut 3: solid fence vs slatted fence, far away
    FX = 60.0
    box((14, 8, 0.05), (FX, 0, 0), GRASSR)
    FS = empty((FX - 2.0, 0.0, 0.0))
    fb = box((2.6, 0.08, 1.4), (0, 0, 0.7), FENCE, bevel=0.01)
    fb.parent = FS
    key(FS, "rotation_euler", 200, (0, 0, 0))
    key(FS, "rotation_euler", 212, (math.radians(-12), 0, 0))
    key(FS, "rotation_euler", 228, (math.radians(-88), 0, 0))
    for k in range(9):
        box((0.18, 0.08, 1.4), (FX + 0.8 + k * 0.3, 0, 0.7), FENCE, bevel=0.01)
    box((2.8, 0.06, 0.1), (FX + 2.0, -0.07, 1.1), FENCE)
    box((2.8, 0.06, 0.1), (FX + 2.0, -0.07, 0.3), FENCE)
    rnd = random.Random(5)
    for i in range(16):
        x = FX + rnd.uniform(0.7, 3.4)
        z = rnd.uniform(0.2, 1.3)
        stream([(x, 4, z), (x, -4, z)], 20, WINDK, t0=200 + rnd.randint(0, 8), every=8, travel=22, r=0.035)
    cams = cuts([(1, (8.0, -7.0, 3.0), (0, 0, 1.6), 30, (7.5, -6.6, 2.8), (0, 0, 1.6)),
                 (60, (2.2, -3.0, 2.2), (0, 0, 1.6), 30, (2.0, -2.8, 2.0), (0, 0, 1.6)),
                 (129, (3.6, -4.2, 1.7), (0, 0, 1.5), 28, (3.2, -4.0, 1.6), (0, 0, 1.5)),
                 (198, (FX + 1.0, 6.0, 1.6), (FX + 1.0, 0, 0.7), 30, (FX + 1.0, 5.6, 1.5), (FX + 1.0, 0, 0.7))])
    label(cams, "TWIST", 31, 59, bad=True)
    label(cams, "SHAKES APART", 98, 128, bad=True)
    label(cams, "OPEN TRUSS", 176, 197)
    label(cams, "WIND PASSES", 240, N)


def shot_tower():
    sky_day(0.9, top="#5A7EA8", bottom="#D0DCE6")
    box((80, 80, 0.02), (0, 0, 0.0), SEAK)
    T = k_tower(0.0)
    G = k_tower(0.0, ghost=True)
    P = empty((0, 0, 5.8))
    P.parent = G
    P.location = (0, 0, 5.8)
    rodp = box((0.03, 0.03, 1.6), (0, 0, -0.8), STEELB)
    rodp.parent = P
    ms = box((0.5, 0.9, 0.5), (0, 0, -1.8), MASSK, bevel=0.04)
    ms.parent = P
    def amp(f):
        if f < 60:
            return 3.0
        return max(0.0, 3.0 * (1 - (f - 60) / 110))
    for f in range(1, N + 1, 3):
        a = amp(f) * math.sin(f * 2 * math.pi / 30)
        for o in (T, G):
            key(o, "rotation_euler", f, (0, math.radians(a), 0))
        key(P, "rotation_euler", f, (0, math.radians(-a * 6 if f >= 54 else 0), 0))
    hide_all(T, 54)
    hide_all(G, 1)
    for o in [G] + list(G.children_recursive):
        if o.type != "EMPTY":
            vis(o, 54, 131)
    cams = cuts([(1, (6.0, -9.0, 4.0), (0, 0, 3.6), 28, (6.4, -9.4, 4.2), (0, 0, 3.6)),
                 (54, (2.6, -4.6, 4.6), (0, 0, 4.6), 30, (2.4, -4.4, 4.5), (0, 0, 4.5)),
                 (131, (-5.0, -10.0, 2.0), (0, 0, 3.6), 28, (-5.4, -10.4, 2.1), (0, 0, 3.6))])
    label(cams, "SWAYS", 28, 53, bad=True)
    label(cams, "PENDULUM", 72, 130)
    label(cams, "CANCELLED", 150, N)


def shot_quake():
    sky_day(0.9)
    k_coasts()
    TL = k_tower(-SP / 2)
    TR = k_tower(SP / 2)
    rnd = random.Random(4)
    fq0, fq1 = 39, 125
    for o, base, end in ((TL, -SP / 2, -SP / 2), (TR, SP / 2, SP / 2 + 0.9)):
        key(o, "location", 1, (base, 0, 0))
        key(o, "location", fq0, (base, 0, 0))
        for f in range(fq0 + 2, fq1, 2):
            t = (f - fq0) / (fq1 - fq0)
            x = base + (end - base) * t
            key(o, "location", f, (x + rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), rnd.uniform(-0.05, 0.05)))
        key(o, "location", fq1, (end, 0, 0))
    # cables (re-drawn longer after the quake)
    c0 = k_cables(SP / 2, susp=False)
    for o in c0:
        hide_at(o, 145)
    c1 = k_cables(SP / 2 + 0.45, susp=True)
    for o in c1:
        show_at(o, 145)
    # deck built out in segments, a meter longer
    segs = 16
    L = SP + 0.9
    for i in range(segs):
        x0 = -SP / 2 + i * L / segs
        parts = truss_deck(x0, x0 + L / segs, step=L / segs / 2)
        for p in parts:
            pop_in(p, 150 + (i if i < segs / 2 else segs - 1 - i) * 7, 6)
    for s in (-1, 1):
        truss_deck(s * (SP / 2 + 3.5 + (0.45 if s > 0 else 0)) - 3.5, s * (SP / 2 + 3.5 + (0.45 if s > 0 else 0)) + 3.5)
    gap = text3d("+1 m", (SP / 2 + 0.45, -1.2, 7.4), size=0.7, m=LGOOD)
    pop_in(gap, 120, 8)
    pop_out(gap, 144, 5)
    yr = text3d("1995", (0, 0, 0), size=0.5, m=YEARB, rot=(0, 0, 0))
    for i in range(6):
        Cc = car((-SP / 2 - 6 + i * 3.2, -0.35 if i % 2 else 0.35, DZ + 0.05), CARS[i % 3], rotz=0 if i % 2 else math.pi, s=0.35)
        for o in [Cc] + list(Cc.children_recursive):
            if o.type != "EMPTY":
                show_at(o, 255)
        key(Cc, "location", 255, (-SP / 2 - 6 + i * 3.2, -0.35 if i % 2 else 0.35, DZ + 0.05))
        key(Cc, "location", N, (-SP / 2 - 6 + i * 3.2 + (3 if i % 2 else -3), -0.35 if i % 2 else 0.35, DZ + 0.05))
    cams = cuts([(1, (0, -30.0, 6.0), (0, 0, 3.5), 28, (0.5, -29.0, 5.8), (0, 0, 3.5)),
                 (58, (SP / 2 + 4.0, -7.0, 9.0), (SP / 2, 0, 5.5), 28, (SP / 2 + 4.0, -7.4, 9.2), (SP / 2 + 0.4, 0, 5.5)),
                 (145, (-6.0, -16.0, 6.0), (0, 0, 2.5), 28, (6.0, -16.0, 5.5), (0, 0, 2.5)),
                 (255, (SP / 2 + 6.0, -6.0, 2.4), (0, 0, 2.6), 26, (SP / 2 + 5.0, -6.5, 2.6), (0, 0, 2.6))])
    yr.parent = cams[0][2]
    yr.location = (0, 1.2, -5)
    pop_in(yr, 4, 6)
    pop_out(yr, 36, 4)
    label(cams, "EARTHQUAKE", 40, 57, bad=True)
    label(cams, "TOWERS APART", 92, 144, bad=True)
    label(cams, "1 M LONGER", 220, 254)
    s = sun_obj()
    key(s, "rotation_euler", 250, (math.radians(45), 0, math.radians(-35)))
    key(s, "rotation_euler", N, (math.radians(78), 0, math.radians(-70)))


# ---------------------------------------------------------------- Water Pumps (story style)
WATERP = mat("water_pp", "#4FA8E0", rough=0.1, alpha=0.85, emit=0.3)
WDROP = mat("wdrop_pp", "#7FC8F2", rough=0.05, emit=0.8, alpha=0.9)
WDROP.shadow_method = "NONE"
RIVERP = flowing("river_pp", "#3F86BC", "#6FAEDB", scale=2.0, speed=(0.8, 0.2, 0))
BUCK = mat("buck_pp", "#8A6A44", rough=0.6, noise=("#6E5232", 14))
TINP = mat("tin_pp", "#B9BEC4", rough=0.3, metal=0.9)
STONEP = mat("stone_pp", "#8E8A82", rough=0.9, noise=("#76726A", 8))
CASTI = mat("casti_pp", "#2F4A5A", rough=0.5, metal=0.6)
GHOSTP = mat("ghost_pp", "#7FA0B4", alpha=0.3, rough=0.3)
REDP = mat("red_pp", "#C8302C", rough=0.4, metal=0.3)
BRICKP = mat("brick_pp", "#B5654A", rough=0.9, noise=("#9A5038", 25))
SANDP = mat("sand_pp", "#D9C08E", rough=0.95, noise=("#C4A874", 6))


def bucket(r=0.22, h=0.32, m=BUCK, full=True):
    B = empty((0, 0, 0))
    parts = [cyl(r, h, (0, 0, h / 2), m, verts=24, r2=r * 1.15), torus(r * 1.05, 0.012, (0, 0, h * 0.75), TINP, rot=(math.radians(90), 0, 0))]
    if full:
        parts.append(cyl(r * 1.1, 0.02, (0, 0, h * 0.88), WATERP, verts=24))
    for p in parts:
        p.parent = B
    return B


def drops(src, f0, f1, every=2, seed=0, spread=0.25, fall=1.2, life=14, r=(0.02, 0.04)):
    puffs(src, f0, f1, every=every, m=WDROP, r=r, drift=(0, 0, -fall), spread=spread, life=life, seed=seed)


def shot_bucket():
    sky_day(1.0)
    def hz(x, y):
        return max(0.0, x * 0.35) + nz(x, y, 0.15, 0.4)
    terrain("hill", hz, -20, 30, -20, 30, 0.5, snow=99, steep=1.2, mats=[ROCKA, GRASSR, GRASSR])
    box((6, 40, 0.05), (-8, 0, 0.02), RIVERP)
    P = person(0, 0, 0, s=1.6, shirt=SHIRT)
    B = bucket()
    B.parent = P
    B.location = (0.0, -0.32, 0.25)
    path = [(-4 + i * 0.6, 0, hz(-4 + i * 0.6, 0)) for i in range(16)]
    for i, p in enumerate(path):
        key(P, "location", 1 + i * 12, p)
        key(P, "rotation_euler", 1 + i * 12, (0, math.radians(-8 + (6 if i % 2 else -6)), 0))
    drops(lambda f: (P.location.x if False else -4 + 0.6 * (f - 1) / 12, -0.32, hz(-4 + 0.6 * (f - 1) / 12, 0) + 0.8), 104, 150, every=1, seed=1)
    tr = box((2.2, 1.0, 0.5), (6.0, 1.4, hz(6.0, 1.4) + 0.25), mat("trough_pp", "#7A5232", rough=0.8))
    tw = box((2.0, 0.85, 0.05), (6.0, 1.4, hz(6.0, 1.4) + 0.1), WATERP)
    px = lambda f: -4 + 0.6 * (f - 1) / 12
    cams = cuts([(1, (px(1) + 3.0, -5.5, hz(px(1), 0) + 2.2), (px(1), 0, hz(px(1), 0) + 1.0), 30, (px(79) + 3.0, -5.5, hz(px(79), 0) + 2.2), (px(79), 0, hz(px(79), 0) + 1.0)),
                 (80, (px(80) + 1.3, -2.0, hz(px(80), 0) + 1.2), (px(80), -0.32, hz(px(80), 0) + 0.6), 30, (px(139) + 1.3, -2.0, hz(px(139), 0) + 1.2), (px(139), -0.32, hz(px(139), 0) + 0.6)),
                 (140, (9.0, -3.5, 5.0), (6.0, 1.4, 2.2), 30, (9.2, -3.7, 5.2), (6.0, 1.4, 2.2))])
    label(cams, "HEAVY", 89, 104, bad=True)
    label(cams, "SPILLS", 109, 139, bad=True)
    label(cams, "ONE BUCKET", 152, N, bad=True)


def shaduf(loc, cycle=60, f0=1, f1=None):
    f1 = f1 or N
    S = empty(loc)
    for y in (-0.35, 0.35):
        p = box((0.14, 0.14, 2.0), (0, y, 1.0), WOODP, bevel=0.02)
        p.parent = S
    cb = box((0.12, 0.9, 0.12), (0, 0, 2.0), WOODP)
    cb.parent = S
    Pv = empty((0, 0, 2.0))
    Pv.parent = S
    Pv.location = (0, 0, 2.0)
    pole = box((4.4, 0.1, 0.1), (0.9, 0, 0), WOODP, bevel=0.02)
    pole.parent = Pv
    st = ball(0.35, (-1.2, 0, -0.05), STONEP, seg=12, squash=0.8)
    st.parent = Pv
    rope = box((0.015, 0.015, 1.4), (3.0, 0, -0.7), ROPEK)
    rope.parent = Pv
    bk = bucket(full=True)
    bk.parent = Pv
    bk.location = (3.0, 0, -1.7)
    f = f0
    while f <= f1:
        key(Pv, "rotation_euler", f, (0, math.radians(-25), 0))
        key(Pv, "rotation_euler", f + cycle // 2, (0, math.radians(22), 0))
        f += cycle
    key(Pv, "rotation_euler", f, (0, math.radians(-25), 0))
    return S, Pv


def shot_shaduf():
    sky_day(1.05, top="#5E9AD6", bottom="#F0E2C8")
    box((60, 30, 0.05), (0, 14, 0.0), SANDP)
    box((60, 6, 0.06), (0, -4.0, -0.3), RIVERP)
    box((60, 0.6, 0.4), (0, -0.8, -0.1), DIRT)
    S, Pv = shaduf((0, 0, 0), cycle=70)
    S.rotation_euler = (0, 0, math.radians(-90))
    pp = person(-0.9, -2.0, 0, s=1.6, shirt=mat("linen_pp", "#E8E0CC"))
    for k in range(6):
        ball(0.8, (8 + k * 2.5, 12 + (k % 2) * 3, 0.5), mat("palm_pp", "#4E7A36"), seg=10)
        cyl(0.12, 3.0, (8 + k * 2.5, 12 + (k % 2) * 3, -0.9), WOODP, verts=8)
    # seesaw analogy far away
    SX = 60.0
    box((10, 10, 0.05), (SX, 0, 0), GRASSR)
    prism(0.6, 0.6, 0.5, (SX, 0, 0.0), REDP)
    Sv = empty((SX, 0, 0.55))
    plank = box((3.4, 0.4, 0.08), (0, 0, 0), YELLOW, bevel=0.02)
    plank.parent = Sv
    wt = box((0.5, 0.5, 0.5), (-1.4, 0, 0.29), STONEP, bevel=0.05)
    wt.parent = Sv
    bk2 = bucket()
    bk2.parent = Sv
    bk2.location = (1.4, 0, 0.04)
    key(Sv, "rotation_euler", 170, (0, math.radians(-14), 0))
    key(Sv, "rotation_euler", 200, (0, math.radians(14), 0))
    cams = cuts([(1, (6.0, -4.5, 2.4), (0, -1.2, 1.3), 28, (5.6, -4.2, 2.2), (0, -1.2, 1.3)),
                 (110, (-2.4, 3.2, 2.2), (0, 1.0, 1.8), 30, (-2.2, 3.0, 2.2), (0, 1.0, 1.9)),
                 (167, (SX + 1.6, -4.0, 1.4), (SX, 0, 0.6), 30, (SX + 1.4, -3.8, 1.4), (SX, 0, 0.6)),
                 (206, (2.8, -5.0, 1.0), (0, -2.6, 1.6), 28, (3.0, -5.2, 1.2), (0, -2.6, 1.8))])
    label(cams, "SHADUF", 68, 109)
    label(cams, "HEAVY STONE", 128, 166)
    label(cams, "LIKE A SEESAW", 179, 205)
    label(cams, "STONE LIFTS", 213, N)


def helix_pts(L, r, turns, n=120, ph=0.0):
    return [(L * i / n, r * math.cos(ph + 2 * math.pi * turns * i / n), r * math.sin(ph + 2 * math.pi * turns * i / n)) for i in range(n + 1)]


def shot_screw():
    sky_day(1.0, top="#5E9AD6", bottom="#F0E2C8")
    box((60, 30, 0.05), (0, 14, 0.0), SANDP)
    box((60, 5, 0.06), (0, -4.0, -0.3), RIVERP)
    # cut 1: one bucket at a time, a dry field channel
    ch = box((10, 0.6, 0.06), (-14.0, 3.0, 0.02), DIRT)
    bk = bucket()
    bk.location = (-14.0, 2.4, 1.2)
    key(bk, "rotation_euler", 20, (0, 0, 0))
    key(bk, "rotation_euler", 34, (math.radians(-80), 0, 0))
    drops((-14.0, 2.7, 1.25), 30, 50, every=1, seed=2, fall=1.2)
    # the screw: tilted tube with a turning helix inside
    ang = math.radians(32)
    L = 6.0
    R = empty((0, -3.2, -0.6))
    R.rotation_euler = (0, -ang, 0)
    tube = cyl(0.42, L, (L / 2, 0, 0), GLASSK, rot=(0, math.radians(90), 0), verts=32)
    tube.parent = R
    Sp = empty((0, 0, 0))
    Sp.parent = R
    hx = curve_tube(helix_pts(L, 0.3, 7), 0.07, WOODP)
    hx.parent = Sp
    shaft = cyl(0.07, L, (L / 2, 0, 0), WOODP, rot=(0, math.radians(90), 0), verts=12)
    shaft.parent = Sp
    key(Sp, "rotation_euler", 1, (0, 0, 0))
    key(Sp, "rotation_euler", N, (math.radians(-360 * N / 40), 0, 0))
    linear(Sp)
    # water pockets riding up the helix
    for k in range(12):
        f0 = 60 + k * 18
        ws = ball(0.17, (0, 0, -0.2), WATERP, seg=12)
        ws.parent = R
        key(ws, "scale", 1, (0, 0, 0))
        key(ws, "scale", f0 - 1, (0, 0, 0))
        key(ws, "scale", f0, (1, 1, 1))
        key(ws, "location", f0, (0.2, 0, -0.22))
        key(ws, "location", f0 + 140, (L - 0.1, 0, -0.22))
        key(ws, "scale", f0 + 140, (1, 1, 1))
        key(ws, "scale", f0 + 143, (0, 0, 0))
        linear(ws)
    top = (math.cos(ang) * L, -3.2, -0.6 + math.sin(ang) * L)
    drops((top[0] + 0.3, top[1], top[2] - 0.2), 200, N, every=1, seed=3, spread=0.2, fall=1.8)
    box((6, 0.6, 0.1), (top[0] + 3.0, -3.2, top[2] - 2.0), DIRT)
    # spiral staircase analogy far away
    SX = 60.0
    box((10, 10, 0.05), (SX, 0, 0), STONEP)
    cyl(0.25, 5.0, (SX, 0, 2.5), CONCR, verts=16)
    for k in range(24):
        a = k * math.radians(30)
        box((1.2, 0.5, 0.08), (SX + 0.7 * math.cos(a), 0.7 * math.sin(a), 0.2 * k + 0.1), WOODP, rot=(0, 0, a))
    bl = ball(0.14, (SX, 0, 0), WATERP, seg=12)
    for k in range(0, 24):
        a = k * math.radians(30)
        key(bl, "location", 232 + k * 3, (SX + 0.9 * math.cos(a), 0.9 * math.sin(a), 0.2 * k + 0.28))
    cams = cuts([(1, (-11.5, -2.0, 2.2), (-14.0, 2.6, 0.8), 30, (-11.7, -2.2, 2.0), (-14.0, 2.6, 0.8)),
                 (75, (3.0, -11.0, 2.4), (2.2, -3.2, 1.2), 28, (3.6, -11.0, 2.6), (2.6, -3.2, 1.4)),
                 (160, (2.4, -5.2, 1.6), (2.2, -3.2, 0.9), 30, (3.2, -5.2, 2.0), (3.0, -3.2, 1.4)),
                 (232, (SX + 4.0, -4.0, 3.0), (SX, 0, 2.2), 28, (SX + 4.0, -4.0, 4.0), (SX, 0, 3.2))])
    label(cams, "ONE AT A TIME", 29, 74, bad=True)
    label(cams, "NONSTOP", 112, 159)
    label(cams, "EACH TWIST", 152, 231)
    label(cams, "SPIRAL STAIRS", 247, N)


def shot_piston():
    sky_day(1.0)
    box((60, 40, 0.05), (0, 10, 0.0), GRASSR)
    # cut 1: a tank far too high for a screw
    tw = box((1.2, 1.2, 7.0), (-14.0, 2.0, 3.5), BRICKP, bevel=0.03)
    tk = cyl(0.9, 1.0, (-14.0, 2.0, 7.5), TINP, verts=24)
    sc = cyl(0.3, 3.0, (-15.5, 0.4, 1.0), GLASSK, rot=(0, math.radians(60), 0), verts=20)
    drops((-14.4, 0.4, 1.9), 30, 66, every=1, seed=4, fall=1.6)
    # cut 2/3: cast-iron hand pump, x-ray body
    body = cyl(0.22, 1.4, (0, 0, 0.9), GHOSTP, verts=24)
    cap = cyl(0.26, 0.12, (0, 0, 1.65), CASTI, verts=24)
    base = cyl(0.32, 0.2, (0, 0, 0.1), CASTI, verts=24)
    sp = beam((0.2, 0, 1.2), (0.75, 0, 1.0), 0.1, CASTI)
    pipe = cyl(0.07, 3.0, (0, 0, -1.3), GHOSTP, verts=16)
    well = box((1.4, 1.4, 0.4), (0, 0, -2.6), WATERP)
    Pi = empty((0, 0, 0.4))
    disk = cyl(0.2, 0.08, (0, 0, 0), STEELB, verts=24)
    disk.parent = Pi
    rodp = cyl(0.03, 1.4, (0, 0, 0.7), STEELB, verts=8)
    rodp.parent = Pi
    Hv = empty((-0.15, 0, 1.75))
    hd = beam((0, 0, 0), (-1.3, 0, 0.25), 0.07, CASTI)
    hd.parent = Hv
    Wc = empty((0, 0, -2.4))
    wcol = cyl(0.06, 1.0, (0, 0, 0.5), WATERP, verts=12)
    wcol.parent = Wc
    for f in range(70, N, 40):
        key(Pi, "location", f, (0, 0, 0.4))
        key(Pi, "location", f + 20, (0, 0, 1.3))
        key(Hv, "rotation_euler", f, (0, math.radians(-20), 0))
        key(Hv, "rotation_euler", f + 20, (0, math.radians(20), 0))
    key(Wc, "scale", 1, (1, 1, 0.3))
    key(Wc, "scale", 150, (1, 1, 0.3))
    key(Wc, "scale", 190, (1, 1, 3.6))
    drops((0.78, 0, 0.95), 188, 208, every=1, seed=5, fall=0.9, spread=0.08)
    # syringe far away
    SX = 60.0
    box((4, 3, 0.2), (SX, 0, -0.1), mat("table_pp", "#D8D2C8", rough=0.4))
    cup = cyl(0.4, 0.5, (SX - 1.0, 0, 0.25), GLASSK, verts=24)
    cyl(0.37, 0.35, (SX - 1.0, 0, 0.2), WATERP, verts=24)
    S = empty((SX - 1.0, 0, 0.25))
    S.rotation_euler = (0, math.radians(35), 0)
    barrel = cyl(0.1, 1.2, (0, 0, 0.6), GLASSK, rot=(0, 0, 0), verts=20)
    barrel.parent = S
    Pl = empty((0, 0, 0.15))
    Pl.parent = S
    pd = cyl(0.09, 0.05, (0, 0, 0), STEELB, verts=20)
    pd.parent = Pl
    pr = cyl(0.02, 1.2, (0, 0, 0.6), STEELB, verts=8)
    pr.parent = Pl
    Lq = empty((0, 0, 0.05))
    Lq.parent = S
    lq = cyl(0.09, 1.0, (0, 0, 0.5), WATERP, verts=20)
    lq.parent = Lq
    key(Pl, "location", 212, (0, 0, 0.15))
    key(Pl, "location", 245, (0, 0, 1.0))
    key(Lq, "scale", 1, (1, 1, 0.1))
    key(Lq, "scale", 212, (1, 1, 0.1))
    key(Lq, "scale", 245, (1, 1, 0.95))
    cams = cuts([(1, (-9.0, -9.0, 4.0), (-14.0, 1.5, 3.0), 28, (-9.0, -9.5, 4.5), (-14.0, 1.5, 3.4)),
                 (67, (2.4, -3.6, 1.4), (0, 0, 1.0), 30, (2.2, -3.4, 1.3), (0, 0, 0.9)),
                 (147, (1.6, -4.4, -0.4), (0, 0, -0.6), 30, (1.6, -4.2, 0.0), (0, 0, -0.2)),
                 (208, (SX + 0.4, -2.8, 1.1), (SX - 0.5, 0, 0.8), 32, (SX + 0.3, -2.6, 1.1), (SX - 0.5, 0, 0.8))])
    label(cams, "TOO HIGH", 48, 66, bad=True)
    label(cams, "PISTON", 102, 146)
    label(cams, "SUCKED UP", 170, 207)
    label(cams, "LIKE A SYRINGE", 219, N)


def shot_electric():
    sky_day(1.0)
    box((80, 60, 0.05), (0, 10, 0.0), CONCR)
    # pump: motor + volute casing (x-ray front) + spinning impeller
    M = cyl(0.45, 1.2, (-1.0, 0, 0.6), mat("motor_pp", "#2E5EAA", rough=0.4, metal=0.4), rot=(0, math.radians(90), 0), verts=32)
    for k in range(8):
        a = k * math.pi / 4
        box((1.1, 0.04, 0.12), (-1.0, 0.46 * math.cos(a), 0.6 + 0.46 * math.sin(a)), mat("motor_pp", "#2E5EAA"), rot=(a, 0, 0))
    cas = cyl(0.7, 0.4, (0.0, 0, 0.75), GHOSTP, rot=(0, math.radians(90), 0), verts=40)
    outl = cyl(0.16, 1.4, (0.0, 0.0, 1.9), GHOSTP, verts=16)
    inl = cyl(0.16, 1.0, (0.6, 0, 0.75), GHOSTP, rot=(0, math.radians(90), 0), verts=16)
    I = empty((0.0, 0, 0.75))
    hub = cyl(0.12, 0.3, (0, 0, 0), STEELB, rot=(0, math.radians(90), 0), verts=16)
    hub.parent = I
    for k in range(6):
        a = k * math.pi / 3
        bl = box((0.25, 0.5, 0.06), (0, 0.3 * math.cos(a), 0.3 * math.sin(a)), STEELB, rot=(a + 0.4, 0, 0))
        bl.parent = I
    key(I, "rotation_euler", 1, (0, 0, 0))
    key(I, "rotation_euler", N, (math.radians(360 * N / 6), 0, 0))
    linear(I)
    rnd = random.Random(3)
    for i in range(70):
        f0 = 60 + i * 2
        a0 = rnd.uniform(0, 6.28)
        pts = []
        for q in range(7):
            r = 0.05 + q * 0.1
            a = a0 + q * 0.5
            pts.append((0.0, r * math.cos(a), 0.75 + r * math.sin(a)))
        pts += [(0.0, 0.0, 1.5), (0.0, 0.0, 2.6)]
        stream(pts, 1, WDROP, t0=f0, every=4, travel=24, r=0.04)
    # building with a riser pipe
    BX = 30.0
    bd = box((5.0, 5.0, 16.0), (BX, 4.0, 8.0), BLDG[1], bevel=0.05)
    for fl in range(1, 16):
        box((5.05, 5.05, 0.08), (BX, 4.0, fl * 1.0), CONCR)
        for k in range(4):
            box((0.7, 0.05, 0.5), (BX - 1.8 + k * 1.2, 1.47, fl * 1.0 - 0.45), WIN)
    cyl(0.12, 17.0, (BX - 2.7, 1.3, 8.5), TINP, verts=12)
    cyl(0.8, 1.4, (BX, 4.0, 16.7), TINP, verts=24)
    cyl(0.4, 0.8, (BX - 2.7, 1.3, 0.4), mat("motor_pp", "#2E5EAA"), verts=24)
    stream([(BX - 2.7, 1.12, 0.5), (BX - 2.7, 1.12, 16.6)], 40, WDROP, t0=152, every=3, travel=40, r=0.07)
    cams = cuts([(1, (2.4, -3.2, 1.6), (-0.3, 0, 0.8), 30, (2.2, -3.0, 1.5), (-0.3, 0, 0.8)),
                 (60, (0.0, -2.4, 1.1), (0.0, 0, 1.0), 32, (0.0, -2.2, 1.1), (0.0, 0, 1.0)),
                 (150, (BX - 10.0, -12.0, 3.0), (BX, 3.0, 7.0), 28, (BX - 11.0, -14.0, 5.0), (BX, 3.0, 8.5)),
                 (225, (BX - 18.0, -22.0, 9.0), (BX, 3.0, 8.0), 28, (BX - 20.0, -25.0, 11.0), (BX, 3.0, 8.0))])
    label(cams, "SPINS FAST", 42, 59)
    label(cams, "FLUNG OUTWARD", 115, 149)
    label(cams, "UP BUILDINGS", 189, 224)


# ---------------- Palm Jumeirah ----------------
SANDJ = mat("sand_j", "#E8D3A2", rough=0.95, noise=("#D6BC84", 4))
SANDWJ = mat("sandw_j", "#C9AE7A", rough=0.7, noise=("#B39664", 5))
SEAJ = flowing("sea_j", "#1F86AE", "#45B3D2", scale=1.4, speed=(0.3, 0.2, 0))
STALEJ = flowing("stale_j", "#5E7A46", "#7E8C4E", scale=1.2, speed=(0.05, 0.02, 0))
WAVEJ = mat("wave_j", "#2A92BC", rough=0.1, spec=0.7)
FOAMJ = mat("foam_j", "#F4F8FA", rough=0.6, emit=0.5)
PALMJ = mat("palm_j", "#3E7A3A", rough=0.9)
HULLJ = mat("hull_j", "#C8302C", rough=0.4, metal=0.2)
DECKJ = mat("deck_j", "#E8E4DA", rough=0.5)
HOSEJ = mat("hose_j", "#2E8B3A", rough=0.4)
SUGARJ = mat("sugar_j", "#F6F4EE", rough=0.4, noise=("#E4E0D6", 60))
TARGJ = mat("targ_j", "#FFD24A", emit=3.0)
COMPJ = mat("comp_j", "#B89A66", rough=0.9, noise=("#A4865A", 6))
GRAINJ = mat("grain_j", "#F0DDAE", rough=0.9)
FLOWJ = mat("flow_j", "#8FE4FF", emit=2.2, alpha=0.85)
CRANEJ = mat("crane_j", "#F2B632", rough=0.4, metal=0.3)
SEAU = mat("seau_j", "#5FB8DA", alpha=0.5, rough=0.1)
SEABJ = mat("seab_j", "#CDB688", rough=0.95, noise=("#B39C70", 8))

C_CX, C_CY, C_R = 0.0, 2.0, 15.5


def palm_island(ox=0.0, oy=0.0, crescent=True, gaps=None):
    """Palm-shaped sand island with villas, trees and an optional rock crescent. Returns plug pieces."""
    box((2.0, 22.0, 0.3), (ox, oy - 4.0, 0.15), SANDJ, bevel=0.2)
    box((90, 30, 0.6), (ox, oy - 29.0, 0.2), SANDJ)
    cubes = []
    rnd = random.Random(7)
    for side in (-1, 1):
        for i in range(8):
            ay = -5.0 + i * 1.6
            a = math.radians(18 + 7.5 * i)
            L = 8.6 - 0.45 * i
            dx, dy = math.cos(a) * side, math.sin(a)
            cx, cy = ox + side * 1.0 + dx * L / 2, oy + ay + dy * L / 2
            box((L, 0.75, 0.3), (cx, cy, 0.15), SANDJ, bevel=0.15, rot=(0, 0, math.atan2(dy, dx)))
            for k in range(10):
                t = 0.8 + k * (L - 1.2) / 9
                for off in (-0.2, 0.2):
                    px = ox + side * 1.0 + dx * t - dy * off
                    py = oy + ay + dy * t + dx * off
                    cubes.append(((px, py, 0.38), (0.2, 0.2, rnd.uniform(0.12, 0.22)), (0, 0, math.atan2(dy, dx)), rnd.randrange(4)))
                    if rnd.random() < 0.6:
                        cubes.append(((px - dy * 0.12, py + dx * 0.12, 0.38), (0.08, 0.08, 0.16), (0, 0, 0), 4))
    rubble(cubes, BLDG + [PALMJ], "villas")
    box((4.0, 1.2, 2.4), (ox, oy + 7.6, 1.2), BLDG[0], bevel=0.1)
    box((1.4, 1.25, 1.4), (ox, oy + 7.6, 0.7), WIN)
    plugs = []
    if crescent:
        def arc(a0, a1):
            n = max(3, int((a1 - a0) / 6) + 1)
            pts = [(ox + C_CX + C_R * math.cos(math.radians(a0 + (a1 - a0) * j / (n - 1))),
                    oy + C_CY + C_R * math.sin(math.radians(a0 + (a1 - a0) * j / (n - 1))), 0.2) for j in range(n)]
            return curve_tube(pts, 0.55, ROCKA)
        cuts_ = gaps or []
        edges = [-35.0]
        for g in cuts_:
            edges += [g - 4, g + 4]
        edges.append(215.0)
        for j in range(0, len(edges) - 1):
            o = arc(edges[j], edges[j + 1])
            if j % 2 == 1:
                plugs.append(o)
    return plugs


def wave_bar(x, L, y0, y1, f0, dur, z=0.12, r=0.22, stop_frames=6):
    W = empty((x, y0, z))
    w = cyl(r, L, (0, 0, 0), WAVEJ, rot=(0, math.radians(90), 0), verts=16)
    fo = cyl(r * 0.45, L * 0.98, (0, -r * 0.5, r * 0.75), FOAMJ, rot=(0, math.radians(90), 0), verts=10)
    for o in (w, fo):
        o.parent = W
    key(W, "scale", 1, (0, 0, 0))
    key(W, "scale", max(1, f0 - 1), (0, 0, 0))
    key(W, "scale", f0 + 4, (1, 1, 1))
    key(W, "location", f0, (x, y0, z))
    key(W, "location", f0 + dur, (x, y1, z))
    key(W, "scale", f0 + dur, (1, 1, 1))
    key(W, "scale", f0 + dur + stop_frames, (1, 0.2, 0))
    return W


def splash(c, f, n=12, seed=0, m=FOAMJ, h=1.2, spread=1.5):
    rnd = random.Random(seed)
    for i in range(n):
        b = ball(rnd.uniform(0.06, 0.14), c, m, seg=8)
        pop_in(b, f, 3)
        e = (c[0] + rnd.uniform(-spread, spread), c[1] + rnd.uniform(-0.6, 0.3), c[2] + rnd.uniform(0.4, h))
        key(b, "location", f, c)
        key(b, "location", f + 10, e)
        key(b, "location", f + 18, (e[0], e[1] - 0.3, c[2]))
        pop_out(b, f + 15, 4)


def sandcastle(loc):
    C = empty(loc)
    parts = [cyl(0.55, 0.28, (0, 0, 0.14), SANDWJ, verts=32), box((0.5, 0.5, 0.36), (0, 0, 0.46), SANDWJ, bevel=0.03),
             cyl(0.12, 0.12, (0, 0, 0.7), SANDWJ, verts=16, r2=0.0)]
    for dx, dy in ((-0.32, -0.32), (0.32, -0.32), (-0.32, 0.32), (0.32, 0.32)):
        parts.append(cyl(0.1, 0.42, (dx, dy, 0.49), SANDWJ, verts=16))
        parts.append(cyl(0.12, 0.16, (dx, dy, 0.78), SANDWJ, verts=16, r2=0.0))
    for p in parts:
        p.parent = C
    return C


def shot_castle():
    sky_day(1.1)
    box((40, 40, 0.04), (0, -18.0, 0.0), SANDJ)
    box((40, 3.0, 0.04), (0, 1.5, 0.0), SANDWJ)
    box((60, 40, 0.04), (0, 23.0, 0.02), SEAJ)
    C = sandcastle((0, 0.3, 0.02))
    key(C, "scale", 76, (1, 1, 1))
    key(C, "scale", 92, (1.6, 1.4, 0.12))
    wave_bar(0, 8, 6.0, 0.2, 52, 30, z=0.1, r=0.28, stop_frames=12)
    splash((0, 0.5, 0.2), 80, n=14, seed=3)
    for k in range(3):
        box((8, 0.05, 0.012), (0, 3.2 + k * 1.1, 0.045), FOAMJ)
    BX = 400.0
    box((300, 300, 0.04), (BX, 0, 0.0), SEAJ)
    palm_island(BX, 0.0)
    cams = cuts([(1, (1.5, -2.2, 0.75), (0, 0.4, 0.38), 30, (1.3, -2.0, 0.7), (0, 0.4, 0.36)),
                 (60, (0.2, -3.2, 1.3), (0, 1.6, 0.25), 28, (0.2, -3.0, 1.2), (0, 1.2, 0.2)),
                 (109, (BX + 18.0, -38.0, 26.0), (BX, -1.0, 0.0), 28, (BX + 12.0, -36.0, 24.0), (BX, 0.0, 0.0)),
                 (190, (BX + 4.0, -8.0, 5.0), (BX + 4.0, 3.0, 0.3), 30, (BX + 2.0, -7.0, 4.6), (BX + 3.0, 4.0, 0.3)),
                 (267, (BX - 26.0, -24.0, 12.0), (BX, 2.0, 0.0), 26, (BX - 22.0, -26.0, 11.0), (BX, 2.0, 0.0))])
    label(cams, "ONE WAVE", 70, 107, bad=True)
    label(cams, "MADE OF SAND", 172, 266)
    label(cams, "PALM JUMEIRAH", 281, N)


def dredger(loc, rotz=0.0, nozzle=True):
    S = empty(loc)
    S.rotation_euler = (0, 0, rotz)
    parts = [box((3.4, 1.0, 0.5), (0, 0, 0.0), HULLJ, bevel=0.12), box((3.3, 0.9, 0.06), (0, 0, 0.27), DECKJ),
             box((0.8, 0.8, 0.7), (-1.1, 0, 0.62), DECKJ, bevel=0.04), box((0.82, 0.82, 0.12), (-1.1, 0, 0.82), WIN),
             cyl(0.08, 0.5, (-1.4, 0, 1.2), BODYB, verts=12)]
    if nozzle:
        parts.append(cyl(0.07, 0.9, (1.35, 0, 0.65), PIPER, rot=(0, math.radians(45), 0), verts=12))
    for p in parts:
        p.parent = S
    return S


def shot_spray():
    sky_day(1.1)
    # failure: dumped sand drifts away underwater
    box((40, 30, 0.4), (0, 0, -4.2), SEABJ)
    box((40, 30, 0.02), (0, 0, 0.0), SEAU)
    dredger((0, 0.5, 0.05), nozzle=False)
    box((60, 0.2, 4.4), (0, 9.0, -2.1), mat("deep_j", "#1F5F86", rough=1.0, emit=0.6))
    box((60, 30, 0.02), (0, 0, -0.04), mat("usurf2_j", "#3F86B0", alpha=0.35, rough=0.1))
    torus(0.9, 0.05, (0, 0.5, -3.95), TARGJ)
    for k in range(8):
        z = -0.6 - k * 0.45
        stream([(-12, -0.3 + (k % 3) * 0.7, z), (12, -0.3 + (k % 3) * 0.7, z)], 40, CURR, t0=1 + k * 2, every=9, travel=40, r=0.04)
    rnd = random.Random(4)
    for i in range(60):
        f = 12 + i
        b = ball(rnd.uniform(0.05, 0.1), (0, 0.5, -0.3), GRAINJ, seg=8)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f - 1, (0, 0, 0))
        key(b, "scale", f, (1, 1, 1))
        key(b, "location", f, (rnd.uniform(-0.3, 0.3), 0.5 + rnd.uniform(-0.3, 0.3), -0.3))
        key(b, "location", f + 40, (rnd.uniform(3.5, 7.5), 0.5 + rnd.uniform(-1.2, 1.2), -3.95))
    mound_bad = cyl(1.0, 0.3, (5.5, 0.5, -4.0), GRAINJ, verts=24, r2=0.2)
    pop_in(mound_bad, 60, 40)
    # rainbowing: sand sprayed in a high arc
    SX = 120.0
    box((120, 80, 0.04), (SX, 0, 0.0), SEAJ)
    dredger((SX, 0, 0.05))
    def arc_pts(x0, z0, x1, h, n=12, y=0.0):
        return [(x0 + (x1 - x0) * j / (n - 1), y + 0.15 * math.sin(j), z0 + h * math.sin(math.pi * j / (n - 1)) - (z0 - 0.1) * j / (n - 1)) for j in range(n)]
    for lane, yy in enumerate((-0.16, -0.08, 0.0, 0.08, 0.16)):
        stream(arc_pts(SX + 1.7, 1.0, SX + 9.0, 3.2, y=yy), 220, SANDJ, t0=106 + lane, every=1, travel=26, r=0.11)
    jet = curve_tube(arc_pts(SX + 1.7, 1.0, SX + 9.0, 3.2, n=16), 0.13, mat("jet_j", "#E2CC98", rough=0.9, alpha=0.75))
    vis(jet, 108, N + 1)
    mound = empty((SX + 9.0, 0, -0.2))
    mc = cyl(2.4, 0.8, (0, 0, 0.4), SANDJ, verts=32, r2=0.9)
    mc.parent = mound
    key(mound, "scale", 1, (0.3, 0.3, 0.05))
    key(mound, "scale", 130, (0.3, 0.3, 0.05))
    key(mound, "scale", N, (1.2, 1.2, 1.0))
    ring = torus(1.4, 0.06, (SX + 9.0, 0, 0.25), TARGJ)
    pop_in(ring, 272, 8)
    # garden hose
    HX = -60.0
    box((20, 20, 0.04), (HX, 0, 0.0), GRASSR)
    curve_tube([(HX - 2.5, 1.0, 0.03), (HX - 1.5, 0.2, 0.03), (HX - 0.6, 0, 0.3), (HX - 0.3, 0, 0.6)], 0.04, HOSEJ)
    cyl(0.05, 0.25, (HX - 0.25, 0, 0.66), CRANEJ, rot=(0, math.radians(55), 0), verts=12)
    for lane, yy in enumerate((-0.03, 0.03)):
        stream(arc_pts(HX - 0.1, 0.75, HX + 2.6, 0.9, y=yy), 80, WDROP, t0=190 + lane, every=1, travel=20, r=0.035)
    hj = curve_tube(arc_pts(HX - 0.1, 0.75, HX + 2.6, 0.9, n=16), 0.03, mat("hjet_j", "#9FD8F8", alpha=0.6, emit=0.5))
    vis(hj, 190, N + 1)
    for i in range(14):
        r2 = random.Random(i)
        ball(0.1, (HX + 2.6 + r2.uniform(-0.6, 0.6), r2.uniform(-0.5, 0.5), 0.12), mat("fl%d_j" % (i % 3), ("#E8352C", "#F2C230", "#D85AA8")[i % 3], rough=0.6), seg=8)
    cams = cuts([(1, (-1.0, -9.0, -1.4), (0.5, 0.5, -1.6), 28, (-0.5, -9.0, -1.5), (1.5, 0.5, -2.0)),
                 (52, (3.0, -6.0, -3.0), (2.8, 0.5, -3.8), 28, (3.6, -6.0, -3.0), (4.0, 0.5, -3.8)),
                 (107, (SX + 3.0, -9.0, 2.2), (SX + 4.5, 0, 1.6), 28, (SX + 2.5, -8.5, 2.4), (SX + 4.5, 0, 1.6)),
                 (150, (SX + 4.0, -15.0, 2.6), (SX + 4.2, 0, 1.4), 24, (SX + 4.5, -15.0, 2.6), (SX + 4.6, 0, 1.3)),
                 (196, (HX + 1.0, -5.0, 1.3), (HX + 1.0, 0, 0.5), 28, (HX + 1.2, -4.8, 1.2), (HX + 1.0, 0, 0.5)),
                 (235, (SX - 6.0, -10.0, 12.0), (SX + 5.0, 0, 0.0), 26, (SX - 4.0, -9.0, 11.0), (SX + 6.0, 0, 0.0))])
    label(cams, "DUMPED", 12, 50, bad=True)
    label(cams, "DRIFTS AWAY", 60, 105, bad=True)
    label(cams, "SPRAYED HIGH", 137, 194)
    label(cams, "LIKE A HOSE", 208, 234)
    label(cams, "GPS PLACED", 278, N)


def shot_wall():
    sky_day(1.1)
    box((80, 60, 0.04), (0, 10, 0.0), SEAJ)
    box((14, 1.4, 0.3), (0, 0, 0.15), SANDJ, bevel=0.15)
    box((40, 6, 0.3), (0, -5.0, 0.15), SANDJ)
    rnd = random.Random(2)
    vil = []
    for k in range(10):
        x = -5.0 + k * 1.1
        vil.append(((x, -0.1, 0.38), (0.36, 0.36, 0.2), (0, 0, 0), k % 4))
        vil.append(((x + 0.5, -0.15, 0.36), (0.1, 0.1, 0.16), (0, 0, 0), 4))
    rubble(vil, BLDG + [PALMJ], "vil")
    # erodible edge chunks
    chunks = []
    for k in range(14):
        x = -6.4 + k * 1.0
        c = ball(0.42, (x, 0.65, 0.12), SANDJ, seg=12, squash=0.5)
        chunks.append(c)
    hits = [40, 62, 84]
    for j, f in enumerate(hits):
        wave_bar(0, 16, 9.0, 1.0, f - 28, 28)
        splash((0, 0.9, 0.2), f, n=10, seed=j, spread=5)
    for i, c in enumerate(chunks):
        f = hits[i % 3] + 2
        x = c.location.x
        key(c, "location", f, (x, 0.65, 0.12))
        key(c, "location", f + 14, (x + rnd.uniform(-0.3, 0.3), 2.2, -0.35))
        key(c, "location", 113, (x, 2.2, -0.35))
        key(c, "location", 114, (x, 0.65, 0.12))
    # rock wall rises
    cubes = gen_cubes(-9, 9, 4.0, 5.6, -1.0, 0.6, step=0.55, seed=3, keep=lambda c: abs(c[1] - 4.8) + max(0, c[2]) * 0.9 < 0.95)
    W = rubble(cubes, [ROCKA, ROCKB, ROCKC], "wall")
    key(W, "location", 1, (0, 0, -2.0))
    key(W, "location", 150, (0, 0, -2.0))
    key(W, "location", 182, (0, 0, 0))
    for j, f in enumerate((232, 256, 280, 300)):
        wave_bar(0, 18, 12.0, 5.6, f - 26, 26, r=0.3)
        splash((rnd.uniform(-3, 3), 5.4, 0.6), f, n=16, seed=10 + j, h=1.8, spread=6)
    cams = cuts([(1, (5.0, -4.0, 2.6), (0, 1.5, 0.2), 28, (4.4, -3.8, 2.4), (0, 1.5, 0.2)),
                 (69, (-1.5, -2.2, 1.0), (0.5, 1.0, 0.2), 28, (-1.2, -2.0, 0.9), (0.8, 1.0, 0.2)),
                 (116, (0.0, -10.0, 9.0), (0, 3.0, 0.0), 28, (2.0, -10.0, 8.0), (0, 3.0, 0.0)),
                 (186, (6.0, 0.8, 1.6), (0, 5.0, 0.3), 28, (5.6, 0.6, 1.5), (0, 5.0, 0.3)),
                 (240, (-6.0, -3.5, 3.0), (0, 4.0, 0.2), 28, (-5.4, -3.6, 2.8), (0, 4.0, 0.2))])
    label(cams, "WAVES", 8, 66, bad=True)
    label(cams, "WASH AWAY", 72, 114, bad=True)
    label(cams, "WALL OF ROCK", 154, 185)
    label(cams, "11 KM", 190, 239)
    label(cams, "BREAKS WAVES", 244, N)


def shot_probe():
    sky_day(1.1)
    # sugar jar
    JX = 60.0
    box((6, 4, 0.2), (JX, 0, -0.1), mat("counter_j", "#D8D2C8", rough=0.4))
    J = empty((JX, 0, 0))
    jar = cyl(0.45, 1.3, (0, 0, 0.65), GLASSK, verts=40)
    lid = cyl(0.47, 0.1, (0, 0, 1.35), TINP, verts=40)
    fe = empty((0, 0, 0.02))
    fill = cyl(0.42, 1.1, (0, 0, 0.55), SUGARJ, verts=40)
    fill.parent = fe
    for o in (jar, lid, fe):
        o.parent = J
    for f in range(69, 112, 3):
        key(J, "rotation_euler", f, (0, math.radians(7 if (f // 3) % 2 else -7), 0))
        key(J, "location", f, (JX, 0, 0.06 if (f // 3) % 2 else 0.0))
    key(J, "rotation_euler", 114, (0, 0, 0))
    key(J, "location", 114, (JX, 0, 0))
    key(fe, "scale", 69, (1, 1, 1))
    key(fe, "scale", 112, (1, 1, 0.8))
    # island cross-section
    SE = empty((0, 0, -4.0))
    sb = box((9, 4, 4.0), (0, 0.5, 2.0), SANDJ)
    sb.parent = SE
    box((9, 4, 0.6), (0, 0.5, -4.3), ROCKB)
    box((60, 40, 0.04), (0, 22.5, -0.2), SEAJ)
    grains = []
    rnd = random.Random(5)
    for gx in range(-12, 13):
        for gz in range(1, 12):
            x, z = gx * 0.34 + rnd.uniform(-0.06, 0.06), -gz * 0.34 + rnd.uniform(-0.06, 0.06)
            g = ball(0.11, (x, -1.52, z), GRAINJ, seg=6)
            grains.append((g, x, z))
    bld = empty((0, 0.5, 0))
    bb = box((1.6, 1.6, 2.6), (0, 0, 1.3), BLDG[2], bevel=0.04)
    for fl in range(4):
        box((1.62, 1.62, 0.06), (0, 0, 0.6 + fl * 0.6), CONCR).parent = bld
        box((1.0, 0.05, 0.3), (0, -0.81, 0.35 + fl * 0.6), WIN).parent = bld
    bb.parent = bld
    key(bld, "location", 120, (0, 0.5, 0))
    key(bld, "rotation_euler", 120, (0, 0, 0))
    key(bld, "location", 160, (0.15, 0.5, -0.9))
    key(bld, "rotation_euler", 160, (0, math.radians(9), 0))
    key(bld, "location", 164, (0.15, 0.5, -0.9))
    key(bld, "rotation_euler", 164, (0, math.radians(9), 0))
    key(bld, "location", 165, (2.6, 0.5, 30.0))
    key(bld, "rotation_euler", 165, (0, 0, 0))
    key(bld, "location", 255, (2.6, 0.5, 30.0))
    key(bld, "location", 256, (2.6, 0.5, 2.0))
    key(bld, "location", 275, (2.6, 0.5, -0.36))
    # vibro probe on a crane
    cr = box((0.3, 0.3, 6.0), (-0.9, -1.75, 3.0), CRANEJ)
    arm = box((2.0, 0.2, 0.2), (-0.1, -1.75, 5.9), CRANEJ)
    P = empty((0.6, -1.75, 5.8))
    pr = cyl(0.12, 4.6, (0, 0, -2.3), STEELB, verts=16)
    pr.parent = P
    for o in (cr, arm):
        vis(o, 165, N + 1)
    vis(pr, 165, N + 1)
    key(P, "location", 170, (0.6, -1.75, 5.8))
    key(P, "location", 205, (0.6, -1.75, 1.2))
    for f in range(205, 262, 2):
        key(P, "location", f, (0.6 + (0.05 if (f // 2) % 2 else -0.05), -1.75, 1.2))
    key(P, "location", 270, (0.6, -1.75, 5.8))
    for g, x, z in grains:
        key(g, "location", 206, (x, -1.52, z))
        nx = 0.6 + (x - 0.6) * 0.88
        key(g, "location", 262, (nx, -1.52, -4.0 + (z + 4.0) * 0.86))
    key(SE, "scale", 206, (1, 1, 1))
    key(SE, "scale", 262, (1, 1, 0.86))
    rings = cyl(0.9, 3.4, (0.6, -1.3, -1.9), COMPJ, verts=32)
    key(rings, "scale", 1, (0, 0, 0))
    key(rings, "scale", 206, (0, 0, 0))
    key(rings, "scale", 262, (1.3, 1.3, 1))
    vis(rings, 206, N + 1)
    cams = cuts([(1, (JX + 2.5, -5.6, 1.7), (JX, 0, 0.65), 45, (JX + 2.2, -5.4, 1.6), (JX, 0, 0.65)),
                 (68, (JX + 1.0, -5.8, 1.2), (JX, 0, 0.75), 50, (JX + 0.9, -5.7, 1.2), (JX, 0, 0.8)),
                 (116, (2.5, -8.5, 1.5), (0, 0.5, -0.4), 28, (2.0, -8.0, 1.2), (0, 0.5, -0.6)),
                 (166, (3.0, -9.5, 3.0), (0, 0.5, 0.6), 26, (2.6, -9.0, 2.0), (0, 0.5, -0.6)),
                 (230, (1.5, -5.5, -1.2), (0.6, 0.5, -1.8), 28, (1.8, -5.6, -1.0), (0.6, 0.5, -1.6)),
                 (264, (4.5, -8.0, 2.0), (1.5, 0.5, 0.3), 28, (4.2, -7.6, 1.8), (1.5, 0.5, 0.3))])
    label(cams, "LIKE SUGAR", 34, 67)
    label(cams, "SETTLES", 98, 115, bad=True)
    label(cams, "SINKS", 146, 165, bad=True)
    label(cams, "VIBRO PROBE", 196, 229)
    label(cams, "PACKED TIGHT", 260, N)


def shot_flush():
    sky_day(1.1)
    box((300, 300, 0.04), (0, 0, 0.0), SEAJ)
    plugs = palm_island(0, 0, gaps=[20.0, 160.0])
    stale = cyl(C_R - 0.4, 0.02, (C_CX, C_CY, 0.04), STALEJ, verts=64)
    key(stale, "scale", 1, (0, 0, 1))
    key(stale, "scale", 20, (0, 0, 1))
    key(stale, "scale", 80, (1, 1, 1))
    key(stale, "scale", 150, (1, 1, 1))
    key(stale, "scale", 205, (0.0, 0.0, 1))
    for p in plugs:
        key(p, "location", 104, (0, 0, 0))
        key(p, "location", 124, (0, 0, -2.0))
    for g in (20.0, 160.0):
        a = math.radians(g)
        for lane in (-0.6, 0.0, 0.6):
            pts = []
            for rr in (C_R + 6, C_R + 2, C_R, C_R - 3, C_R - 7):
                t = math.atan2(lane, rr)
                pts.append((C_CX + rr * math.cos(a + t), C_CY + rr * math.sin(a + t), 0.25))
            stream(pts, 40, FLOWJ, t0=128 + int(lane * 3), every=4, travel=40, r=0.22)
    cams = cuts([(1, (18.0, -36.0, 28.0), (0, 1.0, 0.0), 28, (14.0, -34.0, 26.0), (0, 1.0, 0.0)),
                 (64, (-12.0, -6.0, 8.0), (-4.0, 6.0, 0.0), 28, (-11.0, -5.0, 7.5), (-4.0, 6.0, 0.0)),
                 (102, (C_R * math.cos(0.35) + 6.0, C_CY + C_R * math.sin(0.35) - 10.0, 8.0), (C_R * math.cos(0.35), C_CY + C_R * math.sin(0.35), 0.0), 28,
                  (C_R * math.cos(0.35) + 5.0, C_CY + C_R * math.sin(0.35) - 9.0, 7.5), (C_R * math.cos(0.35), C_CY + C_R * math.sin(0.35), 0.0)),
                 (160, (0.0, -30.0, 34.0), (0, 2.0, 0.0), 28, (0.0, -28.0, 32.0), (0, 2.0, 0.0)),
                 (212, (-24.0, -26.0, 10.0), (0, 2.0, 0.0), 26, (-20.0, -28.0, 9.0), (0, 2.0, 0.0))])
    label(cams, "TRAPPED", 22, 63, bad=True)
    label(cams, "STALE", 84, 101, bad=True)
    label(cams, "GAPS CUT", 108, 159)
    label(cams, "TIDE FLUSHES", 170, 211)


# ---------------- Microscopes ----------------
GLASSM = mat("glass_m", "#DFF4FF", alpha=0.25, rough=0.02, spec=0.9)
DROPM = mat("drop_m", "#CFEFFF", alpha=0.35, rough=0.02, spec=0.9)
LEAFM = mat("leaf_m", "#4E9A3A", rough=0.6, noise=("#3E8A2E", 8))
VEINM = mat("vein_m", "#A8D86A", rough=0.6)
GERMM = mat("germ_m", "#7FFF5A", emit=2.0)
BRASS = mat("brass_m", "#C9A044", rough=0.3, metal=0.9)
RAYM = mat("ray_m", "#FFF2B0", emit=4.0, alpha=0.8)
VIEWM = mat("view_m", "#F4F0E2", emit=1.0)
BLACKM = mat("black_m", "#0A0A0C", rough=1.0)
CORKM = mat("cork_m", "#D9B07A", rough=0.9, emit=0.3)
CELLW = mat("cellw_m", "#6E4A26", rough=0.9)
BACM = mat("bac_m", "#4FA0D8", rough=0.4)
RBOW = [mat("rb%d_m" % i, c, emit=4.0, alpha=0.85) for i, c in enumerate(("#FF3B30", "#FF9500", "#FFD60A", "#34C759", "#0A84FF", "#8E5CF7"))]
FRINGE_R = mat("frr_m", "#FF4A3A", emit=1.5, alpha=0.6)
FRINGE_B = mat("frb_m", "#3A7AFF", emit=1.5, alpha=0.6)
VIRUSM = mat("virus_m", "#E8503A", rough=0.5)
GLOVEM = mat("glove_m", "#C8302C", rough=0.35, spec=0.6)
ATOMM = mat("atom_m", "#7FB8FF", rough=0.3, emit=0.6)
EBEAM = mat("ebeam_m", "#6FD8FF", emit=6.0, alpha=0.9)
COLM = mat("col_m", "#D8DDE0", rough=0.3, metal=0.8)
FLINT = mat("flint_m", "#BFD8FF", alpha=0.35, rough=0.02, spec=0.9)
DESK = mat("desk_m", "#8A5A34", rough=0.5, noise=("#6E4626", 10))
ARROWM = mat("arrow_m", "#FFD24A", emit=2.0)


def desk(x=0.0, size=(12, 8)):
    box((size[0], size[1], 0.1), (x, 0, -0.05), DESK)
    box((size[0], 0.1, 6), (x, size[1] / 2, 3), mat("wall_m", "#4A5462", rough=0.8))


def ray(p1, p2, f0, length=8, r=0.012, m=RAYM):
    """Glowing tube from p1 to p2 that grows from p1."""
    P = empty(p1)
    d = Vector(p2) - Vector(p1)
    c = cyl(r, 1.0, (0, 0, 0.5), m, verts=8)
    c.parent = P
    P.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    key(P, "scale", 1, (1, 1, 0.0001))
    key(P, "scale", max(1, f0), (1, 1, 0.0001))
    key(P, "scale", f0 + length, (1, 1, d.length))
    return P


def view_disk(c, r=1.6):
    """Eyepiece view: lit disk with black surround, facing -y."""
    x, y, z = c
    box((12, 0.1, 12), (x, y + 0.1, z), BLACKM)
    cyl(r, 0.05, (x, y, z), VIEWM, rot=(math.radians(90), 0, 0), verts=64)


def hand(loc, s=1.0):
    H = empty(loc)
    parts = [box((0.9 * s, 1.0 * s, 0.22 * s), (0, 0, 0.11 * s), SKIN, bevel=0.08 * s)]
    for i, (dx, L) in enumerate(((-0.33, 0.55), (-0.11, 0.65), (0.11, 0.62), (0.33, 0.5))):
        parts.append(cyl(0.09 * s, L * s, (dx * s, (0.5 + L / 2) * s, 0.1 * s), SKIN, rot=(math.radians(90), 0, 0), verts=12))
    parts.append(cyl(0.1 * s, 0.5 * s, (-0.6 * s, 0.05 * s, 0.1 * s), SKIN, rot=(math.radians(90), 0, math.radians(50)), verts=12))
    for p in parts:
        p.parent = H
    return H


def shot_drop():
    sky_day(1.0)
    desk()
    hand((0, -0.5, 0.0))
    rnd = random.Random(1)
    for i in range(40):
        ball(0.006, (rnd.uniform(-0.4, 0.4), -0.5 + rnd.uniform(-0.45, 0.45), 0.225), GERMM, seg=6)
    # leaf with a water drop
    LX = 30.0
    box((14, 10, 0.1), (LX, 0, -0.05), mat("soil_m", "#5A4632", rough=0.95, noise=("#4A3828", 6)))
    ball(1.0, (LX, 0, 0.05), LEAFM, seg=32, squash=0.05).scale = (2.2, 1.0, 0.05)
    box((4.0, 0.035, 0.012), (LX, 0, 0.1), VEINM)
    for k in range(-4, 5):
        if k == 0:
            continue
        box((0.9, 0.025, 0.012), (LX + k * 0.42, 0.28 * (1 if k > 0 else 1), 0.1), VEINM, rot=(0, 0, math.radians(40)))
        box((0.9, 0.025, 0.012), (LX + k * 0.42, -0.28, 0.1), VEINM, rot=(0, 0, math.radians(-40)))
    big = [box((0.9, 0.11, 0.02), (LX, 0, 0.115), VEINM), box((0.7, 0.07, 0.02), (LX + 0.12, 0.2, 0.115), VEINM, rot=(0, 0, math.radians(40))),
           box((0.7, 0.07, 0.02), (LX - 0.2, -0.2, 0.115), VEINM, rot=(0, 0, math.radians(-40)))]
    for b in big:
        vis(b, 131, N + 1)
    D = ball(0.4, (LX, 0, 0.12), DROPM, seg=32, squash=0.45)
    key(D, "location", 1, (LX, 0, 3.0))
    key(D, "location", 121, (LX, 0, 3.0))
    key(D, "location", 130, (LX, 0, 0.12))
    for i, x in enumerate((-0.3, -0.15, 0.0, 0.15, 0.3)):
        ray((LX + x, -0.0, 1.6), (LX + x, 0, 0.3), 202 + i * 2, 10)
        ray((LX + x, 0, 0.3), (LX + x * 0.15, 0, -0.05), 212 + i * 2, 8)
    cams = cuts([(1, (1.2, -2.6, 1.6), (0, -0.2, 0.3), 30, (1.0, -2.4, 1.4), (0, -0.3, 0.3)),
                 (52, (0.15, -0.9, 0.5), (0, -0.5, 0.22), 40, (0.1, -0.85, 0.45), (0, -0.5, 0.22)),
                 (112, (LX + 0.6, -1.4, 1.1), (LX, 0, 0.15), 40, (LX + 0.4, -1.1, 0.9), (LX, 0, 0.15)),
                 (201, (LX + 0.2, -2.6, 0.7), (LX, 0, 0.55), 34, (LX + 0.2, -2.5, 0.7), (LX, 0, 0.5))])
    label(cams, "GERMS", 10, 51, bad=True)
    label(cams, "TOO SMALL", 84, 111, bad=True)
    label(cams, "LOOKS BIGGER", 184, 200)
    label(cams, "BENDS LIGHT", 219, N)


def hooke_scope(x):
    S = empty((x, 0, 0))
    parts = [cyl(0.45, 0.12, (0, 0, 0.06), DESK, verts=32), cyl(0.06, 1.4, (-0.35, 0, 0.75), BRASS, verts=16),
             box((0.6, 0.6, 0.04), (0, 0, 0.55), BRASS), cyl(0.12, 0.9, (0.0, 0, 1.15), BRASS, verts=24),
             cyl(0.16, 0.25, (0, 0, 1.68), BRASS, verts=24, r2=0.12), cyl(0.06, 0.18, (0, 0, 0.66), BRASS, verts=16, r2=0.04),
             box((0.4, 0.08, 0.06), (-0.17, 0, 1.15), BRASS), cyl(0.18, 0.02, (0, 0, 0.58), CORKM, verts=24)]
    for p in parts:
        p.parent = S
    return S


def arrow_obj(loc, s, m=ARROWM):
    A = empty(loc)
    cyl(0.02, 0.3, (0, 0, 0.15), m, verts=8).parent = A
    cyl(0.06, 0.1, (0, 0, 0.33), m, verts=8, r2=0.0).parent = A
    A.scale = (s, s, s)
    return A


def shot_hooke():
    sky_day(1.0)
    desk()
    hooke_scope(0.0)
    ball(0.12, (0.6, -0.3, 0.7), mat("flame_m", "#FFB040", emit=6.0))
    cyl(0.04, 0.6, (0.6, -0.3, 0.3), BRASS, verts=12)
    ball(0.25, (0.6, -0.3, 0.7), GLASSM, seg=24)
    # cut-away tube with two lenses
    TX = 20.0
    box((12, 8, 0.1), (TX, 0, -0.05), DESK)
    box((12, 0.1, 6), (TX, 4, 3), mat("wall2_m", "#4A5462", rough=0.8))
    cyl(0.32, 2.4, (TX, 0, 1.4), mat("tubeg_m", "#C9A044", alpha=0.25, rough=0.3, metal=0.5), verts=32)
    cyl(0.28, 0.05, (TX, 0, 0.4), GLASSM, verts=32).scale = (1, 1, 1)
    ball(0.28, (TX, 0, 0.4), GLASSM, seg=24, squash=0.25)
    ball(0.3, (TX, 0, 2.4), GLASSM, seg=24, squash=0.25)
    cyl(0.25, 0.03, (TX, 0, 0.1), CORKM, verts=24)
    for i, x in enumerate((-0.18, 0.0, 0.18)):
        ray((TX + x * 0.3, 0, 0.12), (TX + x, 0, 0.4), 80 + i * 2, 8)
        ray((TX + x, 0, 0.4), (TX - x * 1.2, 0, 1.6), 90 + i * 2, 12)
        ray((TX - x * 1.2, 0, 1.6), (TX - x * 1.3, 0, 2.4), 104 + i * 2, 10)
        ray((TX - x * 1.3, 0, 2.4), (TX - x * 0.6, 0, 3.2), 116 + i * 2, 10)
    a1 = arrow_obj((TX + 0.5, -0.2, 0.08), 0.35)
    a2 = arrow_obj((TX + 0.5, -0.2, 1.3), 1.0)
    a3 = arrow_obj((TX + 0.5, -0.2, 2.5), 2.2)
    pop_in(a1, 150, 6, final=(0.35, 0.35, 0.35))
    pop_in(a2, 160, 8, final=(1.0, 1.0, 1.0))
    pop_in(a3, 190, 8, final=(2.2, 2.2, 2.2))
    # view of cork cells
    VX = 60.0
    view_disk((VX, 0, 2.0), 1.7)
    rnd = random.Random(3)
    for i in range(-6, 7):
        for j in range(-7, 8):
            x = i * 0.31 + (0.155 if j % 2 else 0)
            z = j * 0.27
            if x * x + z * z > 1.6 ** 2:
                continue
            w = rnd.uniform(0.9, 1.1)
            cyl(0.15 * w, 0.05, (VX + x, -0.05, 2.0 + z), CELLW, rot=(math.radians(90), 0, 0), verts=6)
            cyl(0.125 * w, 0.06, (VX + x, -0.08, 2.0 + z), CORKM, rot=(math.radians(90), 0, 0), verts=6)
    cams = cuts([(1, (2.2, -3.4, 1.9), (0, 0, 1.0), 32, (1.9, -3.1, 1.8), (0, 0, 1.0)),
                 (61, (TX + 0.9, -3.4, 2.0), (TX, 0, 1.7), 30, (TX + 0.8, -3.2, 1.9), (TX, 0, 1.7)),
                 (148, (TX + 1.6, -3.6, 1.8), (TX + 0.3, 0, 1.5), 30, (TX + 1.5, -3.4, 1.7), (TX + 0.3, 0, 1.5)),
                 (227, (VX, -6.5, 2.0), (VX, 0, 2.5), 36, (VX, -6.0, 2.0), (VX, 0, 2.5))])
    label(cams, "1665", 16, 60)
    label(cams, "TWO LENSES", 80, 147)
    label(cams, "DOUBLE ZOOM", 160, 226)
    label(cams, "CELLS", 261, N)


def shot_bead():
    sky_day(1.0)
    desk()
    P = empty((0, 0, 1.2))
    plate = box((0.5, 0.03, 1.1), (0, 0, 0), BRASS, bevel=0.01)
    hole = cyl(0.035, 0.2, (0, 0, 0.3), rot=(math.radians(90), 0, 0), verts=24)
    cut(plate, hole)
    bead = ball(0.04, (0, 0, 0.3), GLASSM, seg=20)
    pin = cyl(0.01, 0.5, (0, -0.18, 0.05), BRASS, verts=8)
    scr = cyl(0.03, 0.5, (0, -0.1, -0.25), BRASS, verts=12)
    for o in (plate, hole, bead, pin, scr):
        o.parent = P
    key(P, "rotation_euler", 1, (0, 0, math.radians(-20)))
    key(P, "rotation_euler", 105, (0, 0, math.radians(15)))
    # bead vs drop, side by side, with rays
    BX = 20.0
    box((12, 8, 0.1), (BX, 0, -0.05), DESK)
    box((12, 0.1, 6), (BX, 4, 3), mat("wall3_m", "#4A5462", rough=0.8))
    ball(0.3, (BX - 0.6, 0, 1.2), GLASSM, seg=32)
    dr = ball(0.3, (BX + 0.6, 0, 1.2), DROPM, seg=32, squash=0.9)
    pop_in(dr, 118, 8, final=(1, 1, 0.9))
    for i, z in enumerate((-0.15, 0.0, 0.15)):
        ray((BX - 1.8, 0, 1.2 + z), (BX - 0.6, 0, 1.2 + z), 108 + i * 2, 8)
        ray((BX - 0.6, 0, 1.2 + z), (BX + 0.0, 0, 1.2 - z * 0.1), 116 + i * 2, 6)
    # view of swimming bacteria
    VX = 60.0
    view_disk((VX, 0, 2.0), 1.7)
    rnd = random.Random(5)
    for i in range(14):
        b = ball(0.06, (0, 0, 0), BACM, seg=12)
        b.scale = (2.6, 1, 1)
        x0, z0 = rnd.uniform(-0.8, 0.8), rnd.uniform(-0.8, 0.8)
        ang = rnd.uniform(0, 2 * math.pi)
        for f in range(160, N + 1, 6):
            t = (f - 160) / 30.0
            x = x0 + 0.2 * t * math.cos(ang) + 0.06 * math.sin(t * 9 + i)
            z = z0 + 0.2 * t * math.sin(ang) + 0.06 * math.cos(t * 9 + i)
            key(b, "location", f, (VX + x, -0.08, 2.0 + z))
            key(b, "rotation_euler", f, (0, -ang + 0.3 * math.sin(t * 9 + i), 0))
    cams = cuts([(1, (0.9, -1.8, 1.5), (0, 0, 1.25), 34, (0.7, -1.5, 1.45), (0, 0, 1.3)),
                 (57, (0.25, -0.7, 1.55), (0, 0, 1.5), 40, (0.2, -0.6, 1.52), (0, 0, 1.5)),
                 (106, (BX - 0.2, -2.6, 1.5), (BX - 0.3, 0, 1.2), 34, (BX - 0.2, -2.4, 1.5), (BX - 0.3, 0, 1.2)),
                 (162, (VX, -6.5, 2.0), (VX, 0, 2.5), 36, (VX, -6.0, 2.0), (VX, 0, 2.5))])
    label(cams, "ONE BEAD", 72, 105)
    label(cams, "LIKE A DROP", 140, 161)
    label(cams, "BACTERIA", 190, N)


def cells_view(VX, fringe, n=18, seed=7):
    rnd = random.Random(seed)
    for i in range(n):
        x, z = rnd.uniform(-1.1, 1.1), rnd.uniform(-1.1, 1.1)
        r = rnd.uniform(0.18, 0.3)
        torus(r, 0.025, (VX + x, -0.08, 2.0 + z), CELLW, rot=(math.radians(90), 0, 0))
        ball(0.05, (VX + x + 0.04, -0.08, 2.0 + z), mat("nuc_m", "#8A4A6A", rough=0.6), seg=10)
        if fringe:
            torus(r * 1.08, 0.03, (VX + x + 0.05, -0.1, 2.0 + z), FRINGE_R, rot=(math.radians(90), 0, 0))
            torus(r * 0.92, 0.03, (VX + x - 0.05, -0.1, 2.0 + z), FRINGE_B, rot=(math.radians(90), 0, 0))


def shot_color():
    sky_day(0.5)
    box((12, 8, 0.1), (0, 0, -0.05), mat("dark_m", "#2A2C30", rough=0.6))
    box((12, 0.1, 6), (0, 3, 3), mat("wallc_m", "#4A5462", rough=0.8))
    pr = cyl(0.4, 0.6, (0, 0, 0.3), GLASSM, verts=3)
    ray((-3.0, 0, 0.3), (-0.2, 0, 0.3), 5, 14, r=0.03, m=mat("white_m", "#FFFFFF", emit=6.0))
    for i, m in enumerate(RBOW):
        ray((0.2, 0, 0.3), (2.8, 2.9, 0.2 + i * 0.14), 22 + i, 14, r=0.025, m=m)
    VX = 60.0
    view_disk((VX, 0, 2.0), 1.7)
    cells_view(VX, True)
    # achromatic doublet: two glasses join
    DX = 30.0
    box((12, 8, 0.1), (DX, 0, -0.05), mat("dark2_m", "#2A2C30", rough=0.6))
    box((12, 0.1, 6), (DX, 3, 3), mat("wallc2_m", "#4A5462", rough=0.8))
    L1 = ball(0.6, (DX - 0.6, 0, 1.2), GLASSM, seg=32)
    L1.scale = (0.18, 1, 1)
    L2 = cyl(0.6, 0.14, (DX + 0.6, 0, 1.2), FLINT, rot=(0, math.radians(90), 0), verts=40)
    key(L1, "location", 172, (DX - 0.6, 0, 1.2))
    key(L1, "location", 219, (DX - 0.1, 0, 1.2))
    key(L2, "location", 172, (DX + 0.6, 0, 1.2))
    key(L2, "location", 219, (DX + 0.08, 0, 1.2))
    red_bad = [ray((DX + 0.2, 0, 1.2 + z), (DX + 2.0, 0, 1.2), 180, 10, m=RBOW[0]) for z in (-0.3, 0.3)]
    blue_bad = [ray((DX + 0.2, 0, 1.2 + z), (DX + 1.5, 0, 1.2), 180, 10, m=RBOW[4]) for z in (-0.25, 0.25)]
    good = [ray((DX + 0.2, 0, 1.2 + z), (DX + 1.8, 0, 1.2), 222, 10, m=mat("white2_m", "#FFFFFF", emit=6.0)) for z in (-0.3, 0.3)]
    for o in red_bad + blue_bad:
        vis(o.children[0], 1, 220)
    for i, z in enumerate((-0.3, 0.3)):
        ray((DX - 2.0, 0, 1.2 + z), (DX - 0.6, 0, 1.2 + z), 174, 8, m=mat("white3_m", "#FFFFFF", emit=6.0))
    # sharp view
    SX = 90.0
    view_disk((SX, 0, 2.0), 1.7)
    cells_view(SX, False)
    cams = cuts([(1, (1.2, -4.6, 1.4), (0.4, 0, 0.5), 30, (1.0, -4.4, 1.3), (0.5, 0, 0.5)),
                 (66, (2.0, -1.4, 0.8), (2.6, 2.9, 0.6), 30, (1.9, -1.3, 0.8), (2.6, 2.9, 0.6)),
                 (95, (VX, -6.5, 2.0), (VX, 0, 2.5), 36, (VX, -6.0, 2.0), (VX, 0, 2.5)),
                 (171, (DX + 0.3, -4.8, 1.6), (DX + 0.3, 0, 1.2), 32, (DX + 0.3, -4.5, 1.6), (DX + 0.4, 0, 1.2)),
                 (250, (SX, -6.5, 2.0), (SX, 0, 2.5), 36, (SX, -6.0, 2.0), (SX, 0, 2.5))])
    label(cams, "SPLITS COLORS", 20, 65, bad=True)
    label(cams, "PRISM", 79, 94, bad=True)
    label(cams, "RAINBOW EDGES", 138, 170, bad=True)
    label(cams, "TWO GLASSES", 185, 218)
    label(cams, "GLUED", 222, 249)
    label(cams, "SHARP", 260, N)


def shot_electron():
    sky_day(0.8)
    box((14, 18, 0.1), (0, 0, -0.05), mat("lab_m", "#3A3E44", rough=0.6))
    box((14, 0.1, 8), (0, 8, 4), mat("labw_m", "#4A5462", rough=0.8))
    V = empty((0, 0, 1.2))
    vb = ball(0.12, (0, 0, 0), VIRUSM, seg=16)
    vb.parent = V
    for k in range(26):
        th, ph = math.acos(1 - 2 * (k + 0.5) / 26), math.pi * (1 + 5 ** 0.5) * k
        d = Vector((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
        s = ball(0.025, tuple(d * 0.16), VIRUSM, seg=6)
        s.parent = V
    spin(V, 2, 1, 1, N)
    pts = [(-4 + i * 0.1, -0.1, 1.2 + 0.9 * math.sin(i * 0.1 * 2 * math.pi / 3.0)) for i in range(81)]
    W = empty((0, 0, 0))
    wv = curve_tube(pts, 0.05, RAYM)
    wv.parent = W
    key(W, "location", 1, (-4.0, 0, 0))
    key(W, "location", 62, (5.0, 0, 0))
    # boxing glove on sand grains
    GX = 20.0
    box((12, 8, 0.1), (GX, 0, -0.05), SANDJ)
    rnd = random.Random(2)
    gr = []
    for i in range(160):
        gr.append(((GX + rnd.uniform(-1.0, 1.0), rnd.uniform(-0.8, 0.8), 0.04), (0.07, 0.07, 0.07), (rnd.random(), rnd.random(), rnd.random()), rnd.randrange(3)))
    rubble(gr, [SANDJ, SANDWJ, GRAINJ], "grains")
    G = empty((GX, 0, 1.5))
    gb = ball(0.42, (0, 0, 0), GLOVEM, seg=24)
    gb.scale = (1.0, 0.8, 0.75)
    th = ball(0.16, (-0.35, -0.15, 0.05), GLOVEM, seg=16)
    cuff = cyl(0.3, 0.4, (0.4, 0, 0.1), mat("cuff_m", "#F2F2EE", rough=0.5), rot=(0, math.radians(90), 0), verts=24)
    for o in (gb, th, cuff):
        o.parent = G
    key(G, "location", 100, (GX, 0, 1.5))
    key(G, "location", 125, (GX, 0, 0.32))
    key(G, "location", 140, (GX, 0, 0.6))
    key(G, "location", 155, (GX, 0, 0.32))
    # electron microscope column
    EX = 40.0
    box((14, 10, 0.1), (EX, 0, -0.05), mat("lab2_m", "#3A3E44", rough=0.6))
    box((14, 0.1, 8), (EX, 4, 4), mat("labw2_m", "#4A5462", rough=0.8))
    box((2.4, 1.4, 1.0), (EX, 0, 0.5), COLM, bevel=0.05)
    col = cyl(0.35, 3.0, (EX, 0, 2.5), COLM, verts=32)
    win = box((0.5, 0.6, 2.6), (EX, -0.3, 2.4))
    cut(col, win)
    for k in range(4):
        torus(0.36, 0.06, (EX, 0, 1.4 + k * 0.65), COPPER)
    beam = empty((EX, 0, 3.8))
    bc = cyl(0.015, 2.6, (0, 0, -1.3), EBEAM, verts=8)
    bc.parent = beam
    key(beam, "scale", 1, (1, 1, 0.001))
    key(beam, "scale", 190, (1, 1, 0.001))
    key(beam, "scale", 210, (1, 1, 1))
    cyl(0.15, 0.04, (EX, 0, 1.15), mat("sample_m", "#C9A044", rough=0.3, metal=0.8), verts=24)
    box((0.9, 0.05, 0.7), (EX + 1.5, -0.6, 1.4), mat("screen_m", "#1E2A3A", emit=0.2))
    # atoms grid
    AX = 70.0
    box((14, 10, 0.1), (AX, 0, -0.05), BLACKM)
    for i in range(-6, 7):
        for j in range(-6, 7):
            ball(0.16, (AX + i * 0.4 + (0.2 if j % 2 else 0), j * 0.35, 0.16), ATOMM, seg=16)
    sc_ = empty((AX - 3, 0, 2.5))
    sbm = cyl(0.02, 2.4, (0, 0, -1.2), EBEAM, verts=8)
    sbm.parent = sc_
    for k in range(6):
        f = 275 + k * 18
        key(sc_, "location", f, (AX - 2.6, -2.0 + k * 0.7, 2.5))
        key(sc_, "location", f + 16, (AX + 2.6, -2.0 + k * 0.7, 2.5))
    cams = cuts([(1, (0.0, -3.2, 1.4), (0, 0, 1.2), 34, (0.3, -3.0, 1.35), (0, 0, 1.2)),
                 (45, (0.3, -1.3, 1.25), (0, 0, 1.2), 40, (0.25, -1.2, 1.25), (0, 0, 1.2)),
                 (92, (GX + 1.6, -2.8, 1.4), (GX, 0, 0.4), 32, (GX + 1.4, -2.6, 1.3), (GX, 0, 0.4)),
                 (169, (EX + 2.4, -6.5, 3.0), (EX, 0, 2.2), 30, (EX + 2.0, -6.0, 2.8), (EX, 0, 2.2)),
                 (230, (EX + 0.6, -2.2, 2.4), (EX, 0, 2.2), 34, (EX + 0.5, -2.0, 2.3), (EX, 0, 2.0)),
                 (274, (AX + 1.5, -6.0, 4.0), (AX, 0, 0.0), 30, (AX + 1.0, -5.5, 3.6), (AX, 0, 0.0))])
    label(cams, "TOO COARSE", 47, 91, bad=True)
    label(cams, "BOXING GLOVES", 134, 168, bad=True)
    label(cams, "ELECTRON BEAM", 205, 273)
    label(cams, "SINGLE ATOMS", 300, N)


# ---------------- Gotthard Base Tunnel ----------------
HOTR = mat("hot_g", "#8A4A34", rough=0.85, emit=0.25, noise=("#B8502A", 6))
COOLR = mat("cool_g", "#7E7A74", rough=0.85, noise=("#66625C", 6))
HEATM = mat("heat_g", "#FF7A2A", emit=3.0, alpha=0.5)
HEATM.shadow_method = "NONE"
COLDM = mat("cold_g", "#BFF3FF", emit=2.0, alpha=0.6)
COLDM.shadow_method = "NONE"
CHILL = mat("chill_g", "#3FA8FF", emit=3.0)
DUCT = mat("duct_g", "#D8D2C0", rough=0.6)
TBMY = mat("tbmy_g", "#F2B632", rough=0.4, metal=0.4)
TBMG = mat("tbmg_g", "#3A5A3A", rough=0.5, metal=0.4)
LASER = mat("laser_g", "#FF2A2A", emit=10.0)
LASER.shadow_method = "NONE"
CRACKM = mat("crack_g", "#141210", rough=1.0)
PASTE = mat("paste_g", "#F2F6FA", rough=0.3)
PASTER = mat("paster_g", "#E8352C", rough=0.4)
WALNUT = mat("walnut_g", "#8A5A34", rough=0.8, noise=("#6E4626", 12))
THERMO = mat("thermo_g", "#E8352C", emit=1.5)
THERMB = mat("thermb_g", "#3FA8FF", emit=1.5)


def tunnel(y0, y1, m=HOTR, r=2.0, name="tun"):
    s = arch_shell(y0, y1, r0=r, r1=r + 0.6, m=m)
    box((2 * r, y1 - y0, 0.2), (0, (y0 + y1) / 2, 0.0), mat("floor_" + name, "#5A554E", rough=0.9))
    for x in (-0.5, 0.5):
        box((0.08, y1 - y0, 0.08), (x, (y0 + y1) / 2, 0.14), PIPER)
    return s


def tbm(loc, rotz=0.0, f_spin=(1, None), r=1.8):
    T = empty(loc)
    T.rotation_euler = (0, 0, rotz)
    parts = [cyl(r, 4.0, (0, -2.0, r), STEELB, rot=(math.radians(90), 0, 0), verts=48)]
    for k in range(3):
        parts.append(box((r * 1.4, 2.6, r * 1.2), (0, -5.5 - k * 2.9, r * 0.75), TBMG if k % 2 else TBMY, bevel=0.06))
    parts.append(cyl(0.12, 10.0, (r * 0.6, -9.0, r * 1.6), PIPER, rot=(math.radians(90), 0, 0), verts=12))
    for p in parts:
        p.parent = T
    H = empty((0, 0.05, r))
    H.parent = T
    disc = cyl(r * 0.98, 0.3, (0, 0, 0), TBMY, rot=(math.radians(90), 0, 0), verts=48)
    disc.parent = H
    for i in range(22):
        rr = 0.3 + (r - 0.45) * ((i * 0.618) % 1.0)
        a = i * 2.4
        c = cyl(0.12, 0.1, (rr * math.cos(a), 0.2, rr * math.sin(a)), STEELB, rot=(0, math.radians(90), 0), verts=16)
        c.parent = H
    for a in range(4):
        b = box((r * 1.9, 0.12, 0.16), (0, 0.18, 0), TBMG, rot=(0, math.radians(45 * a), 0))
        b.parent = H
    f0, f1 = f_spin
    spin(H, 1, 6, f0, f1 or N)
    return T


def shot_heat():
    sky_day(1.0)
    # garden hole with a thermometer (cut open toward the camera)
    soil = box((20, 10, 2.0), (0, 4.4, -1.0), SOILP)
    grass = box((20, 10, 0.06), (0, 4.4, 0.03), GRASSR)
    box((40, 20, 0.05), (0, 19.4, 0.0), GRASSR)
    cut(soil, box((1.0, 1.2, 1.7), (0, 0.0, -0.8)))
    cut(grass, box((1.0, 1.2, 0.5), (0, 0.0, 0.0)))
    box((1.0, 1.0, 0.05), (0, 0.1, -1.62), SOILD)
    Th = empty((0.0, 0.0, 0.6))
    cyl(0.04, 0.8, (0, 0, 0), GLASSM, verts=12).parent = Th
    bulb = ball(0.07, (0, 0, -0.42), THERMB, seg=12)
    bulb.parent = Th
    liq = cyl(0.02, 0.6, (0, 0, -0.1), THERMB, verts=8)
    liq.parent = Th
    key(Th, "location", 10, (0.0, 0.0, 0.6))
    key(Th, "location", 70, (0.0, 0.0, -0.9))
    key(liq, "scale", 40, (1, 1, 1))
    key(liq, "scale", 80, (1, 1, 0.4))
    # mountain cut-away with the deep tunnel
    MX = 200.0
    def mz(x, y):
        return mtn_z(x - MX, y) * 1.4
    terrain("mtn", mz, MX - 32, MX + 32, 0, 16, 0.5, snow=-99, steep=1.3)
    v, f = [], []
    xs = [MX - 32 + 0.5 * i for i in range(129)]
    for i, x in enumerate(xs):
        v += [(x, 0.0, -0.5), (x, 0.0, mz(x, 0.0))]
        if i:
            f.append((2 * i - 2, 2 * i, 2 * i + 1, 2 * i - 1))
    mesh_obj("section", v, f, [ROCKB], recalc=False)
    box((160, 60, 0.1), (MX, -30, 0.25), DIRT)
    P = empty((MX - 20.0, 0, 0.9))
    tb = cyl(0.4, 40.0, (20.0, 0, 0), HEATM, rot=(0, math.radians(90), 0), verts=24)
    tb.parent = P
    key(P, "scale", 1, (0.001, 1, 1))
    key(P, "scale", 100, (0.001, 1, 1))
    key(P, "scale", 140, (1, 1, 1))
    hl = curve_tube([(MX + 4.0, -0.05, 0.9), (MX + 4.0, -0.05, mz(MX + 4.0, 0) - 0.3)], 0.05, ARROWM)
    vis(hl, 110, 170)
    # hot tunnel interior
    TX = 400.0
    T = empty((TX, 0, 0))
    objs0 = set(bpy.data.objects)
    tunnel(-2, 30)
    for o in set(bpy.data.objects) - objs0 - {T}:
        if o.parent is None:
            o.parent = T
    T.location = (TX, 0, 0)
    for k in range(5):
        L = point_light((TX, 2 + k * 5, 3.2), 120, (1.0, 0.55, 0.3), radius=0.4, flicker=False)
        L.data.use_shadow = False
    puffs(lambda f: (TX + 0.6 * math.sin(f), 4.0 + (f % 9), 0.4), 160, N, every=2, m=HEATM, r=(0.04, 0.1), drift=(0, 0, 2.5), spread=1.4, life=30, seed=4)
    wk = person(TX + 0.6, 4.0, 0.1, s=1.6, shirt=mat("vest_g", "#FF8A1A", rough=0.5))
    # portal
    PX = 600.0
    box((40, 30, 0.1), (PX, 0, -0.05), GRASSR)
    face = box((16, 4, 8), (PX, 3.0, 4.0), ROCKB)
    cut(face, cyl(2.0, 6, (PX, 3.0, 2.0), rot=(math.radians(90), 0, 0), verts=32))
    cut(face, box((4.0, 6, 2.0), (PX, 3.0, 1.0)))
    arch_shell(0.6, 1.2, r0=2.0, r1=2.5, m=CONCR).location = (PX, 0, 0)
    for x in (-0.7, 0.7):
        box((0.1, 30, 0.1), (PX + x, -10, 0.05), PIPER)
    cams = cuts([(1, (1.6, -3.2, 1.0), (0, 0, -0.4), 30, (1.4, -3.0, 0.8), (0, 0, -0.7)),
                 (95, (MX, -46.0, 8.0), (MX, 0, 6.0), 28, (MX + 3.0, -44.0, 7.0), (MX + 2.0, 0, 5.0)),
                 (172, (TX + 1.2, -1.2, 1.6), (TX + 0.3, 4.0, 1.3), 26, (TX + 1.0, -0.8, 1.5), (TX + 0.3, 4.0, 1.3)),
                 (264, (PX + 6.0, -12.0, 3.0), (PX, 2.0, 2.5), 28, (PX + 5.0, -11.0, 2.8), (PX, 2.0, 2.5))])
    label(cams, "COOLER", 76, 94)
    label(cams, "2 KM DEEP", 112, 171)
    label(cams, "45°C", 178, 263, bad=True)
    label(cams, "GOTTHARD", 280, N)


def shot_cool():
    sky_day(0.6)
    hot = tunnel(-2, 30, m=HOTR, name="h")
    cold = arch_shell(-2, 30, r0=1.99, r1=2.05, m=COOLR)
    vis(cold, 150, N + 1)
    Ls = []
    for k in range(5):
        L = point_light((0, 2 + k * 5, 3.2), 120, (1.0, 0.55, 0.3), radius=0.4, flicker=False)
        L.data.use_shadow = False
        key(L.data, "color", 140, (1.0, 0.55, 0.3))
        key(L.data, "color", 180, (0.75, 0.88, 1.0))
    for x in (-1.55, -1.3):
        cyl(0.1, 32, (x, 14, 0.5), PIPER, rot=(math.radians(90), 0, 0), verts=16)
        stream([(x, -2, 0.62), (x, 30, 0.62)], 30, CHILL, t0=10, every=8, travel=90, r=0.05)
    du = cyl(0.45, 26, (1.0, 17, 3.1), DUCT, rot=(math.radians(90), 0, 0), verts=24)
    for k in range(14):
        torus(0.46, 0.03, (1.0, 5 + k * 1.8, 3.1), PIPER, rot=(math.radians(90), 0, 0))
    puffs(lambda f: (1.0, 3.8, 3.0), 80, N, every=1, m=COLDM, r=(0.05, 0.1), drift=(0, -2.0, -1.6), spread=0.3, life=30, seed=2)
    # home air conditioner
    AX = 60.0
    box((10, 0.1, 6), (AX, 2.0, 3), mat("room_g", "#4A5462", rough=0.8))
    box((10, 8, 0.1), (AX, -2, -0.05), mat("flr_g", "#B8A88A", rough=0.6))
    box((1.8, 0.4, 0.55), (AX, 1.75, 2.6), WHITEA, bevel=0.08)
    for k in range(5):
        box((1.6, 0.02, 0.03), (AX, 1.54, 2.42 + k * 0.03), mat("vent_g", "#B8BEC4"))
    puffs(lambda f: (AX, 1.5, 2.4), 118, 180, every=1, m=COLDM, r=(0.03, 0.07), drift=(0, -2.0, -0.8), spread=0.7, life=28, seed=3)
    # thermometer reading
    Th = empty((0.0, 6.0, 1.4))
    cyl(0.08, 1.4, (0, 0, 0), GLASSM, verts=16).parent = Th
    ball(0.13, (0, 0, -0.75), THERMB, seg=16).parent = Th
    lq = empty((0, 0, -0.7))
    lq.parent = Th
    cyl(0.045, 1.2, (0, 0, 0.6), THERMO, verts=12).parent = lq
    key(lq, "scale", 180, (1, 1, 1.0))
    key(lq, "scale", 240, (1, 1, 0.45))
    cams = cuts([(1, (0.6, -1.5, 1.0), (-1.3, 6.0, 0.6), 28, (0.5, -1.2, 1.0), (-1.3, 6.0, 0.6)),
                 (77, (-0.6, -1.6, 1.6), (1.0, 4.0, 2.6), 26, (-0.5, -1.3, 1.5), (1.0, 4.0, 2.5)),
                 (121, (AX + 1.6, -3.8, 1.8), (AX, 1.7, 2.2), 30, (AX + 1.4, -3.6, 1.8), (AX, 1.7, 2.2)),
                 (177, (0.9, 2.6, 1.6), (0.0, 6.0, 1.3), 30, (0.8, 2.8, 1.6), (0.0, 6.0, 1.2))])
    label(cams, "CHILLED WATER", 34, 76, size=0.34)
    label(cams, "COLD AIR", 100, 120)
    label(cams, "LIKE AN AC", 150, 176)
    label(cams, "UNDER 28°C", 218, N)


def shot_tbm():
    sky_day(0.6)
    # drill and blast
    box((8, 0.8, 5), (0, 3.0, 2.2), ROCKB)
    tunnel(-6, 2.6, m=COOLR, name="a")
    for i in range(12):
        x, z = -1.2 + (i % 4) * 0.8, 0.8 + (i // 4) * 0.8
        cyl(0.05, 0.1, (x, 2.58, z), CRACKM, rot=(math.radians(90), 0, 0), verts=8)
    for f in (40, 72):
        fl = ball(1.6, (0, 2.4, 1.6), FLASHR, seg=16)
        pop_in(fl, f, 3)
        pop_out(fl, f + 4, 5)
        splash((0, 2.4, 1.2), f + 1, n=18, seed=f, m=ROCKA, h=1.6, spread=1.6)
    for k in range(4):
        L = point_light((0, -1 + k * 2.5, 3.2), 60, (1.0, 0.88, 0.7), radius=0.3, flicker=False)
        L.data.use_shadow = False
    # TBM
    BX = 40.0
    objs0 = set(bpy.data.objects)
    shb = tunnel(-20, 2.0, m=COOLR, name="b")
    cut(shb, box((4, 30, 7), (-2.4, -8, 2)))
    face = box((8, 2.0, 6), (0, 3.0, 2.0), GHOSTR)
    box((8, 0.3, 6), (0, 4.2, 2.0), ROCKB)
    for o in set(bpy.data.objects) - objs0:
        o.location.x += BX
    T = tbm((BX, 0.0, 0.0), f_spin=(93, N))
    key(T, "location", 93, (BX, -0.6, 0.0))
    key(T, "location", 209, (BX, 1.9, 0.0))
    for k in range(5):
        L = point_light((BX, -16 + k * 4, 3.4), 60, (1.0, 0.88, 0.7), radius=0.3, flicker=False)
        L.data.use_shadow = False
    puffs(lambda f: (BX + (f % 7 - 3) * 0.3, 2.0, 0.3 + (f % 5) * 0.6), 120, 209, every=1, m=DUSTA, r=(0.05, 0.12), drift=(0, -0.8, 0.4), spread=0.5, life=24, seed=6)
    # one disc cutter on rock, then a nutcracker
    CX = 80.0
    box((6, 3, 2), (CX, 0, -1.0), ROCKB)
    W = empty((CX - 1.0, 0, 0.42))
    wh = cyl(0.4, 0.12, (0, 0, 0), STEELB, rot=(math.radians(90), 0, 0), verts=32)
    wh.parent = W
    key(W, "location", 210, (CX - 1.0, 0, 0.42))
    key(W, "location", 237, (CX + 0.8, 0, 0.38))
    spin(W, 1, 2, 210, 237)
    rnd = random.Random(8)
    for i in range(10):
        x = CX - 0.8 + i * 0.17
        for s_ in (-1, 1):
            c = box((0.02, 0.5, 0.012), (x, s_ * 0.3, 0.006), CRACKM, rot=(0, 0, s_ * rnd.uniform(0.3, 0.8)))
            pop_in(c, 212 + i * 2, 4)
    splash((CX, 0, 0.1), 220, n=12, seed=9, m=ROCKA, h=0.6, spread=0.6)
    NX = 120.0
    box((6, 4, 0.1), (NX, 0, -0.05), DESK)
    nut = ball(0.22, (NX, 0, 0.42), WALNUT, seg=16)
    key(nut, "scale", 250, (1, 1, 1))
    key(nut, "scale", 262, (1.4, 1.4, 0.45))
    A1 = empty((NX - 0.8, 0, 0.42))
    A2 = empty((NX - 0.8, 0, 0.42))
    box((1.6, 0.1, 0.08), (0.8, 0, 0.27), BRASS).parent = A1
    box((1.6, 0.1, 0.08), (0.8, 0, -0.27), BRASS).parent = A2
    key(A1, "rotation_euler", 242, (0, math.radians(-12), 0))
    key(A2, "rotation_euler", 242, (0, math.radians(12), 0))
    key(A1, "rotation_euler", 262, (0, math.radians(3), 0))
    key(A2, "rotation_euler", 262, (0, math.radians(-3), 0))
    cams = cuts([(1, (1.0, -3.5, 1.6), (0, 2.6, 1.5), 28, (0.8, -3.2, 1.5), (0, 2.6, 1.5)),
                 (93, (BX + 0.8, 3.9, 2.2), (BX, 0, 1.8), 26, (BX + 0.6, 3.95, 2.1), (BX, 0.5, 1.8)),
                 (150, (BX - 8.0, -7.0, 2.6), (BX, -4.0, 1.6), 26, (BX - 7.5, -6.0, 2.5), (BX, -3.0, 1.6)),
                 (210, (CX + 0.4, -1.8, 0.9), (CX, 0, 0.3), 32, (CX + 0.6, -1.7, 0.85), (CX + 0.2, 0, 0.3)),
                 (238, (NX + 0.2, -2.2, 1.0), (NX - 0.1, 0, 0.42), 32, (NX + 0.2, -2.0, 0.95), (NX - 0.1, 0, 0.42))])
    label(cams, "57 KM", 16, 60)
    label(cams, "FOREVER", 68, 92, bad=True)
    label(cams, "BORING MACHINE", 152, 209, size=0.34)
    label(cams, "CRACKS ROCK", 212, 237)
    label(cams, "NUTCRACKER", 244, N)


def helix(L, r, turns, n=160, z0=0.0):
    return [(r * math.cos(2 * math.pi * turns * i / n), r * math.sin(2 * math.pi * turns * i / n), z0 + L * i / n) for i in range(n + 1)]


def shot_squeeze():
    sky_day(0.6)
    # rigid lining crushed by soft rock
    soft = mat("soft_g", "#7A6A5A", rough=0.9, noise=("#665646", 8))
    R = empty((0, 0, 0))
    ring = arch_shell(0, 6, r0=2.0, r1=2.3, m=CONCR)
    ring.parent = R
    box((7, 6, 0.2), (0, 3, -0.1), mat("floorq_g", "#5A554E", rough=0.9))
    box((10, 0.3, 7), (0, 6.2, 2.5), soft)
    for x in (-3.4, 3.4):
        P = box((2.0, 6, 5), (x, 3, 2.2), soft)
        key(P, "location", 20, (x, 3, 2.2))
        key(P, "location", 137, (x * 0.88, 3, 2.2))
    top = box((6, 6, 1.6), (0, 3, 5.2), soft)
    key(top, "location", 20, (0, 3, 5.2))
    key(top, "location", 137, (0, 3, 4.7))
    key(R, "scale", 20, (1, 1, 1))
    key(R, "scale", 137, (0.86, 1, 0.9))
    rnd = random.Random(3)
    for i in range(16):
        a = rnd.uniform(0.2, math.pi - 0.2)
        c = box((0.04, 0.02, rnd.uniform(0.4, 0.9)), (2.0 * math.cos(a) * 0.98, -0.02, 2.0 + 2.0 * math.sin(a) * 0.98), CRACKM, rot=(0, rnd.uniform(-0.6, 0.6), 0))
        c.parent = R
        pop_in(c, 98 + i * 2, 4)
    for k in range(3):
        L = point_light((0, 1 + k * 2, 3.0), 50, (1.0, 0.88, 0.7), radius=0.3, flicker=False)
        L.data.use_shadow = False
    # toothpaste
    PX = 40.0
    box((6, 4, 0.1), (PX, 0, -0.05), mat("sink_g", "#E8E8EA", rough=0.3))
    tube = cyl(0.25, 1.4, (PX - 0.4, 0, 0.3), PASTE, rot=(0, math.radians(90), 0), verts=24)
    cyl(0.1, 0.15, (PX + 0.37, 0, 0.3), PASTER, rot=(0, math.radians(90), 0), verts=16)
    key(tube, "scale", 62, (1, 1, 1))
    key(tube, "scale", 92, (0.55, 1.15, 1))
    rib = empty((PX + 0.45, 0, 0.3))
    cyl(0.07, 1.0, (0.5, 0, 0), PASTE, rot=(0, math.radians(90), 0), verts=12).parent = rib
    key(rib, "scale", 64, (0.001, 1, 1))
    key(rib, "scale", 94, (1, 1, 1))
    # sliding steel rings
    SX = 80.0
    box((7, 10, 0.2), (SX, 3, -0.1), mat("floorr_g", "#5A554E", rough=0.9))
    for x in (-3.3, 3.3):
        P = box((2.0, 10, 5), (SX + x, 3, 2.2), soft)
        key(P, "location", 150, (SX + x, 3, 2.2))
        key(P, "location", 240, (SX + x * 0.93, 3, 2.2))
    for k in range(6):
        Rg = empty((SX, k * 1.2, 0))
        s1 = arch_shell(-0.12, 0.12, r0=2.0, r1=2.15, m=STEELB, seg=24)
        s1.parent = Rg
        for a in (0.5, math.pi - 0.5):
            cl = box((0.25, 0.3, 0.3), (2.07 * math.cos(a), 0, 2.0 + 2.07 * math.sin(a)), mat("clamp_g", "#FFD24A", emit=1.5), rot=(0, -a, 0))
            cl.parent = Rg
        key(Rg, "scale", 150, (1, 1, 1))
        key(Rg, "scale", 240, (0.92, 1, 0.94))
    # spring
    GX = 120.0
    box((6, 4, 0.1), (GX, 0, -0.05), DESK)
    Sp = empty((GX, 0, 0.0))
    curve_tube(helix(1.2, 0.3, 8), 0.035, STEELB).parent = Sp
    plate = box((0.8, 0.8, 0.06), (GX, 0, 1.25), BRASS)
    for f, s_ in ((246, 1.0), (262, 0.6), (278, 1.0), (292, 0.65), (308, 1.0)):
        key(Sp, "scale", f, (1, 1, s_))
        key(plate, "location", f, (GX, 0, 1.2 * s_ + 0.05))
    cams = cuts([(1, (1.6, -7.0, 2.4), (0, 3, 2.0), 32, (1.4, -6.6, 2.3), (0, 3, 2.0)),
                 (60, (PX + 0.3, -2.4, 1.0), (PX + 0.2, 0, 0.3), 30, (PX + 0.3, -2.2, 0.95), (PX + 0.3, 0, 0.3)),
                 (96, (-1.2, -5.4, 1.6), (0.6, 2, 2.6), 30, (-1.1, -5.2, 1.6), (0.6, 2, 2.6)),
                 (138, (SX + 1.4, -6.4, 2.2), (SX, 3, 2.0), 30, (SX + 1.2, -6.0, 2.2), (SX, 3, 2.0)),
                 (245, (GX + 1.4, -2.6, 1.0), (GX, 0, 0.7), 30, (GX + 1.3, -2.4, 1.0), (GX, 0, 0.7))])
    label(cams, "SOFT ROCK", 24, 59, bad=True)
    label(cams, "TOOTHPASTE", 74, 95, bad=True)
    label(cams, "CRUSHED", 98, 137, bad=True)
    label(cams, "SLIDING RINGS", 170, 199)
    label(cams, "GIVE WAY", 212, 244)
    label(cams, "LIKE A SPRING", 247, N)


def shot_meet():
    sky_day(0.6)
    # tunnel along x, two machines meeting in the middle
    objs0 = set(bpy.data.objects)
    shm = tunnel(-24, 24, m=COOLR, name="m")
    cut(shm, box((4, 60, 7), (-2.4, 0, 2)))
    G = empty((0, 0, 0))
    for o in set(bpy.data.objects) - objs0 - {G}:
        if o.parent is None:
            o.parent = G
    G.rotation_euler = (0, 0, math.radians(90))
    box((60, 1.0, 7), (0, 3.2, 2.5), ROCKB)
    box((60, 4, 1.0), (0, 1.0, 5.2), ROCKB)
    wall = box((0.6, 4.4, 4.6), (0, 0.8, 2.2), ROCKB)
    key(wall, "scale", 84, (1, 1, 1))
    key(wall, "scale", 88, (0.001, 1, 1))
    splash((0, 0, 1.8), 85, n=30, seed=5, m=ROCKA, h=2.0, spread=2.0)
    T1 = tbm((-12, 0, 0), rotz=math.radians(-90), f_spin=(1, 88))
    T2 = tbm((12, 0, 0), rotz=math.radians(90), f_spin=(1, 88))
    key(T1, "location", 1, (-14, 0, 0))
    key(T1, "location", 84, (-0.35, 0, 0))
    key(T2, "location", 1, (14, 0, 0))
    key(T2, "location", 84, (0.35, 0, 0))
    for k in range(7):
        L = point_light((-18 + k * 6, 0, 3.4), 60, (1.0, 0.88, 0.7), radius=0.3, flicker=False)
        L.data.use_shadow = False
    las = empty((-23.0, 0.9, 3.0))
    cyl(0.012, 1.0, (0, 0, 0.5), LASER, verts=8).parent = las
    las.rotation_euler = (0, math.radians(90), 0)
    key(las, "scale", 1, (1, 1, 0.001))
    key(las, "scale", 140, (1, 1, 0.001))
    key(las, "scale", 160, (1, 1, 18.9))
    tg = box((0.05, 0.4, 0.4), (-4.1, 0.9, 3.0), mat("target_g", "#FFD24A", emit=2.0))
    box((0.3, 0.2, 0.25), (-23.0, 0.9, 3.0), BODYB)
    cams = cuts([(1, (0, -34.0, 6.0), (0, 0, 1.8), 26, (0, -32.0, 5.6), (0, 0, 1.8)),
                 (70, (2.5, -6.5, 2.6), (0, 0, 1.8), 26, (2.3, -6.2, 2.5), (0, 0, 1.8)),
                 (131, (-17.0, -1.6, 3.4), (-8.0, 0.9, 3.0), 30, (-15.5, -1.5, 3.4), (-6.0, 0.9, 3.0)),
                 (180, (0, -30.0, 5.5), (0, 0, 1.8), 26, (0, -27.0, 5.0), (0, 0, 1.8))])
    label(cams, "BOTH ENDS", 22, 69)
    label(cams, "8 CM APART", 88, 130)
    label(cams, "LASERS", 150, 179)


# ---------------- Pressure Cookers ----------------
ALUM = mat("alum_c", "#C9CED4", rough=0.25, metal=0.9)
ALUMD = mat("alumd_c", "#9AA0A6", rough=0.3, metal=0.9)
BLACKC = mat("blackc_c", "#1E1F22", rough=0.5)
RUBBER = mat("rubber_c", "#2A2A2C", rough=0.7)
DAL = mat("dal_c", "#E8B53A", rough=0.4, noise=("#D49A28", 30))
WATC = mat("wat_c", "#7FB8D8", rough=0.05, alpha=0.75, spec=0.8)
IRONC = mat("iron_c", "#3E3A36", rough=0.6, metal=0.6, noise=("#5A4434", 12))
GHOSTI = mat("ghosti_c", "#5A5650", alpha=0.25, rough=0.5)
STEAMC = mat("steam_c", "#F2F4F6", rough=1.0, alpha=0.55)
STEAMC.shadow_method = "NONE"
HOTB = mat("hotb_c", "#FF8A3A", emit=2.5, alpha=0.8)
BRICKC = mat("brick_c", "#A8553A", rough=0.9, noise=("#8A4430", 20))
TILEC = mat("tile_c", "#E8E2D6", rough=0.3, noise=("#D8D2C6", 40))
COUNTER = mat("counter_c", "#4A4E54", rough=0.4, noise=("#3A3E44", 20))
RINGM = mat("ringm_c", "#FFD24A", emit=3.0, alpha=0.7)
RINGM.shadow_method = "NONE"


def kitchen(x=0.0):
    box((12, 14, 0.9), (x, 1.0, -0.45), COUNTER, bevel=0.02)
    box((14, 0.1, 6), (x, 6.0, 2.0), mat("ktile_c", "#3E5A6A", rough=0.4, noise=("#4E6A7A", 30)))


def stove(x, y=0.0, f0=1):
    box((1.6, 0.9, 0.12), (x, y, 0.06), BLACKC, bevel=0.03)
    box((1.55, 0.85, 0.01), (x, y, 0.125), mat("glasstop_c", "#141416", rough=0.05, metal=0.3))
    torus(0.16, 0.025, (x - 0.4, y, 0.15), ALUMD)
    for i in range(16):
        a = i * 2 * math.pi / 16
        c = cyl(0.025, 0.08, (x - 0.4 + 0.16 * math.cos(a), y + 0.16 * math.sin(a), 0.2), BLUEF, verts=8, r2=0.0)
        pop_in(c, f0, 6)
    for d in (-0.15, 0.15):
        box((0.6, 0.03, 0.03), (x - 0.4, y + d, 0.19), BLACKC)
        box((0.03, 0.6, 0.03), (x - 0.4 + d, y, 0.19), BLACKC)
    return (x - 0.4, y, 0.2)


def open_pot(c, r=0.38, h=0.4, m=ALUM):
    x, y, z = c
    o = cyl(r, h, (x, y, z + h / 2), m, verts=48)
    cut(o, cyl(r - 0.025, h, (x, y, z + h / 2 + 0.025), verts=48))
    torus(r, 0.015, (x, y, z + h), m)
    for s in (-1, 1):
        box((0.14, 0.05, 0.04), (x + s * (r + 0.06), y, z + h * 0.85), BLACKC, bevel=0.01)
    return o


def thermo(loc, f_rise, f_top, h0=0.2, h1=0.75, tilt=0.0):
    Th = empty(loc)
    Th.rotation_euler = (0, tilt, 0)
    cyl(0.03, 1.0, (0, 0, 0.5), GLASSM, verts=12).parent = Th
    ball(0.05, (0, 0, 0.0), THERMO, seg=12).parent = Th
    L = empty((0, 0, 0.02))
    L.parent = Th
    cyl(0.016, 1.0, (0, 0, 0.5), THERMO, verts=8).parent = L
    for k in range(9):
        box((0.04, 0.005, 0.005), (0.035, 0, 0.12 + k * 0.1), BLACKC).parent = Th
    key(L, "scale", 1, (1, 1, h0))
    key(L, "scale", f_rise, (1, 1, h0))
    key(L, "scale", f_top, (1, 1, h1))
    return Th, L


def cooker(c, cutaway=False, weight_lift=None, plug_melt=None, f_steam=None):
    x, y, z = c
    body = cyl(0.5, 0.62, (x, y, z + 0.31), ALUM, verts=56)
    cut(body, cyl(0.47, 0.62, (x, y, z + 0.34), verts=56))
    lid = cyl(0.49, 0.05, (x, y, z + 0.64), ALUM, verts=56)
    torus(0.475, 0.022, (x, y, z + 0.6), RUBBER)
    box((0.9, 0.08, 0.06), (x + 0.75, y, z + 0.68), BLACKC, bevel=0.02)
    box((0.9, 0.08, 0.06), (x + 0.75, y, z + 0.56), BLACKC, bevel=0.02)
    box((0.12, 0.12, 0.08), (x, y, z + 0.71), BLACKC, bevel=0.02)
    if cutaway:
        for o in (body, lid):
            cut(o, box((1.4, 0.8, 1.6), (x, y - 0.4, z + 0.5)))
        box((0.94, 0.4, 0.5), (x, y + 0.2, z + 0.28), WATC)
    vt = cyl(0.025, 0.16, (x - 0.22, y, z + 0.74), ALUMD, verts=12)
    W = empty((x - 0.22, y, z + 0.82))
    wgt = cyl(0.075, 0.14, (0, 0, 0.07), BLACKC, verts=24)
    cap = ball(0.05, (0, 0, 0.16), BLACKC, seg=12)
    for o in (wgt, cap):
        o.parent = W
    if weight_lift:
        for f in range(weight_lift[0], weight_lift[1], 6):
            key(W, "location", f, (x - 0.22, y, z + 0.82))
            key(W, "location", f + 3, (x - 0.22, y, z + 0.9))
        puffs(lambda f: (x - 0.22, y, z + 0.84), weight_lift[0], weight_lift[1], every=1, m=STEAMC, r=(0.03, 0.07), drift=(0, 0, 1.4), spread=0.12, life=24, seed=3)
    pl = cyl(0.04, 0.05, (x + 0.2, y, z + 0.69), mat("plug_c", "#D8D2C0", rough=0.5), verts=16)
    if plug_melt:
        key(pl, "scale", plug_melt, (1, 1, 1))
        key(pl, "scale", plug_melt + 20, (1.5, 1.5, 0.0))
        puffs(lambda f: (x + 0.2, y, z + 0.7), plug_melt + 12, plug_melt + 80, every=1, m=STEAMC, r=(0.04, 0.09), drift=(0, 0, 1.5), spread=0.1, life=26, seed=5)
    return body, W


def shot_pot():
    sky_day(0.7)
    kitchen()
    b = stove(0.4)
    open_pot(b)
    bx, by, bz = b
    W = empty((bx, by, bz + 0.03))
    w = cyl(0.355, 0.36, (0, 0, 0.18), WATC, verts=40)
    w.parent = W
    d = cyl(0.354, 0.02, (0, 0, 0.36), DAL, verts=40)
    d.parent = W
    key(W, "scale", 80, (1, 1, 1))
    key(W, "scale", 150, (1, 1, 0.55))
    rnd = random.Random(2)
    for i in range(40):
        bb = ball(rnd.uniform(0.02, 0.04), (bx + rnd.uniform(-0.25, 0.25), by + rnd.uniform(-0.25, 0.25), bz + 0.3), WATC, seg=8)
        f0 = 1 + (i * 7) % 300
        for k in range(3):
            ff = f0 + k * 100
            if ff + 8 > N:
                break
            key(bb, "scale", ff, (0.3, 0.3, 0.3))
            key(bb, "scale", ff + 6, (1, 1, 0.6))
            key(bb, "scale", ff + 8, (0, 0, 0))
    puffs(lambda f: (bx, by, bz + 0.45), 1, N, every=2, m=STEAMC, r=(0.03, 0.08), drift=(0, 0, 1.4), spread=0.25, life=32, seed=1)
    Th, L = thermo((bx + 0.18, by - 0.1, bz + 0.08), 160, 230, 0.2, 0.62, tilt=math.radians(15))
    cams = cuts([(1, (2.0, -2.6, 1.5), (0.0, 0, 0.4), 30, (1.8, -2.4, 1.4), (0.0, 0, 0.4)),
                 (82, (bx + 0.5, by - 1.2, bz + 1.1), (bx, by, bz + 0.3), 32, (bx + 0.45, by - 1.1, bz + 1.05), (bx, by, bz + 0.3)),
                 (148, (bx + 0.6, by - 1.0, bz + 0.6), (bx + 0.25, by - 0.1, bz + 0.6), 34, (bx + 0.55, by - 0.95, bz + 0.65), (bx + 0.25, by - 0.1, bz + 0.65)),
                 (256, (bx - 0.6, by - 1.6, bz + 0.9), (bx, by, bz + 1.0), 30, (bx - 0.6, by - 1.6, bz + 1.1), (bx, by, bz + 1.3))])
    label(cams, "FOREVER", 64, 81, bad=True)
    label(cams, "BOILS AWAY", 118, 147, bad=True)
    label(cams, "100°C MAX", 222, 255, bad=True)
    label(cams, "STEAM", 286, N)


def digester(c, ghost=False):
    x, y, z = c
    m = GHOSTI if ghost else IRONC
    parts = [cyl(0.42, 0.9, (x, y, z + 0.45), m, verts=40), cyl(0.46, 0.06, (x, y, z + 0.03), IRONC, verts=40)]
    for s in (-1, 1):
        parts.append(box((0.08, 0.12, 1.4), (x + s * 0.55, y, z + 0.6), IRONC, bevel=0.02))
    parts.append(box((1.3, 0.14, 0.1), (x, y, z + 1.3), IRONC, bevel=0.02))
    return parts


def shot_papin():
    sky_day(0.7)
    box((14, 14, 0.1), (0, 0, -0.05), mat("stone_c", "#8E8A82", rough=0.9, noise=("#76726A", 8)))
    box((14, 0.1, 6), (0, 6.0, 3.0), BRICKC)
    box((1.4, 1.0, 0.5), (0, 0, 0.25), BRICKC, bevel=0.03)
    for i in range(10):
        f = ball(0.06, (-0.3 + i * 0.07, -0.45, 0.2), HOTB, seg=8)
    digester((0, 0, 0.5))
    lid = cyl(0.44, 0.08, (0, 0, 1.52), IRONC, verts=40)
    key(lid, "location", 46, (0, 0, 1.52))
    key(lid, "location", 80, (0, 0, 1.44))
    scr = empty((0, 0, 1.8))
    cyl(0.04, 0.5, (0, 0, 0), IRONC, verts=12).parent = scr
    box((0.5, 0.05, 0.05), (0, 0, 0.25), IRONC).parent = scr
    key(scr, "location", 46, (0, 0, 1.8))
    key(scr, "location", 80, (0, 0, 1.7))
    spin(scr, 2, 3, 46, 80)
    # cutaway with bouncing steam
    GX = 30.0
    box((14, 14, 0.1), (GX, 0, -0.05), mat("stone2_c", "#8E8A82", rough=0.9))
    box((14, 0.1, 6), (GX, 6.0, 3.0), BRICKC)
    digester((GX, 0, 0.0), ghost=True)
    cyl(0.44, 0.08, (GX, 0, 0.94), IRONC, verts=40)
    cyl(0.4, 0.35, (GX, 0, 0.2), WATC, verts=40)
    rnd = random.Random(4)
    for i in range(30):
        b = ball(0.035, (GX, 0, 0.6), STEAMC, seg=8)
        for f in range(128, 206, 5):
            key(b, "location", f, (GX + rnd.uniform(-0.35, 0.35), rnd.uniform(-0.35, 0.35), rnd.uniform(0.45, 0.85)))
    for k in range(6):
        a = k * math.pi / 3
        ar = arrow_obj((GX + 0.3 * math.cos(a), 0.3 * math.sin(a) - 0.4, 0.3), 0.6, m=HOTB)
        ar.rotation_euler = (0, math.radians(180), 0)
        pop_in(ar, 182 + k, 6, final=(0.6, 0.6, 0.6))
    Th, L = thermo((GX + 0.9, -0.5, 0.1), 225, 320, 0.45, 0.85)
    # faster: a clock
    CX = 60.0
    box((14, 14, 0.1), (CX, 0, -0.05), COUNTER)
    box((14, 0.1, 6), (CX, 6.0, 3.0), mat("ktile2_c", "#3E5A6A", rough=0.4))
    cyl(0.9, 0.06, (CX, 5.9, 1.8), WHITEA, rot=(math.radians(90), 0, 0), verts=48)
    torus(0.9, 0.04, (CX, 5.87, 1.8), ALUMD, rot=(math.radians(90), 0, 0))
    hand_ = empty((CX, 5.83, 1.8))
    box((0.05, 0.01, 0.75), (0, 0, 0.33), BLACKC).parent = hand_
    key(hand_, "rotation_euler", 334, (0, 0, 0))
    key(hand_, "rotation_euler", N, (0, math.radians(270), 0))
    bowl = open_pot((CX, 0.6, 0.0), r=0.3, h=0.25, m=ALUM)
    cyl(0.28, 0.02, (CX, 0.6, 0.2), DAL, verts=40)
    puffs(lambda f: (CX, 0.6, 0.3), 334, N, every=2, m=STEAMC, r=(0.05, 0.1), drift=(0, 0, 1.2), spread=0.2, life=30, seed=2)
    cams = cuts([(1, (1.6, -3.0, 1.6), (0, 0, 1.1), 30, (1.4, -2.8, 1.5), (0, 0, 1.1)),
                 (82, (0.5, -1.4, 1.9), (0, 0, 1.55), 32, (0.45, -1.3, 1.85), (0, 0, 1.55)),
                 (128, (GX + 0.5, -2.4, 1.0), (GX, 0, 0.55), 32, (GX + 0.4, -2.2, 1.0), (GX, 0, 0.55)),
                 (206, (GX + 1.3, -1.8, 0.9), (GX + 0.9, -0.5, 0.65), 32, (GX + 1.25, -1.7, 0.95), (GX + 0.9, -0.5, 0.75)),
                 (334, (CX + 0.6, -2.6, 1.3), (CX, 3.0, 1.1), 26, (CX + 0.5, -2.4, 1.25), (CX, 3.0, 1.1))])
    label(cams, "1679", 8, 45)
    label(cams, "LOCKED LID", 84, 127)
    label(cams, "TRAPPED STEAM", 152, 205, size=0.36)
    label(cams, "HOTTER", 241, 299)
    label(cams, "120°C", 300, 333)
    label(cams, "FASTER", 376, N)


def shot_burst():
    sky_day(0.7)
    box((14, 14, 0.1), (0, 0, -0.05), mat("stone3_c", "#8E8A82", rough=0.9))
    box((14, 0.1, 6), (0, 6.0, 3.0), BRICKC)
    P = empty((0, 0, 0))
    for o in digester((0, 0, 0)):
        o.parent = P
    lidb = cyl(0.44, 0.08, (0, 0, 0.94), IRONC, verts=40)
    lidb.parent = P
    for f in range(10, 70, 4):
        s = 1 + 0.06 * (f - 10) / 60 + (0.01 if (f // 4) % 2 else 0)
        key(P, "scale", f, (s, s, 1 + 0.03 * (f - 10) / 60))
    rnd = random.Random(1)
    for i in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        c = box((0.02, 0.01, rnd.uniform(0.15, 0.3)), (0.44 * math.cos(a), 0.44 * math.sin(a), rnd.uniform(0.3, 0.7)), CRACKM, rot=(0, rnd.uniform(-0.5, 0.5), a))
        pop_in(c, 40 + i * 3, 3)
    puffs(lambda f: (0.4, -0.2, 0.5), 50, 72, every=1, m=STEAMC, r=(0.04, 0.08), drift=(0.6, -0.4, 0.8), spread=0.2, life=20, seed=6)
    # balloon
    BX = 30.0
    box((14, 14, 0.1), (BX, 0, -0.05), COUNTER)
    box((14, 0.1, 6), (BX, 6.0, 3.0), mat("ktile3_c", "#3E5A6A", rough=0.4))
    bl = ball(0.3, (BX, 0, 1.2), BALL, seg=32)
    bl.scale = (0.4, 0.4, 0.45)
    key(bl, "scale", 72, (0.4, 0.4, 0.45))
    key(bl, "scale", 100, (1.3, 1.3, 1.45))
    key(bl, "scale", 101, (0, 0, 0))
    cyl(0.03, 0.12, (BX, 0, 0.75), BALL, verts=12)
    splash((BX, 0, 1.2), 101, n=16, seed=2, m=BALL, h=0.8, spread=1.0)
    fl = ball(0.6, (BX, 0, 1.2), FLASHR, seg=16)
    pop_in(fl, 100, 2)
    pop_out(fl, 103, 4)
    # lever safety valve
    VX = 60.0
    box((14, 14, 0.1), (VX, 0, -0.05), mat("stone4_c", "#8E8A82", rough=0.9))
    box((14, 0.1, 6), (VX, 6.0, 3.0), BRICKC)
    digester((VX, 0, 0))
    cyl(0.44, 0.08, (VX, 0, 0.94), IRONC, verts=40)
    cyl(0.03, 0.1, (VX, 0, 1.02), IRONC, verts=12)
    box((0.05, 0.08, 0.3), (VX - 0.3, 0, 1.12), IRONC)
    Lv = empty((VX - 0.3, 0, 1.26))
    box((1.2, 0.05, 0.04), (0.6, 0, 0), IRONC).parent = Lv
    wt = cyl(0.09, 0.16, (1.05, 0, -0.1), IRONC, verts=16)
    wt.parent = Lv
    for f in range(196, N, 16):
        key(Lv, "rotation_euler", f, (0, 0, 0))
        key(Lv, "rotation_euler", f + 6, (0, math.radians(-10), 0))
        key(Lv, "rotation_euler", f + 13, (0, 0, 0))
    key(Lv, "rotation_euler", 1, (0, 0, 0))
    puffs(lambda f: (VX, 0, 1.08), 198, N, every=2, m=STEAMC, r=(0.03, 0.06), drift=(0, 0, 1.6), spread=0.1, life=26, seed=7)
    cams = cuts([(1, (1.4, -2.8, 1.3), (0, 0, 0.7), 30, (1.2, -2.5, 1.2), (0, 0, 0.7)),
                 (72, (BX + 0.4, -3.0, 1.4), (BX, 0, 1.2), 32, (BX + 0.3, -2.8, 1.35), (BX, 0, 1.2)),
                 (122, (VX + 1.8, -2.8, 1.8), (VX + 0.2, 0, 1.0), 30, (VX + 1.6, -2.6, 1.7), (VX + 0.2, 0, 1.0)),
                 (190, (VX + 0.6, -1.5, 1.4), (VX + 0.1, 0, 1.15), 32, (VX + 0.55, -1.4, 1.4), (VX + 0.1, 0, 1.15))])
    label(cams, "TOO MUCH", 14, 71, bad=True)
    label(cams, "BURST", 101, 121, bad=True)
    label(cams, "SAFETY VALVE", 158, 189)
    label(cams, "WEIGHT LIFTS", 197, N)


def shot_whistle():
    sky_day(0.7)
    kitchen()
    b = stove(0.4, f0=1)
    cooker(b, weight_lift=(178, N))
    for k in range(5):
        rg = torus(0.12, 0.004, (b[0] - 0.22, b[1], b[2] + 1.0), RINGM)
        f = 190 + k * 9
        key(rg, "scale", 1, (0, 0, 0))
        key(rg, "scale", f, (0.2, 0.2, 0.2))
        key(rg, "scale", f + 14, (2.5, 2.5, 1.0))
        key(rg, "scale", f + 15, (0, 0, 0))
    CX = 30.0
    kitchen(CX)
    c2 = (CX - 0.4, 0, 0.2)
    stove(CX, f0=1)
    cooker(c2, cutaway=True, weight_lift=(178, N))
    hole = cyl(0.012, 0.2, (c2[0] - 0.22, c2[1], c2[2] + 0.74), RINGM, verts=8)
    pop_in(hole, 98, 8)
    cams = cuts([(1, (1.8, -2.6, 1.6), (0.2, 0, 0.6), 30, (1.6, -2.4, 1.5), (0.2, 0, 0.6)),
                 (70, (c2[0] + 0.1, -1.4, c2[2] + 1.0), (c2[0] - 0.22, 0, c2[2] + 0.78), 36, (c2[0] + 0.08, -1.3, c2[2] + 0.98), (c2[0] - 0.22, 0, c2[2] + 0.78)),
                 (169, (b[0] + 0.5, -1.7, b[2] + 1.2), (b[0] - 0.22, 0, b[2] + 0.95), 32, (b[0] + 0.45, -1.6, b[2] + 1.15), (b[0] - 0.22, 0, b[2] + 1.0))])
    label(cams, "WHISTLE", 22, 69)
    label(cams, "TINY HOLE", 100, 168)
    label(cams, "STEAM LIFTS IT", 181, N, size=0.36)


def shot_gasket():
    sky_day(0.7)
    kitchen()
    # lid tilted to show the rubber ring going into its groove
    Ld = empty((0.0, 0.0, 0.9))
    cyl(0.49, 0.05, (0, 0, 0), ALUM, verts=56).parent = Ld
    g = torus(0.44, 0.035, (0, 0, -0.3), RUBBER)
    g.parent = Ld
    key(g, "location", 4, (0, 0, -0.3))
    key(g, "location", 40, (0, 0, -0.06))
    Ld.rotation_euler = (math.radians(-60), 0, 0)
    # bottle with a cap
    BX = 30.0
    kitchen(BX)
    bt = cyl(0.18, 0.8, (BX, 0, 0.4), GLASSM, verts=32)
    cyl(0.16, 0.6, (BX, 0, 0.32), WATC, verts=32)
    cyl(0.08, 0.15, (BX, 0, 0.87), GLASSM, verts=24)
    cp = cyl(0.095, 0.08, (BX, 0, 1.06), mat("cap_c", "#2E5EAA", rough=0.4), verts=24)
    key(cp, "location", 62, (BX, 0, 1.06))
    key(cp, "location", 100, (BX, 0, 0.97))
    spin(cp, 2, 3, 62, 100)
    # blocked hole, then the safety plug melts
    CX = 60.0
    kitchen(CX)
    c = stove(CX, f0=1)
    body, W = cooker(c, plug_melt=192)
    grain = ball(0.03, (c[0] - 0.22, c[1], c[2] + 0.82), mat("rice_c", "#F6F4EE", rough=0.4), seg=8)
    pop_in(grain, 120, 6)
    key(body, "scale", 140, (1, 1, 1))
    for f in range(150, 190, 4):
        s = 1.0 + (0.015 if (f // 4) % 2 else 0.0)
        key(body, "scale", f, (s, s, 1))
    key(body, "scale", 214, (1, 1, 1))
    cams = cuts([(1, (0.4, -2.2, 0.7), (0, 0, 0.75), 32, (0.3, -2.0, 0.7), (0, 0, 0.75)),
                 (61, (BX + 0.6, -2.2, 1.2), (BX, 0, 0.8), 32, (BX + 0.5, -2.0, 1.15), (BX, 0, 0.8)),
                 (113, (c[0] + 0.3, -1.4, c[2] + 1.2), (c[0] - 0.1, 0, c[2] + 0.75), 34, (c[0] + 0.25, -1.3, c[2] + 1.15), (c[0] - 0.1, 0, c[2] + 0.75)),
                 (186, (c[0] + 0.7, -1.3, c[2] + 1.1), (c[0] + 0.2, 0, c[2] + 0.8), 34, (c[0] + 0.65, -1.2, c[2] + 1.1), (c[0] + 0.2, 0, c[2] + 0.85)),
                 (265, (c[0] + 1.6, -2.4, c[2] + 1.4), (c[0] + 0.2, 0, c[2] + 0.6), 30, (c[0] + 1.4, -2.2, c[2] + 1.3), (c[0] + 0.2, 0, c[2] + 0.6))])
    label(cams, "RUBBER RING", 6, 60)
    label(cams, "LIKE A CAP", 78, 112)
    label(cams, "BLOCKED", 150, 185, bad=True)
    label(cams, "PLUG MELTS", 190, 264)


# ---------------- Bandra-Worli Sea Link ----------------
RUSTS = mat("rust_s", "#A8552A", rough=0.95, noise=("#7A3A1A", 25))
SALTS = mat("salt_s", "#F4F8FA", emit=0.6, alpha=0.8)
SALTS.shadow_method = "NONE"
SHEATH = mat("sheath_s", "#E8E4DA", rough=0.35, alpha=0.85)
CABLES = mat("cable_s", "#E8E4DA", rough=0.3)
LEGOR = mat("lego_s", "#E8352C", rough=0.3, spec=0.6)
LEGOY = mat("legoy_s", "#F2C230", rough=0.3, spec=0.6)
COATY = mat("coat_s", "#F2C230", rough=0.35, spec=0.6)
AUTOY = mat("auto_s", "#F2C230", rough=0.4)
AUTOG = mat("autog_s", "#2E6B3A", rough=0.4)
STORMSEA = flowing("storm_s", "#2A4A5A", "#4A6A7A", scale=1.2, speed=(0.8, 0.6, 0))
CEMENT = mat("cement_s", "#8E8A82", rough=0.9, noise=("#7A766E", 20))
WOODS = mat("wood_s", "#8A5A34", rough=0.8, noise=("#6E4626", 12))


def seg(p1, p2, r, m, verts=8):
    p1, p2 = Vector(p1), Vector(p2)
    d = p2 - p1
    c = cyl(r, d.length, tuple((p1 + p2) / 2), m, verts=verts)
    c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    return c


def deck_y(x):
    return -0.004 * x * x


def sealink(ox=0.0, oy=0.0, x0=-44, x1=44, cars=True, f0=1):
    for i in range(int((x1 - x0) / 2)):
        xa, xb = x0 + i * 2, x0 + i * 2 + 2
        xm = (xa + xb) / 2
        ang = math.atan2(deck_y(xb) - deck_y(xa), 2.0)
        box((2.05, 2.4, 0.35), (ox + xm, oy + deck_y(xm), 3.0), CONCR, rot=(0, 0, ang))
        box((2.05, 0.08, 0.22), (ox + xm, oy + deck_y(xm) - 1.2, 3.28), CONCR, rot=(0, 0, ang))
        box((2.05, 0.08, 0.22), (ox + xm, oy + deck_y(xm) + 1.2, 3.28), CONCR, rot=(0, 0, ang))
    x = x0 + 2
    while x < x1:
        if abs(x) > 13:
            for dy in (-0.7, 0.7):
                cyl(0.28, 3.0, (ox + x, oy + deck_y(x) + dy, 1.4), CONCR, verts=16)
            box((0.8, 2.4, 0.3), (ox + x, oy + deck_y(x), 2.7), CONCR)
        x += 4
    # inverted-Y tower with a fan of cables
    for dy in (-1.8, 1.8):
        seg((ox, oy + dy, -0.5), (ox, oy, 10.0), 0.3, CONCR, verts=12)
    cyl(0.32, 5.5, (ox, oy, 12.6), CONCR, verts=12)
    cbl = []
    for k in range(8):
        zt = 10.6 + k * 0.55
        for s in (-1, 1):
            xd = s * (2.0 + k * 1.4)
            cbl.append(seg((ox, oy, zt), (ox + xd, oy + deck_y(xd), 3.2), 0.035, CABLES))
    box((90, 8, 0.6), (ox - 66, oy, 0.2), SANDJ)
    box((90, 8, 0.6), (ox + 66, oy - 30, 0.2), SANDJ)
    rnd = random.Random(3)
    for side, cx, cy in ((-1, ox - 52, oy), (1, ox + 52, oy - 30)):
        for i in range(14):
            h = rnd.uniform(3, 9)
            box((rnd.uniform(2, 3.5), rnd.uniform(2, 3.5), h), (cx + side * rnd.uniform(0, 18), cy + rnd.uniform(4, 14), h / 2 + 0.4), BLDG[i % 4], bevel=0.05)
    if cars:
        for i in range(8):
            c = car((0, 0, 0), CARS[i % 3], s=0.35)
            lane = -0.5 if i % 2 else 0.5
            ts = f0 + i * 14
            for k in range(0, 9):
                xx = x0 + 4 + k * (x1 - x0 - 8) / 8
                key(c, "location", ts + k * 12, (ox + xx, oy + deck_y(xx) + lane, 3.18))
                key(c, "rotation_euler", ts + k * 12, (0, 0, math.atan(-0.008 * xx)))
    return cbl


def shot_traffic():
    sky_day(1.0)
    box((12, 60, 0.05), (0, 0, 0.0), ROAD)
    for x in (-6.5, 6.5):
        box((1.0, 60, 0.2), (x, 0, 0.1), CONCR)
    rnd = random.Random(5)
    for i in range(16):
        for side in (-1, 1):
            h = rnd.uniform(5, 14)
            box((4, 4.5, h), (side * 9.5, -25 + i * 4.8, h / 2), BLDG[(i + side) % 4], bevel=0.05)
            for fl in range(1, int(h)):
                box((0.05, 3.6, 0.35), (side * 7.48, -25 + i * 4.8, fl * 1.0), WIN)
    cars_ = []
    for row in range(9):
        for lane in range(4):
            x = -4.2 + lane * 2.8
            y = -8 + row * 3.0 + rnd.uniform(-0.4, 0.4)
            if (row + lane) % 4 == 1:
                a = empty((x, y, 0))
                a.rotation_euler = (0, 0, math.radians(90))
                box((1.3, 0.9, 0.5), (0, 0, 0.4), AUTOG, bevel=0.06).parent = a
                box((1.0, 0.95, 0.6), (-0.1, 0, 0.95), AUTOY, bevel=0.1).parent = a
                for dx in (-0.45, 0.5):
                    cyl(0.14, 0.1, (dx, 0, 0.14), TYRE, rot=(math.radians(90), 0, 0), verts=12).parent = a
                cars_.append(a)
            else:
                cars_.append(car((x, y, 0), CARS[(row * 3 + lane) % 3], rotz=math.radians(90), s=0.95))
    for i, c in enumerate(cars_):
        y0 = c.location.y
        key(c, "location", 1, (c.location.x, y0, 0))
        key(c, "location", 140, (c.location.x, y0 + 0.4 + 0.2 * (i % 3), 0))
    CX = 40.0
    box((10, 10, 0.1), (CX, 0, -0.05), ROAD)
    cyl(1.0, 0.1, (CX, 0, 1.4), WHITEA, rot=(math.radians(90), 0, 0), verts=48)
    torus(1.0, 0.06, (CX, -0.06, 1.4), BODYB, rot=(math.radians(90), 0, 0))
    hd = empty((CX, -0.1, 1.4))
    box((0.07, 0.02, 0.85), (0, 0, 0.38), BODYB).parent = hd
    key(hd, "rotation_euler", 72, (0, 0, 0))
    key(hd, "rotation_euler", 142, (0, math.radians(360), 0))
    for k in range(12):
        a = k * math.pi / 6
        box((0.05, 0.02, 0.15), (CX + 0.85 * math.sin(a), -0.07, 1.4 + 0.85 * math.cos(a)), BODYB, rot=(0, a, 0))
    BX = 300.0
    box((400, 300, 0.04), (BX, 0, 0.0), SEAJ)
    sealink(BX, 0.0, f0=143)
    cams = cuts([(1, (3.5, -14.0, 4.5), (0, 4.0, 1.0), 28, (3.0, -13.0, 4.2), (0, 4.0, 1.0)),
                 (46, (-2.6, -6.0, 1.3), (0, 2.0, 0.9), 28, (-2.4, -5.6, 1.3), (0, 2.0, 0.9)),
                 (98, (CX + 0.5, -4.4, 1.6), (CX, 0, 1.4), 32, (CX + 0.4, -4.0, 1.55), (CX, 0, 1.4)),
                 (143, (BX - 30.0, -60.0, 30.0), (BX, -4.0, 2.0), 28, (BX - 20.0, -60.0, 26.0), (BX, -4.0, 2.0)),
                 (240, (BX + 10.0, -14.0, 4.5), (BX + 2.0, 0, 4.0), 28, (BX + 8.0, -13.0, 4.0), (BX + 2.0, 0, 4.0)),
                 (313, (BX - 7.0, -10.0, 2.5), (BX, 0, 8.0), 26, (BX - 6.0, -9.5, 2.5), (BX, 0, 8.5))])
    label(cams, "TRAFFIC", 28, 45, bad=True)
    label(cams, "BANDRA TO WORLI", 72, 97, size=0.34)
    label(cams, "1 HOUR", 124, 142, bad=True)
    label(cams, "ACROSS THE SEA", 200, 239, size=0.36)
    label(cams, "10 MINUTES", 272, 312)
    label(cams, "SEA LINK", 326, N)


def section_sea(x=0.0):
    box((14, 8, 3.0), (x, 2.5, -1.5), mat("water_s%d" % int(x), "#3F8AB8", alpha=0.45, rough=0.1))
    box((14, 8, 2.0), (x, 2.5, -4.0), MUDP)
    box((14, 8, 4.0), (x, 2.5, -7.0), ROCKB)
    box((14, 0.1, 9.0), (x, 6.5, -4.5), mat("back_s%d" % int(x), "#1F4A66", rough=1.0))


def shot_piles():
    sky_day(1.0)
    section_sea(0)
    rnd = random.Random(2)
    for i in range(30):
        ball(rnd.uniform(0.08, 0.2), (rnd.uniform(-6, 6), -1.45, rnd.uniform(-4.9, -3.1)), mat("mudb_s", "#3E2E1F", rough=0.9), seg=8)
    # a pole pushed into mud tilts
    PX = 30.0
    section_sea(PX)
    P = empty((PX, -1.5, -3.0))
    cyl(0.15, 5.0, (0, 0, 2.0), WOODS, verts=12).parent = P
    key(P, "location", 88, (PX, -1.5, 1.0))
    key(P, "location", 120, (PX, -1.5, -3.6))
    key(P, "rotation_euler", 125, (0, 0, 0))
    key(P, "rotation_euler", 152, (0, math.radians(24), 0))
    # drilled pile
    DX = 60.0
    section_sea(DX)
    box((5, 3, 0.6), (DX, -1.5, 0.3), mat("barge_s", "#4A5A6A", rough=0.5, metal=0.3))
    box((0.4, 0.4, 5.0), (DX - 1.2, -1.5, 3.1), CRANEJ)
    box((2.4, 0.3, 0.3), (DX - 0.1, -1.5, 5.5), CRANEJ)
    T = empty((DX, -1.5, 4.0))
    tube = cyl(0.5, 7.0, (0, 0, -3.5), STEELB, verts=32)
    tube.parent = T
    key(T, "location", 156, (DX, -1.5, 4.0))
    key(T, "location", 185, (DX, -1.5, 2.0))
    B = empty((DX, -1.5, 2.0))
    bit = cyl(0.42, 0.6, (0, 0, -0.3), PIPER, verts=16, r2=0.05)
    bit.parent = B
    cyl(0.08, 6.0, (0, 0, 3.0), PIPER, verts=8).parent = B
    key(B, "location", 156, (DX, -1.5, -1.0))
    key(B, "location", 185, (DX, -1.5, -4.8))
    key(B, "location", 240, (DX, -1.5, -7.6))
    key(B, "location", 250, (DX, -1.5, 6.0))
    spin(B, 2, 18, 156, 250)
    puffs(lambda f: (DX, -2.0, -5.0), 190, 245, every=1, m=DUSTA, r=(0.05, 0.12), drift=(0, -0.6, 1.0), spread=0.4, life=20, seed=3)
    F = empty((DX, -1.5, -7.7))
    cyl(0.47, 11.0, (0, 0, 5.5), CONCR, verts=32).parent = F
    key(F, "scale", 1, (1, 1, 0.001))
    key(F, "scale", 252, (1, 1, 0.001))
    key(F, "scale", 279, (1, 1, 1))
    # fence post in a cement bucket
    FX = 90.0
    box((10, 10, 0.1), (FX, 0, -0.05), GRASSR)
    b = cyl(0.45, 0.6, (FX, 0, 0.3), mat("bucket_s", "#2E5EAA", rough=0.4), verts=32, r2=0.5)
    cyl(0.43, 0.02, (FX, 0, 0.55), CEMENT, verts=32)
    Pf = empty((FX, 0, 0.1))
    box((0.18, 0.18, 2.4), (0, 0, 1.2), WOODS, bevel=0.02).parent = Pf
    hnd = person(FX + 1.2, -0.3, 0, s=1.4, shirt=SHIRT)
    for f, a in ((290, 0), (310, 6), (325, 0), (340, 6), (355, 0)):
        key(hnd, "location", f, (FX + 1.2 - a * 0.02, -0.3, 0))
    cams = cuts([(1, (2.0, -9.0, -2.0), (0, 0.5, -4.0), 28, (1.6, -8.5, -2.2), (0, 0.5, -4.2)),
                 (87, (PX + 1.5, -8.0, -1.0), (PX, -1.5, -1.6), 28, (PX + 1.3, -7.6, -1.0), (PX, -1.5, -1.8)),
                 (155, (DX + 2.0, -10.0, 0.5), (DX, -1.5, -2.4), 26, (DX + 1.8, -10.0, 0.0), (DX, -1.5, -3.5)),
                 (215, (DX + 1.6, -10.0, -4.6), (DX, -1.5, -5.6), 30, (DX + 1.5, -9.8, -4.4), (DX, -1.5, -5.2)),
                 (280, (FX + 2.2, -4.4, 1.8), (FX, 0, 1.0), 30, (FX + 2.0, -4.2, 1.7), (FX, 0, 1.0))])
    label(cams, "SOFT MUD", 37, 68, bad=True)
    label(cams, "HARD ROCK", 70, 86)
    label(cams, "TILTS", 136, 154, bad=True)
    label(cams, "INTO THE ROCK", 186, 214)
    label(cams, "CONCRETE", 254, 279)
    label(cams, "FENCE POST", 294, N)


def segment_box(loc, m=CONCR):
    o = box((1.9, 2.4, 0.9), loc, m, bevel=0.03)
    cut(o, box((1.95, 1.8, 0.6), (loc[0], loc[1], loc[2] - 0.1)))
    return o


def shot_monsoon():
    sky_day(0.45, top="#3A4A5A", bottom="#7A8A96")
    box((200, 200, 0.04), (0, 0, 0.0), STORMSEA)
    S = empty((0, 0, 0.3))
    box((5, 2.4, 0.6), (0, 0, 0), mat("barge2_s", "#4A5A6A", rough=0.5, metal=0.3)).parent = S
    box((0.4, 0.4, 5.0), (-1.4, 0, 2.8), CRANEJ).parent = S
    for f in range(1, 106, 10):
        key(S, "rotation_euler", f, (math.radians(9 if (f // 10) % 2 else -9), math.radians(4 if (f // 10) % 2 else -3), 0))
        key(S, "location", f, (0, 0, 0.5 if (f // 10) % 2 else 0.1))
    for k in range(5):
        wave_bar(0, 30, 16.0, -14.0, 1 + k * 20, 40, z=0.2, r=0.7, stop_frames=4)
    rnd = random.Random(4)
    for i in range(70):
        x, y = rnd.uniform(-6, 6), rnd.uniform(-6, 6)
        stream([(x, y, 7.0), (x + 0.6, y, 0.0)], 12, mat("rain_s", "#C8D8E8", emit=0.6, alpha=0.6), t0=1 + i % 9, every=9, travel=8, r=0.02, t1=106)
    for i in range(8):
        splash((rnd.uniform(-2, 2), rnd.uniform(-1.5, 1.5), 0.6), 10 + i * 12, n=8, seed=i, h=1.4, spread=2.0)
    # casting yard on land
    YX = 60.0
    box((40, 30, 0.1), (YX, 0, -0.05), mat("yard_s", "#8E8A82", rough=0.9))
    for i in range(4):
        for j in range(3):
            segment_box((YX - 5 + i * 2.6, -3 + j * 3.2, 0.45))
    for x in (YX - 7, YX + 6):
        box((0.3, 0.3, 4.0), (x, -3.0, 2.0), CRANEJ)
        box((0.3, 0.3, 4.0), (x, 4.0, 2.0), CRANEJ)
    box((13.3, 0.3, 0.4), (YX - 0.5, -3.0, 4.1), CRANEJ)
    box((13.3, 0.3, 0.4), (YX - 0.5, 4.0, 4.1), CRANEJ)
    # lifted into place over the sea
    LX = 120.0
    box((120, 80, 0.04), (LX, 0, 0.0), SEAJ)
    for i in range(4):
        segment_box((LX - 6 + i * 2.0, 0, 3.0))
    for x in (LX - 6, LX - 2):
        for dy in (-0.7, 0.7):
            cyl(0.28, 3.0, (x, dy, 1.3), CONCR, verts=16)
    Lf = empty((LX + 6.0, 0, 7.0))
    sgm = segment_box((0, 0, -1.5))
    sgm.parent = Lf
    seg((0, 0, -1.0), (0, 0, 2.0), 0.03, PIPER).parent = Lf
    key(Lf, "location", 181, (LX + 6.0, 0, 7.0))
    key(Lf, "location", 205, (LX + 2.0, 0, 7.0))
    key(Lf, "location", 217, (LX + 2.0, 0, 4.5))
    box((10, 0.3, 0.4), (LX - 1.0, -1.4, 9.2), CRANEJ)
    box((10, 0.3, 0.4), (LX - 1.0, 1.4, 9.2), CRANEJ)
    # Lego
    GX = 200.0
    box((8, 8, 0.1), (GX, 0, -0.05), DESK)
    def brick(loc, m):
        B = empty(loc)
        box((0.8, 0.4, 0.3), (0, 0, 0.15), m, bevel=0.02).parent = B
        for dx in (-0.3, -0.1, 0.1, 0.3):
            cyl(0.07, 0.06, (dx, 0, 0.33), m, verts=12).parent = B
        return B
    for k in range(3):
        brick((GX - 0.8 + k * 0.8, 0, 0.0), LEGOR if k % 2 else LEGOY)
    nb = brick((GX + 0.4, 0, 1.4), LEGOR)
    key(nb, "location", 226, (GX + 0.4, 0, 1.4))
    key(nb, "location", 240, (GX + 0.4, 0, 0.3))
    cams = cuts([(1, (6.0, -14.0, 3.0), (0, 0, 1.0), 28, (5.0, -13.0, 2.6), (0, 0, 1.0)),
                 (54, (-3.0, -6.0, 1.6), (0, 0, 1.2), 28, (-2.6, -5.6, 1.5), (0, 0, 1.2)),
                 (106, (YX + 7.0, -12.0, 6.0), (YX, 0, 0.5), 28, (YX + 6.0, -11.0, 5.5), (YX, 0, 0.5)),
                 (181, (LX + 3.0, -12.0, 5.0), (LX + 1.0, 0, 4.0), 28, (LX + 2.6, -11.0, 4.8), (LX + 1.0, 0, 4.0)),
                 (218, (GX + 1.6, -3.4, 1.4), (GX, 0, 0.4), 32, (GX + 1.4, -3.2, 1.3), (GX, 0, 0.4))])
    label(cams, "MONSOON", 4, 53, bad=True)
    label(cams, "TOO ROUGH", 56, 105, bad=True)
    label(cams, "CAST ON LAND", 137, 180)
    label(cams, "LIFTED IN", 189, 217)
    label(cams, "LIKE LEGO", 227, N)


def shot_cables():
    sky_day(1.0)
    box((400, 300, 0.04), (0, 0, 0.0), SEAJ)
    cbl = sealink(0.0, 0.0, f0=1)
    for i, c in enumerate(cbl):
        sc = c.scale.copy()
        key(c, "scale", 1, (1, 1, 0.001))
        key(c, "scale", 100 + i * 3, (1, 1, 0.001))
        key(c, "scale", 106 + i * 3, (1, 1, 1))
    HX = 320.0
    box((10, 10, 0.1), (HX, 0, -0.05), DESK)
    box((14, 0.1, 6), (HX, 7.0, 3.0), mat("hwall_s", "#4A5462", rough=0.8))
    curve_tube([(HX - 0.8, 0, 0.1), (HX - 0.9, 0, 1.6), (HX - 0.6, 0, 2.6)], 0.06, WOODS)
    curve_tube([(HX - 0.6, 0, 2.6), (HX + 0.2, 0, 2.3), (HX + 0.9, 0, 1.6)], 0.06, WOODS)
    curve_tube([(HX - 0.8, 0, 0.1), (HX + 0.2, 0, 0.6), (HX + 0.9, 0, 1.6)], 0.05, WOODS)
    for k in range(9):
        x = HX - 0.7 + k * 0.17
        ztop = 2.5 - k * 0.1
        zb = 0.18 + k * 0.17
        st = seg((x, 0, zb), (x, 0, ztop), 0.008, mat("str_s", "#E8D8A8", emit=0.6))
        for f in range(186, N, 4):
            key(st, "location", f, (x + (0.006 if (f // 4 + k) % 2 else -0.006), 0, (zb + ztop) / 2))
    cams = cuts([(1, (-30.0, -40.0, 12.0), (0, 0, 4.0), 28, (-26.0, -40.0, 11.0), (0, 0, 4.0)),
                 (52, (0.0, -16.0, 1.2), (0, 0, 3.0), 26, (1.0, -15.0, 1.2), (0, 0, 3.0)),
                 (87, (9.0, -11.0, 4.2), (0, 0, 8.0), 26, (8.0, -10.0, 4.0), (0, 0, 8.0)),
                 (150, (-4.0, -5.0, 3.8), (0, 0, 11.0), 26, (-3.5, -4.6, 3.8), (0, 0, 11.5)),
                 (177, (HX + 0.4, -4.0, 1.5), (HX, 0, 1.4), 32, (HX + 0.3, -3.8, 1.5), (HX, 0, 1.4))])
    label(cams, "NO POLES", 53, 86)
    label(cams, "CABLES", 120, 176)
    label(cams, "LIKE A HARP", 186, N)


def shot_salt():
    sky_day(1.0)
    box((10, 10, 0.1), (0, 0, 0.55), mat("dk_s", "#2A2E34", rough=0.7))
    box((14, 0.1, 6), (0, 7.0, 3.0), mat("swall_s", "#4A5462", rough=0.8))
    bar = cyl(0.12, 3.0, (0, 0, 1.0), STEELB, rot=(0, math.radians(90), 0), verts=24)
    rnd = random.Random(6)
    for i in range(40):
        a = rnd.uniform(0, 2 * math.pi)
        r_ = ball(rnd.uniform(0.06, 0.12), (rnd.uniform(-1.4, 1.4), 0.12 * math.cos(a), 1.0 + 0.12 * math.sin(a)), RUSTS, seg=8, squash=0.5)
        pop_in(r_, 30 + i, 10)
    puffs(lambda f: (-2.5, -0.4, 1.2), 1, 68, every=1, m=SALTS, r=(0.01, 0.025), drift=(4.0, 0.3, -0.4), spread=0.4, life=24, seed=7)
    # cable strands and plastic sheath
    CX = 30.0
    box((10, 10, 0.1), (CX, 0, 0.55), mat("dk2_s", "#2A2E34", rough=0.7))
    box((14, 0.1, 6), (CX, 7.0, 3.0), mat("swall2_s", "#4A5462", rough=0.8))
    for k in range(7):
        a = k * math.pi / 3
        dy, dz = (0, 0) if k == 6 else (0.07 * math.cos(a), 0.07 * math.sin(a))
        cyl(0.035, 3.2, (CX, dy, 1.0 + dz), STEELB, rot=(0, math.radians(90), 0), verts=12)
    Sh = empty((CX - 1.6, 0, 1.0))
    cyl(0.13, 3.2, (1.6, 0, 0), SHEATH, rot=(0, math.radians(90), 0), verts=24).parent = Sh
    key(Sh, "scale", 1, (0.001, 1, 1))
    key(Sh, "scale", 96, (0.001, 1, 1))
    key(Sh, "scale", 140, (1, 1, 1))
    # raincoat
    RX = 60.0
    box((12, 12, 0.1), (RX, 0, -0.05), mat("wet_s", "#5A5E64", rough=0.2, spec=0.8))
    box((14, 0.1, 6), (RX, 7.0, 3.0), mat("swall3_s", "#4A5462", rough=0.8))
    body = cyl(0.3, 1.1, (RX, 0, 0.55), COATY, verts=24, r2=0.22)
    ball(0.24, (RX, 0, 1.3), COATY, seg=16)
    ball(0.17, (RX, -0.1, 1.26), SKIN, seg=12)
    for i in range(50):
        x, y = rnd.uniform(-1.5, 1.5), rnd.uniform(-1.0, 1.0)
        stream([(RX + x, y, 4.0), (RX + x, y, 0.0)], 8, mat("rain2_s", "#C8D8E8", emit=0.6, alpha=0.6), t0=147 + i % 8, every=8, travel=10, r=0.015, t1=194)
    BX = 300.0
    box((400, 300, 0.04), (BX, 0, 0.0), SEAJ)
    sealink(BX, 0.0, f0=150)
    cams = cuts([(1, (0.5, -1.0, 1.5), (0, 0, 1.0), 34, (0.35, -0.9, 1.45), (0, 0, 1.0)),
                 (69, (CX + 0.5, -0.9, 1.45), (CX, 0, 1.0), 34, (CX + 0.35, -0.8, 1.4), (CX, 0, 1.0)),
                 (147, (RX + 0.8, -3.4, 1.6), (RX, 0, 1.0), 30, (RX + 0.7, -3.2, 1.55), (RX, 0, 1.0)),
                 (194, (BX - 26.0, -24.0, 6.0), (BX, 0, 6.0), 26, (BX - 22.0, -26.0, 5.5), (BX, 0, 6.0))])
    label(cams, "SALT AIR", 8, 30, bad=True)
    label(cams, "RUSTS", 32, 68, bad=True)
    label(cams, "PLASTIC WRAP", 100, 146)
    label(cams, "RAINCOAT", 162, 193)


# ================================================================ ZIPPERS
TOOTHZ = mat("tooth_z", "#D4A93E", rough=0.28, metal=0.95)
TAPEZ = mat("tape_z", "#1F2E48", rough=0.9, noise=("#2A3B58", 60))
TAPEO = mat("tapeo_z", "#5A4632", rough=0.9, noise=("#4A3826", 60))
JACKZ = mat("jack_z", "#8A3A2A", rough=0.9, noise=("#7A2E20", 40))
SHIRTZ = mat("shirt_z", "#6E9BC8", rough=0.85, noise=("#5E8BB8", 50))
UNDERZ = mat("under_z", "#EDEAE2", rough=0.9)
BTNZ = mat("btn_z", "#F2EEE4", rough=0.3, spec=0.6)
LEATHZ = mat("leath_z", "#4A2E1E", rough=0.5, noise=("#3A2216", 20))
WALLZ = mat("wall_z", "#4A5462", rough=0.8)
GHOSTZ = mat("ghost_z", "#C9CED4", alpha=0.28, rough=0.3)
WEDGEZ = mat("wedge_z", "#FF9A3A", emit=1.6)
GAPZ = mat("gap_z", "#FF3B30", emit=3.0, alpha=0.8)
HOLEZ = mat("hole_z", "#2A2A2A", rough=0.6)


def zroom(x=0.0, floor=TABLE):
    box((19.9, 0.1, 14), (x, 7.0, 6.0), WALLZ)
    box((19.9, 14, 0.1), (x, 0, -0.05), floor)


def zspread_std(dz):
    return 0.0 if dz < 0.06 else min(0.05 + 0.55 * (dz - 0.06), 0.42)


def zipper(ox, oz, n, zs, frames, pitch=0.11, tape=TAPEZ, tw=0.17, extra=None):
    """Zip along z in the x-z plane. zs(f) = slider height; teeth above it spread into a V."""
    for side in (-1, 1):
        for i in range(n):
            z = oz + i * pitch + (pitch / 2 if side > 0 else 0)
            E = empty((ox, 0, z))
            t = box((0.11, 0.045, pitch * 0.46), (side * 0.01, 0, 0), TOOTHZ, bevel=0.008)
            t.parent = E
            b = ball(0.015, (-side * 0.03, 0, pitch * 0.23 + 0.002), TOOTHZ, seg=8, squash=0.6)
            b.parent = E
            tp = box((tw, 0.014, pitch * 1.02), (side * (0.045 + tw / 2), 0.0, 0), tape)
            tp.parent = E
            for f in frames:
                sp = zspread_std(z - zs(f))
                if extra:
                    sp += extra(z, f)
                key(E, "location", f, (ox + side * sp, 0, z))


def zslider(loc, s=1.0, ghost=False):
    S = empty(loc)
    S.scale = (s, s, s)
    F = box((0.30, 0.03, 0.24), (0, -0.045, 0), GHOSTZ if ghost else STEELB, bevel=0.012)
    F.parent = S
    B = box((0.30, 0.03, 0.24), (0, 0.045, 0), STEELB, bevel=0.012)
    B.parent = S
    w = prism(0.12, 0.09, 0.13, (0, 0, 0.12), WEDGEZ if ghost else STEELB)
    w.rotation_euler = (0, math.pi, 0)
    w.parent = S
    if not ghost:
        t = box((0.07, 0.012, 0.2), (0, -0.075, -0.15), STEELB, bevel=0.005)
        t.parent = S
        r = torus(0.03, 0.008, (0, -0.07, -0.03), STEELB, rot=(0, math.radians(90), 0))
        r.parent = S
    return S, F, B, w


def zslide(S, ox, zs, frames, y=0.0):
    for f in frames:
        key(S, "location", f, (ox, y, zs(f)))


def lerp_f(pts):
    """pts [(frame, value)] -> piecewise-linear smooth-stepped function of frame."""
    def fn(f):
        if f <= pts[0][0]:
            return pts[0][1]
        for (a, va), (b, vb) in zip(pts, pts[1:]):
            if a <= f <= b:
                u = (f - a) / max(1, b - a)
                u = u * u * (3 - 2 * u)
                return va + (vb - va) * u
        return pts[-1][1]
    return fn


def zframes(*wins, step=2):
    fs = set([1, N])
    for a, b in wins:
        fs.update(range(a, b + 1, step))
        fs.add(b)
    return sorted(f for f in fs if 1 <= f <= N)


def shirt(x, f_pop=None, f_burst=None, seed=0):
    cyl(0.85, 1.9, (x, 0.82, 1.05), SHIRTZ, verts=48)
    for sg in (-1, 1):
        ball(0.42, (x + sg * 0.62, 0.82, 1.98), SHIRTZ, seg=24, squash=0.7)
    cyl(0.3, 0.35, (x, 0.75, 2.15), SKIN, verts=32)
    torus(0.3, 0.06, (x, 0.75, 2.05), SHIRTZ)
    ball(0.38, (x, 0.75, 2.6), SKIN, seg=24)
    cyl(0.05, 0.12, (x, 0.75, 0.04), STEELB, verts=12)
    box((0.3, 0.02, 1.9), (x, -0.02, 1.1), UNDERZ)
    L = empty((x, 0, 0))
    R = empty((x, 0, 0))
    box((0.5, 0.03, 1.9), (-0.23, -0.04, 1.1), SHIRTZ, bevel=0.01).parent = L
    box((0.5, 0.03, 1.9), (0.23, -0.05, 1.1), SHIRTZ, bevel=0.01).parent = R
    box((0.07, 0.01, 1.9), (0.0, -0.066, 1.1), mat("plack_z", "#5E8BB8", rough=0.8)).parent = R
    btns = []
    for k, z in enumerate((0.5, 0.8, 1.1, 1.4, 1.7)):
        B = empty((x, -0.075, z))
        c = cyl(0.045, 0.018, (0, 0, 0), BTNZ, rot=(math.radians(90), 0, 0), verts=24, bevel=0.004)
        c.parent = B
        for hx, hz in ((-0.012, -0.012), (0.012, -0.012), (-0.012, 0.012), (0.012, 0.012)):
            h = cyl(0.006, 0.02, (hx, -0.004, hz), HOLEZ, rot=(math.radians(90), 0, 0), verts=8)
            h.parent = B
        btns.append(B)
    rnd = random.Random(seed)

    def fly(B, f, k):
        x0, y0, z0 = B.location
        key(B, "location", f - 1, (x0, y0, z0))
        key(B, "rotation_euler", f - 1, (0, 0, 0))
        dx = rnd.uniform(-0.6, 0.6)
        key(B, "location", f + 10, (x0 + dx, y0 - 1.0, z0 + 0.35))
        key(B, "location", f + 24, (x0 + dx * 1.6, y0 - 1.6, 0.05))
        key(B, "rotation_euler", f + 24, (rnd.uniform(4, 9), rnd.uniform(-3, 3), rnd.uniform(4, 9)))
    if f_pop:
        for f in range(f_pop - 24, f_pop, 4):
            key(btns[2], "location", f, (x, -0.075, 1.1))
            key(btns[2], "location", f + 2, (x + 0.006, -0.085, 1.1))
        fly(btns[2], f_pop, 2)
        for o, sg in ((L, -1), (R, 1)):
            key(o, "location", f_pop - 1, (x, 0, 0))
            key(o, "location", f_pop + 5, (x + sg * 0.07, 0, 0))
    if f_burst:
        for k, B in enumerate(btns):
            fly(B, f_burst + (k * 3) % 8, k)
        for o, sg in ((L, -1), (R, 1)):
            key(o, "location", f_burst - 1, (x, 0, 0))
            key(o, "location", f_burst + 6, (x + sg * 0.12, 0, 0))
    return btns


def shot_buttons():
    sky_day(0.6)
    zroom(0)
    shirt(0, f_pop=31, seed=1)
    # Victorian button boot
    BX = 20.0
    zroom(BX)
    box((0.38, 0.9, 0.24), (BX, -0.2, 0.12), LEATHZ, bevel=0.1)
    ball(0.2, (BX, -0.58, 0.13), LEATHZ, seg=24, squash=0.6)
    cyl(0.22, 1.3, (BX, 0.1, 0.85), LEATHZ, verts=40, bevel=0.03)
    box((0.44, 0.2, 0.08), (BX, 0.2, 0.04), mat("heel_z", "#231710", rough=0.6), bevel=0.02)
    flap = box((0.1, 0.03, 1.2), (BX + 0.08, -0.12, 0.92), mat("flap_z", "#6A4430", rough=0.5, noise=("#5A3624", 20)), bevel=0.01)
    btn_z = [0.42 + 0.085 * i for i in range(14)]
    for i, z in enumerate(btn_z):
        b = ball(0.022, (BX + 0.08, -0.145, z), mat("bb_z", "#111114", rough=0.2, spec=0.7), seg=12)
        f = 150 + i * 8
        if f < 250:
            pop_in(b, f, 4, final=(1, 1, 1))
    hook_pts = [(0, 0, 0), (0, 0, 0.16), (0.0, -0.01, 0.2), (0.02, -0.03, 0.21), (0.035, -0.02, 0.19)]
    H = empty((BX + 0.1, -0.2, btn_z[0]))
    hk = curve_tube(hook_pts, 0.006, STEELB)
    hk.parent = H
    cyl(0.02, 0.14, (0, 0, -0.07), mat("hh_z", "#E8DDC4", rough=0.4), verts=12).parent = H
    for i in range(13):
        f = 146 + i * 8
        if f > 250:
            break
        key(H, "location", f, (BX + 0.08, -0.18, btn_z[i] - 0.2))
        key(H, "location", f + 4, (BX + 0.11, -0.21, btn_z[i] - 0.18))
    # burst shirt
    shirt(40, f_burst=261, seed=3)
    zroom(40)
    cams = cuts([(1, (0.5, -2.2, 1.7), (0, 0, 1.45), 34, (0.4, -1.9, 1.6), (0, 0, 1.35)),
                 (78, (BX + 1.3, -2.4, 1.3), (BX, 0, 0.7), 32, (BX + 1.1, -2.2, 1.2), (BX, 0, 0.7)),
                 (140, (BX + 0.75, -1.0, 0.95), (BX + 0.08, -0.14, 0.8), 36, (BX + 0.7, -0.95, 1.2), (BX + 0.08, -0.14, 1.0)),
                 (252, (40.6, -2.6, 1.8), (40, 0, 1.4), 32, (40.55, -2.9, 1.75), (40, 0, 1.35))])
    label(cams, "POP!", 31, 76, bad=True)
    label(cams, "BUTTONS", 163, 210, bad=True)
    label(cams, "SLOW", 215, 250, bad=True)
    label(cams, "BURST", 261, N, bad=True)


def shot_hooks():
    sky_day(0.6)
    zroom(0)
    n = 10
    zz = [0.65 + 0.11 * i for i in range(n)]
    box((0.18, 0.02, 1.3), (-0.2, 0.0, 1.15), LEATHZ, bevel=0.005)
    rnd = random.Random(5)
    order = list(range(n))
    rnd.shuffle(order)
    zs = lerp_f([(141, 0.55), (180, 1.75)])
    for i, z in enumerate(zz):
        curve_tube([(-0.14, -0.012, z), (0.03, -0.012, z), (0.06, -0.012, z + 0.03), (0.04, -0.012, z + 0.06)], 0.009, STEELB)
        E = empty((0, 0, z))
        tp = box((0.18, 0.02, 0.105), (0.2, 0.0, 0), LEATHZ)
        tp.parent = E
        ey = torus(0.03, 0.008, (0.07, -0.012, 0.035), STEELB, rot=(math.radians(90), 0, 0))
        ey.parent = E
        fc = 141 + (z - 0.55) / 1.2 * 39
        key(E, "location", 1, (0.28, 0, z))
        key(E, "location", int(fc), (0.28, 0, z))
        key(E, "location", int(fc) + 4, (0.0, 0, z))
        fo = 200 + order.index(i) * 5
        key(E, "location", fo, (0.0, 0, z))
        key(E, "location", fo + 3, (0.24, 0, z + 0.02))
        key(E, "rotation_euler", fo, (0, 0, 0))
        key(E, "rotation_euler", fo + 3, (0, math.radians(rnd.uniform(-14, 14)), 0))
        key(E, "location", fo + 6, (0.21, 0, z))
    C = empty((0.05, -0.04, 0.55))
    box((0.22, 0.03, 0.12), (0, 0, 0), STEELB, bevel=0.01).parent = C
    box((0.05, 0.01, 0.14), (0, -0.025, -0.1), STEELB, bevel=0.004).parent = C
    for f in range(1, N + 1, 3):
        key(C, "location", f, (0.05, -0.04, zs(f)))
    cams = cuts([(1, (0.7, -2.6, 1.5), (0.05, 0, 1.15), 32, (0.6, -2.3, 1.45), (0.05, 0, 1.15)),
                 (98, (0.45, -1.2, 1.2), (0.05, 0, 1.0), 36, (0.4, -1.2, 1.55), (0.05, 0, 1.35)),
                 (193, (-0.4, -1.4, 1.4), (0.08, 0, 1.15), 34, (-0.35, -1.2, 1.35), (0.08, 0, 1.15))])
    label(cams, "1893", 7, 60)
    label(cams, "CLASP LOCKER", 68, 97)
    label(cams, "ONE PULL", 163, 192)
    label(cams, "SPRANG OPEN", 230, N, bad=True)


def big_tooth(loc, side=-1, s=1.0):
    T = empty(loc)
    T.scale = (s, s, s)
    box((1.0, 0.45, 0.36), (side * 0.0, 0, 0), TOOTHZ, bevel=0.07).parent = T
    ball(0.13, (-side * 0.25, 0, 0.18), TOOTHZ, seg=24, squash=0.55).parent = T
    cyl(0.135, 0.02, (-side * 0.25, 0, -0.18), DARKA, verts=24).parent = T
    box((0.7, 0.08, 0.5), (side * 0.75, 0, 0), TAPEZ).parent = T
    return T


def shot_teeth():
    sky_day(0.6)
    zroom(0)
    zs = lerp_f([(25, 0.6), (112, 2.3)])
    zipper(0, 0.4, 26, zs, zframes((24, 114)))
    S, *_ = zslider((0, 0, 0.6))
    zslide(S, 0, zs, zframes((24, 114)))
    # macro tooth
    TX = 20.0
    zroom(TX)
    T = big_tooth((TX, 0, 1.2), side=-1)
    key(T, "rotation_euler", 118, (0, 0, math.radians(-25)))
    key(T, "rotation_euler", 221, (0, 0, math.radians(25)))
    # stacking teeth
    SX = 40.0
    zroom(SX)
    for k in range(5):
        side = -1 if k % 2 == 0 else 1
        z = 0.7 + 0.34 * k
        T = big_tooth((SX + side * 1.6, 0, z + 0.4), side=side, s=0.8)
        f = 224 + k * 11
        key(T, "location", 1, (SX + side * 1.6, 0, z + 0.4))
        key(T, "location", f, (SX + side * 1.6, 0, z + 0.4))
        key(T, "location", f + 6, (SX + side * 0.2, 0, z + 0.25))
        key(T, "location", f + 10, (SX + side * 0.2, 0, z))
    # fingers
    FX = 60.0
    zroom(FX)
    for side in (-1, 1):
        G = empty((FX + side * 0.9, 0, 0))
        box((0.5, 0.35, 0.8), (side * 0.45, 0, 1.25), SKIN, bevel=0.12).parent = G
        for j in range(4):
            z = 0.98 + 0.18 * j + (0.09 if side > 0 else 0)
            c = cyl(0.075, 0.75, (-side * 0.15, 0, z), SKIN, rot=(0, math.radians(90), 0), verts=16)
            c.parent = G
            ball(0.075, (-side * 0.52, 0, z), SKIN, seg=12).parent = G
        key(G, "location", 1, (FX + side * 0.9, 0, 0))
        key(G, "location", 284, (FX + side * 0.9, 0, 0))
        key(G, "location", 306, (FX + side * 0.38, 0, 0))
    cams = cuts([(1, (0.35, -1.5, 1.6), (0, 0, 1.45), 34, (0.3, -1.3, 1.6), (0, 0, 1.5)),
                 (118, (TX + 1.0, -2.6, 2.0), (TX, 0, 1.25), 38, (TX + 0.8, -2.3, 2.0), (TX, 0, 1.25)),
                 (188, (TX + 0.7, -2.4, 0.6), (TX, 0, 1.2), 38, (TX + 0.6, -2.2, 0.62), (TX, 0, 1.2)),
                 (222, (SX + 1.2, -3.6, 1.8), (SX, 0, 1.35), 34, (SX + 1.0, -3.3, 1.8), (SX, 0, 1.4)),
                 (280, (FX + 0.4, -2.5, 1.5), (FX, 0, 1.2), 34, (FX + 0.3, -2.2, 1.45), (FX, 0, 1.2))])
    label(cams, "1913", 7, 60)
    label(cams, "TEETH", 95, 117)
    label(cams, "BUMP", 152, 187)
    label(cams, "DIP", 190, 221)
    label(cams, "LOCKS", 235, 279)
    label(cams, "LIKE FINGERS", 289, N)


def shot_slider():
    sky_day(0.6)
    zroom(0)
    zs = lerp_f([(108, 1.4), (200, 2.6), (237, 2.6), (320, 1.6)])
    fr = zframes((108, 200), (237, 320))
    zipper(0, 0.3, 30, zs, fr)
    S1, *_ = zslider((0, 0, 1.4))
    zslide(S1, 0, zs, fr)
    vis(S1.children[0], 1, 53)
    for c in S1.children:
        vis(c, 1, 53)
    S2, *_ = zslider((0, 0, 1.4), ghost=True)
    zslide(S2, 0, zs, fr)
    for c in S2.children:
        vis(c, 53, N + 1)
    cams = cuts([(1, (0.6, -2.3, 1.7), (0, 0, 1.5), 32, (0.5, -2.0, 1.65), (0, 0, 1.45)),
                 (53, (0.18, -0.85, 1.48), (0, 0, 1.42), 40, (0.14, -0.78, 1.46), (0, 0, 1.42)),
                 (108, (0.45, -1.3, 1.6), (0, 0, 1.5), 36, (0.45, -1.3, 2.75), (0, 0, 2.65)),
                 (196, (0.14, -0.7, 2.5), (0, 0, 2.55), 40, (0.12, -0.66, 2.48), (0, 0, 2.55)),
                 (237, (0.5, -1.6, 2.6), (0, 0, 2.4), 34, (0.5, -1.6, 2.1), (0, 0, 1.9))])
    label(cams, "SLIDER", 8, 52)
    label(cams, "Y WEDGE", 89, 107)
    label(cams, "SQUEEZE", 141, 195)
    label(cams, "SNAP", 213, 236)
    label(cams, "PRIES APART", 283, N)


def worn_slider(loc, f_spread=None, f_fix=None):
    S, F, B, w = zslider(loc, s=3.0)
    gap = empty((0, 0, 0))
    gap.parent = S
    gap.location = (0, 0, 0)
    box((0.26, 0.06, 0.2), (0, 0, 0), GAPZ).parent = gap
    if f_spread:
        for o, sg in ((F, -1), (B, 1)):
            key(o, "location", f_spread - 1, (0, sg * 0.045, 0))
            key(o, "location", f_spread + 14, (0, sg * 0.085, 0))
        key(gap, "scale", f_spread - 1, (1, 0.2, 1))
        key(gap, "scale", f_spread + 14, (1, 1.4, 1))
    else:
        F.location = (0, -0.085, 0)
        B.location = (0, 0.085, 0)
        gap.scale = (1, 1.4, 1)
    if f_fix:
        for o, sg in ((F, -1), (B, 1)):
            key(o, "location", f_fix, (0, sg * 0.085, 0))
            key(o, "location", f_fix + 14, (0, sg * 0.045, 0))
        key(gap, "scale", f_fix, (1, 1.4, 1))
        key(gap, "scale", f_fix + 14, (0, 0, 0))
    return S


def shot_split():
    sky_day(0.6)
    zroom(0)
    zs = lerp_f([(8, 0.9), (80, 2.5)])
    amp = lerp_f([(34, 0.0), (70, 0.16)])

    def split_extra(z, f):
        dz = zs(f) - z
        if 0.12 < dz < 1.1:
            return amp(f) * math.sin(math.pi * (dz - 0.12) / 0.98)
        return 0.0
    fr = zframes((8, 90))
    zipper(0, 0.4, 26, zs, fr, tape=TAPEO, extra=split_extra)
    S, *_ = zslider((0, 0, 0.9))
    zslide(S, 0, zs, fr)
    # worn slider, side view
    WX = 20.0
    zroom(WX)
    box((0.1, 14, 14), (WX - 8, 0, 6), WALLZ)
    worn_slider((WX, 0, 1.2), f_spread=95)
    # pliers fix
    PX = 40.0
    zroom(PX)
    box((0.1, 14, 14), (PX - 8, 0, 6), WALLZ)
    worn_slider((PX, 0, 1.2), f_fix=200)
    for sg in (-1, 1):
        J = empty((PX, 0, 1.2))
        box((0.5, 0.08, 0.5), (0, sg * 0.0, 0), STEELB, bevel=0.03).parent = J
        box((0.18, 0.09, 1.4), (0, 0, -0.9), mat("plh_z", "#D8352A", rough=0.5), bevel=0.04).parent = J
        key(J, "location", 1, (PX, sg * 0.75, 1.2))
        key(J, "location", 180, (PX, sg * 0.75, 1.2))
        key(J, "location", 200, (PX, sg * 0.42, 1.2))
        key(J, "location", 214, (PX, sg * 0.32, 1.2))
    # fixed zip closing smoothly
    GX = 60.0
    zroom(GX)
    zs2 = lerp_f([(243, 0.9), (305, 2.5)])
    fr2 = zframes((243, 305))
    zipper(GX, 0.4, 26, zs2, fr2, tape=TAPEO)
    S2, *_ = zslider((GX, 0, 0.9))
    zslide(S2, GX, zs2, fr2)
    cams = cuts([(1, (0.45, -1.7, 1.9), (0, 0, 1.7), 32, (0.4, -1.5, 1.9), (0, 0, 1.75)),
                 (87, (WX + 2.4, -0.9, 1.6), (WX, 0, 1.2), 36, (WX + 2.2, -0.8, 1.55), (WX, 0, 1.2)),
                 (132, (0.15, -1.0, 1.95), (0, 0, 1.9), 36, (0.12, -0.9, 1.9), (0, 0, 1.9)),
                 (172, (PX + 2.6, -1.0, 1.4), (PX, 0, 1.0), 34, (PX + 2.4, -0.9, 1.35), (PX, 0, 1.0)),
                 (243, (GX + 0.45, -1.7, 1.6), (GX, 0, 1.5), 32, (GX + 0.4, -1.6, 2.0), (GX, 0, 1.8))])
    label(cams, "SPLITS", 37, 86, bad=True)
    label(cams, "SIDES SPREAD", 95, 131, bad=True)
    label(cams, "NO GRIP", 141, 171, bad=True)
    label(cams, "PLIERS", 220, 242)
    label(cams, "GRIPS", 250, N)


# ================================================================ DELHI METRO
METROS = mat("metro_m", "#C9CED4", rough=0.3, metal=0.7)
METROR = mat("metror_m", "#C8302C", rough=0.4)
HOUSEC = [mat("house%d_m" % i, c, rough=0.8, noise=(c, 20)) for i, c in enumerate(("#E8B04A", "#D46A4A", "#7FA8C8", "#E6D3A8", "#9AC48A", "#C98AB0"))]
BALCM = mat("balc_m", "#5A4632", rough=0.6)
BARRM = mat("barr_m", "#F26A2A", rough=0.5)
ENERGY = mat("energy_m", "#7CFF9A", emit=8.0)
ENERGY.shadow_method = "NONE"
LEAFM = mat("leaf_m", "#3FBF5A", emit=1.2)


def metro_train(loc, ncar=3, s=1.0):
    T = empty(loc)
    parts = []
    for k in range(ncar):
        cx = -k * 3.8
        parts += [box((3.6, 1.2, 1.3), (cx, 0, 0.85), METROS, bevel=0.12),
                  box((3.62, 1.22, 0.12), (cx, 0, 0.5), METROR),
                  box((3.1, 1.23, 0.42), (cx, 0, 1.08), WIN)]
        for dx in (-1.2, 1.2):
            parts.append(box((0.9, 1.0, 0.25), (cx + dx, 0, 0.12), BODYB))
    parts.append(box((0.06, 1.0, 0.6), (1.81, 0, 1.08), WIN))
    parts.append(box((0.04, 0.5, 0.08), (1.82, 0, 0.6), HEADL))
    P = empty((0, 0, 1.55))
    for p in parts:
        p.parent = T
    P.parent = T
    box((0.04, 0.04, 0.5), (0, 0, 0.25), BODYB, rot=(0, math.radians(30), 0)).parent = P
    box((0.5, 0.06, 0.04), (0.12, 0, 0.48), BODYB).parent = P
    T.scale = (s, s, s)
    return T


def viaduct(x0, x1, y=0.0, h=6.0, every=6.0, deck=True):
    x = x0
    while x <= x1 + 0.01:
        cyl(0.45, h, (x, y, h / 2), CONCR, verts=24)
        box((1.2, 2.8, 0.6), (x, y, h), CONCR, bevel=0.05)
        x += every
    if deck:
        box((x1 - x0 + 4, 3.0, 0.7), ((x0 + x1) / 2, y, h + 0.65), CONCR, bevel=0.04)
        for dy in (-1.45, 1.45):
            box((x1 - x0 + 4, 0.1, 0.35), ((x0 + x1) / 2, y + dy, h + 1.15), CONCR)
    return h + 1.0


def auto_rick(loc, rotz=0.0):
    a = empty(loc)
    a.rotation_euler = (0, 0, rotz)
    box((1.3, 0.9, 0.5), (0, 0, 0.4), AUTOG, bevel=0.06).parent = a
    box((1.0, 0.95, 0.6), (-0.1, 0, 0.95), AUTOY, bevel=0.1).parent = a
    for dx in (-0.45, 0.5):
        cyl(0.14, 0.1, (dx, 0, 0.14), TYRE, rot=(math.radians(90), 0, 0), verts=12).parent = a
    return a


def street_x(cx, L=60, rows=10, seed=5, jiggle=True, bldg_y=9.5, front=False):
    box((L, 12, 0.05), (cx, 0, 0.0), ROAD)
    for y in (-6.5, 6.5):
        box((L, 1.0, 0.2), (cx, y, 0.1), CONCR)
    rnd = random.Random(seed)
    sides = (1, -1) if front else (1,)
    for side in sides:
        x = cx - L / 2
        i = 0
        while x < cx + L / 2:
            w = rnd.uniform(3.5, 5)
            h = rnd.uniform(5, 13)
            box((w - 0.2, 4.5, h), (x + w / 2, side * bldg_y, h / 2), BLDG[i % 4], bevel=0.05)
            for fl in range(1, int(h)):
                box((w - 0.9, 0.05, 0.35), (x + w / 2, side * (bldg_y - 2.27), fl * 1.0), WIN)
            x += w
            i += 1
    cars_ = []
    for r in range(rows):
        for lane in range(4):
            y = -4.2 + lane * 2.8
            x = cx - L / 2 + 4 + r * 3.2 + rnd.uniform(-0.4, 0.4)
            if (r + lane) % 4 == 1:
                cars_.append(auto_rick((x, y, 0)))
            else:
                cars_.append(car((x, y, 0), CARS[(r * 3 + lane) % 3], s=0.95))
    if jiggle:
        for i, c in enumerate(cars_):
            x0 = c.location.x
            key(c, "location", 1, (x0, c.location.y, 0))
            key(c, "location", N, (x0 + 0.5 + 0.2 * (i % 3), c.location.y, 0))
    return cars_


def house(loc, w, h, m, seed=0):
    H = empty(loc)
    parts = [box((w - 0.1, 3.0, h), (0, 1.5, h / 2), m, bevel=0.04)]
    rnd = random.Random(seed)
    for fl in range(int(h // 1.4)):
        z = 0.9 + fl * 1.4
        for wx in (-w / 4, w / 4):
            parts.append(box((0.45, 0.05, 0.65), (wx, -0.02, z), WIN))
        if fl > 0 and rnd.random() < 0.6:
            parts.append(box((w * 0.7, 0.5, 0.08), (0, -0.25, z - 0.45), BALCM))
            parts.append(box((w * 0.7, 0.04, 0.35), (0, -0.5, z - 0.28), BALCM))
    parts.append(box((w, 3.1, 0.15), (0, 1.5, h + 0.07), BALCM))
    for p in parts:
        p.parent = H
    return H


def cracks(H, pts, f0, m=CRACKM, y=-0.04):
    for k, (x, z, ang, L) in enumerate(pts):
        c = box((0.04, 0.02, L), (x, y, z), m, rot=(0, math.radians(ang), 0))
        c.parent = H
        pop_in(c, f0 + k * 3, 4)


def set_night(f, on=True, base=0.6):
    w = bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"]
    s = sun_obj()
    for ff, night in ((f - 1, not on), (f, on)):
        w.default_value = 0.05 if night else base
        w.keyframe_insert("default_value", frame=max(1, ff))
        s.data.energy = 0.15 if night else 3.8
        s.data.keyframe_insert("energy", frame=max(1, ff))


def shot_traffic():
    sky_day(0.9)
    street_x(0)
    VX = 100.0
    street_x(VX, seed=7)
    top = viaduct(VX - 30, VX + 30, y=0.0)
    T = metro_train((VX - 30, 0, top), ncar=4)
    key(T, "location", 144, (VX - 10, 0, top))
    key(T, "location", 330, (VX + 20, 0, top))
    # cross-section: under and above
    SX = 200.0
    box((40, 10, 7), (SX, 5.5, -3.5), SOILP)
    box((40, 1.0, 1.6), (SX, 0, -0.8), SOILP)
    box((40, 1.0, 3.0), (SX, 0, -5.5), SOILD)
    box((40, 0.1, 2.4), (SX, 0.45, -2.8), CONCR)
    box((40, 12, 0.05), (SX, 5.5, 0.02), ROAD)
    for k in range(5):
        L = point_light((SX - 16 + k * 8, -0.2, -2.0), 40, (1.0, 0.9, 0.75), radius=0.3, flicker=False)
        L.data.use_shadow = False
    T2 = metro_train((SX - 18, 0, -4.0), ncar=3, s=0.9)
    key(T2, "location", 243, (SX - 12, 0, -4.0))
    key(T2, "location", 330, (SX + 8, 0, -4.0))
    top2 = viaduct(SX - 18, SX + 18, y=3.0)
    T3 = metro_train((SX + 12, 3.0, top2), ncar=3)
    T3.rotation_euler = (0, 0, math.pi)
    key(T3, "location", 243, (SX + 14, 3.0, top2))
    key(T3, "location", 330, (SX - 6, 3.0, top2))
    rnd = random.Random(3)
    for i in range(10):
        car((SX - 14 + i * 3.0, 1.5 + (i % 2) * 2.5, 0.05), CARS[i % 3], s=0.95)
    cams = cuts([(1, (-6.0, -15.0, 5.0), (0, 2.0, 1.0), 28, (-5.0, -14.0, 4.6), (0, 2.0, 1.0)),
                 (62, (-4.0, -6.8, 1.2), (3.0, 0, 0.9), 28, (-3.6, -6.4, 1.2), (3.0, 0, 0.9)),
                 (144, (VX - 10.0, -15.0, 3.0), (VX - 2.0, 0, 5.0), 28, (VX - 8.0, -14.0, 3.0), (VX, 0, 5.0)),
                 (203, (VX + 6.0, -6.0, 7.9), (VX, 0, 7.6), 28, (VX + 6.5, -5.6, 7.9), (VX + 1.0, 0, 7.6)),
                 (243, (SX + 1.0, -15.0, 1.0), (SX, 1.0, 0.6), 28, (SX + 0.6, -14.0, 1.0), (SX, 1.0, 0.6))])
    label(cams, "JAMMED", 42, 61, bad=True)
    label(cams, "NO SPACE", 76, 143, bad=True)
    label(cams, "1998", 157, 202)
    label(cams, "METRO", 224, 242)
    label(cams, "UNDER & ABOVE", 252, N, size=0.36)


def shot_trench():
    sky_day(0.9)
    # Old Delhi lane with an open trench
    box((24, 4.4, 3), (0, -3.8, -1.5), SOILP)
    box((24, 9, 3), (0, 5.5, -1.5), SOILP)
    box((24, 2.8, 0.1), (0, -0.3, -3.0), SOILD)
    box((24, 4.4, 0.05), (0, -3.8, 0.02), ROAD)
    for x in (-6, -3, 3, 6):
        box((1.2, 0.15, 0.6), (x, -1.9, 0.3), BARRM, bevel=0.02)
    rnd = random.Random(2)
    H0 = None
    for i in range(-4, 5):
        w = 2.2
        hh = rnd.uniform(4.0, 6.5)
        if i == 0:
            P = empty((0, 1.25, 0))
            H0 = house((0, 0.1, 0), w, 5.6, HOUSEC[0], seed=1)
            H0.parent = P
            key(P, "rotation_euler", 70, (0, 0, 0))
            key(P, "rotation_euler", 115, (math.radians(5), 0, 0))
            cracks(H0, [(-0.3, 1.4, 25, 0.9), (0.2, 2.4, -30, 0.8), (-0.5, 3.4, 15, 0.7), (0.4, 1.0, -10, 0.6)], 79)
        else:
            house((i * 2.25, 1.35, 0), w, hh, HOUSEC[(i + 4) % 6], seed=i + 10)
    for k in range(6):
        c = box((0.7, 0.4, 0.4), (-2.0 + k * 0.8, 1.2, -0.25), SOILP, bevel=0.05)
        f = 74 + k * 5
        key(c, "location", f, (-2.0 + k * 0.8, 1.2, -0.25))
        key(c, "location", f + 14, (-2.0 + k * 0.8, 0.3, -2.7))
        key(c, "rotation_euler", f + 14, (math.radians(rnd.uniform(40, 90)), 0, 0))
    # cross-section
    TX = 40.0
    box((6, 8, 4), (TX - 4, 2, -2), SOILP)
    box((5.2, 8, 4), (TX + 4.4, 2, -2), SOILP)
    box((14, 8, 2), (TX, 2, -5), SOILD)
    E = empty((TX + 1.8, 2, -4.0))
    box((0.8, 8, 4), (-0.4, 0, 2.0), mat("soilw2_m", "#8A6440", rough=0.95, noise=("#76543A", 14))).parent = E
    key(E, "location", 175, (TX + 1.8, 2, -4.0))
    key(E, "location", 200, (TX + 1.2, 2, -4.3))
    key(E, "rotation_euler", 175, (0, 0, 0))
    key(E, "rotation_euler", 200, (0, math.radians(-28), 0))
    P2 = empty((TX + 1.8, -1.0, 0))
    hb = house((1.3, 0, 0), 2.4, 4.6, HOUSEC[1], seed=3)
    hb.parent = P2
    key(P2, "rotation_euler", 180, (0, 0, 0))
    key(P2, "rotation_euler", 210, (0, math.radians(-6), 0))
    house((TX - 4.5, -1.0, 0), 2.4, 5.0, HOUSEC[2], seed=4)
    box((14, 0.1, 14), (TX, 7.0, 3.0), mat("skywall_m", "#9CB8CC", rough=0.9))
    # beach
    BX = 80.0
    box((40, 40, 0.04), (BX, 30, -0.4), SEAJ)
    for (dx, dy, sx, sy) in ((-1.6, 0, 2.0, 5.2), (1.6, 0, 2.0, 5.2), (0, -1.6, 1.2, 2.0), (0, 1.6, 1.2, 2.0)):
        box((sx, sy, 1.0), (BX + dx, dy, -0.5), SANDB)
    box((14, 14, 0.1), (BX, 0, -1.05), SANDB)
    box((4, 4, 0.1), (BX, 0, -0.98), mat("wsand_m", "#8A7048", rough=0.6))
    for k in range(4):
        a = k * math.pi / 2
        c = box((1.0, 0.25, 0.35), (BX + 0.48 * math.cos(a), 0.48 * math.sin(a), -0.15), SANDB, rot=(0, 0, a + math.pi / 2), bevel=0.08)
        f = 228 + k * 6
        key(c, "location", f, (BX + 0.48 * math.cos(a), 0.48 * math.sin(a), -0.15))
        key(c, "location", f + 12, (BX + 0.2 * math.cos(a), 0.2 * math.sin(a), -0.85))
    bk = bucket(0.2, 0.3, BARRM, full=False)
    bk.location = (BX + 1.4, -1.2, 0.0)
    cams = cuts([(1, (-9.0, -0.6, 2.6), (2.0, 0.6, -1.4), 28, (-8.2, -0.6, 2.4), (2.0, 0.6, -1.4)),
                 (79, (2.2, -4.6, 2.2), (0, 1.3, 2.2), 30, (2.0, -4.3, 2.2), (0, 1.3, 2.2)),
                 (138, (TX, -10.0, 0.5), (TX + 0.8, 2.0, -0.8), 28, (TX + 0.2, -9.4, 0.5), (TX + 0.8, 2.0, -0.8)),
                 (219, (BX + 1.4, -3.8, 2.3), (BX, 0, -0.4), 30, (BX + 1.2, -3.5, 2.1), (BX, 0, -0.4))])
    label(cams, "OPEN TRENCH", 35, 78, bad=True)
    label(cams, "CRACKS", 82, 137, bad=True)
    label(cams, "SLIDES IN", 177, 218, bad=True)
    label(cams, "LIKE SAND", 227, N, bad=True)


def shot_tbm():
    sky_day(0.8)
    box((60, 10, 20), (0, 7.2, -10.0), SOILP)
    box((60, 4.4, 20), (0, 0, -10.0), mat("ghsoil_m", "#B08A60", alpha=0.12, rough=0.6))
    box((60, 14, 0.05), (0, 5.0, 0.02), ROAD)
    rnd = random.Random(6)
    for i in range(-7, 8):
        house((i * 2.6, 2.4, 0.05), 2.5, rnd.uniform(4, 7), HOUSEC[(i + 7) % 6], seed=i + 20)
    T = tbm((-14, 0, -6.0), rotz=math.radians(-90), f_spin=(1, N))
    xT = lambda f: -14.0 + 20.0 * (f - 1) / (N - 1)
    key(T, "location", 1, (-14.0, 0, -6.0), ease=False)
    key(T, "location", N, (6.0, 0, -6.0), ease=False)
    for fc in T.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    xk = -30.0
    while xk < 2.0:
        f_on = None
        for f in range(1, N + 1):
            if xT(f) - 4.2 > xk:
                f_on = f
                break
        r = torus(1.85, 0.14, (xk, 0, -4.2), CONCR, rot=(0, math.radians(90), 0))
        g = torus(2.02, 0.07, (xk, 0, -4.2), GROUTM, rot=(0, math.radians(90), 0))
        if f_on is None or f_on > 1:
            if f_on is None:
                f_on = N + 10
            pop_in(r, f_on, 4, final=(1, 1, 1))
            pop_in(g, f_on + 14, 6, final=(1, 1, 1))
        xk += 0.75
    for k in range(6):
        L = point_light((-24 + k * 6, -2.6, -4.0), 30, (1.0, 0.9, 0.75), radius=0.3, flicker=False)
        L.data.use_shadow = False
    cams = cuts([(1, (-12.0, -13.0, -0.8), (-13.0, 0, -2.6), 28, (-11.0, -12.5, -0.8), (-12.0, 0, -2.6)),
                 (93, (-3.6, -4.6, -3.4), (-8.6, 0, -4.2), 30, (-3.4, -4.4, -3.4), (-8.2, 0, -4.2)),
                 (135, (-13.5, -5.2, -2.6), (-11.0, 0, -4.2), 30, (-13.0, -5.0, -2.6), (-10.6, 0, -4.2)),
                 (225, (-10.0, -4.6, -3.0), (-7.6, 0, -4.4), 32, (-9.6, -4.4, -3.0), (-7.2, 0, -4.4)),
                 (275, (2.0, -14.0, 0.2), (0.0, 0, -1.8), 28, (2.4, -13.5, 0.2), (0.4, 0, -1.8))])
    label(cams, "TUNNEL BORER", 19, 92)
    label(cams, "SPINS", 118, 134)
    label(cams, "RINGS", 180, 224)
    label(cams, "GROUT", 232, 274)
    label(cams, "NO SINKING", 310, N)


def shot_elevated():
    sky_day(0.6)
    street_x(0, seed=9)
    for x in (-8, -5, -2, 1, 4):
        box((1.4, 0.2, 0.9), (x, -1.0, 0.45), BARRM, bevel=0.03)
        box((1.4, 0.2, 0.9), (x, 1.0, 0.45), BARRM, bevel=0.03)
    for x in (-6, 0, 6):
        cyl(0.45, 2.5, (x, 0, 1.25), CONCR, verts=24)
        for dz in (0.8, 1.6, 2.4):
            box((1.6, 1.6, 0.05), (x, 0, dz), CRANEJ)
    # casting yard
    YX = 100.0
    box((40, 30, 0.1), (YX, 0, -0.05), mat("yard_m", "#8E8A82", rough=0.9))
    for i in range(4):
        for j in range(3):
            segment_box((YX - 5 + i * 2.6, -3 + j * 3.2, 0.45))
    for x in (YX - 7, YX + 6):
        for y in (-3.0, 4.0):
            box((0.3, 0.3, 4.0), (x, y, 2.0), CRANEJ)
    for y in (-3.0, 4.0):
        box((13.3, 0.3, 0.4), (YX - 0.5, y, 4.1), CRANEJ)
    # launching girder at night
    GX = 200.0
    street_x(GX, seed=11, rows=6)
    h = 6.0
    viaduct(GX - 12, GX + 12, y=0.0, h=h, deck=False)
    for k in range(6):
        segment_box((GX - 12 + k * 1.95, 0, h + 0.75))
    for dy in (-1.7, 1.7):
        box((34, 0.35, 1.2), (GX + 2, dy, h + 4.2), CRANEJ, bevel=0.03)
        for k in range(12):
            box((0.12, 0.36, 1.3), (GX - 14 + k * 3, dy, h + 4.2), CRANEJ, rot=(0, math.radians(35 if k % 2 else -35), 0))
    for dy in (-1.7, 1.7):
        box((0.35, 0.35, 3.0), (GX - 6, dy, h + 2.2), CRANEJ)
        box((0.35, 0.35, 3.0), (GX + 12, dy, h + 2.2), CRANEJ)
    for k, (f0, xt) in enumerate(((196, GX - 0.3), (240, GX + 1.65))):
        Tr = empty((GX - 13, 0, h + 3.3))
        box((1.0, 3.8, 0.4), (0, 0, 0.6), STEELB).parent = Tr
        sg = segment_box((0, 0, -1.2))
        sg.parent = Tr
        for dy in (-0.8, 0.8):
            seg((0, dy, -0.8), (0, dy, 0.5), 0.03, PIPER).parent = Tr
        key(Tr, "location", 1, (GX - 13, 0, h + 3.3))
        key(Tr, "location", f0, (GX - 13, 0, h + 3.3))
        key(Tr, "location", f0 + 26, (xt, 0, h + 3.3))
        key(Tr, "location", f0 + 40, (xt, 0, h + 1.95))
        vis(sg, 1, N + 1) if False else None
    for k in range(5):
        L = point_light((GX - 10 + k * 5, -3.0, h + 6.5), 300, (1.0, 0.92, 0.8), radius=0.5, flicker=False)
        L.data.use_shadow = False
        vis(L, 195, 289)
    for x in range(-12, 13, 6):
        cyl(0.08, 5.0, (GX + x, -6.3, 2.5), BODYB, verts=8)
        lp = ball(0.25, (GX + x, -6.0, 5.0), LAMP, seg=8)
    set_night(195, True)
    set_night(289, False)
    # beads on a string
    DX = 300.0
    box((8, 6, 0.1), (DX, 0, -0.05), DESK)
    curve_tube([(DX - 3, 0, 0.6), (DX, 0, 0.62), (DX + 3, 0, 0.6)], 0.008, mat("string_m", "#F2EEE4", rough=0.8))
    bc = [mat("bead%d_m" % i, c, rough=0.2, spec=0.7) for i, c in enumerate(("#C8302C", "#F2B632", "#2E5EAA"))]
    for k in range(8):
        b = ball(0.16, (DX + 2.8, 0, 0.61), bc[k % 3], seg=20, squash=0.8)
        xf = DX - 0.8 + k * 0.33
        f = 290 + k * 6
        key(b, "location", 1, (DX + 2.8, 0, 0.61))
        key(b, "location", f, (DX + 2.8, 0, 0.61))
        key(b, "location", f + 10, (xf, 0, 0.61))
        if k > 4:
            vis(b, f - 1, N + 1)
    cams = cuts([(1, (-5.0, -13.0, 4.5), (0, 0.5, 1.2), 28, (-4.5, -12.0, 4.2), (0, 0.5, 1.2)),
                 (116, (YX + 7.0, -12.0, 6.0), (YX, 0, 0.5), 28, (YX + 6.0, -11.0, 5.5), (YX, 0, 0.5)),
                 (195, (GX + 9.0, -15.0, 4.0), (GX + 1.0, 0, 7.5), 28, (GX + 8.0, -14.0, 4.0), (GX + 1.0, 0, 7.5)),
                 (289, (DX + 0.6, -3.0, 1.4), (DX, 0, 0.7), 32, (DX + 0.5, -2.8, 1.35), (DX, 0, 0.7))])
    label(cams, "BLOCKED", 63, 115, bad=True)
    label(cams, "CAST IN A YARD", 156, 194, size=0.34)
    label(cams, "GIRDER", 209, 266)
    label(cams, "AT NIGHT", 273, 288)
    label(cams, "LIKE BEADS", 297, N)


def catenary(x0, x1, y, z):
    x = x0
    while x <= x1:
        cyl(0.08, z + 0.6 - (z - 7.0), (x, y + 1.9, z - 0.7), BODYB, verts=8)
        box((0.06, 2.0, 0.06), (x, y + 0.95, z), BODYB)
        x += 8.0
    curve_tube([(x0, y, z), (x1, y, z)], 0.025, PIPER)


def energy_dots(path_fn, f0, f1, n=30, seed=0):
    rnd = random.Random(seed)
    for i in range(n):
        b = ball(0.09, path_fn(0.0), ENERGY, seg=8)
        s0 = f0 + int((f1 - f0 - 20) * i / n)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", s0, (0, 0, 0))
        key(b, "scale", s0 + 2, (1, 1, 1))
        for k in range(5):
            u = k / 4
            key(b, "location", s0 + int(u * 20), path_fn(u))
        key(b, "scale", s0 + 20, (1, 1, 1))
        key(b, "scale", s0 + 22, (0, 0, 0))


def shot_brakes():
    sky_day(0.9)
    street_x(0, seed=13, rows=8, jiggle=False)
    top = viaduct(-30, 30, y=0.0)
    zc = top + 2.4
    catenary(-28, 28, 0.0, zc)
    T = metro_train((-14, 0, top), ncar=3)
    key(T, "location", 1, (-14, 0, top))
    key(T, "location", 70, (-2, 0, top))
    key(T, "location", 110, (0, 0, top))
    T2 = metro_train((16, 0, top), ncar=3)
    T2.rotation_euler = (0, 0, math.pi)
    T2.location = (26, 0, top)
    key(T2, "location", 152, (26, 0, top))
    key(T2, "location", 216, (14, 0, top))
    energy_dots(lambda u: (0.1 - u * 0.0, 0, top + 1.6 + u * 0.8), 30, 108, n=12, seed=1)
    energy_dots(lambda u: (0.2 + u * 12.0, 0, zc), 152, 216, n=26, seed=2)
    # motor close-up
    MX = 60.0
    box((10, 10, 0.1), (MX, 0, -0.05), CONCR)
    box((10, 0.1, 10), (MX, 6.0, 4.0), mat("mwall_m", "#4A5462", rough=0.8))
    W = empty((MX - 0.8, 0, 0.6))
    cyl(0.6, 0.15, (0, 0, 0), STEELB, rot=(math.radians(90), 0, 0), verts=40).parent = W
    for a in range(6):
        box((1.1, 0.04, 0.06), (0, -0.08, 0), BODYB, rot=(0, math.radians(30 * a), 0)).parent = W
    spin(W, 1, 3, 49, 108)
    M = cyl(0.42, 0.9, (MX + 0.5, 0, 0.7), COPPER, rot=(math.radians(90), 0, 0), verts=32)
    box((0.2, 0.06, 0.06), (MX - 0.05, -0.1, 0.65), BODYB)
    glow = torus(0.5, 0.06, (MX + 0.5, -0.5, 0.7), ENERGY, rot=(math.radians(90), 0, 0))
    pop_in(glow, 85, 6, final=(1, 1, 1))
    energy_dots(lambda u: (MX + 0.5, -0.45, 0.7 + u * 2.2), 88, 108, n=6, seed=3)
    # bicycle dynamo
    BX = 100.0
    box((10, 10, 0.1), (BX, 0, -0.05), CONCR)
    box((10, 0.1, 10), (BX, 6.0, 4.0), mat("bwall_m", "#4A5462", rough=0.8))
    Wh = empty((BX, 0, 0.75))
    torus(0.7, 0.05, (0, 0, 0), TYRE, rot=(math.radians(90), 0, 0)).parent = Wh
    for a in range(12):
        box((1.36, 0.01, 0.012), (0, 0, 0), STEELB, rot=(0, math.radians(15 * a), 0)).parent = Wh
    spin(Wh, 1, 4, 109, 151)
    dyn = cyl(0.06, 0.22, (BX + 0.52, -0.08, 1.29), BODYB, verts=16)
    cap = cyl(0.04, 0.05, (BX + 0.52, -0.08, 1.16), STEELB, verts=12)
    box((0.04, 0.04, 1.3), (BX + 0.2, 0.1, 0.65), mat("frame_m", "#C8302C", rough=0.4), rot=(0, math.radians(20), 0))
    lamp = cyl(0.12, 0.18, (BX + 0.95, -0.2, 1.2), BODYB, rot=(0, math.radians(90), 0), verts=16)
    lit = ball(0.1, (BX + 1.05, -0.2, 1.2), LAMP, seg=12)
    pop_in(lit, 132, 4, final=(1, 1, 1))
    curve_tube([(BX + 0.55, -0.08, 1.4), (BX + 0.8, -0.15, 1.45), (BX + 0.92, -0.2, 1.3)], 0.006, BODYB)
    # over the city
    CX = 200.0
    street_x(CX, seed=17, rows=6)
    for i in range(16):
        ball(0.9, (CX - 28 + i * 3.7, -9.5, 2.0), TREER, seg=10)
        cyl(0.12, 1.4, (CX - 28 + i * 3.7, -9.5, 0.7), WOODP, verts=8)
    top3 = viaduct(CX - 30, CX + 30, y=0.0)
    T3 = metro_train((CX - 20, 0, top3), ncar=4)
    key(T3, "location", 217, (CX - 6, 0, top3))
    key(T3, "location", N, (CX + 10, 0, top3))
    lf = empty((CX + 0.5, -2.2, top3 + 3.2))
    l1 = ball(0.6, (0, 0, 0), LEAFM, seg=16, squash=0.25)
    l1.parent = lf
    l1.rotation_euler = (math.radians(90), math.radians(40), 0)
    l1.scale = (1.0, 0.45, 1.0)
    pop_in(lf, 321, 8, final=(1, 1, 1))
    cams = cuts([(1, (-2.0, -14.0, 8.5), (-10.0, 0, 7.0), 28, (-2.0, -13.0, 8.2), (-5.0, 0, 7.0)),
                 (49, (MX + 1.6, -3.2, 1.6), (MX + 0.1, 0, 0.7), 30, (MX + 1.4, -3.0, 1.55), (MX + 0.1, 0, 0.7)),
                 (109, (BX + 1.6, -2.8, 1.5), (BX + 0.4, 0, 0.95), 30, (BX + 1.4, -2.6, 1.45), (BX + 0.4, 0, 0.95)),
                 (152, (-2.0, -16.0, 10.0), (6.0, 0, 7.5), 28, (-1.0, -15.0, 9.8), (7.0, 0, 7.5)),
                 (217, (CX - 14.0, -22.0, 10.0), (CX - 2.0, 0, 6.0), 28, (CX - 10.0, -21.0, 9.5), (CX, 0, 6.0)),
                 (300, (CX + 6.0, -10.0, 8.6), (CX + 1.0, 0, 7.6), 28, (CX + 5.0, -9.5, 8.4), (CX + 1.0, 0, 7.6))])
    label(cams, "BRAKES", 31, 48)
    label(cams, "GENERATOR", 85, 108)
    label(cams, "DYNAMO", 134, 151)
    label(cams, "POWER BACK", 165, 216)
    label(cams, "FIRST IN WORLD", 261, 299, size=0.34)
    label(cams, "CARBON CREDITS", 321, N, size=0.34)


# ================================================================ WATER HEATERS
TILEB = mat("tileb_w", "#3E5A6A", rough=0.35, noise=("#4E6A7A", 40))
FLOORW = mat("floorw_w", "#8E8A82", rough=0.5, noise=("#7E7A72", 30))
SKINW = mat("skin_w", "#C68A60", rough=0.6)
TOWEL = mat("towel_w", "#E8E4DA", rough=0.95)
ICEW = mat("ice_w", "#BFE9FF", emit=1.5, alpha=0.8)
COPW = mat("cop_w", "#B87333", rough=0.3, metal=0.9, noise=("#9A5A26", 30))
COPG = mat("copg_w", "#B87333", alpha=0.3, rough=0.3)
COALW = mat("coal_w", "#1E1C1A", rough=0.7)
EMBER = mat("ember_w", "#FF5A1A", emit=5.0)
COILW = mat("coil_w", "#FF6A1A", emit=6.0)
TUBEG = mat("tubeg_w", "#C9CED4", alpha=0.25, rough=0.2)
WHITEG = mat("whiteg_w", "#F2F2EE", rough=0.3)
SHELLG = mat("shellg_w", "#F2F2EE", alpha=0.18, rough=0.3)
FOAMG = mat("foamg_w", "#F2C14E", alpha=0.35, rough=0.8)
HOTW = mat("hotw_w", "#FF5A3A", emit=1.6, alpha=0.85)
COLDW = mat("coldw_w", "#4FA8FF", emit=1.6, alpha=0.85)
for _m in (ICEW, EMBER, COILW, HOTW, COLDW):
    _m.shadow_method = "NONE"


def broom(x=0.0, wall=TILEB, floor=FLOORW):
    box((19.9, 14, 0.1), (x, 0, -0.05), floor)
    box((19.9, 0.1, 14), (x, 6.0, 6.0), wall)


def bather(loc, s=1.0):
    B = empty(loc)
    parts = [cyl(0.24, 0.75, (0, 0, 0.95), SKINW, verts=24), ball(0.24, (0, 0, 1.35), SKINW, seg=16),
             ball(0.17, (0, 0, 1.72), SKINW, seg=20), cyl(0.25, 0.4, (0, 0, 0.58), TOWEL, verts=24),
             cyl(0.08, 0.6, (-0.12, 0, 0.3), SKINW, verts=12), cyl(0.08, 0.6, (0.12, 0, 0.3), SKINW, verts=12)]
    for sg in (-1, 1):
        parts.append(cyl(0.06, 0.6, (sg * 0.3, -0.05, 1.05), SKINW, verts=12, rot=(0, sg * math.radians(15), 0)))
    parts.append(ball(0.03, (-0.06, -0.15, 1.75), BODYB, seg=8))
    parts.append(ball(0.03, (0.06, -0.15, 1.75), BODYB, seg=8))
    mo = ball(0.035, (0, -0.16, 1.64), BODYB, seg=8)
    parts.append(mo)
    for p in parts:
        p.parent = B
    B.scale = (s, s, s)
    return B, mo


def shot_cold():
    sky_day(0.6)
    broom(0)
    B, mo = bather((0, 0.5, 0))
    key(mo, "scale", 70, (1, 1, 1))
    key(mo, "scale", 76, (1.8, 1.2, 2.6))
    for f in range(70, 92, 2):
        key(B, "location", f, (0.03 * (1 if (f // 2) % 2 else -1), 0.5, 0))
    key(B, "location", 93, (0, 0.5, 0))
    M = empty((0.25, 0.3, 2.3))
    mg = cyl(0.13, 0.25, (0, 0, 0), TINP, verts=24)
    mg.parent = M
    key(M, "rotation_euler", 30, (0, 0, 0))
    key(M, "rotation_euler", 44, (0, math.radians(-120), 0))
    stream([(0.1, 0.3, 2.25), (0.0, 0.45, 1.6), (0.0, 0.4, 0.0)], 50, ICEW, t0=44, every=1, travel=14, r=0.03, t1=92)
    rnd = random.Random(3)
    for i in range(24):
        a = rnd.uniform(0, 6.28)
        b = ball(0.03, (0.0, 0.4, 1.85), ICEW, seg=8)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", 46 + i, (0, 0, 0))
        key(b, "scale", 48 + i, (1, 1, 1))
        key(b, "location", 46 + i, (0.0, 0.4, 1.85))
        key(b, "location", 60 + i, (0.5 * math.cos(a), 0.4 - 0.3 * abs(math.sin(a)), 1.85 + 0.4 * math.sin(a)))
        key(b, "scale", 62 + i, (0, 0, 0))
    # old way: pot on a fire, one bucket at a time
    FX = 20.0
    broom(FX, wall=BRICKC, floor=mat("earth_w", "#8A6A44", rough=0.95, noise=("#6E5232", 10)))
    for k in range(3):
        a = k * 2 * math.pi / 3
        box((0.3, 0.3, 0.3), (FX + 0.42 * math.cos(a), 0.42 * math.sin(a), 0.15), mat("stone_w", "#8E8A82", rough=0.9), bevel=0.06)
    for k in range(6):
        cyl(0.04, 0.6, (FX + 0.12 * math.cos(k), 0.12 * math.sin(k), 0.08), WOODP, rot=(0, math.radians(80), k), verts=8)
    F = empty((FX, 0, 0.05))
    flame(F, 0.0, r=0.2, L=0.6, down=False)
    open_pot((FX, 0, 0.3), r=0.36, h=0.45, m=COPW)
    cyl(0.33, 0.3, (FX, 0, 0.45), WATC, verts=32)
    puffs(lambda f: (FX, 0, 0.8), 93, N, every=3, m=STEAMC, r=(0.02, 0.045), drift=(0, 0, 0.9), spread=0.3, life=30, seed=1)
    bk = bucket(0.25, 0.4, BUCK, full=False)
    bk.location = (FX + 1.3, -0.2, 0)
    Wl = cyl(0.26, 0.02, (FX + 1.3, -0.2, 0.02), WATERP, verts=24)
    key(Wl, "location", 175, (FX + 1.3, -0.2, 0.02))
    key(Wl, "location", 249, (FX + 1.3, -0.2, 0.08))
    cams = cuts([(1, (0.4, -2.6, 1.9), (0, 0.4, 1.6), 30, (0.3, -2.3, 1.85), (0, 0.4, 1.6)),
                 (93, (FX + 1.4, -2.8, 1.5), (FX + 0.4, 0, 0.5), 30, (FX + 1.2, -2.6, 1.45), (FX + 0.4, 0, 0.5)),
                 (160, (FX + 2.2, -1.6, 1.3), (FX + 1.3, -0.2, 0.3), 32, (FX + 2.0, -1.5, 1.2), (FX + 1.3, -0.2, 0.3))])
    label(cams, "COLD!", 5, 70, bad=True)
    label(cams, "GASP", 74, 92, bad=True)
    label(cams, "ON A FIRE", 168, 199, bad=True)
    label(cams, "ONE BUCKET", 200, N, bad=True)


def copper_boiler(loc, ghost=False):
    x, y, z = loc
    sh = cyl(0.55, 1.3, (x, y, z + 0.85), COPG if ghost else COPW, verts=48)
    torus(0.55, 0.03, (x, y, z + 1.5), COPW)
    torus(0.55, 0.03, (x, y, z + 0.2), COPW)
    cyl(0.6, 0.2, (x, y, z + 0.1), IRONC, verts=48)
    cyl(0.12, 1.9, (x, y, z + 1.15), IRONC, verts=24)
    cyl(0.07, 0.25, (x + 0.55, y - 0.1, z + 0.4), TINP, rot=(0, math.radians(90), 0), verts=12)
    box((0.3, 0.05, 0.25), (x, y - 0.6, z + 0.12), BLACKC)
    if ghost:
        cyl(0.52, 1.1, (x, y, z + 0.8), WATC, verts=48)
    return sh


def shot_copper():
    sky_day(0.6)
    broom(0, wall=BRICKC)
    copper_boiler((0, 0, 0))
    puffs(lambda f: (0, 0, 2.15), 1, N, every=3, m=SMK, r=(0.03, 0.06), drift=(0.2, 0, 1.2), spread=0.3, life=34, seed=2)
    F = empty((0, -0.62, 0.05))
    flame(F, 0.0, r=0.08, L=0.2, down=False)
    # cutaway
    GX = 20.0
    broom(GX, wall=BRICKC)
    copper_boiler((GX, 0, 0), ghost=True)
    inner = cyl(0.13, 1.2, (GX, -0.0, 0.8), EMBER, verts=16)
    for k in range(8):
        a = k * math.pi / 4
        for j in range(2):
            ar = arrow_obj((GX + 0.18 * math.cos(a), 0.18 * math.sin(a), 0.5 + j * 0.5), 0.8, m=HOTB)
            ar.rotation_euler = (0, math.radians(90), a)
            pop_in(ar, 150 + k * 2 + j * 4, 6, final=(0.8, 0.8, 0.8))
    rnd = random.Random(4)
    for i in range(30):
        b = ball(0.025, (GX + rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 0.3), STEAMC, seg=6)
        f0 = 180 + i * 2
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f0, (0, 0, 0))
        key(b, "scale", f0 + 2, (1, 1, 1))
        key(b, "location", f0, tuple(b.location))
        key(b, "location", f0 + 30, (b.location.x, b.location.y, 1.3))
    # feeding coal
    CX = 40.0
    broom(CX, wall=BRICKC)
    copper_boiler((CX, 0, 0))
    S = empty((CX + 0.9, -1.4, 0.4))
    box((0.3, 0.02, 0.25), (0, 0, 0), IRONC).parent = S
    cyl(0.025, 0.9, (0.45, 0.0, 0.2), WOODP, rot=(0, math.radians(70), 0), verts=8).parent = S
    for c in range(3):
        f = 245 + c * 30
        key(S, "location", f, (CX + 0.9, -1.4, 0.4))
        key(S, "location", f + 12, (CX + 0.2, -0.75, 0.2))
        key(S, "location", f + 22, (CX + 0.9, -1.4, 0.4))
    for k in range(10):
        ball(rnd.uniform(0.06, 0.1), (CX + 1.2 + rnd.uniform(-0.3, 0.3), -1.3 + rnd.uniform(-0.3, 0.3), 0.06), COALW, seg=8)
    F2 = empty((CX, -0.62, 0.05))
    flame(F2, 0.0, r=0.08, L=0.2, down=False)
    cams = cuts([(1, (1.0, -3.2, 1.6), (0, 0, 1.1), 30, (0.9, -2.9, 1.6), (0, 0, 1.1)),
                 (59, (GX + 0.7, -2.6, 1.6), (GX, 0, 0.9), 30, (GX + 0.6, -2.4, 1.55), (GX, 0, 0.9)),
                 (147, (GX + 0.2, -1.6, 1.0), (GX, 0, 0.85), 32, (GX + 0.2, -1.4, 1.0), (GX, 0, 0.85)),
                 (243, (CX + 1.8, -2.8, 1.4), (CX + 0.4, -0.5, 0.5), 30, (CX + 1.6, -2.6, 1.35), (CX + 0.4, -0.5, 0.5))])
    label(cams, "COPPER", 18, 58)
    label(cams, "FIRE TUBE", 90, 146)
    label(cams, "HEATS FAST", 169, 242)
    label(cams, "KEEP FEEDING", 270, 303, bad=True)
    label(cams, "COAL", 311, N, bad=True)


def rod_model(loc, ghost=False, glow_f=None):
    R = empty(loc)
    pts = []
    for i in range(60):
        t = i / 59
        a = t * 6 * math.pi
        pts.append((0.09 * math.cos(a), 0.09 * math.sin(a), -t * 0.5))
    tube = curve_tube(pts, 0.025, TUBEG if ghost else STEELB)
    tube.parent = R
    if ghost:
        for i in range(60):
            pass
        wpts = []
        for i in range(200):
            t = i / 199
            a = t * 6 * math.pi
            b = t * 120
            wpts.append((0.09 * math.cos(a) + 0.012 * math.cos(b), 0.09 * math.sin(a) + 0.012 * math.sin(b), -t * 0.5))
        w = curve_tube(wpts, 0.004, COILW)
        w.parent = R
        if glow_f:
            vis(w, glow_f, N + 1)
    cyl(0.04, 0.5, (0.0, 0, 0.25), mat("rodh_w", "#2C2F33", rough=0.5), verts=12).parent = R
    return R


def shot_rod():
    sky_day(0.6)
    broom(0)
    bk = bucket(0.3, 0.5, mat("bucket_w", "#2E5EAA", rough=0.4), full=False)
    cyl(0.285, 0.4, (0, 0, 0.22), WATERP, verts=32)
    R = rod_model((0.0, 0, 0.62))
    R.scale = (1.4, 1.4, 1.4)
    curve_tube([(0, 0, 1.4), (0.3, 0.2, 1.6), (0.9, 1.0, 1.2), (1.2, 2.0, 0.0)], 0.012, BODYB)
    rnd = random.Random(5)
    for i in range(30):
        b = ball(0.018, (rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), 0.05), STEAMC, seg=6)
        f0 = 30 + (i * 9) % 200
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f0, (0, 0, 0))
        key(b, "scale", f0 + 2, (1, 1, 1))
        key(b, "location", f0, tuple(b.location))
        key(b, "location", f0 + 24, (b.location.x * 1.5, b.location.y, 0.42))
        key(b, "scale", f0 + 25, (0, 0, 0))
    # macro cutaway
    MX = 20.0
    broom(MX)
    R2 = rod_model((MX, 0, 1.7), ghost=True, glow_f=104)
    R2.scale = (3, 3, 3)
    # toaster
    TX = 40.0
    broom(TX)
    box((4, 3, 0.8), (TX, 0, 0.4), COUNTER)
    tb = box((0.9, 0.5, 0.55), (TX, 0, 1.08), mat("toast_w", "#C8302C", rough=0.3, metal=0.3), bevel=0.08)
    for dy in (-0.1, 0.1):
        box((0.6, 0.06, 0.02), (TX, dy, 1.36), BLACKC)
        sl = box((0.5, 0.05, 0.4), (TX, dy, 1.3), mat("bread_w", "#D9A55A", rough=0.9), bevel=0.03)
        for k in range(4):
            box((0.5, 0.005, 0.01), (TX, dy + 0.035, 1.12 + k * 0.05), COILW)
    # shock
    SX = 60.0
    broom(SX)
    bucket(0.3, 0.5, mat("bucket2_w", "#2E5EAA", rough=0.4), full=False).location = (SX, 0, 0)
    cyl(0.285, 0.4, (SX, 0, 0.22), WATERP, verts=32)
    rod_model((SX, 0, 0.62)).scale = (1.4, 1.4, 1.4)
    Hd = hand((SX - 1.2, -0.3, 0.9), s=0.35)
    Hd.rotation_euler = (0, math.radians(20), math.radians(-90))
    key(Hd, "location", 236, (SX - 1.2, -0.3, 0.9))
    key(Hd, "location", 300, (SX - 0.25, -0.1, 0.5))
    for k in range(6):
        pts = [(SX - 0.2, -0.1, 0.45)]
        for j in range(5):
            pts.append((SX - 0.2 + rnd.uniform(-0.3, 0.3), -0.1 + rnd.uniform(-0.2, 0.2), 0.45 + j * 0.12))
        z = curve_tube(pts, 0.012, SPARKR)
        f = 318 + k * 5
        vis(z, f, f + 4)
    fl = ball(0.6, (SX - 0.2, -0.1, 0.6), FLASHR, seg=12)
    vis(fl, 328, 334)
    cams = cuts([(1, (0.8, -2.0, 1.4), (0, 0, 0.6), 30, (0.7, -1.8, 1.35), (0, 0, 0.6)),
                 (67, (MX + 0.4, -2.6, 1.3), (MX, 0, 1.05), 32, (MX + 0.3, -2.4, 1.3), (MX, 0, 1.05)),
                 (184, (TX + 1.0, -2.2, 1.8), (TX, 0, 1.15), 32, (TX + 0.9, -2.0, 1.75), (TX, 0, 1.15)),
                 (236, (SX + 0.6, -2.4, 1.5), (SX - 0.3, 0, 0.6), 30, (SX + 0.5, -2.2, 1.45), (SX - 0.3, 0, 0.6))])
    label(cams, "IMMERSION ROD", 36, 66, size=0.36)
    label(cams, "COILED WIRE", 104, 183)
    label(cams, "LIKE A TOASTER", 191, 235, size=0.34)
    label(cams, "TOUCH IT?", 242, 327, bad=True)
    label(cams, "SHOCK!", 328, N, bad=True)


def geyser_model(loc, ghost=False, s=1.0):
    x, y, z = loc
    G = empty(loc)
    parts = []
    if ghost:
        parts += [cyl(0.42, 1.1, (0, 0, 0), SHELLG, verts=48), cyl(0.37, 1.0, (0, 0, 0), FOAMG, verts=48),
                  cyl(0.3, 0.92, (0, 0, 0), mat("inner_w", "#9AA0A6", alpha=0.3, rough=0.3, metal=0.5), verts=48)]
    else:
        parts += [cyl(0.42, 1.1, (0, 0, 0), WHITEG, verts=48, bevel=0.03)]
        parts.append(box((0.18, 0.03, 0.12), (0, -0.42, -0.2), BODYB, bevel=0.01))
        parts.append(ball(0.025, (0.05, -0.44, -0.2), REDL, seg=8))
    for sg, zz in ((-1, -0.62), (1, -0.62)):
        parts.append(cyl(0.035, 0.3, (sg * 0.15, 0, zz), TINP, verts=12))
    for p in parts:
        p.parent = G
    G.scale = (s, s, s)
    return G


def shot_geyser():
    sky_day(0.6)
    broom(0)
    geyser_model((0, 5.3, 2.4))
    curve_tube([(0.15, 5.3, 1.75), (0.15, 5.3, 1.4), (0.9, 5.3, 1.4), (0.9, 5.3, 1.9)], 0.03, TINP)
    box((0.6, 0.6, 0.1), (0.9, 5.0, 1.95), TINP)
    # cutaway
    GX = 20.0
    broom(GX)
    geyser_model((GX, 0, 1.3), ghost=True, s=1.4)
    el = curve_tube([(GX - 0.15, 0, 0.6), (GX - 0.15, 0, 1.1), (GX, 0, 1.25), (GX + 0.15, 0, 1.1), (GX + 0.15, 0, 0.6)], 0.035, COILW)
    vis(el, 44, N + 1)
    # bimetal thermostat
    BX = 40.0
    broom(BX)
    box((3, 2, 0.6), (BX, 0, 0.3), COUNTER)
    box((0.3, 0.4, 0.5), (BX - 1.1, 0, 0.85), BLACKC, bevel=0.03)
    root = empty((BX - 1.0, 0, 1.0))
    prev = root
    segs = []
    for i in range(8):
        E = empty((0, 0, 0))
        E.parent = prev
        E.location = (0.25 if i else 0.0, 0, 0)
        box((0.25, 0.3, 0.03), (0.125, 0, 0.015), COPW).parent = E
        box((0.25, 0.3, 0.03), (0.125, 0, -0.015), STEELB).parent = E
        key(E, "rotation_euler", 175, (0, 0, 0))
        key(E, "rotation_euler", 230, (0, math.radians(-4.5), 0))
        prev = E
        segs.append(E)
    box((0.12, 0.12, 0.3), (BX + 0.95, 0, 0.85), BLACKC)
    ct = ball(0.05, (BX + 0.95, 0, 1.0), mat("ct_w", "#FFD24A", rough=0.3, metal=0.9), seg=12)
    sp = ball(0.12, (BX + 0.95, 0, 1.03), SPARKR, seg=10)
    vis(sp, 232, 238)
    hf = ball(0.5, (BX, -0.2, 0.75), HOTB, seg=12, squash=0.3)
    pop_in(hf, 180, 10)
    # kettle
    KX = 60.0
    broom(KX)
    box((3, 2, 0.6), (KX, 0, 0.3), COUNTER)
    cyl(0.28, 0.55, (KX, 0, 0.9), ALUM, verts=40, r2=0.22)
    cyl(0.2, 0.04, (KX, 0, 1.19), ALUMD, verts=32)
    ball(0.05, (KX, 0, 1.24), BLACKC, seg=12)
    curve_tube([(KX - 0.28, 0, 1.0), (KX - 0.45, 0, 1.15), (KX - 0.5, 0, 1.3)], 0.04, ALUM)
    curve_tube([(KX + 0.18, 0, 1.2), (KX + 0.35, 0, 1.15), (KX + 0.35, 0, 0.8), (KX + 0.25, 0, 0.75)], 0.035, BLACKC)
    sw = empty((KX + 0.35, -0.02, 0.72))
    box((0.08, 0.04, 0.12), (0, 0, 0), BLACKC).parent = sw
    key(sw, "rotation_euler", 320, (0, 0, 0))
    key(sw, "rotation_euler", 326, (0, math.radians(-35), 0))
    lt = ball(0.03, (KX + 0.36, -0.06, 0.62), REDL, seg=8)
    vis(lt, 1, 326)
    puffs(lambda f: (KX - 0.5, 0, 1.32), 275, 326, every=2, m=STEAMC, r=(0.03, 0.07), drift=(-0.4, 0, 0.8), spread=0.2, life=26, seed=4)
    cams = cuts([(1, (0.8, 2.6, 2.2), (0, 5.3, 2.3), 30, (0.7, 2.8, 2.2), (0, 5.3, 2.3)),
                 (57, (GX + 0.6, -3.0, 1.6), (GX, 0, 1.25), 30, (GX + 0.5, -2.7, 1.55), (GX, 0, 1.25)),
                 (110, (BX + 0.2, -3.9, 1.55), (BX, 0, 1.0), 30, (BX + 0.15, -3.7, 1.5), (BX, 0, 1.0)),
                 (275, (KX + 0.9, -2.0, 1.4), (KX, 0, 1.0), 32, (KX + 0.8, -1.8, 1.35), (KX, 0, 0.95))])
    label(cams, "GEYSER", 14, 56)
    label(cams, "INSULATED", 74, 109)
    label(cams, "TWO METALS", 154, 186)
    label(cams, "BENDS", 187, 232)
    label(cams, "CLICK!", 233, 274)
    label(cams, "LIKE A KETTLE", 288, N, size=0.36)


def shot_flow():
    sky_day(0.6)
    broom(0)
    geyser_model((0, 0, 1.7), ghost=True, s=1.5)
    curve_tube([(-0.22, 0, 0.75), (-0.22, 0, 0.3), (-1.4, 0, 0.3)], 0.05, TINP)
    curve_tube([(0.22, 0, 2.3), (0.22, 0, 2.95), (1.4, 0, 2.95)], 0.05, TINP)
    for k in range(5):
        z = 1.05 + k * 0.28
        m = mat("lay%d_w" % k, ["#3F7FD0", "#6A70B0", "#9A6090", "#C8505A", "#E8402A"][k], emit=0.6, alpha=0.55)
        cyl(0.43, 0.28, (0, 0, z), m, verts=40)
    rnd = random.Random(8)
    for i in range(22):
        x0 = rnd.uniform(-0.3, 0.3)
        b = ball(0.06, (-1.4, 0, 0.3), COLDW, seg=8)
        f0 = 50 + i * 5
        if f0 + 40 > N:
            break
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f0, (0, 0, 0))
        key(b, "scale", f0 + 2, (1, 1, 1))
        key(b, "location", f0, (-1.4, 0, 0.3))
        key(b, "location", f0 + 10, (-0.22, 0, 0.3))
        key(b, "location", f0 + 16, (x0, 0, 1.0))
        key(b, "location", f0 + 40, (x0 * 0.5, 0, 2.2))
        key(b, "scale", f0 + 41, (0, 0, 0))
    for i in range(22):
        x0 = rnd.uniform(-0.3, 0.3)
        b = ball(0.06, (x0, 0, 1.6), HOTW, seg=8)
        f0 = 20 + i * 6
        if f0 + 40 > N:
            break
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f0, (0, 0, 0))
        key(b, "scale", f0 + 2, (1, 1, 1))
        key(b, "location", f0, (x0, 0, 1.5))
        key(b, "location", f0 + 16, (0.22, 0, 2.35))
        key(b, "location", f0 + 24, (0.22, 0, 2.95))
        key(b, "location", f0 + 40, (1.4, 0, 2.95))
        key(b, "scale", f0 + 41, (0, 0, 0))
    # shower
    SX = 20.0
    broom(SX)
    curve_tube([(SX + 0.6, 5.9, 0.5), (SX + 0.6, 5.9, 2.4), (SX + 0.6, 5.2, 2.6)], 0.04, TINP)
    hd = cyl(0.2, 0.08, (SX + 0.6, 5.1, 2.55), TINP, verts=32, rot=(math.radians(-20), 0, 0))
    rnd2 = random.Random(9)
    for i in range(36):
        dx, dy = rnd2.uniform(-0.15, 0.15), rnd2.uniform(-0.15, 0.15)
        stream([(SX + 0.6 + dx, 5.1 + dy, 2.5), (SX + 0.6 + dx * 3, 4.8 + dy * 3, 0.0)], 4, WATERP, t0=176 + i % 6, every=6, travel=10, r=0.012)
    puffs(lambda f: (SX + 0.6, 4.8, 0.8), 176, N, every=2, m=STEAMC, r=(0.04, 0.08), drift=(0.6, -0.8, 1.2), spread=0.5, life=36, seed=5)
    B, mo = bather((SX + 0.6, 4.6, 0))
    cams = cuts([(1, (0.4, -3.9, 2.0), (0.1, 0, 1.75), 30, (0.35, -3.6, 2.0), (0.1, 0, 1.75)),
                 (176, (SX + 1.6, 1.4, 1.8), (SX + 0.6, 4.8, 1.4), 30, (SX + 1.4, 1.7, 1.8), (SX + 0.6, 4.8, 1.4))])
    label(cams, "HOT RISES", 36, 52)
    label(cams, "COLD IN", 53, 133)
    label(cams, "HOT OUT", 134, 175)
    label(cams, "STAYS HOT", 202, N)


# ================================================================ PAMBAN BRIDGE
PSTEEL = mat("psteel_p", "#B9C2CA", rough=0.3, metal=0.75)
PSTEELD = mat("psteeld_p", "#7E8892", rough=0.35, metal=0.7)
OLDS = mat("olds_p", "#5E5248", rough=0.7, metal=0.4, noise=("#4A3C32", 18))
STONEP = mat("stone_p", "#B8AA92", rough=0.9, noise=("#A08F76", 10))
CONCP = mat("conc_p", "#C9C4BA", rough=0.8, noise=("#B6B0A4", 25))
RAILP = mat("rail_p", "#8A8F94", rough=0.3, metal=0.9)
BALLP = mat("ballast_p", "#5A564E", rough=1.0, noise=("#46423C", 40))
COACH = mat("coach_p", "#2E5EAA", rough=0.4, metal=0.2)
COACHS = mat("coachs_p", "#F2F2EE", rough=0.5)
LOCO = mat("loco_p", "#C8302C", rough=0.4, metal=0.2)
SANDP = mat("sand_p", "#E6CF9E", rough=0.95, noise=("#D4BA86", 4))
PALMT = mat("palmt_p", "#8A6A44", rough=0.9)
PALML = mat("palml_p", "#3E7A36", rough=0.8)
HULLS = [mat("hull%d_p" % i, c, rough=0.5) for i, c in enumerate(("#2E7FC8", "#D9483A", "#F2B632", "#2FA37A"))]
HULLW = mat("hullw_p", "#F2F2EE", rough=0.5)
SHIPH = mat("shiph_p", "#22272E", rough=0.5)
SHIPR = mat("shipr_p", "#9A2A22", rough=0.6)
CWM = mat("cw_p", "#8E8A82", rough=0.85, noise=("#7E7A72", 25))
CWG = mat("cwg_p", "#E0A82E", rough=0.4, metal=0.5, emit=0.4)
CABLEP = mat("cable_p", "#2A2D31", rough=0.4, metal=0.8)
GHOSTP = mat("ghost_p", "#B9C8D6", alpha=0.22, rough=0.4)
GHOSTC = mat("ghostc_p", "#C9C4BA", alpha=0.3, rough=0.6)
PAINTP = mat("paint_p", "#8FA6B8", rough=0.15, metal=0.3, spec=0.8)
SSTEEL = mat("ssteel_p", "#E6EBF0", rough=0.12, metal=1.0, emit=0.25)
SALTP = mat("saltp_p", "#F4F8FA", emit=0.8, alpha=0.8)
MOTORM = mat("motor_p", "#2E6EB0", rough=0.35, metal=0.5)
DRUMM = mat("drum_p", "#F2B632", rough=0.35, metal=0.6)
KIDS = [mat("kid%d_p" % i, c, rough=0.7) for i, c in enumerate(("#E8402C", "#2E9E5A"))]
PLAYG = mat("playg_p", "#9DB36A", rough=0.95, noise=("#86A055", 4))
TILEP = mat("tile_p", "#E6E2DA", rough=0.4)
WALLP = mat("wall_p", "#4A5462", rough=0.8)
LIFTC = mat("liftc_p", "#C9CED4", rough=0.25, metal=0.9)
SPANH = 18.0        # lift span length (72 m at 1 unit = 4 m)
BH = 2.6            # deck top height above the sea
RISE = 4.25         # 17 m
TH = 10.5           # tower height


def sea_world(x=0.0, size=400):
    sky_day(1.0, top="#3F86C9", bottom="#E4EEF4")
    box((size, size, 0.05), (x, 0, 0.0), SEA)


def palm(loc, s=1.0, seed=0):
    rnd = random.Random(seed)
    x, y, z = loc
    h = rnd.uniform(2.5, 3.6) * s
    seg((x, y, z), (x + 0.3 * s, y, z + h), 0.09 * s, PALMT)
    for k in range(6):
        a = k * math.tau / 6 + rnd.uniform(-0.2, 0.2)
        seg((x + 0.3 * s, y, z + h), (x + 0.3 * s + 1.2 * s * math.cos(a), y + 1.2 * s * math.sin(a), z + h - 0.4 * s), 0.12 * s, PALML, verts=4)


def island(x, w=30, seed=1):
    box((w, 60, 0.6), (x, 0, 0.0), SANDP, bevel=0.2)
    rnd = random.Random(seed)
    for i in range(10):
        palm((x + rnd.uniform(-w / 2 + 2, w / 2 - 2), rnd.uniform(4, 20) * rnd.choice((1, -1)), 0.3), seed=seed * 10 + i)


def rtrain(loc, ncar=6):
    T = empty(loc)
    parts = []
    for k in range(ncar):
        cx = -k * 3.8
        m = LOCO if k == 0 else COACH
        parts += [box((3.6, 1.1, 1.25), (cx, 0, 0.85), m, bevel=0.1),
                  box((3.62, 1.12, 0.1), (cx, 0, 1.12), COACHS),
                  box((3.62, 1.12, 0.08), (cx, 0, 0.36), COACHS)]
        for wx in range(4):
            parts.append(box((0.5, 1.13, 0.32), (cx - 1.2 + wx * 0.8, 0, 0.88), WIN))
        for dx in (-1.2, 1.2):
            parts.append(box((0.9, 0.95, 0.25), (cx + dx, 0, 0.13), BODYB))
    parts.append(box((0.06, 0.8, 0.45), (1.81, 0, 0.95), WIN))
    parts.append(box((0.04, 0.3, 0.12), (1.82, 0, 0.5), HEADL))
    for p in parts:
        p.parent = T
    return T


def boat(loc, m, rotz=0.0, s=1.0, mast=True):
    B = empty(loc)
    B.rotation_euler = (0, 0, rotz)
    parts = [box((2.4 * s, 0.9 * s, 0.5 * s), (0, 0, 0.15 * s), m, bevel=0.2 * s),
             box((2.42 * s, 0.92 * s, 0.08 * s), (0, 0, 0.34 * s), HULLW),
             box((0.7 * s, 0.6 * s, 0.45 * s), (-0.4 * s, 0, 0.6 * s), HULLW, bevel=0.04 * s),
             prism(0.9 * s, 0.9 * s, 0.35 * s, (1.2 * s, 0, -0.1 * s), m)]
    parts[-1].rotation_euler = (0, math.radians(90), 0)
    if mast:
        parts.append(cyl(0.04 * s, 3.4 * s, (0.3 * s, 0, 1.9 * s), PALMT, verts=8))
        parts.append(box((0.04 * s, 0.02 * s, 1.8 * s), (0.75 * s, 0, 1.9 * s), mat("sail_p", "#EDE4CC", rough=0.9), rot=(0, math.radians(-14), 0)))
    for p in parts:
        p.parent = B
    return B


def ship(loc, rotz=0.0, s=1.0):
    S = empty(loc)
    S.rotation_euler = (0, 0, rotz)
    parts = [box((7 * s, 1.7 * s, 1.0 * s), (0, 0, 0.2 * s), SHIPR, bevel=0.25 * s),
             box((7.02 * s, 1.72 * s, 0.8 * s), (0, 0, 1.0 * s), SHIPH, bevel=0.2 * s),
             box((2.2 * s, 1.5 * s, 1.6 * s), (-2.2 * s, 0, 2.2 * s), HULLW, bevel=0.06 * s),
             box((2.0 * s, 1.52 * s, 0.25 * s), (-2.2 * s, 0, 2.7 * s), WIN),
             cyl(0.32 * s, 1.2 * s, (-2.6 * s, 0, 3.5 * s), SHIPR, verts=16),
             cyl(0.05 * s, 1.8 * s, (1.6 * s, 0, 2.2 * s), HULLW, verts=8)]
    for k in range(3):
        parts.append(box((1.0 * s, 1.4 * s, 0.6 * s), (0.2 * s + k * 1.1 * s, 0, 1.7 * s), HULLS[k], bevel=0.03 * s))
    for p in parts:
        p.parent = S
    return S


def pamban(ox=0.0, x0=-74.0, x1=74.0, gap=SPANH, old=False, h=BH, posts=40.0):
    """Sea bridge along x with an opening of `gap` centred at ox. Deck top at h."""
    steel = OLDS if old else PSTEEL
    pier = STONEP if old else CONCP
    g0, g1 = ox - gap / 2, ox + gap / 2
    x = x0
    while x <= x1 + 0.01:
        if not (g0 - 0.5 < x < g1 + 0.5):
            for dy in (-0.75, 0.75):
                cyl(0.32, h + 0.2, (x, dy, (h - 0.6) / 2 - 0.1), pier, verts=16)
            box((0.9, 2.5, 0.35), (x, 0, h - 0.78), pier, bevel=0.04)
        x += 6.0
    for a, b in ((x0 - 1, g0), (g1, x1 + 1)):
        L, cx = b - a, (a + b) / 2
        box((L, 2.2, 0.55), (cx, 0, h - 0.3), steel)
        for dy in (-1.08, 1.08):
            box((L, 0.06, 0.75), (cx, dy, h - 0.4), steel)
        box((L, 1.8, 0.08), (cx, 0, h + 0.02), BALLP)
        for dy in (-0.42, 0.42):
            box((L, 0.07, 0.08), (cx, dy, h + 0.09), RAILP)
        for dy in (-1.1, 1.1):
            box((L, 0.05, 0.05), (cx, dy, h + 0.55), steel)
        xa = max(a, ox - posts)
        while xa < min(b, ox + posts):
            for dy in (-1.1, 1.1):
                box((0.05, 0.05, 0.55), (xa, dy, h + 0.28), steel)
            xa += 2.0
    return g0, g1


def lift_span(ox, h=BH, L=SPANH):
    S = empty((ox, 0, h))
    parts = [box((L, 2.2, 0.55), (0, 0, -0.3), PSTEEL), box((L, 1.8, 0.08), (0, 0, 0.02), BALLP)]
    for dy in (-0.42, 0.42):
        parts.append(box((L, 0.07, 0.08), (0, dy, 0.09), RAILP))
    n = 8
    for dy in (-1.15, 1.15):
        parts.append(box((L, 0.22, 0.22), (0, dy, 0.0), PSTEELD))
        parts.append(box((L - 2.2, 0.22, 0.22), (0, dy, 2.3), PSTEELD))
        for k in range(n + 1):
            xk = -L / 2 + 1.1 + k * (L - 2.2) / n
            parts.append(seg((xk, dy, 0), (xk, dy, 2.3), 0.07, PSTEEL, verts=6))
            if k < n:
                xn = xk + (L - 2.2) / n
                a, b = ((xk, dy, 0), (xn, dy, 2.3)) if k < n / 2 else ((xk, dy, 2.3), (xn, dy, 0))
                parts.append(seg(a, b, 0.06, PSTEEL, verts=6))
        parts.append(seg((-L / 2, dy, 0), (-L / 2 + 1.1, dy, 2.3), 0.08, PSTEEL, verts=6))
        parts.append(seg((L / 2, dy, 0), (L / 2 - 1.1, dy, 2.3), 0.08, PSTEEL, verts=6))
    for k in range(5):
        parts.append(box((0.12, 2.3, 0.12), (-L / 2 + 1.1 + k * (L - 2.2) / 4, 0, 2.3), PSTEELD))
    for p in parts:
        p.parent = S
    return S


def cable(top, length, m=CABLEP, r=0.035):
    """Vertical cable hanging down from `top`; returns an empty whose z-scale is the length."""
    E = empty(top)
    c = cyl(r, 1.0, (0, 0, -0.5), m, verts=6)
    c.parent = E
    E.scale = (1, 1, length)
    return E


def towers(ox, ghost=False, h=BH, H=TH, L=SPANH, cwm=CWM):
    """Two lift towers at the span ends with counterweights inside. Returns rig for lift_keys."""
    tm = GHOSTP if ghost else PSTEEL
    rig = []
    for sx in (-1, 1):
        tx = ox + sx * (L / 2 + 0.9)
        for dx in (-0.9, 0.9):
            for dy in (-1.6, 1.6):
                box((0.4, 0.4, H + 1.0), (tx + dx, dy, H / 2 - 0.5), tm)
        for z in (h + 3.0, h + 5.5, H - 0.4):
            for dy in (-1.6, 1.6):
                box((2.2, 0.25, 0.25), (tx, dy, z), tm)
            for dx in (-0.9, 0.9):
                box((0.25, 3.6, 0.25), (tx + dx, 0, z), tm)
        for dy in (-1.6, 1.6):
            seg((tx - 0.9, dy, h + 3.0), (tx + 0.9, dy, h + 5.5), 0.08, tm, verts=6)
            seg((tx + 0.9, dy, h + 5.5), (tx - 0.9, dy, H - 0.4), 0.08, tm, verts=6)
        if not ghost:
            box((2.8, 4.0, 1.3), (tx, 0, H + 0.65), PSTEELD, bevel=0.05)
            box((3.0, 4.2, 0.12), (tx, 0, H + 1.36), PSTEELD)
        else:
            box((2.8, 4.0, 0.1), (tx, 0, H + 0.05), PSTEELD)
        for dy in (-1.4, 1.4):
            cyl(0.32, 0.12, (tx, dy, H), PSTEELD, rot=(math.radians(90), 0, 0), verts=20)
        cz = H - 1.4
        cw = box((1.2, 2.2, 1.6), (tx + sx * 0.15, 0, cz), cwm, bevel=0.05)
        cws = [cable((tx + sx * 0.15 + sx * 0.3, dy, H - 0.3), 0.3 + 0.0, CABLEP) for dy in (-0.7, 0.7)]
        spn = [cable((tx - sx * 0.3, dy * 1.15 / 1.4, H - 0.3), H - 0.3 - (h + 2.3), CABLEP) for dy in (-1.4, 1.4)]
        rig.append((cw, cz, cws, spn))
    return rig


def lift_keys(S, rig, keys, h=BH, H=TH):
    """keys: [(frame, rise)] - moves span up and counterweights down together."""
    for f, r in keys:
        key(S, "location", f, (S.location.x, 0, h + r))
        for cw, cz, cws, spn in rig:
            key(cw, "location", f, (cw.location.x, 0, cz - r))
            for c in cws:
                key(c, "scale", f, (1, 1, max(0.05, (H - 0.3) - (cz - r + 0.8))))
            for c in spn:
                key(c, "scale", f, (1, 1, max(0.05, (H - 0.3) - (h + 2.3 + r))))


def crank(loc, f0, f1, turns=4):
    """Hand-cranked wheel (in x-z plane) with a worker; spins f0..f1."""
    x, y, z = loc
    W = empty((x, y, z + 1.0))
    torus(0.45, 0.04, (0, 0, 0), OLDS, rot=(math.radians(90), 0, 0)).parent = W
    for k in range(3):
        box((0.86, 0.05, 0.05), (0, 0, 0), OLDS, rot=(0, k * math.pi / 3, 0)).parent = W
    cyl(0.03, 0.3, (0.45, -0.15, 0), STEELB, rot=(math.radians(90), 0, 0), verts=8).parent = W
    spin(W, 1, turns, f0, f1)
    box((0.25, 0.25, 1.0), (x, y + 0.2, z + 0.5), OLDS)
    p = person(x + 0.25, y - 0.55, z, s=1.2, shirt=mat("kurta_p", "#E6DCC4", rough=0.9))
    key(p, "rotation_euler", f0, (0, 0, 0))
    for i, f in enumerate(range(f0, f1, 12)):
        key(p, "rotation_euler", f, (math.radians(8 if i % 2 else -4), 0, 0))
    return W


def rusty_beam(loc, L, f0, seed=0, n=50, m=OLDS):
    x, y, z = loc
    box((L, 0.06, 0.6), (x, y, z), m)
    for dz in (-0.3, 0.3):
        box((L, 0.4, 0.06), (x, y, z + dz), m)
    rnd = random.Random(seed)
    for i in range(n):
        side = rnd.choice((-1, 1))
        b = ball(rnd.uniform(0.04, 0.1), (x + rnd.uniform(-L / 2, L / 2), y + side * 0.04, z + rnd.uniform(-0.26, 0.26)), RUSTS, seg=8, squash=0.4)
        b.rotation_euler = (math.radians(90), 0, 0)
        pop_in(b, f0 + int(i * 1.2), 8)


# ---------------------------------------------------------------- shots
TRAIN_V = 0.3


def train_on(T, x0, f0=1, f1=None, v=TRAIN_V, z=BH + 0.1):
    f1 = f1 or N
    key(T, "location", f0, (x0, 0, z))
    key(T, "location", f1, (x0 + v * (f1 - f0), 0, z))
    for fc in T.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"


def shot_train():
    sea_world()
    island(-88, seed=1)
    island(88, seed=2)
    pamban(0.0)
    S = lift_span(0.0)
    towers(0.0)
    T = rtrain((0, 0, 0))
    train_on(T, -52.0)
    for i, (bx, by, rz) in enumerate(((-3.5, -6.5, 1.5), (0.5, -7.8, 1.6), (4.0, -6.2, 1.45), (-6.0, -10.5, 1.55), (2.0, -12.0, 1.6))):
        b = boat((bx, by, 0.1), HULLS[i % 4], rotz=rz)
        key(b, "location", 1, (bx, by, 0.1))
        key(b, "location", N, (bx + 0.3, by + 0.6, 0.1))
        key(b, "rotation_euler", 1, (0, 0, rz))
        for f in range(1, N, 30):
            key(b, "rotation_euler", f, (math.radians(3 if (f // 30 + i) % 2 else -3), 0, rz))
    ship((1.0, -22.0, 0.0), rotz=math.radians(90), s=1.1)
    cams = cuts([(1, (-36.0, -18.0, 15.0), (-8.0, 0, 2.0), 26, (-31.0, -15.0, 12.5), (-5.0, 0, 2.0)),
                 (100, (-34.0, -7.5, 3.6), (-26.0, 0, 2.9), 28, (-31.0, -7.5, 3.6), (-9.0, 0, 2.9)),
                 (182, (-7.0, -19.0, 1.3), (0.0, -3.0, 2.8), 26, (-5.5, -18.0, 1.4), (0.5, -3.0, 2.8))])
    label(cams, "OPEN SEA", 58, 99)
    label(cams, "PAMBAN BRIDGE", 118, 181, size=0.36)
    label(cams, "SHIPS NEED WAY", 205, N, bad=True, size=0.35)


def shot_old():
    sea_world()
    island(88, seed=3)
    g0, g1 = pamban(0.0, old=True, gap=12.0)
    leaves = []
    for sx in (-1, 1):
        hx = sx * 6.0
        P = empty((hx, 0, BH - 0.3))
        parts = [box((6.0, 2.2, 0.55), (-sx * 3.0, 0, 0), OLDS),
                 box((6.0, 1.8, 0.08), (-sx * 3.0, 0, 0.32), BALLP)]
        for dy in (-0.42, 0.42):
            parts.append(box((6.0, 0.07, 0.08), (-sx * 3.0, dy, 0.39), RAILP))
        for dy in (-1.1, 1.1):
            parts.append(box((6.0, 0.08, 0.9), (-sx * 3.0, dy, 0.2), OLDS))
        parts.append(cyl(0.6, 2.3, (0, 0, 0), OLDS, rot=(math.radians(90), 0, 0), verts=32))
        for p in parts:
            p.parent = P
        key(P, "rotation_euler", 1, (0, 0, 0))
        key(P, "rotation_euler", 50, (0, 0, 0))
        key(P, "rotation_euler", 150, (0, math.radians(sx * 55), 0))
        leaves.append(P)
    b = boat((-1.0, -14.0, 0.1), HULLS[1], rotz=math.radians(90))
    key(b, "location", 1, (-1.0, -14.0, 0.1))
    key(b, "location", 100, (-1.0, -9.0, 0.1))
    key(b, "location", 186, (-0.6, 6.0, 0.1))
    boat((5.0, -16.0, 0.1), HULLS[2], rotz=math.radians(80))
    # workers cranking near the hinge
    crank((-7.6, -1.9, BH + 0.05), 50, 186, turns=6)
    crank((-9.4, -1.9, BH + 0.05), 54, 186, turns=6)
    box((4.0, 1.0, 0.1), (-8.5, -1.7, BH), OLDS)
    # rust close-up
    RX = 100.0
    box((30, 30, 0.05), (RX, 0, 0.0), SEA)
    for dy in (-0.75, 0.75):
        cyl(0.32, 3.2, (RX - 1.2, dy, 1.2), STONEP, verts=16)
    rusty_beam((RX, 0.0, 2.9), 5.0, 205, seed=4, n=70)
    rusty_beam((RX, 1.2, 2.9), 5.0, 215, seed=5, n=40)
    puffs(lambda f: (RX - 3.0, -1.6, 1.2), 187, N, every=1, m=SALTP, r=(0.015, 0.03), drift=(3.5, 1.0, 1.4), spread=0.6, life=30, seed=7)
    puffs(lambda f: (RX - 1.0, -2.5, 0.2), 187, N, every=3, m=mat("spray_p", "#E8F4FA", emit=0.5, alpha=0.7), r=(0.02, 0.05), drift=(0.6, 0.6, 1.5), spread=0.5, life=24, seed=8)
    cams = cuts([(1, (-11.0, -14.0, 5.5), (0.0, 0, 3.0), 28, (-10.0, -12.5, 5.0), (0.0, 0, 3.5)),
                 (104, (-4.6, -6.8, 4.6), (-7.6, -1.0, 3.6), 28, (-5.0, -6.4, 4.5), (-7.6, -1.0, 3.6)),
                 (187, (RX - 1.3, -2.6, 2.6), (RX + 0.3, 0, 2.9), 30, (RX - 0.8, -2.3, 2.7), (RX + 0.5, 0, 2.9))])
    label(cams, "1914", 40, 103)
    label(cams, "BY HAND", 160, 186, bad=True)
    label(cams, "SALTY AIR", 221, 248, bad=True)
    label(cams, "RUSTED", 249, N, bad=True)


def shot_lift():
    sea_world()
    island(88, seed=4)
    pamban(0.0)
    S = lift_span(0.0)
    rig = towers(0.0)
    lift_keys(S, rig, [(1, 0.0), (128, 0.0), (192, RISE)])
    sh = ship((1.0, -26.0, 0.0), rotz=math.radians(90), s=1.0)
    key(sh, "location", 1, (1.0, -26.0, 0.0))
    key(sh, "location", 192, (1.0, -16.0, 0.0))
    key(sh, "location", N, (1.0, 6.0, 0.0))
    boat((-6.0, -12.0, 0.1), HULLS[0], rotz=math.radians(85))
    boat((7.0, -14.0, 0.1), HULLS[3], rotz=math.radians(95))
    # building lift analogy
    EX = 100.0
    box((16, 14, 0.1), (EX, 0, 0.02), TILEP)
    box((16, 0.1, 14), (EX, 6.0, 6.0), WALLP)
    for fl in range(4):
        z = fl * 3.0
        for sx in (-1, 1):
            box((4.0, 4.0, 0.25), (EX + sx * 3.4, 2.0, z + 0.12), CONCP)
    for sx in (-1, 1):
        for dy in (0.4, 3.6):
            box((0.12, 0.12, 12.5), (EX + sx * 1.25, dy, 6.25), LIFTC)
    cab = empty((EX, 2.0, 0.15))
    for part in (box((2.2, 3.0, 0.12), (0, 0, 0.06), LIFTC),
                 box((2.2, 3.0, 0.12), (0, 0, 2.5), LIFTC),
                 box((0.08, 3.0, 2.5), (-1.08, 0, 1.25), LIFTC),
                 box((0.08, 3.0, 2.5), (1.08, 0, 1.25), LIFTC),
                 box((2.2, 0.08, 2.5), (0, 1.48, 1.25), LIFTC)):
        part.parent = cab
    pp = person(0, 0, 0.12, s=2.4, shirt=SUIT[1])
    pp.parent = cab
    pp.location = (0, 0.2, 0.12 + 0.72)
    key(cab, "location", 1, (EX, 2.0, 0.15))
    key(cab, "location", 200, (EX, 2.0, 0.15))
    key(cab, "location", 244, (EX, 2.0, 3.15))
    curve_tube([(EX, 2.0, 12.5), (EX, 2.0, 2.8)], 0.03, CABLEP)
    cams = cuts([(1, (-24.0, -21.0, 8.0), (0.0, 0, 4.0), 26, (-20.0, -19.0, 7.0), (0.0, 0, 4.0)),
                 (120, (-15.0, -15.0, 3.5), (0.0, 0, 5.0), 26, (-14.0, -14.5, 3.8), (0.0, 0, 5.5)),
                 (193, (EX + 1.0, -9.5, 3.5), (EX, 2.0, 3.0), 30, (EX + 0.8, -9.0, 4.2), (EX, 2.0, 3.6)),
                 (246, (-20.0, -13.0, 2.0), (0.0, -2.0, 4.5), 24, (-18.5, -11.0, 2.2), (0.0, 0.0, 4.5))])
    label(cams, "LIFT SPAN", 45, 119)
    label(cams, "RISES 17 m", 132, 192)
    label(cams, "LIKE A LIFT", 206, 245)
    label(cams, "SHIPS PASS", 253, N)


def shot_weights():
    sea_world()
    pamban(0.0)
    S = lift_span(0.0)
    rig = towers(0.0, ghost=True, cwm=CWG)
    lift_keys(S, rig, [(1, 0.0), (40, 0.0), (110, RISE), (118, RISE), (160, 0.0), (172, 0.0), (262, RISE)])
    ship((1.0, -30.0, 0.0), rotz=math.radians(90))
    # motor + winding drum on the right tower top (inside the ghost machine house)
    tx = SPANH / 2 + 0.9
    MZ = TH + 0.12
    mot = cyl(0.22, 0.5, (tx + 0.3, -1.0, MZ + 0.3), MOTORM, rot=(math.radians(90), 0, 0), verts=24, bevel=0.02)
    for k in range(6):
        torus(0.23, 0.015, (tx + 0.3, -1.25 + k * 0.1, MZ + 0.3), STEELB, rot=(math.radians(90), 0, 0))
    box((0.5, 0.6, 0.12), (tx + 0.3, -1.0, MZ + 0.06), PSTEELD)
    D = empty((tx - 0.4, 0.0, MZ + 0.5))
    cyl(0.42, 1.6, (0, 0, 0), DRUMM, rot=(math.radians(90), 0, 0), verts=32).parent = D
    for k in range(9):
        torus(0.43, 0.02, (0, -0.72 + k * 0.18, 0), CABLEP, rot=(math.radians(90), 0, 0)).parent = D
    box((0.06, 0.06, 0.8), (0, 0, 0.0), PSTEELD).parent = D
    spin(D, 1, 6, 172, 262)
    spin(mot, 1, 30, 172, 262, base=(math.radians(90), 0, 0))
    seg((tx + 0.3, -0.7, MZ + 0.3), (tx - 0.4, -0.8, MZ + 0.5), 0.05, STEELB)
    # seesaw analogy
    SX = 100.0
    box((30, 30, 0.1), (SX, 0, 0.02), PLAYG)
    box((30, 0.1, 14), (SX, 8.0, 6.0), mat("sky_wall_p", "#9FC4E0", rough=1.0))
    prism(0.8, 0.6, 0.7, (SX, 0, 0.07), mat("pivot_p", "#E8402C", rough=0.5))
    Pv = empty((SX, 0, 0.8))
    box((5.0, 0.4, 0.08), (0, 0, 0), mat("plank_p", "#F2B632", rough=0.6)).parent = Pv
    for sx in (-1, 1):
        k = person(0, 0, 0, s=1.1, shirt=KIDS[(sx + 1) // 2])
        k.parent = Pv
        k.location = (sx * 2.2, 0, 0.37)
        bpy.ops.object.empty_add(location=(0, 0, 0))
    for i, f in enumerate(range(114, 164, 12)):
        key(Pv, "rotation_euler", f, (0, math.radians((8, -6, 4, -2, 0)[i % 5]), 0))
    key(Pv, "rotation_euler", 1, (0, math.radians(8), 0))
    cams = cuts([(1, (-17.0, -8.5, 9.5), (-9.9, 0, 6.5), 30, (-16.0, -8.0, 9.0), (-9.9, 0, 6.0)),
                 (114, (SX + 0.4, -5.4, 1.3), (SX, 0, 1.0), 30, (SX + 0.2, -5.0, 1.3), (SX, 0, 1.0)),
                 (164, (tx - 2.6, -4.6, MZ + 1.2), (tx - 0.1, -0.4, MZ + 0.4), 32, (tx - 2.3, -4.3, MZ + 1.15), (tx - 0.1, -0.4, MZ + 0.4))])
    label(cams, "COUNTERWEIGHT", 11, 78, size=0.36)
    label(cams, "BALANCE", 79, 113)
    label(cams, "LIKE A SEESAW", 125, 163, size=0.36)
    label(cams, "SMALL MOTORS", 179, N, size=0.38)


def shot_salt():
    sky_day(1.0)
    box((12, 12, 0.1), (0, 0, 0.0), mat("dk_p", "#2A2E34", rough=0.7))
    box((14, 0.1, 8), (0, 6.0, 4.0), WALLP)
    # bare steel rusts, painted steel stays clean
    rusty_beam((-1.05, 0.0, 1.0), 1.8, 34, seed=11, n=45, m=STEELB)
    box((1.8, 0.06, 0.6), (1.05, 0, 1.0), STEELB)
    for dz in (-0.3, 0.3):
        box((1.8, 0.4, 0.06), (1.05, 0, 1.0 + dz), STEELB)
    Pt = empty((0.15, 0.0, 1.0))
    pts = [box((1.8, 0.1, 0.64), (0.9, 0, 0), PAINTP)]
    for dz in (-0.3, 0.3):
        pts.append(box((1.8, 0.44, 0.1), (0.9, 0, dz), PAINTP))
    for p in pts:
        p.parent = Pt
    key(Pt, "scale", 1, (0.001, 1, 1))
    key(Pt, "scale", 94, (0.001, 1, 1))
    key(Pt, "scale", 124, (1, 1, 1))
    puffs(lambda f: (-2.6, -1.6, 1.2), 1, 126, every=1, m=SALTP, r=(0.012, 0.025), drift=(4.5, 2.0, -0.2), spread=0.4, life=26, seed=7)
    # concrete pier with stainless steel bars
    CX = 40.0
    box((12, 12, 0.1), (CX, 0, 0.0), mat("dk2_p", "#2A2E34", rough=0.7))
    box((14, 0.1, 8), (CX, 6.0, 4.0), WALLP)
    box((1.8, 1.8, 3.0), (CX, 0, 1.55), GHOSTC, bevel=0.04)
    for k in range(8):
        a = k * math.tau / 8
        b = cyl(0.04, 2.8, (CX + 0.65 * math.cos(a), 0.65 * math.sin(a), 1.55), SSTEEL, verts=10)
        pop_in(b, 160 + k * 3, 8)
    for z in (0.5, 1.1, 1.7, 2.3, 2.9):
        r = torus(0.67, 0.02, (CX, 0, z), SSTEEL)
        pop_in(r, 176 + int(z * 5), 8)
    puffs(lambda f: (CX - 2.6, -1.8, 1.4), 127, 217, every=2, m=SALTP, r=(0.012, 0.025), drift=(4.5, 2.0, -0.2), spread=0.5, life=26, seed=9)
    # wide finale
    WX = 300.0
    box((400, 400, 0.05), (WX, 0, 0.0), SEA)
    island(WX + 88, seed=6)
    pamban(WX, x0=WX - 74, x1=WX + 74)
    lift_span(WX)
    towers(WX)
    T = rtrain((0, 0, 0))
    train_on(T, WX - 30.0, 218, N)
    boat((WX - 4.0, -9.0, 0.1), HULLS[0], rotz=math.radians(90))
    boat((WX + 6.0, -12.0, 0.1), HULLS[2], rotz=math.radians(100))
    cams = cuts([(1, (0.6, -4.2, 1.9), (0, 0.1, 1.0), 34, (0.4, -3.8, 1.8), (0, 0.1, 1.0)),
                 (127, (CX + 2.0, -5.6, 2.6), (CX, 0, 1.4), 32, (CX + 1.5, -5.2, 2.4), (CX, 0, 1.4)),
                 (218, (WX - 32.0, -20.0, 10.0), (WX - 6.0, 0, 3.0), 26, (WX - 26.0, -18.0, 8.0), (WX - 4.0, 0, 3.0))])
    label(cams, "SALT AIR", 8, 46, bad=True)
    label(cams, "RUST", 48, 93, bad=True)
    label(cams, "SPECIAL PAINT", 95, 126, size=0.36)
    label(cams, "STAINLESS BARS", 164, 217, size=0.34)
    label(cams, "100 YEARS", 251, N)


# ================================================================ MIXER GRINDERS
MIXW = mat("mixw_x", "#F2F0EA", rough=0.35, spec=0.5)
MIXG = mat("mixg_x", "#3A3F46", rough=0.4)
JARS = mat("jars_x", "#D4D9DE", rough=0.18, metal=1.0)
JARG = mat("jarg_x", "#DDEBF2", alpha=0.22, rough=0.05)
JARG.shadow_method = "NONE"
BLADEM = mat("blade_x", "#E6EBF0", rough=0.1, metal=1.0)
BLURM = mat("blur_x", "#E6EBF0", alpha=0.25, rough=0.1, metal=0.8)
BLURM.shadow_method = "NONE"
CHILI = mat("chili_x", "#C8202A", rough=0.4, spec=0.6)
CORI = mat("cori_x", "#3E9A3A", rough=0.6)
COCO = mat("coco_x", "#F4EEDC", rough=0.7)
PEPPER = mat("pepper_x", "#3A2A22", rough=0.8)
TURMX = mat("turm_x", "#E8A21A", rough=0.7)
PASTE = mat("paste_x", "#5FAE48", rough=0.5, spec=0.5, noise=("#4E9A3A", 30))
REDPASTE = mat("redp_x", "#B8302A", rough=0.6, noise=("#A22A22", 30))
SILST = mat("sil_x", "#8A8680", rough=0.95, noise=("#76726C", 12))
SILD = mat("sild_x", "#6E6A64", rough=0.95, noise=("#5E5A54", 12))
IRONX = mat("iron_x", "#2E3034", rough=0.55, metal=0.6)
WOODX = mat("wood_x", "#8A5A34", rough=0.6, noise=("#6E4626", 10))
WALLX = mat("wall_x", "#4A5462", rough=0.8)
TILEX = mat("tile_x", "#C9B48A", rough=0.4, noise=("#B8A27A", 40))
SUNWIN = mat("sunwin_x", "#FFE7B0", emit=4.0)
RINGW = mat("ringw_x", "#FFFFFF", emit=2.0, alpha=0.5)
RINGW.shadow_method = "NONE"
COPPERX = mat("copper_x", "#C8743A", rough=0.3, metal=0.9)
STATORG = mat("stator_x", "#9AA4AE", alpha=0.3, rough=0.4)
SPARKX = mat("spark_x", "#7FD0FF", emit=6.0)
ACHE = mat("ache_x", "#FF3B30", emit=4.0, alpha=0.7)
SWEAT = mat("sweat_x", "#CFEFFF", rough=0.05, alpha=0.7)
POWDER = mat("powder_x", "#7A4A2A", rough=0.9)


def kroom(x=0.0, wall=WALLX, top=TILEX):
    box((14, 14, 0.9), (x, 1.0, -0.45), top, bevel=0.02)
    box((16, 0.1, 10), (x, 6.0, 4.0), wall)


def spice_bits(c, n, R, z0, z1, mats, seed=0, r=(0.05, 0.11)):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        rr = R * math.sqrt(rnd.random())
        b = ball(rnd.uniform(*r), (c[0] + rr * math.cos(a), c[1] + rr * math.sin(a), rnd.uniform(z0, z1)), mats[i % len(mats)], seg=8, squash=rnd.uniform(0.6, 1.0))
        out.append(b)
    return out


def blades(loc, s=1.0, blur_f=None):
    B = empty(loc)
    for k in range(4):
        a = k * math.pi / 2
        up = 1 if k % 2 else -1
        b = box((0.42 * s, 0.1 * s, 0.015 * s), (0.22 * s * math.cos(a), 0.22 * s * math.sin(a), 0.03 * s * up), BLADEM,
                rot=(math.radians(18 * up), 0, a))
        b.parent = B
    cyl(0.06 * s, 0.12 * s, (0, 0, 0), BLADEM, verts=16).parent = B
    if blur_f:
        d = cyl(0.44 * s, 0.01 * s, (loc[0], loc[1], loc[2]), BLURM, verts=48)
        pop_in(d, blur_f, 6)
    return B


def mixer(loc, ghost=False, s=1.0, f_shake=None, f_end=None):
    """Mixer grinder: base with motor, jar on top. Returns (root, jar_centre, blade_z)."""
    x, y, z = loc
    R = empty(loc)
    parts = [box((1.5 * s, 1.3 * s, 0.95 * s), (0, 0, 0.475 * s), MIXW, bevel=0.18 * s),
             box((1.2 * s, 1.0 * s, 0.1 * s), (0, 0, 1.0 * s), MIXG, bevel=0.03 * s),
             cyl(0.13 * s, 0.12 * s, (0, -0.68 * s, 0.45 * s), MIXG, rot=(math.radians(90), 0, 0), verts=20),
             box((0.04 * s, 0.04 * s, 0.1 * s), (0, -0.75 * s, 0.5 * s), MIXW)]
    for dx in (-0.55, 0.55):
        parts.append(cyl(0.08 * s, 0.06 * s, (dx * s, -0.45 * s, 0.03 * s), MIXG, verts=12))
    jm = JARG if ghost else JARS
    parts.append(cyl(0.5 * s, 1.15 * s, (0, 0, 1.65 * s), jm, verts=48, r2=0.58 * s))
    parts.append(cyl(0.6 * s, 0.12 * s, (0, 0, 2.28 * s), MIXG, verts=48))
    parts.append(cyl(0.15 * s, 0.1 * s, (0, 0, 2.38 * s), MIXG, verts=24))
    parts.append(box((0.12 * s, 0.2 * s, 0.85 * s), (0.72 * s, 0, 1.65 * s), MIXG, bevel=0.05 * s))
    for p in parts:
        p.parent = R
    if f_shake:
        rnd = random.Random(3)
        f1 = f_end or N
        key(R, "location", f_shake - 1, (x, y, z))
        for f in range(f_shake, f1, 2):
            key(R, "location", f, (x + rnd.uniform(-0.012, 0.012), y + rnd.uniform(-0.012, 0.012), z))
    return R, (x, y, z + 1.65 * s), z + 1.2 * s


def sound_rings(c, f0, f1, R0=0.8, every=10):
    f = f0
    while f < f1 - 12:
        t = torus(R0, 0.02, c, RINGW)
        key(t, "scale", 1, (0, 0, 0))
        key(t, "scale", f, (0.6, 0.6, 0.6))
        key(t, "scale", f + 14, (1.6, 1.6, 1.6))
        key(t, "scale", f + 15, (0, 0, 0))
        f += every


def shot_kitchen():
    sky_day(1.0)
    kroom()
    box((2.0, 0.05, 1.4), (3.2, 5.92, 1.4), SUNWIN)
    point_light((3.0, 4.5, 2.0), 120, color=(1.0, 0.9, 0.7), radius=1.0, flicker=False)
    R, jc, bz = mixer((0, 0, 0), f_shake=15)
    sound_rings((0, 0, 1.9), 18, 128)
    hh = hand((0.0, -0.1, 2.36), s=0.45)
    hh.rotation_euler = (0, 0, math.radians(180))
    bowl = open_pot((-2.0, -0.4, 0.0), r=0.45, h=0.3, m=JARS)
    spice_bits((-2.0, -0.4), 14, 0.3, 0.32, 0.4, [CHILI, CORI, COCO], seed=1)
    # ghost jar: chunks whirl and shrink, paste rises
    GX = 20.0
    kroom(GX)
    R2, jc2, bz2 = mixer((GX, 0, 0), ghost=True)
    B = blades((GX, 0, bz2 + 0.05), blur_f=129)
    spin(B, 2, 40, 129, 222)
    W = empty((GX, 0, 0))
    bits = spice_bits((0, 0), 26, 0.38, bz2 + 0.1, bz2 + 0.8, [CHILI, CORI, COCO], seed=2, r=(0.06, 0.12))
    for b in bits:
        b.parent = W
        key(b, "scale", 129, tuple(b.scale))
        key(b, "scale", 205, (0, 0, 0))
    spin(W, 2, 6, 129, 222)
    P = empty((GX, 0, bz2 - 0.02))
    cyl(0.5, 1.0, (0, 0, 0.5), PASTE, verts=48, r2=0.54).parent = P
    key(P, "scale", 1, (1, 1, 0.001))
    key(P, "scale", 140, (1, 1, 0.001))
    key(P, "scale", 210, (0.98, 0.98, 0.45))
    # past: heavy grinding stone with hands
    SX = 40.0
    kroom(SX, top=mat("floor_x", "#8A6E4E", rough=0.9, noise=("#76593E", 12)))
    box((2.4, 1.4, 0.3), (SX, 0, 0.15), SILST, bevel=0.06)
    Rl = empty((SX, 0, 0.5))
    cyl(0.2, 1.3, (0, 0, 0), SILD, rot=(math.radians(90), 0, 0), verts=24).parent = Rl
    for f, xx in ((223, -0.6), (240, 0.6), (257, -0.6), (274, 0.6), (291, -0.6), (308, 0.6), (325, -0.6)):
        key(Rl, "location", f, (SX + xx, 0, 0.5))
        key(Rl, "rotation_euler", f, (0, -xx / 0.2, 0))
    Hd = empty((SX, 0, 0.66))
    for dy in (-0.4, 0.4):
        h_ = hand((0, dy, 0), s=0.38)
        h_.parent = Hd
        h_.rotation_euler = (0, 0, math.radians(90))
    for f, xx in ((223, -0.6), (240, 0.6), (257, -0.6), (274, 0.6), (291, -0.6), (308, 0.6), (325, -0.6)):
        key(Hd, "location", f, (SX + xx, 0, 0.66))
    spice_bits((SX + 0.0, 0), 20, 0.6, 0.33, 0.36, [CHILI, PEPPER], seed=3, r=(0.04, 0.07))
    cams = cuts([(1, (1.6, -4.4, 2.3), (0, 0, 1.5), 30, (1.2, -4.0, 2.2), (0, 0, 1.5)),
                 (129, (GX + 0.6, -3.0, 2.0), (GX, 0, 1.6), 30, (GX + 0.4, -2.8, 1.9), (GX, 0, 1.6)),
                 (223, (SX + 1.6, -3.2, 1.8), (SX, 0, 0.4), 30, (SX + 1.3, -2.9, 1.6), (SX, 0, 0.4))])
    label(cams, "WHIRR!", 18, 128)
    label(cams, "IN SECONDS", 199, 222)
    label(cams, "REAL MUSCLE", 291, N, bad=True)


def shot_stone():
    sky_day(1.0)
    floor = mat("floor2_x", "#8A6E4E", rough=0.9, noise=("#76593E", 12))
    kroom(0.0, top=floor)
    box((3.0, 1.6, 0.35), (0, 0, 0.175), SILST, bevel=0.08)
    Rl = empty((0, 0, 0.58))
    cyl(0.22, 1.4, (0, 0, 0), SILD, rot=(math.radians(90), 0, 0), verts=24).parent = Rl
    Hd = empty((0, 0, 0.76))
    for dy in (-0.42, 0.42):
        h_ = hand((0, dy, 0), s=0.4)
        h_.parent = Hd
        h_.rotation_euler = (0, 0, math.radians(90))
    seq = [(1 + i * 16, (-0.8 if i % 2 == 0 else 0.8)) for i in range(9)]
    for f, xx in seq:
        key(Rl, "location", f, (xx, 0, 0.58))
        key(Rl, "rotation_euler", f, (0, -xx / 0.22, 0))
        key(Hd, "location", f, (xx, 0, 0.76))
    bits = spice_bits((0, 0), 26, 0.7, 0.4, 0.42, [CHILI, PEPPER, TURMX], seed=4, r=(0.05, 0.08))
    for k, b in enumerate(bits):
        sc0 = tuple(b.scale)
        key(b, "scale", 1, sc0)
        key(b, "scale", 20 + k * 3, sc0)
        key(b, "scale", 30 + k * 3, (sc0[0] * 1.5, sc0[1] * 1.5, 0.15))
    # mortar and pestle
    MX = 20.0
    kroom(MX, top=floor)
    mo = cyl(0.65, 0.7, (MX, 0, 0.35), SILST, verts=48, r2=0.5)
    cut(mo, cyl(0.5, 0.7, (MX, 0, 0.6), verts=48, r2=0.42))
    pe = empty((MX, 0, 1.4))
    cyl(0.12, 1.0, (0, 0, 0.0), SILD, verts=24, r2=0.08).parent = pe
    ball(0.15, (0, 0, -0.5), SILD, seg=16).parent = pe
    for i, f in enumerate(range(128, 207, 10)):
        key(pe, "location", f, (MX, 0, 1.6))
        key(pe, "location", f + 5, (MX, 0, 0.95))
    bits2 = spice_bits((MX, 0), 16, 0.3, 0.45, 0.55, [PEPPER, CHILI], seed=5, r=(0.04, 0.07))
    for k, b in enumerate(bits2):
        z0 = b.location.z
        for f in range(133, 207, 10):
            key(b, "location", f, (b.location.x, b.location.y, z0))
            key(b, "location", f + 3, (b.location.x, b.location.y, z0 + 0.12))
            key(b, "location", f + 6, (b.location.x, b.location.y, z0))
    # clock: an hour goes by
    CX = 40.0
    kroom(CX)
    cyl(1.0, 0.12, (CX, 5.8, 3.0), MIXW, rot=(math.radians(90), 0, 0), verts=64)
    torus(1.0, 0.06, (CX, 5.75, 3.0), MIXG, rot=(math.radians(90), 0, 0))
    for k in range(12):
        a = k * math.tau / 12
        box((0.05, 0.03, 0.16), (CX + 0.85 * math.sin(a), 5.72, 3.0 + 0.85 * math.cos(a)), MIXG, rot=(0, a, 0))
    hm = empty((CX, 5.7, 3.0))
    box((0.05, 0.03, 0.8), (0, 0, 0.38), MIXG).parent = hm
    hr = empty((CX, 5.69, 3.0))
    box((0.07, 0.03, 0.5), (0, 0, 0.24), MIXG).parent = hr
    spin(hm, 1, 1, 207, 267)
    spin(hr, 1, 1 / 12, 207, 267)
    # sore arm
    AX = 60.0
    kroom(AX)
    arm = empty((AX, 0, 0.6))
    cyl(0.22, 2.2, (0, 0, 0), SKIN, rot=(0, math.radians(90), 0), verts=24).parent = arm
    ball(0.3, (0.3, 0, 0.12), SKIN, seg=16, squash=0.7).parent = arm
    hand((1.15, 0, -0.1), s=0.45).parent = arm
    ac = ball(0.32, (AX + 0.2, -0.12, 0.72), ACHE, seg=16)
    for f in range(268, N, 10):
        key(ac, "scale", f, (0.8, 0.8, 0.8))
        key(ac, "scale", f + 5, (1.2, 1.2, 1.2))
    for i in range(6):
        d = ball(0.04, (AX - 0.4 + i * 0.25, -0.2, 0.9), SWEAT, seg=8, squash=1.4)
        key(d, "location", 268, (AX - 0.4 + i * 0.25, -0.2, 0.9))
        key(d, "location", N, (AX - 0.4 + i * 0.25, -0.2, 0.0))
    cams = cuts([(1, (1.8, -3.6, 2.2), (0, 0, 0.4), 30, (1.4, -3.3, 2.0), (0, 0, 0.4)),
                 (128, (MX + 1.4, -3.0, 2.2), (MX, 0, 0.8), 30, (MX + 1.1, -2.7, 2.1), (MX, 0, 0.8)),
                 (207, (CX, 1.0, 3.0), (CX, 5.8, 3.0), 32, (CX, 1.3, 3.0), (CX, 5.8, 3.0)),
                 (268, (AX + 0.8, -3.2, 1.6), (AX, 0, 0.6), 30, (AX + 0.6, -3.0, 1.5), (AX, 0, 0.6))])
    label(cams, "FLAT STONE", 50, 127)
    label(cams, "MORTAR", 165, 206)
    label(cams, "1 HOUR", 250, 267, bad=True)
    label(cams, "SORE ARMS", 271, N, bad=True)


def grinder(loc, f0, f1, turns):
    """Hand-cranked grinder clamped to a table. Returns the crank empty."""
    x, y, z = loc
    box((0.7, 0.7, 1.0), (x, y, z + 0.5), IRONX, bevel=0.1)
    cyl(0.5, 0.6, (x, y, z + 1.3), IRONX, verts=32, r2=0.25)
    cyl(0.18, 0.5, (x, y - 0.6, z + 0.4), IRONX, rot=(math.radians(90), 0, 0), verts=24)
    box((0.3, 0.3, 0.6), (x, y, z - 0.25), IRONX)
    C = empty((x + 0.4, y, z + 0.6))
    box((0.08, 0.08, 0.9), (0.04, 0, 0.4), IRONX).parent = C
    cyl(0.07, 0.35, (0.2, 0, 0.82), WOODX, rot=(0, math.radians(90), 0), verts=16).parent = C
    cyl(0.07, 0.3, (0, 0, 0), IRONX, rot=(0, math.radians(90), 0), verts=16).parent = C
    spin(C, 0, turns, f0, f1)
    h_ = hand((0.45, 0, 0.82), s=0.35)
    h_.parent = C
    h_.rotation_euler = (0, math.radians(90), 0)
    return C


def ridged_plate(loc, r, m=IRONX, n=18, up=True):
    P = empty(loc)
    cyl(r, 0.12, (0, 0, 0), m, verts=48).parent = P
    for k in range(n):
        a = k * math.tau / n
        b = box((r * 0.9, 0.04, 0.06), (r * 0.5 * math.cos(a), r * 0.5 * math.sin(a), 0.08 if up else -0.08), m, rot=(0, 0, a + 0.3))
        b.parent = P
    return P


def shot_crank():
    sky_day(1.0)
    kroom(0.0, top=WOODX)
    grinder((0, 0, 0), 1, 97, 4)
    spice_bits((0, 0), 10, 0.3, 1.6, 1.65, [PEPPER], seed=6, r=(0.05, 0.07))
    # cutaway plates
    PX = 20.0
    kroom(PX)
    top = ridged_plate((PX, 0, 1.25), 1.0, up=False)
    bot = ridged_plate((PX, 0, 0.95), 1.0, m=STEELB)
    spin(bot, 2, 3, 98, 239)
    rnd = random.Random(7)
    for i in range(18):
        f0 = 98 + i * 7
        a = rnd.uniform(0, math.tau)
        b = ball(0.09, (PX + 0.3 * math.cos(a), 0.3 * math.sin(a), 2.2), PEPPER, seg=10)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f0, (1, 1, 1))
        key(b, "location", f0, (PX + 0.2 * math.cos(a), 0.2 * math.sin(a), 2.2))
        key(b, "location", f0 + 14, (PX + 0.2 * math.cos(a), 0.2 * math.sin(a), 1.1))
        key(b, "scale", f0 + 14, (1, 1, 1))
        key(b, "scale", f0 + 15, (0, 0, 0))
        for k in range(4):
            q = ball(0.03, (PX, 0, 1.1), POWDER, seg=6)
            ang = a + k * 1.5
            key(q, "scale", 1, (0, 0, 0))
            key(q, "scale", f0 + 14, (0, 0, 0))
            key(q, "scale", f0 + 15, (1, 1, 1))
            key(q, "location", f0 + 14, (PX + 0.3 * math.cos(ang), 0.3 * math.sin(ang), 1.1))
            key(q, "location", f0 + 30, (PX + 1.15 * math.cos(ang), 1.15 * math.sin(ang), 0.7))
            key(q, "scale", f0 + 30, (1, 1, 1))
            key(q, "scale", f0 + 31, (0, 0, 0))
    cyl(0.06, 0.8, (PX, 0, 1.6), STEELB, verts=12)
    # back to the grinder, still cranking
    grinder((40.0, 0, 0), 240, N, 4)
    kroom(40.0, top=WOODX)
    box((0.8, 0.8, 0.1), (40.0, -0.9, 0.05), PEPPER)
    for i in range(8):
        d = ball(0.03, (40.6, -0.3, 1.7), SWEAT, seg=8, squash=1.4)
        key(d, "location", 260 + i * 10, (40.6 + 0.05 * i, -0.3, 1.7))
        key(d, "location", 275 + i * 10, (40.6 + 0.05 * i, -0.3, 0.1))
    cams = cuts([(1, (1.8, -3.6, 1.9), (0, 0, 0.9), 30, (1.5, -3.3, 1.8), (0, 0, 0.9)),
                 (98, (PX + 0.4, -3.4, 2.4), (PX, 0, 1.15), 30, (PX + 0.3, -3.1, 2.3), (PX, 0, 1.15)),
                 (240, (41.8, -3.4, 1.7), (40.2, 0, 0.9), 30, (41.5, -3.1, 1.6), (40.2, 0, 0.9))])
    label(cams, "HAND-CRANKED", 37, 97)
    label(cams, "RIDGED PLATES", 136, 177, size=0.36)
    label(cams, "TEAR APART", 178, 239)
    label(cams, "FASTER", 240, 296)
    label(cams, "KEEP CRANKING", 297, N, bad=True, size=0.36)


def shot_motor():
    sky_day(1.0)
    kroom(0.0)
    st = cyl(0.9, 1.6, (0, 0, 1.3), STATORG, verts=48)
    Ro = empty((0, 0, 1.3))
    cyl(0.5, 1.3, (0, 0, 0), IRONX, verts=32).parent = Ro
    for k in range(8):
        a = k * math.tau / 8
        box((0.12, 0.18, 1.25), (0.52 * math.cos(a), 0.52 * math.sin(a), 0), COPPERX, rot=(0, 0, a)).parent = Ro
    cyl(0.06, 2.6, (0, 0, 0.3), STEELB, verts=12).parent = Ro
    spin(Ro, 2, 20, 1, 90)
    for k in range(6):
        a = k * math.tau / 6
        s_ = ball(0.05, (0.8 * math.cos(a), 0.8 * math.sin(a), 1.3), SPARKX, seg=8)
        for f in range(1, 90, 6):
            key(s_, "scale", f, (1, 1, 1) if (f // 6 + k) % 2 else (0.2, 0.2, 0.2))
    for z in (0.5, 2.1):
        box((2.0, 0.2, 0.15), (0, 0, z), IRONX)
    curve_tube([(1.0, 0.4, 0.6), (2.0, 0.6, 0.1), (3.0, 2.0, 0.05)], 0.04, MIXG)
    # 1960s kitchen with India's first mixer grinder
    KX = 20.0
    kroom(KX, wall=mat("wall60_x", "#3E6A6A", rough=0.8), top=TILEX)
    R, jc, bz = mixer((KX, 0, 0), f_shake=116, f_end=214)
    sound_rings((KX, 0, 1.9), 118, 214, every=14)
    open_pot((KX - 1.9, -0.3, 0.0), r=0.42, h=0.35, m=COPPERX)
    spice_bits((KX - 1.9, -0.3), 12, 0.28, 0.36, 0.42, [CHILI, TURMX], seed=8)
    # tough masalas crushed in a see-through jar
    TX = 40.0
    kroom(TX)
    mixer((TX, 0, 0), ghost=True)
    B = blades((TX, 0, 1.25), blur_f=215)
    spin(B, 2, 40, 215, N)
    W = empty((TX, 0, 0))
    bits = spice_bits((0, 0), 18, 0.36, 1.35, 1.9, [TURMX, CHILI, COCO], seed=9, r=(0.08, 0.14))
    for b in bits:
        b.parent = W
        key(b, "scale", 215, tuple(b.scale))
        key(b, "scale", N, (0.15, 0.15, 0.15))
    spin(W, 2, 5, 215, N)
    cams = cuts([(1, (1.8, -3.8, 2.3), (0, 0, 1.3), 30, (1.5, -3.5, 2.2), (0, 0, 1.3)),
                 (91, (KX + 1.8, -4.4, 2.4), (KX, 0, 1.4), 30, (KX + 1.4, -4.0, 2.3), (KX, 0, 1.4)),
                 (215, (TX + 0.6, -3.0, 2.0), (TX, 0, 1.6), 30, (TX + 0.4, -2.8, 1.9), (TX, 0, 1.6))])
    label(cams, "ELECTRIC MOTOR", 11, 90, size=0.35)
    label(cams, "1963", 97, 151)
    label(cams, "INDIA'S FIRST", 152, 214, size=0.38)
    label(cams, "TOUGH MASALAS", 247, N, size=0.36)


def shot_blades():
    sky_day(1.0)
    kroom(0.0)
    cyl(0.55, 0.9, (0, 0, 0.45), JARG, verts=48)
    cyl(0.56, 0.06, (0, 0, 0.03), JARS, verts=48)
    B = blades((0, 0, 0.3), s=1.6)
    spin(B, 2, 18, 1, 110)
    cyl(0.12, 0.3, (0, 0, 0.1), STEELB, verts=16)
    d = cyl(0.72, 0.01, (0, 0, 0.3), BLURM, verts=48)
    pop_in(d, 50, 8)
    # slicing again and again
    SX = 20.0
    kroom(SX)
    rnd = random.Random(10)
    for g in range(3):
        f0 = 111 + g * 25
        n = 2 ** (g + 1)
        for i in range(n):
            a = rnd.uniform(0, math.tau)
            rr = 0.15 + 0.12 * g
            b = ball(0.36 / (g + 1), (SX + rr * math.cos(a), rr * math.sin(a), 1.0 + rnd.uniform(-0.2, 0.2)), CHILI, seg=12)
            key(b, "scale", 1, (0, 0, 0))
            key(b, "scale", f0 - 1, (0, 0, 0))
            key(b, "scale", f0, (1, 1, 1))
            if g < 2:
                key(b, "scale", f0 + 24, (1, 1, 1))
                key(b, "scale", f0 + 25, (0, 0, 0))
    cyl(0.95, 1.9, (SX, 0, 0.95), JARG, verts=48)
    cyl(0.96, 0.08, (SX, 0, 0.04), JARS, verts=48)
    cyl(0.12, 0.7, (SX, 0, 0.4), STEELB, verts=16)
    Bs = blades((SX, 0, 0.75), s=1.6)
    spin(Bs, 2, 12, 111, 188)
    flash = ball(0.12, (SX, 0, 0.9), SPARKX, seg=8)
    for g in range(3):
        key(flash, "scale", 1, (0, 0, 0))
        key(flash, "scale", 110 + g * 25, (0, 0, 0))
        key(flash, "scale", 111 + g * 25, (2, 2, 2))
        key(flash, "scale", 115 + g * 25, (0, 0, 0))
    # jar ridges throw food back into the blades
    RX = 40.0
    kroom(RX)
    cyl(0.9, 2.0, (RX, 0, 1.0), JARG, verts=48, r2=1.0)
    for k in range(4):
        a = k * math.pi / 2 + 0.6
        box((0.14, 0.05, 1.9), (RX + 0.86 * math.cos(a), 0.86 * math.sin(a), 1.0), STEELB, rot=(0, 0, a + math.pi / 2))
    cyl(0.95, 0.08, (RX, 0, 0.04), JARS, verts=48)
    Br = blades((RX, 0, 0.3), s=2.0)
    spin(Br, 2, 20, 189, N)
    for k in range(6):
        a = k * math.tau / 6
        path = [(RX + 0.2 * math.cos(a), 0.2 * math.sin(a), 0.35), (RX + 0.8 * math.cos(a + 0.6), 0.8 * math.sin(a + 0.6), 0.9),
                (RX + 0.7 * math.cos(a + 1.0), 0.7 * math.sin(a + 1.0), 1.6), (RX + 0.2 * math.cos(a + 1.3), 0.2 * math.sin(a + 1.3), 1.4),
                (RX + 0.1 * math.cos(a + 1.6), 0.1 * math.sin(a + 1.6), 0.4)]
        stream(path, 5, PASTE if k % 2 else CHILI, t0=189 + k * 2, every=8, travel=40, r=0.07, t1=N)
    P = empty((RX, 0, 0.02))
    cyl(0.88, 1.0, (0, 0, 0.5), PASTE, verts=48).parent = P
    key(P, "scale", 1, (1, 1, 0.001))
    key(P, "scale", 270, (1, 1, 0.001))
    key(P, "scale", 310, (1, 1, 0.75))
    cams = cuts([(1, (0.5, -2.6, 1.3), (0, 0, 0.35), 30, (0.35, -2.4, 1.2), (0, 0, 0.35)),
                 (111, (SX + 0.4, -3.2, 1.4), (SX, 0, 0.95), 30, (SX + 0.3, -3.0, 1.35), (SX, 0, 0.95)),
                 (189, (RX + 0.8, -4.6, 2.2), (RX, 0, 0.9), 30, (RX + 0.6, -4.3, 2.1), (RX, 0, 0.9))])
    label(cams, "SHARP BLADES", 39, 61, size=0.38)
    label(cams, "18,000 RPM", 62, 110)
    label(cams, "AGAIN & AGAIN", 147, 188, size=0.36)
    label(cams, "RIDGES", 189, 245)
    label(cams, "BACK TO BLADES", 246, 299, size=0.34)
    label(cams, "SMOOTH", 310, N)


# ================================================================ STATUE OF UNITY
BRONZE = mat("bronze_u", "#8C6A3E", rough=0.4, metal=0.85, noise=("#6E5230", 8))
BRONZEP = mat("bronzep_u", "#A07A44", rough=0.35, metal=0.85, noise=("#86643A", 6))
GHOSTB = mat("ghostb_u", "#B08A54", alpha=0.3, rough=0.4)
GHOSTB.shadow_method = "NONE"
COREU = mat("core_u", "#C9C4BA", rough=0.8, noise=("#B6B0A4", 25))
FRAMEU = mat("frame_u", "#5FA8E0", rough=0.3, metal=0.8, emit=0.6)
DAMPU = mat("damp_u", "#E0A82E", rough=0.4, metal=0.5, emit=0.5)
PEDU = mat("ped_u", "#B8AA92", rough=0.9, noise=("#A08F76", 10))
PENCIL = mat("pencil_u", "#F2B632", rough=0.5)
FANM = mat("fan_u", "#E8E4DA", rough=0.4)
WINDU = mat("wind_u", "#DDF2FF", emit=1.8, alpha=0.7)
WINDU.shadow_method = "NONE"
ARROWU = mat("arrow_u", "#FF4A3A", emit=2.5)
SH = 1.0


def statue(loc, ghost=False, m=None):
    """Stylised standing figure in a dhoti and shawl, ~16.5 units tall. Root at the feet (rotate it to sway)."""
    m = m or (GHOSTB if ghost else BRONZE)
    R = empty(loc)
    parts = []
    for sx in (-1, 1):
        parts.append(cyl(0.55, 4.2, (sx * 0.85, 0, 2.1), m, verts=24, r2=0.65))
        parts.append(box((0.8, 1.5, 0.45), (sx * 0.85, -0.3, 0.22), m, bevel=0.15))
    parts.append(cyl(1.95, 5.2, (0, 0, 5.8), m, verts=32, r2=1.75))    # dhoti
    for k in range(10):
        a = k * math.tau / 10
        parts.append(cyl(0.16, 5.0, (1.85 * math.cos(a), 1.85 * math.sin(a), 5.8), m, verts=8, r2=0.1))
    parts.append(cyl(2.0, 4.4, (0, 0, 10.2), m, verts=32, r2=2.25))    # torso + shawl
    parts.append(cyl(2.3, 0.9, (0, 0, 12.6), m, verts=32, r2=1.6))     # shoulders
    parts.append(cyl(2.45, 2.6, (0, 0, 11.4), m, verts=32, r2=1.75))   # shawl over the shoulders
    parts.append(seg((-1.8, -1.9, 12.0), (1.4, -2.05, 8.2), 0.45, m, verts=16))
    for sx in (-1, 1):
        parts.append(cyl(0.48, 5.0, (sx * 2.55, 0, 10.0), m, verts=20, r2=0.42))
        parts.append(ball(0.5, (sx * 2.6, 0, 7.3), m, seg=16))
    parts.append(cyl(0.55, 0.9, (0, 0, 13.4), m, verts=20))
    parts.append(ball(1.15, (0, 0, 14.6), m, seg=32, squash=1.15))
    parts.append(ball(0.35, (0, -1.05, 14.5), m, seg=12))
    for p in parts:
        p.parent = R
    return R


def pedestal(x=0.0, h=3.0):
    box((9, 7, h), (x, 0, h / 2), PEDU, bevel=0.15)
    box((10.5, 8.5, 0.6), (x, 0, 0.3), PEDU, bevel=0.1)
    for k in range(4):
        box((4, 1.0, 0.25), (x, -4.3 - k * 0.5, 0.6 - k * 0.15), PEDU)
    return h


def valley(x=0.0, storm=False):
    box((400, 400, 0.05), (x, 0, -0.3), SEA)
    box((26, 22, 0.8), (x, 0, 0.0), GRASSR, bevel=0.4)
    terrain("hills%d" % int(x), lambda xx, yy: max(-1.0, 14 * (0.5 + nz(xx, yy, 0.03, 1.0, x)) * min(1.0, (yy - 40) / 30)),
            x - 160, x + 160, 40, 180, 8, snow=999, mats=[ROCKA, GRASSR, GRASSR])


def storm_sky():
    sky_day(0.5, top="#4A5866", bottom="#9AA6B0")
    sun_obj().data.energy = 1.6


def wind_lines(x, f0, f1, n=26, z0=2, z1=20, y=-6.0, seed=0, speed=1.6, L=6.0):
    rnd = random.Random(seed)
    for i in range(n):
        z, yy = rnd.uniform(z0, z1), y + rnd.uniform(-4, 3)
        E = empty((0, 0, 0))
        c = curve_tube([(0, 0, 0), (L * 0.5, 0, 0.15), (L, 0, 0)], 0.04, WINDU)
        c.parent = E
        per = int(60 / speed)
        f = f0 + rnd.randint(0, per)
        key(E, "location", 1, (x - 40, yy, z))
        while f < f1:
            key(E, "location", f, (x - 30, yy, z))
            key(E, "location", f + per, (x + 30, yy, z))
            key(E, "location", f + per + 1, (x - 30, yy, z))
            f += per + 1
        for fc in E.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def sway(R, f0, f1, amp0, amp1, period=24, base=0.0):
    k = 0
    f = f0
    while f <= f1:
        t = (f - f0) / max(1, f1 - f0)
        a = amp0 + (amp1 - amp0) * t
        key(R, "rotation_euler", f, (0, math.radians(base + (a if k % 2 else -a)), 0))
        f += period // 2
        k += 1


def push_arrow(loc, L=3.0, m=ARROWU):
    A = empty(loc)
    cyl(0.25, L, (L / 2, 0, 0), m, rot=(0, math.radians(90), 0), verts=16).parent = A
    cyl(0.6, 1.0, (L + 0.5, 0, 0), m, rot=(0, math.radians(90), 0), verts=16, r2=0.0).parent = A
    return A


def shot_hook():
    sky_day(1.0)
    box((14, 14, 0.9), (0, 1.0, -0.45), TABLE, bevel=0.02)
    box((16, 0.1, 10), (0, 6.0, 4.0), WALLX)
    P = empty((0, 0, 0))
    cyl(0.09, 2.0, (0, 0, 1.0), PENCIL, verts=6).parent = P
    cyl(0.09, 0.25, (0, 0, 2.12), mat("wood_u", "#E8C89A", rough=0.7), verts=6, r2=0.0).parent = P
    cyl(0.095, 0.15, (0, 0, 0.07), mat("eraser_u", "#E88A9A", rough=0.7), verts=12).parent = P
    key(P, "rotation_euler", 1, (0, 0, 0))
    for f, a in ((70, 0), (85, 2), (95, -1), (104, 4), (118, 90)):
        key(P, "rotation_euler", f, (0, math.radians(a), 0))
    # table fan blowing from the left
    FX = -2.6
    cyl(0.6, 0.12, (FX, 0, 0.06), FANM, verts=32)
    cyl(0.08, 1.4, (FX, 0, 0.75), FANM, verts=12)
    torus(0.75, 0.03, (FX + 0.1, 0, 1.6), FANM, rot=(0, math.radians(90), 0))
    for k in range(6):
        seg((FX + 0.1, 0, 1.6), (FX + 0.1, 0.75 * math.cos(k * math.pi / 3), 1.6 + 0.75 * math.sin(k * math.pi / 3)), 0.015, FANM, verts=4)
    Bl = empty((FX + 0.2, 0, 1.6))
    for k in range(3):
        b = box((0.05, 0.25, 0.65), (0, 0.32 * math.cos(k * math.tau / 3 + math.pi / 2), 0.32 * math.sin(k * math.tau / 3 + math.pi / 2)), mat("fanb_u", "#5FA8E0", rough=0.4), rot=(k * math.tau / 3, 0, 0))
        b.parent = Bl
    spin(Bl, 0, 60, 1, 130)
    wind_lines(0, 1, 130, n=10, z0=0.6, z1=2.4, y=0.0, seed=1, speed=3.0, L=1.0)
    # the statue on its island
    SX = 100.0
    valley(SX)
    pedestal(SX)
    statue((SX, 0, 3.0))
    tw = box((5, 5, 19.5), (SX + 16, 14, 9.75), GLASS)
    for k in range(1, 20, 3):
        box((5.05, 5.05, 0.12), (SX + 16, 14, k), mat("band_u", "#A9B4BF", rough=0.4))
    cams = cuts([(1, (1.2, -4.6, 1.8), (-0.4, 0, 1.1), 30, (0.9, -4.3, 1.7), (-0.4, 0, 1.1)),
                 (131, (SX - 14, -28, 3.0), (SX + 3, 0, 9.5), 24, (SX - 10, -26, 3.5), (SX + 3, 0, 10.0)),
                 (277, (SX + 4, -17, 1.5), (SX, 0, 9.0), 24, (SX + 3, -16, 2.0), (SX, 0, 9.5))])
    label(cams, "TOPPLES", 109, 130, bad=True)
    label(cams, "60 STOREYS", 193, 244)
    label(cams, "TWO LEGS", 245, 276)
    label(cams, "182 m TALL", 290, N)


def shot_wind():
    storm_sky()
    valley(0.0)
    pedestal(0.0)
    R = statue((0, 0, 3.0))
    sway(R, 40, 240, 0.6, 3.5, period=30)
    cracks(R, [(-0.85, 0.9, 20, 0.7), (-0.7, 1.4, -30, 0.6), (0.9, 1.0, -15, 0.8), (0.75, 1.6, 35, 0.5), (-0.95, 2.1, 10, 0.5)], 203, y=-0.62)
    wind_lines(0.0, 1, N, n=36, z0=3, z1=20, seed=2)
    puffs(lambda f: (-14, -2, 1.0), 1, N, every=3, m=mat("spray_u", "#E8F4FA", emit=0.4, alpha=0.6), r=(0.2, 0.4), drift=(10, 2, 2), spread=1.0, life=30, seed=3)
    cams = cuts([(1, (-26, -26, 8), (0, 0, 10), 26, (-22, -24, 7), (0, 0, 10)),
                 (105, (-9, -15, 13), (0, 0, 12), 28, (-8, -13.5, 13), (0, 0, 12)),
                 (197, (1.5, -4.6, 4.2), (0, 0, 4.4), 30, (1.3, -4.3, 4.2), (0, 0, 4.4))])
    label(cams, "WIND", 36, 104, bad=True)
    label(cams, "SWAY", 160, 196, bad=True)
    label(cams, "CRACKS", 213, N, bad=True)


def shot_core():
    sky_day(1.0)
    valley(0.0)
    pedestal(0.0)
    statue((0, 0, 3.0), ghost=True)
    C = empty((0, 0, 3.0))
    for sx in (-1, 1):
        box((0.7, 0.7, 1.0), (sx * 0.85, 0, 0.5), COREU).parent = C
    box((2.4, 0.9, 1.0), (0, 0, 0.5), COREU).parent = C
    key(C, "scale", 1, (1, 1, 0.001))
    key(C, "scale", 65, (1, 1, 0.001))
    key(C, "scale", 140, (1, 1, 1))
    C2 = empty((0, 0, 4.0))
    for sx in (-1, 1):
        box((0.7, 0.7, 9.0), (sx * 0.85, 0, 4.5), COREU).parent = C2
    for z in (2.0, 4.5, 7.0):
        box((1.2, 0.4, 0.35), (0, 0, z), COREU).parent = C2
    key(C2, "scale", 1, (1, 1, 0.001))
    key(C2, "scale", 100, (1, 1, 0.001))
    key(C2, "scale", 160, (1, 1, 1))
    for k, (z, r) in enumerate(((4.5, 0.75), (6.5, 1.65), (8.5, 1.9), (10.5, 2.05), (12.5, 2.1), (14.0, 0.9))):
        t = torus(r, 0.05, (0, 0, z + 3.0), FRAMEU)
        pop_in(t, 186 + k * 4, 8)
    for k in range(12):
        a = k * math.tau / 12
        s_ = seg((1.6 * math.cos(a), 1.6 * math.sin(a), 7.5), (2.0 * math.cos(a), 2.0 * math.sin(a), 15.5), 0.04, FRAMEU, verts=6)
        pop_in(s_, 196 + k * 2, 8)
    cams = cuts([(1, (-14, -20, 9), (0, 0, 10), 26, (-12, -18, 9), (0, 0, 10)),
                 (65, (3, -11, 3.5), (0, 0, 6.5), 26, (2.5, -10.5, 4.5), (0, 0, 7.5)),
                 (172, (-6, -10.5, 13), (0, 0, 11), 28, (-5, -10, 12.5), (0, 0, 11))])
    label(cams, "NOT SOLID", 23, 64)
    label(cams, "CONCRETE CORES", 97, 171, size=0.34)
    label(cams, "STEEL FRAME", 196, 230)
    label(cams, "LIKE BONES", 231, N)


def shot_damper():
    storm_sky()
    valley(0.0)
    pedestal(0.0)
    R = statue((0, 0, 0), ghost=True)
    R.location = (0, 0, 3.0)
    for sx in (-1, 1):
        box((0.6, 0.6, 13.0), (sx * 0.85, 0.5, 6.5), COREU).parent = R
    pend = []
    for sx in (-1, 1):
        P = empty((sx * 0.9, 0, 13.3))
        box((1.0, 1.2, 1.2), (0, 0, -2.0), DAMPU, bevel=0.06).parent = P
        for dy in (-0.4, 0.4):
            cyl(0.04, 1.5, (0, dy, -0.7), CABLEP, verts=6).parent = P
        P.parent = R
        pend.append(P)
    box((2.8, 1.6, 0.2), (0, 0, 13.4), FRAMEU).parent = R
    for f, a in ((1, 0), (91, 0), (150, 2.5), (200, 1.2), (260, 0), (N, 0)):
        key(R, "rotation_euler", f, (0, math.radians(a), 0))
    for P in pend:
        for f, a in ((1, 0), (150, 0), (175, -14), (200, -9), (230, 4), (260, 0), (N, 0)):
            key(P, "rotation_euler", f, (0, math.radians(a), 0))
    A = push_arrow((-12, -1.5, 12), L=4.0)
    key(A, "location", 1, (-14, -1.5, 12))
    key(A, "location", 91, (-14, -1.5, 12))
    key(A, "location", 120, (-8, -1.5, 12))
    key(A, "location", 160, (-8.6, -1.5, 12))
    wind_lines(0.0, 91, 210, n=20, z0=6, z1=18, seed=4)
    # leaning into a push
    PX = 60.0
    box((40, 40, 0.1), (PX, 0, 0.0), GRASSR)
    box((40, 0.1, 14), (PX, 10.0, 6.0), mat("skyw_u", "#9FC4E0", rough=1.0))
    pp = person(PX, 0, 0, s=2.2, shirt=SUIT[1])
    key(pp, "rotation_euler", 211, (0, 0, 0))
    key(pp, "rotation_euler", 235, (0, math.radians(14), 0))
    A2 = push_arrow((PX + 2.2, 0, 1.4), L=1.4)
    A2.rotation_euler = (0, 0, math.pi)
    key(A2, "location", 211, (PX + 3.5, 0, 1.4))
    key(A2, "location", 232, (PX + 1.6, 0, 1.4))
    cams = cuts([(1, (-3.5, -7.0, 13.5), (0, 0, 13.5), 30, (-3.0, -6.6, 13.3), (0, 0, 13.3)),
                 (91, (-4, -15, 12), (0, 0, 12), 28, (-3.5, -14, 12), (0, 0, 12)),
                 (211, (PX + 0.6, -4.8, 1.5), (PX + 0.6, 0, 1.3), 30, (PX + 0.5, -4.4, 1.5), (PX + 0.6, 0, 1.3))])
    label(cams, "250 TONNES", 49, 90)
    label(cams, "WIND PUSH", 100, 159, bad=True)
    label(cams, "SWINGS BACK", 169, 210)
    label(cams, "LEAN IN", 219, 260)
    label(cams, "CALM", 268, N)


def shot_skin():
    sky_day(1.0)
    box((14, 14, 0.9), (0, 1.0, -0.45), mat("yard_u", "#6E6A64", rough=0.9), bevel=0.02)
    box((16, 0.1, 10), (0, 6.0, 4.0), WALLX)
    box((5.6, 0.3, 6.4), (0, 0.4, 3.4), mat("frame2_u", "#3A4E64", rough=0.5, metal=0.5))
    rnd = random.Random(5)
    k = 0
    for j in range(8):
        for i in range(6):
            x, z = -2.3 + i * 0.92, 0.75 + j * 0.8
            p = box((0.88, 0.12, 0.76), (x, 0.15, z), BRONZEP, bevel=0.03, rot=(0, rnd.uniform(-0.02, 0.02), 0))
            f0 = 20 + k * 2
            key(p, "location", 1, (x + rnd.uniform(-4, 4), -6, z + rnd.uniform(2, 6)))
            key(p, "location", f0, (x + rnd.uniform(-4, 4), -6, z + rnd.uniform(2, 6)))
            key(p, "location", f0 + 14, (x, 0.15, z))
            k += 1
    WX = 200.0
    storm_sky()
    valley(WX)
    pedestal(WX)
    statue((WX, 0, 3.0))
    wind_lines(WX, 154, N, n=36, z0=3, z1=20, seed=6)
    cams = cuts([(1, (1.4, -8.5, 4.2), (0, 0, 3.6), 30, (1.0, -7.6, 4.0), (0, 0, 3.6)),
                 (154, (WX - 18, -24, 3.0), (WX + 2, 0, 10), 24, (WX - 14, -23, 3.5), (WX + 2, 0, 10.5))])
    label(cams, "BRONZE PANELS", 30, 102, size=0.36)
    label(cams, "JIGSAW", 129, 153)
    label(cams, "180 KM/H", 234, N)


# ================================================================ THERMOMETERS
GLASST = mat("glasst_t", "#E8F4FA", alpha=0.22, rough=0.03, spec=0.9)
GLASST.shadow_method = "NONE"
WATERT = mat("watert_t", "#3F86BC", rough=0.1, alpha=0.85)
ALCO = mat("alco_t", "#D8282A", rough=0.2, emit=0.4)
MERC = mat("merc_t", "#D9DEE3", rough=0.05, metal=1.0)
HOTG = mat("hotg_t", "#FF5A2A", emit=3.0, alpha=0.35)
HOTG.shadow_method = "NONE"
PILLOW = mat("pillow_t", "#F2F0EA", rough=0.9)
BLANKET = mat("blanket_t", "#5A7FB8", rough=0.95, noise=("#4E70A6", 30))
HAIRT = mat("hair_t", "#2A1E18", rough=0.8)
TICK = mat("tick_t", "#1E1F22", rough=0.6)
LCD = mat("lcd_t", "#BFD8B0", rough=0.4, emit=0.3)
LCDT = mat("lcdt_t", "#1E2A1E", rough=0.6)
CHIPT = mat("chip_t", "#1E2A3A", rough=0.4)
SENSE = mat("sense_t", "#FF6A2A", emit=4.0)
DOTT = mat("dott_t", "#5FD8FF", emit=5.0)
CLOUDT = mat("cloud_t", "#5A626C", rough=1.0)
SKYT = mat("skyt_t", "#7A8A9A", emit=0.6)


def column(loc, r, h, m, f_keys):
    """Liquid column from loc upward; f_keys [(frame, height)]."""
    E = empty(loc)
    cyl(r, 1.0, (0, 0, 0.5), m, verts=16).parent = E
    for f, hh in f_keys:
        key(E, "scale", f, (1, 1, max(0.001, hh)))
    return E


def tick_scale(x, y, z0, z1, n, f0, every=2, nums=None, side=1):
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n
        t = box((0.12 if k % 5 == 0 else 0.07, 0.01, 0.012), (x + side * 0.06, y, z), TICK)
        pop_in(t, f0 + k * every, 4)
    for i, s in enumerate(nums or []):
        z = z0 + (z1 - z0) * i / (len(nums) - 1)
        o = text3d(s, (x + side * 0.3, y, z), size=0.12, m=TICK, extrude=0.005)
        pop_in(o, f0 + i * 8, 6)


def clockface(loc, f0, f1, turns, R=0.9):
    x, y, z = loc
    cyl(R, 0.1, (x, y, z), MIXW, rot=(math.radians(90), 0, 0), verts=64)
    torus(R, 0.05, (x, y - 0.06, z), MIXG, rot=(math.radians(90), 0, 0))
    for k in range(12):
        a = k * math.tau / 12
        box((0.04, 0.03, 0.14), (x + 0.78 * R * math.sin(a), y - 0.07, z + 0.78 * R * math.cos(a)), MIXG, rot=(0, a, 0))
    hm = empty((x, y - 0.09, z))
    box((0.04, 0.02, 0.75 * R), (0, 0, 0.36 * R), mat("hand_red_t", "#D8282A", rough=0.5)).parent = hm
    spin(hm, 1, turns, f0, f1)


def shot_hook():
    sky_day(1.0)
    kroom(0.0, wall=mat("bedw_t", "#4A5A6E", rough=0.8), top=mat("bed_t", "#E8E2D6", rough=0.9))
    box((2.4, 1.4, 0.4), (0, 1.4, 0.2), PILLOW, bevel=0.15)
    head = ball(0.55, (0, 0.9, 0.6), SKIN, seg=32)
    ball(0.57, (0, 1.05, 0.72), HAIRT, seg=24, squash=0.8)
    for sx in (-1, 1):
        ball(0.07, (sx * 0.2, 0.42, 0.72), TICK, seg=10)
    box((3.5, 3.0, 0.4), (0, -1.2, 0.25), BLANKET, bevel=0.15)
    H = hand((0, 0.6, 3.0), s=0.55)
    H.rotation_euler = (math.radians(180), 0, 0)
    key(H, "location", 1, (0.2, 0.5, 3.2))
    key(H, "location", 34, (0.2, 0.5, 3.2))
    key(H, "location", 52, (0.0, 0.75, 1.32))
    key(H, "location", 150, (0.0, 0.75, 1.32))
    key(H, "location", 175, (0.4, 0.3, 3.0))
    g = ball(0.8, (0, 0.8, 0.75), HOTG, seg=24)
    for f in range(90, N, 10):
        key(g, "scale", f, (0.9, 0.9, 0.9))
        key(g, "scale", f + 5, (1.15, 1.15, 1.15))
    key(g, "scale", 89, (0, 0, 0))
    key(g, "scale", 1, (0, 0, 0))
    q = text3d("?", (0.9, 0.8, 1.8), size=0.7, m=LBAD, extrude=0.06)
    pop_in(q, 123, 8)
    cams = cuts([(1, (1.4, -2.6, 2.4), (0, 0.8, 0.8), 30, (1.2, -2.4, 2.3), (0, 0.8, 0.8)),
                 (111, (-1.2, -2.2, 1.8), (0.1, 0.8, 1.0), 32, (-1.0, -2.0, 1.75), (0.1, 0.8, 1.0))])
    label(cams, "HOT!", 95, 110, bad=True)
    label(cams, "HOW HOT?", 123, 169)
    label(cams, "NO NUMBER", 170, N, bad=True)


def scope(x, f_hand=None):
    open_pot((x, 0, 0.0), r=0.6, h=0.5, m=GLASST)
    cyl(0.56, 0.35, (x, 0, 0.19), WATERT, verts=32)
    cyl(0.07, 3.2, (x, 0, 1.9), GLASST, verts=16)
    ball(0.38, (x, 0, 3.7), GLASST, seg=32)
    return column((x, 0, 0.2), 0.05, 0, WATERT, [])


def shot_scope():
    sky_day(1.0)
    kroom(0.0, top=WOODX)
    W = scope(0.0)
    for f, h in ((1, 1.8), (137, 1.8), (212, 0.9), (234, 0.9), (290, 1.4), (305, 1.0), (322, 1.7), (340, 0.8), (358, 1.5), (N, 1.1)):
        key(W, "scale", f, (1, 1, h))
    H = hand((0.0, -0.5, 3.6), s=0.4)
    H.rotation_euler = (math.radians(90), 0, 0)
    key(H, "location", 1, (-4.0, -2.5, 5.5))
    key(H, "location", 130, (-4.0, -2.5, 5.5))
    key(H, "location", 145, (0.0, -0.45, 3.5))
    key(H, "location", 234, (0.0, -0.45, 3.5))
    key(H, "location", 250, (-4.0, -2.5, 5.5))
    g = ball(0.42, (0, 0, 3.7), HOTG, seg=24)
    key(g, "scale", 1, (0, 0, 0))
    key(g, "scale", 145, (0, 0, 0))
    key(g, "scale", 160, (1, 1, 1))
    key(g, "scale", 234, (1, 1, 1))
    key(g, "scale", 245, (0, 0, 0))
    rnd = random.Random(3)
    for i in range(14):
        d = ball(0.03, (0, 0, 3.7), DOTT, seg=6)
        for f in range(1, N, 8):
            sp = 0.3 if 145 < f < 240 else 0.15
            key(d, "location", f, (rnd.uniform(-sp, sp), rnd.uniform(-sp, sp), 3.7 + rnd.uniform(-sp, sp)))
    # window with a storm cloud
    box((2.6, 0.06, 2.0), (1.8, 5.9, 3.0), SKYT)
    for k in range(6):
        c = ball(rnd.uniform(0.3, 0.5), (1.2 + k * 0.25, 5.85, 3.3 + rnd.uniform(-0.2, 0.2)), CLOUDT, seg=12, squash=0.6)
        key(c, "location", 290, (0.6 + k * 0.25, 5.85, c.location.z))
        key(c, "location", N, (1.6 + k * 0.25, 5.85, c.location.z))
    cams = cuts([(1, (1.6, -4.6, 2.4), (0, 0, 2.0), 30, (1.3, -4.3, 2.3), (0, 0, 2.0)),
                 (137, (0.9, -2.4, 3.4), (0, 0, 3.0), 32, (0.8, -2.2, 3.3), (0, 0, 2.9)),
                 (235, (0.5, -1.8, 1.6), (0, 0, 1.4), 32, (0.4, -1.7, 1.7), (0, 0, 1.5)),
                 (290, (-1.4, -4.6, 2.6), (0.6, 2.0, 2.2), 28, (-1.2, -4.3, 2.5), (0.6, 2.0, 2.2))])
    label(cams, "1593", 14, 31)
    label(cams, "GALILEO", 32, 136)
    label(cams, "AIR EXPANDS", 155, 234)
    label(cams, "NO SCALE", 258, 289, bad=True)
    label(cams, "WEATHER", 310, N, bad=True)


def thermo_tube(x, L, liquid, f_keys, z0=0.3, r=0.09, bulb=0.18):
    ball(bulb, (x, 0, z0), liquid, seg=24)
    ball(bulb + 0.02, (x, 0, z0), GLASST, seg=24)
    cyl(r, L, (x, 0, z0 + L / 2), GLASST, verts=24)
    ball(r, (x, 0, z0 + L), GLASST, seg=16)
    return column((x, 0, z0), r * 0.55, 0, liquid, f_keys)


def shot_sealed():
    sky_day(1.0)
    kroom(0.0, top=WOODX)
    C = thermo_tube(0.0, 3.0, ALCO, [(1, 0.8), (60, 0.8), (140, 2.0), (N, 2.0)])
    cyl(0.15, 0.35, (0.9, 0, 0.17), mat("candle_t", "#F2EEE4", rough=0.6), verts=16)
    flame(empty((0.9, 0, 0.42)), 0.0, r=0.06, L=0.25, f0=1, f1=140, down=False)
    rnd = random.Random(4)
    for i in range(20):
        z = rnd.uniform(1.0, 3.0)
        d = ball(0.05, (-1.5, 0, z), mat("airb_t", "#BFE9FF", emit=1.5, alpha=0.7), seg=8)
        f0 = 141 + i * 3
        key(d, "location", 1, (-1.5, -0.1, z))
        key(d, "location", f0, (-1.5, -0.1, z))
        key(d, "location", f0 + 12, (-0.13, -0.1, z))
        key(d, "location", f0 + 24, (-1.2, -0.6, z + 0.2))
    # mercury with a scale
    MX = 20.0
    kroom(MX, top=WOODX)
    box((0.9, 0.08, 3.8), (MX, 0.16, 1.95), mat("board_t", "#F2EEE4", rough=0.6), bevel=0.03)
    thermo_tube(MX, 3.2, MERC, [(216, 0.6), (300, 0.6), (330, 2.1), (N, 2.1)])
    tick_scale(MX, 0.1, 0.6, 3.3, 20, 312, every=1, nums=["0", "50", "100", "150", "200"])
    cams = cuts([(1, (1.0, -3.6, 2.0), (0, 0, 1.6), 30, (0.8, -3.3, 1.9), (0, 0, 1.6)),
                 (141, (-0.4, -2.6, 2.4), (-0.4, 0, 2.0), 32, (-0.3, -2.4, 2.3), (-0.4, 0, 2.0)),
                 (216, (MX + 0.9, -3.8, 2.2), (MX, 0, 1.9), 30, (MX + 0.7, -3.5, 2.1), (MX, 0, 1.9))])
    label(cams, "1654", 17, 65)
    label(cams, "SEALED", 66, 140)
    label(cams, "AIR SHUT OUT", 149, 215)
    label(cams, "1714", 224, 282)
    label(cams, "MERCURY", 283, 333)
    label(cams, "SCALE", 334, N)


def shot_clinical():
    sky_day(1.0)
    kroom(0.0, top=WOODX)
    L = empty((0, 0, 0.12))
    for part in (cyl(0.14, 6.0, (0, 0, 0.06), GLASST, rot=(0, math.radians(90), 0), verts=24),
                 ball(0.2, (-3.0, 0, 0.06), MERC, seg=20),
                 cyl(0.06, 3.0, (-1.5, 0, 0.06), MERC, rot=(0, math.radians(90), 0), verts=12)):
        part.parent = L
    L.rotation_euler = (0, 0, math.radians(-15))
    clockface((1.6, 4.0, 2.6), 60, 115, 1 / 3)
    clockface((21.6, 4.0, 2.6), 150, 205, 1 / 12)
    SX = 20.0
    kroom(SX, top=WOODX)
    S = empty((SX, 0, 0.12))
    for part in (cyl(0.14, 1.8, (0, 0, 0.06), GLASST, rot=(0, math.radians(90), 0), verts=24),
                 ball(0.2, (-0.9, 0, 0.06), MERC, seg=20),
                 cyl(0.06, 1.0, (-0.4, 0, 0.06), MERC, rot=(0, math.radians(90), 0), verts=12)):
        part.parent = S
    S.rotation_euler = (0, 0, math.radians(-15))
    # kink macro
    KX = 40.0
    kroom(KX)
    cyl(0.3, 5.0, (KX, 0, 2.5), GLASST, verts=32)
    torus(0.2, 0.1, (KX, 0, 1.6), mat("kinkg_t", "#9FC4E0", alpha=0.7, rough=0.1))
    ball(0.5, (KX, 0, 0.1), MERC, seg=24)
    low = column((KX, 0, 0.3), 0.22, 0, MERC, [(1, 0.6), (206, 0.6), (236, 1.3), (262, 1.3), (292, 0.4), (N, 0.4)])
    up = column((KX, 0, 1.62), 0.22, 0, MERC, [(1, 0.001), (226, 0.001), (246, 2.0), (N, 2.0)])
    ar = push_arrow((KX + 1.1, 0, 1.6), L=0.6, m=ARROWM)
    ar.rotation_euler = (0, 0, math.pi)
    ar.scale = (0.45, 0.45, 0.45)
    pop_in(ar, 250, 8)
    cams = cuts([(1, (2.0, -6.0, 4.6), (0.4, 1.2, 1.0), 26, (1.6, -5.6, 4.4), (0.4, 1.2, 1.0)),
                 (116, (SX + 1.6, -4.4, 3.6), (SX + 0.6, 1.2, 1.2), 28, (SX + 1.4, -4.1, 3.5), (SX + 0.6, 1.2, 1.2)),
                 (206, (KX + 1.0, -3.4, 2.5), (KX, 0, 1.8), 30, (KX + 0.9, -3.2, 2.45), (KX, 0, 1.8))])
    label(cams, "FOOT LONG", 54, 85, bad=True)
    label(cams, "20 MINUTES", 86, 115, bad=True)
    label(cams, "JUST 5 MIN", 171, 205)
    label(cams, "KINK", 206, 290)
    label(cams, "READING STAYS", 296, N, size=0.36)


def shot_digital():
    sky_day(1.0)
    kroom(0.0, wall=mat("clinw_t", "#4A6A7A", rough=0.8))
    D = empty((0, 0, 0.3))
    parts = [box((3.0, 0.55, 0.28), (0, 0, 0), MIXW, bevel=0.12),
             cyl(0.1, 1.4, (2.1, 0, 0), STEELB, rot=(0, math.radians(90), 0), verts=16),
             ball(0.11, (2.8, 0, 0), SENSE, seg=16),
             box((1.0, 0.36, 0.02), (-0.5, 0, 0.145), LCD),
             cyl(0.1, 0.04, (0.6, 0, 0.14), mat("btn_t", "#5FA8E0", rough=0.4), verts=16)]
    for p in parts:
        p.parent = D
    digits = [("34.2", 1, 230), ("35.8", 230, 240), ("37.1", 240, 250), ("38.6", 250, N + 1)]
    for s_, f0, f1 in digits:
        t = text3d(s_, (-0.5, 0, 0.16), size=0.22, m=LCDT if s_ != "38.6" else LBAD, rot=(0, 0, 0), extrude=0.005)
        t.parent = D
        if f0 > 1 or f1 <= N:
            vis(t, f0, f1)
    # tip macro: sensor bead and current
    TX = 20.0
    kroom(TX)
    cyl(0.4, 4.0, (TX - 1.0, 0, 1.2), mat("tipg_t", "#C9CED4", alpha=0.3, rough=0.2), rot=(0, math.radians(90), 0), verts=32)
    s = ball(0.18, (TX + 0.9, 0, 1.2), SENSE, seg=20)
    for f in range(69, 169, 8):
        key(s, "scale", f, (0.85, 0.85, 0.85))
        key(s, "scale", f + 4, (1.2, 1.2, 1.2))
    for dy in (-0.08, 0.08):
        cyl(0.02, 3.0, (TX - 0.6, dy, 1.2), COPPERX, rot=(0, math.radians(90), 0), verts=8)
        stream([(TX + 0.8, dy, 1.2), (TX - 2.8, dy, 1.2)], 6, DOTT, t0=69, every=6, travel=30, r=0.03, t1=169)
    box((0.5, 0.4, 0.12), (TX - 2.9, 0, 1.2), CHIPT, bevel=0.02)
    g = ball(0.5, (TX + 0.9, 0, 1.2), HOTG, seg=20)
    pop_in(g, 127, 10)
    cams = cuts([(1, (1.6, -3.6, 2.8), (0.8, 0, 0.3), 30, (1.4, -3.3, 2.6), (0.8, 0, 0.3)),
                 (69, (TX + 1.0, -2.6, 2.0), (TX + 0.2, 0, 1.2), 30, (TX + 0.8, -2.4, 1.95), (TX + 0.2, 0, 1.2)),
                 (169, (-0.3, -1.4, 1.0), (-0.5, 0, 0.42), 30, (-0.35, -1.3, 0.95), (-0.5, 0, 0.42))])
    label(cams, "DIGITAL", 14, 68)
    label(cams, "SENSOR", 70, 126)
    label(cams, "RESISTANCE", 127, 168)
    label(cams, "IN SECONDS", 215, 260)
    label(cams, "NO MERCURY", 261, N)


# ================================================================ THREE GORGES DAM
DAMC = mat("damc_g3", "#C9C4BA", rough=0.8, noise=("#B4AEA2", 30))
DAMD = mat("damd_g3", "#3A3E44", rough=0.6)
LAKE = flowing("lake_g3", "#3E7A8E", "#5A96A8", scale=1.2, speed=(0.1, 0.2, 0))
RIVER = flowing("river_g3", "#3E6470", "#567C86", scale=1.5, speed=(0, -1.2, 0))
FLOODW = flowing("flood_g3", "#6A5E46", "#827458", scale=1.2, speed=(0.3, -0.6, 0))
JETG = mat("jet_g3", "#E8F4FA", emit=1.2, alpha=0.8)
JETG.shadow_method = "NONE"
SINKM = mat("sink_g3", "#E6EBF0", rough=0.15, metal=0.6)
TURBG = mat("turb_g3", "#F2B632", rough=0.35, metal=0.7)
PINW = [mat("pin%d_g3" % i, c, rough=0.4) for i, c in enumerate(("#E8402C", "#2E9E5A", "#2E6EB0", "#F2B632"))]
TUBM = mat("tub_g3", "#5A6E82", rough=0.4, metal=0.7)
ZAP = mat("zap_g3", "#FFE04A", emit=6.0)


def valley_g(y0=-90, y1=90, half=30, x=0.0, name="valley"):
    def fn(xx, yy):
        d = abs(xx - x) - half
        return max(-0.5, d * 0.9 + 3 * nz(xx, yy, 0.05, 1.0, 3.0)) if d > 0 else -0.5
    terrain(name, fn, x - 90, x + 90, y0, y1, 4, snow=999, steep=1.2, mats=[ROCKA, GRASSR, GRASSR])


def dam_wall(x=0.0, H=18.0, half=31.0):
    box((2 * half, 5.0, H), (x, 0, H / 2), DAMC, bevel=0.1)
    box((2 * half, 6.0, 4.0), (x, -4.0, 2.0), DAMC)
    seg((x - half, -2.5, H), (x - half, -7.0, 0.0), 0.01, DAMC)
    for k in range(-6, 7):
        box((1.4, 0.2, 2.2), (x + k * 4.2, -2.6, H - 5.0), DAMD)
    box((2 * half - 8, 4, 3), (x + 2, -7.5, 1.5), DAMC, bevel=0.05)
    for k in range(-7, 8):
        box((0.5, 0.1, 1.2), (x + 2 + k * 3.2, -9.55, 1.8), WIN)
    box((2 * half, 0.6, 1.0), (x, 0, H + 0.5), DAMD)


def jets(x, f0, f1, n=6):
    for k in range(n):
        xx = x + (k - n / 2 + 0.5) * 4.2
        J = empty((xx, -2.6, 13.0))
        curve_tube([(0, 0, 0), (0, -3.0, -2.0), (0, -6.0, -8.0), (0, -7.5, -12.8)], 0.5, JETG).parent = J
        key(J, "scale", 1, (0, 0, 0))
        key(J, "scale", f0, (0, 0, 0))
        key(J, "scale", f0 + 10, (1, 1, 1))
        key(J, "scale", f1, (1, 1, 1))
        puffs(lambda f, xx=xx: (xx, -10.0, 0.5), f0 + 10, f1, every=4, m=mat("mist_g3", "#F2F8FA", emit=0.4, alpha=0.6), r=(0.6, 1.1), drift=(0, -3, 3), spread=1.5, life=30, seed=k)


def shot_hook():
    sky_day(1.0)
    kroom(0.0)
    S = open_pot((0, 0, 0.0), r=1.0, h=0.6, m=SINKM)
    curve_tube([(0, 1.3, 0.0), (0, 1.3, 1.6), (0, 0.6, 1.8)], 0.07, STEELB)
    stream([(0, 0.6, 1.75), (0, 0.6, 0.1)], 10, WATERT, t0=1, every=3, travel=8, r=0.05, t1=128)
    cyl(0.06, 1.6, (0, 0.6, 0.95), WATERT, verts=12)
    W = empty((0, 0, 0.04))
    cyl(0.97, 1.0, (0, 0, 0.5), WATERT, verts=48).parent = W
    key(W, "scale", 1, (1, 1, 0.1))
    key(W, "scale", 95, (1, 1, 0.55))
    key(W, "scale", 128, (1, 1, 0.58))
    for k in range(8):
        a = k * math.tau / 8 + 0.3
        stream([(0.98 * math.cos(a), 0.98 * math.sin(a), 0.6), (1.2 * math.cos(a), 1.2 * math.sin(a), 0.0)], 4, WATERT, t0=100 + k, every=4, travel=8, r=0.05, t1=128)
    # flooding river town
    TX = 100.0
    valley_g(x=TX, half=24, name="valley_hook")
    hs = []
    rnd = random.Random(3)
    for i in range(12):
        hx, hy = TX + rnd.uniform(-18, 18), rnd.uniform(-30, 10)
        if abs(hx - TX) < 6:
            hx += 12 * (1 if hx > TX else -1)
        hs.append(house((hx, hy, 0), rnd.uniform(3, 4.5), rnd.uniform(3, 6), HOUSEC[i % 6], seed=i))
    box((10, 200, 0.05), (TX, 0, 0.0), RIVER)
    F = box((60, 200, 0.05), (TX, 0, -0.2), FLOODW)
    key(F, "location", 1, (TX, 0, -0.2))
    key(F, "location", 140, (TX, 0, -0.2))
    key(F, "location", 270, (TX, 0, 2.6))
    for i in range(30):
        rx, ry = rnd.uniform(-60, 60), rnd.uniform(-60, 60)
        stream([(TX + rx, ry, 30), (TX + rx - 2, ry, 0)], 6, mat("rain_g3", "#C8D8E8", emit=0.5, alpha=0.6), t0=129 + i % 6, every=6, travel=12, r=0.06)
    cams = cuts([(1, (1.6, -3.0, 2.2), (0, 0, 0.5), 30, (1.3, -2.7, 2.0), (0, 0, 0.5)),
                 (129, (TX - 22, -48, 14), (TX, 0, 2), 26, (TX - 18, -44, 11), (TX, -4, 2)),
                 (219, (TX + 12, -34, 9), (TX, -8, 2.0), 26, (TX + 10, -31, 8), (TX, -8, 2.0))])
    label(cams, "OVERFLOWS", 101, 128, bad=True)
    label(cams, "MONSOON", 129, 218, bad=True)
    label(cams, "FLOODING", 219, N, bad=True)


def shot_dam():
    sky_day(1.0)
    valley_g()
    dam_wall()
    box((70, 90, 0.05), (0, 47, 15.0), LAKE)
    box((70, 100, 0.05), (0, -55, 0.4), RIVER)
    L = box((70, 90, 0.05), (0, 47, 12.0), LAKE)
    key(L, "location", 1, (0, 47, 12.0))
    key(L, "location", 160, (0, 47, 12.0))
    key(L, "location", 240, (0, 47, 15.5))
    jets(0.0, 262, N)
    cams = cuts([(1, (-40, -70, 26), (0, 0, 10), 24, (-34, -64, 22), (0, 0, 10)),
                 (99, (-18, -24, 6), (6, 0, 12), 24, (-15, -22, 7), (6, 0, 12)),
                 (163, (-14, 70, 30), (0, 10, 10), 24, (-12, 64, 28), (0, 10, 10)),
                 (262, (22, -40, 6), (0, -4, 8), 26, (19, -37, 6.5), (0, -4, 8))])
    label(cams, "THREE GORGES", 42, 98, size=0.36)
    label(cams, "2 KM WALL", 99, 162)
    label(cams, "HOLDS BACK", 223, 261)
    label(cams, "SLOW RELEASE", 291, N, size=0.38)


def shot_power():
    sky_day(1.0)
    kroom(0.0, wall=WALLX, top=mat("plant_g3", "#5A5E64", rough=0.7))
    cyl(1.4, 6.0, (-1.6, 0, 4.2), GLASST, rot=(0, math.radians(55), 0), verts=32)
    for k in range(14):
        a = k * math.tau / 14
        stream([(-4.0, 0.6 * math.cos(a), 7.6 + 0.6 * math.sin(a)), (0.2, 0.6 * math.cos(a), 1.8 + 0.6 * math.sin(a))], 4, WATERT, t0=1 + k, every=6, travel=16, r=0.1, t1=96)
    T = empty((1.2, 0, 1.2))
    cyl(0.5, 0.6, (0, 0, 0), TURBG, verts=24).parent = T
    for k in range(10):
        a = k * math.tau / 10
        b = box((1.2, 0.08, 0.5), (0.8 * math.cos(a), 0.8 * math.sin(a), 0), TURBG, rot=(math.radians(30), 0, a))
        b.parent = T
    spin(T, 2, 10, 1, 96)
    cyl(0.25, 3.0, (1.2, 0, 2.8), STEELB, verts=16)
    gen = cyl(1.4, 1.4, (1.2, 0, 4.8), mat("gen_g3", "#C8302C", rough=0.4, metal=0.4), verts=32)
    # pinwheel under a tap
    PX = 20.0
    kroom(PX)
    curve_tube([(PX - 0.6, 1.6, 0.0), (PX - 0.6, 1.6, 3.4), (PX - 0.6, 0.4, 3.6)], 0.08, STEELB)
    stream([(PX - 0.6, 0.4, 3.5), (PX - 0.6, 0.4, 0.0)], 10, WATERT, t0=97, every=3, travel=10, r=0.06, t1=158)
    cyl(0.04, 2.6, (PX, 0.6, 1.3), WOODX, verts=8)
    Pw = empty((PX, 0.4, 2.4))
    for k in range(4):
        a = k * math.pi / 2
        b = box((0.7, 0.03, 0.3), (0.38 * math.cos(a), 0, 0.38 * math.sin(a)), PINW[k], rot=(math.radians(25), -a, 0))
        b.parent = Pw
    ball(0.06, (0, -0.05, 0), MIXG, seg=10).parent = Pw
    spin(Pw, 1, 6, 97, 158)
    # electricity: lit city grid fed by lines
    CX = 40.0
    box((80, 80, 0.1), (CX, 0, 0), mat("night_g3", "#1E2228", rough=0.9))
    box((80, 0.1, 30), (CX, 30, 15), mat("nsky_g3", "#1A2436", emit=0.4))
    rnd = random.Random(8)
    for i in range(60):
        h = rnd.uniform(1, 6)
        x, y = CX + rnd.uniform(-14, 14), rnd.uniform(0, 22)
        b = box((1.2, 1.2, h), (x, y, h / 2), mat("bld%d_g3" % (i % 3), ("#2A3240", "#323A48", "#262C38")[i % 3], rough=0.6))
        w = box((1.0, 0.05, h * 0.8), (x, y - 0.62, h / 2), mat("winl_g3", "#FFD27A", emit=4.0))
        pop_in(w, 165 + int((y) * 3), 4)
    for k in range(5):
        seg((CX - 10 + k * 5, -6, 4), (CX - 10 + k * 5, -6, 0), 0.08, STEELB)
    curve_tube([(CX - 14, -6, 4), (CX - 4, -6, 3.4), (CX + 6, -6, 4), (CX + 14, -6, 3.4)], 0.03, CABLEP)
    stream([(CX - 14, -6, 4), (CX - 4, -6, 3.4), (CX + 6, -6, 4), (CX + 14, -6, 3.4)], 8, ZAP, t0=159, every=4, travel=24, r=0.1)
    cams = cuts([(1, (5.0, -7.5, 4.6), (-0.5, 0, 3.4), 26, (4.5, -7.0, 4.4), (-0.5, 0, 3.4)),
                 (97, (PX + 1.6, -3.8, 2.6), (PX - 0.2, 0.4, 2.0), 30, (PX + 1.4, -3.5, 2.5), (PX - 0.2, 0.4, 2.0)),
                 (159, (CX - 6, -18, 6), (CX, 8, 2), 26, (CX - 5, -16, 5.5), (CX, 8, 2))])
    label(cams, "32 TURBINES", 56, 96)
    label(cams, "PINWHEEL", 136, 158)
    label(cams, "MOST POWER", 181, N)


def lock_steps(x, n=5, step=3.0, L=8.0):
    for k in range(n):
        y = k * L
        z = k * step
        box((4.6, L, 0.6), (x, y, z), DAMC)
        for sx in (-1, 1):
            box((0.6, L, z + step + 1.5), (x + sx * 2.6, y, (z + step + 1.5) / 2), DAMC)
        box((4.0, 0.4, z + step + 0.3), (x, y + L / 2, (z + step + 0.3) / 2), DAMD)
        box((4.0, L - 0.4, 0.05), (x, y, z + step - 0.4), LAKE)


def shot_locks():
    sky_day(1.0)
    valley_g(half=40)
    dam_wall()
    box((70, 90, 0.05), (0, 47, 15.0), LAKE)
    box((90, 100, 0.05), (0, -55, 0.4), RIVER)
    sh = ship((0, -16, 0.4), rotz=math.radians(90), s=1.0)
    key(sh, "location", 1, (0, -18, 0.4))
    key(sh, "location", 60, (0, -9.5, 0.4))
    LX = 100.0
    valley_g(x=LX, half=40, name="valley_locks")
    box((90, 120, 0.05), (LX, -40, 0.4), RIVER)
    lock_steps(LX)
    s2 = ship((LX, -2, 2.8), rotz=math.radians(90), s=0.55)
    for k, f in enumerate(range(75, 219, 28)):
        key(s2, "location", f, (LX, k * 8.0, k * 3.0 + 2.6))
        key(s2, "location", f + 20, (LX, k * 8.0, k * 3.0 + 2.6))
    clockface((LX + 6, -6, 9.0), 157, N, 4, R=2.0)
    cams = cuts([(1, (14, -34, 4), (0, -4, 8), 26, (12, -31, 4.5), (0, -4, 8)),
                 (75, (LX + 22, -22, 18), (LX, 14, 6), 26, (LX + 19, -20, 16), (LX, 14, 6))])
    label(cams, "180 m WALL", 13, 39)
    label(cams, "BLOCKED", 40, 74, bad=True)
    label(cams, "5 STEPS", 90, 156)
    label(cams, "4 HOURS", 178, N, bad=True)


def shot_lift():
    sky_day(1.0)
    LX = 0.0
    valley_g(half=40)
    box((90, 100, 0.05), (0, -55, 0.4), RIVER)
    box((90, 60, 0.05), (0, 35, 11.7), LAKE)
    box((90, 12, 12), (0, 12, 6), DAMC)
    for sx in (-1, 1):
        for dy in (-6, 6):
            box((1.6, 1.6, 16), (LX + sx * 5.5, dy - 4, 8), DAMC, bevel=0.05)
        box((1.0, 14, 1.2), (LX + sx * 5.5, -4, 15.6), DAMC)
    box((12.6, 14, 1.0), (LX, -4, 16.5), DAMC)
    Tb = empty((LX, -4, 0.4))
    parts = [box((9.0, 11.0, 0.4), (0, 0, 0.0), TUBM)]
    for sx in (-1, 1):
        parts.append(box((0.3, 11.0, 2.2), (sx * 4.5, 0, 1.0), TUBM))
    for sy in (-1, 1):
        parts.append(box((9.0, 0.3, 2.2), (0, sy * 5.5, 1.0), TUBM))
    parts.append(box((8.6, 10.6, 0.05), (0, 0, 1.6), WATERT))
    for p in parts:
        p.parent = Tb
    sh = ship((0, 0, 0.3), rotz=math.radians(90), s=0.85)
    sh.parent = Tb
    sh.location = (0, -0.5, 0.3)
    key(Tb, "location", 1, (LX, -4, 0.4))
    key(Tb, "location", 100, (LX, -4, 0.4))
    key(Tb, "location", 215, (LX, -4, 11.4))
    for sx in (-1, 1):
        for dy in (-4, 4):
            c = cable((LX + sx * 4.6, -4 + dy, 16.0), 15.4, CABLEP, r=0.06)
            key(c, "scale", 100, (1, 1, 15.4))
            key(c, "scale", 215, (1, 1, 4.4))
    TX = 40.0
    kroom(TX)
    box((3.0, 3.0, 0.1), (TX, 0, 0.05), TUBM)
    clockface((TX + 1.8, 5.8, 3.2), 222, 270, 8 / 60, R=1.2)
    cams = cuts([(1, (-24, -36, 10), (0, 0, 7), 24, (-21, -33, 10), (0, 0, 7)),
                 (64, (-12, -20, 4), (0, -4, 3), 26, (-11, -19, 6), (0, -4, 6)),
                 (145, (-20, -28, 6), (0, -2, 9), 24, (-18, -26, 9), (0, -2, 11)),
                 (222, (-16, -34, 18), (0, 0, 10), 24, (-14, -31, 17), (0, 0, 10))])
    label(cams, "SHIP LIFT", 35, 63)
    label(cams, "WATER TUB", 79, 144)
    label(cams, "113 m UP", 167, 221)
    label(cams, "8 MINUTES", 239, N)


# ================================================================ CONCRETE
MUDB = mat("mudb_c2", "#9A6E44", rough=0.95, noise=("#86603A", 12))
MUDW = mat("mudw_c2", "#6E4E30", rough=0.6, noise=("#5E4028", 20), spec=0.6)
THATCH = mat("thatch_c2", "#C9A45A", rough=0.95, noise=("#B08A44", 30))
LIME = mat("lime_c2", "#F2F0E6", rough=0.9)
ASH = mat("ash_c2", "#6E6A66", rough=0.95, noise=("#5A5652", 20))
ROMAN = mat("roman_c2", "#D8CCB4", rough=0.85, noise=("#C4B89E", 15))
POWD = mat("powd_c2", "#B8B4AC", rough=0.95)
FIREC = mat("fire_c2", "#FF7A2A", emit=6.0, alpha=0.85)
CONCB = mat("concb_c2", "#B9B4AA", rough=0.8, noise=("#A8A398", 25))
CRACKC = mat("crack_c2", "#1A1816", rough=1.0)
REBAR = mat("rebar_c2", "#C8743A", rough=0.4, metal=0.8, emit=0.3)
GHOSTCC = mat("ghostcc_c2", "#7E786C", alpha=0.5, rough=0.6)
GHOSTCC.shadow_method = "NONE"
WEIGHT = mat("weight_c2", "#3A3E44", rough=0.4, metal=0.6)
TANKW = mat("tankw_c2", "#4F94BA", alpha=0.45, rough=0.05)
TANKW.shadow_method = "NONE"


def mud_hut(x, y=0.0, s=1.0):
    H = empty((x, y, 0))
    parts = []
    for row in range(8):
        for k in range(-3, 4):
            off = 0.5 if row % 2 else 0.0
            for sy in (-1, 1):
                parts.append(box((0.9 * s, 0.5 * s, 0.38 * s), ((k + off) * 0.95 * s, sy * 1.8 * s, (0.2 + row * 0.4) * s), MUDB, bevel=0.04 * s))
    box_roof = cyl(3.6 * s, 1.6 * s, (0, 0, 4.0 * s), THATCH, verts=4, r2=0.2 * s)
    box_roof.rotation_euler = (0, 0, math.radians(45))
    parts.append(box_roof)
    for p in parts:
        p.parent = H
    return H


def dome_temple(x, y=0.0):
    cyl(5.0, 4.0, (x, y, 2.0), ROMAN, verts=48)
    b = ball(5.0, (x, y, 4.0), ROMAN, seg=48)
    cut(b, box((12, 12, 6), (x, y, 1.0)))
    cyl(0.8, 0.3, (x, y, 9.0), ROMAN, verts=24)
    box((6.5, 3.0, 0.8), (x, y - 6.2, 0.4), ROMAN)
    for k in range(6):
        cyl(0.3, 4.0, (x - 2.7 + k * 1.08, y - 7.0, 2.8), ROMAN, verts=16)
    prism(7.0, 3.0, 1.6, (x, y - 6.2, 4.8), ROMAN)
    box((7.0, 3.0, 0.4), (x, y - 6.2, 4.8), ROMAN)


def beam(loc, L=4.0, ghost=False):
    x, y, z = loc
    B = []
    for sx in (-1, 1):
        P = empty((x, y, z))
        b = box((L / 2, 0.25, 0.5), (sx * L / 4, 0.13, 0), CONCB, bevel=0.02) if ghost else box((L / 2, 0.5, 0.5), (sx * L / 4, 0, 0), CONCB, bevel=0.02)
        b.parent = P
        B.append(P)
    for sx in (-1, 1):
        prism(0.6, 0.6, 0.6, (x + sx * (L / 2 - 0.3), y, z - 0.85), WEIGHT)
    return B


def shot_hook():
    sky_day(1.0)
    box((200, 200, 0.1), (0, 0, -0.05), CONCB)
    box((12, 200, 0.06), (0, 0, 0.02), ROAD)
    viaduct(-40, 40, y=6.0, h=6.0, every=8.0)
    T = metro_train((-30, 6.0, 7.0), ncar=4)
    key(T, "location", 1, (-40, 6.0, 7.0))
    key(T, "location", 150, (20, 6.0, 7.0))
    rnd = random.Random(5)
    for i in range(10):
        h = rnd.uniform(10, 24)
        box((7, 7, h), (-30 + i * 7.5, 22 + rnd.uniform(0, 6), h / 2), BLDG[i % 4], bevel=0.05)
    for k in range(6):
        car((-20 + k * 7, -2 + (k % 2) * 3, 0.05), CARS[k % 3], s=1.0)
    HX = 100.0
    box((60, 60, 0.1), (HX, 0, -0.05), mat("dirt_c2", "#A88A62", rough=0.95, noise=("#94764E", 6)))
    mud_hut(HX)
    cams = cuts([(1, (6, -16, 1.2), (0, 6, 4), 26, (5, -15, 1.8), (0, 6, 5)),
                 (103, (-14, -6, 2.0), (-4, 6, 6.5), 26, (-13, -5.5, 2.5), (-4, 6, 7)),
                 (187, (HX + 6, -9, 2.5), (HX, 0, 1.8), 28, (HX + 5, -8, 2.5), (HX, 0, 1.8))])
    label(cams, "CONCRETE", 165, 186)
    label(cams, "MUD HOMES", 255, N)


def shot_mud():
    sky_day(0.5, top="#4A5866", bottom="#9AA6B0")
    sun_obj().data.energy = 1.5
    box((60, 60, 0.1), (0, 0, -0.05), MUDW)
    H = mud_hut(0.0)
    for o in H.children[:28]:
        pass
    key(H, "scale", 1, (1, 1, 1))
    key(H, "scale", 130, (1, 1, 1))
    key(H, "scale", 190, (1.15, 1.1, 0.35))
    key(H, "rotation_euler", 130, (0, 0, 0))
    key(H, "rotation_euler", 190, (math.radians(6), math.radians(-8), 0))
    rnd = random.Random(2)
    for i in range(16):
        rx, ry = rnd.uniform(-6, 6), rnd.uniform(-5, 3)
        stream([(rx, ry, 9), (rx - 1, ry, 0)], 5, mat("rain_c2", "#C8D8E8", emit=0.5, alpha=0.6), t0=60 + i % 5, every=5, travel=10, r=0.05)
    puffs(lambda f: (0, -2.0, 0.3), 160, N, every=2, m=mat("mudsplash_c2", "#7A5A3A", rough=0.9), r=(0.1, 0.25), drift=(0, -1.5, 0.6), spread=1.5, life=24, seed=4)
    cams = cuts([(1, (5, -9, 3), (0, 0, 1.8), 28, (4.5, -8.5, 3), (0, 0, 1.8)),
                 (71, (2.5, -5.5, 1.2), (0, -1.8, 1.4), 30, (2.2, -5.2, 1.2), (0, -1.8, 1.4)),
                 (136, (6, -10, 2.5), (0, 0, 1.0), 26, (5.5, -9.5, 2.3), (0, 0, 1.0))])
    label(cams, "SUN-DRIED", 19, 70)
    label(cams, "MONSOON", 95, 135, bad=True)
    label(cams, "COLLAPSE", 165, N, bad=True)


def shot_roman():
    sky_day(1.0)
    kroom(0.0, top=mat("stoneyard_c2", "#B8AA92", rough=0.9, noise=("#A08F76", 10)))
    T = open_pot((0, 0, 0.0), r=0.9, h=0.6, m=mat("trough_c2", "#8A6A44", rough=0.8))
    lime = spice_bits((-0.3, 0), 30, 0.5, 0.55, 0.65, [LIME], seed=1, r=(0.06, 0.1))
    ashb = []
    for i in range(30):
        a = random.Random(i).uniform(0, math.tau)
        b = ball(0.07, (0.3 + 0.4 * math.cos(a), 0.4 * math.sin(a), 0.6), ASH, seg=8)
        ashb.append(b)
        key(b, "location", 1, (0.6 + 0.3 * math.cos(a), 0.3 * math.sin(a), 2.2))
        key(b, "location", 50 + i, (0.6 + 0.3 * math.cos(a), 0.3 * math.sin(a), 2.2))
        key(b, "location", 64 + i, (0.3 + 0.4 * math.cos(a), 0.4 * math.sin(a), 0.6))
    P = empty((0, 0, 0.05))
    cyl(0.86, 1.0, (0, 0, 0.5), mat("mortar_c2", "#A8A49C", rough=0.9, noise=("#98948C", 30)), verts=48).parent = P
    key(P, "scale", 1, (1, 1, 0.001))
    key(P, "scale", 95, (1, 1, 0.001))
    key(P, "scale", 130, (1, 1, 0.6))
    for b in ashb + lime:
        key(b, "scale", 110, tuple(b.scale))
        key(b, "scale", 125, (0, 0, 0))
    DX = 60.0
    box((80, 80, 0.1), (DX, 0, -0.05), mat("piazza_c2", "#C9BEA6", rough=0.9, noise=("#B8AC92", 8)))
    dome_temple(DX, 4.0)
    for k in range(5):
        person(DX - 4 + k * 2.0, -12 + (k % 2), 0, s=1.0, shirt=SUIT[k % 3])
    cams = cuts([(1, (1.6, -3.2, 2.6), (0, 0, 0.6), 30, (1.3, -2.9, 2.4), (0, 0, 0.6)),
                 (149, (DX - 10, -26, 2.0), (DX, 0, 6.0), 24, (DX - 8, -24, 2.5), (DX, 0, 6.5)),
                 (209, (DX + 9, -20, 4.0), (DX, 2, 6.5), 26, (DX + 7, -18, 4.0), (DX, 2, 6.5))])
    label(cams, "LIME", 35, 54)
    label(cams, "VOLCANIC ASH", 55, 148, size=0.38)
    label(cams, "PANTHEON", 170, 208)
    label(cams, "1,900 YEARS", 234, N)


def shot_portland():
    sky_day(1.0)
    kroom(0.0, top=mat("yard2_c2", "#6E6A64", rough=0.9))
    K = cyl(0.9, 6.0, (0, 1.0, 1.5), mat("kiln_c2", "#8A3A2A", rough=0.6, metal=0.3), rot=(0, math.radians(84), 0), verts=32)
    spin(K, 0, 2, 1, 182, base=(0, math.radians(84), 0))
    flame(empty((3.2, 1.0, 1.2)), 0.0, r=0.5, L=1.2, f0=1, f1=182, down=False)
    rocks = spice_bits((-2.6, 1.0), 14, 0.5, 2.2, 2.4, [mat("limest_c2", "#D8D2C4", rough=0.9), mat("clay_c2", "#B8704A", rough=0.9)], seed=3, r=(0.12, 0.2))
    pile = cyl(1.0, 0.6, (2.0, -1.6, 0.0), POWD, verts=32, r2=0.1)
    pop_in(pile, 132, 20)
    # water makes it hard
    WX = 20.0
    kroom(WX)
    mold = empty((WX, 0, 0))
    box((1.6, 1.6, 0.1), (WX, 0, 0.05), mat("mold_c2", "#8A6A44", rough=0.8))
    slurry = box((1.4, 1.4, 1.0), (WX, 0, 0.6), mat("slurry_c2", "#9A968E", rough=0.2, spec=0.8))
    stream([(WX - 0.4, -0.2, 2.6), (WX - 0.2, -0.1, 1.1)], 8, WATERT, t0=183, every=3, travel=8, r=0.06, t1=220)
    hard = box((1.42, 1.42, 1.02), (WX, 0, 0.6), CONCB, bevel=0.03)
    vis(hard, 236, N + 1)
    vis(slurry, 1, 236)
    # underwater tank
    TX = 40.0
    kroom(TX)
    box((3.0, 2.0, 0.08), (TX, 0, 0.04), GLASST)
    box((3.0, 2.0, 2.0), (TX, 0, 1.0), TANKW)
    box((1.0, 1.0, 1.0), (TX, 0, 0.55), CONCB, bevel=0.03)
    for i in range(8):
        stream([(TX - 0.3 + i * 0.08, 0.2, 1.1), (TX - 0.2 + i * 0.08, 0.2, 1.95)], 3, mat("bub_c2", "#E8F4FA", emit=0.5, alpha=0.6), t0=264 + i, every=10, travel=20, r=0.03)
    cams = cuts([(1, (0.8, -7.8, 2.9), (0.2, 0.6, 1.3), 26, (0.3, -7.2, 2.7), (0.2, 0.6, 1.3)),
                 (183, (WX + 1.6, -3.4, 2.6), (WX, 0, 0.9), 30, (WX + 1.3, -3.1, 2.4), (WX, 0, 0.9)),
                 (264, (TX + 1.4, -4.2, 2.0), (TX, 0, 0.9), 30, (TX + 1.2, -3.9, 1.9), (TX, 0, 0.9))])
    label(cams, "1824", 8, 70)
    label(cams, "BAKED", 111, 131)
    label(cams, "POWDER", 154, 182)
    label(cams, "ADD WATER", 192, 233)
    label(cams, "ROCK HARD", 236, 263)
    label(cams, "UNDERWATER", 275, N)


def shot_steel():
    sky_day(1.0)
    kroom(0.0)
    A, Bp = beam((0, 0, 1.2))
    Wt = box((0.7, 0.7, 0.7), (0, 0, 1.8), WEIGHT, bevel=0.03)
    key(Wt, "location", 1, (0, 0, 3.2))
    key(Wt, "location", 14, (0, 0, 1.8))
    key(Wt, "location", 23, (0, 0, 1.8))
    key(Wt, "location", 34, (0, 0, 0.9))
    key(A, "rotation_euler", 23, (0, 0, 0))
    key(A, "rotation_euler", 34, (0, math.radians(-22), 0))
    key(Bp, "rotation_euler", 23, (0, 0, 0))
    key(Bp, "rotation_euler", 34, (0, math.radians(22), 0))
    puffs(lambda f: (0, -0.3, 1.0), 23, 40, every=1, m=mat("dustc_c2", "#C9C4BA", rough=1.0, alpha=0.7), r=(0.05, 0.12), drift=(0, -0.6, -0.4), spread=0.5, life=20, seed=1)
    # biscuit
    BX = 20.0
    kroom(BX, top=TABLE)
    for sx in (-1, 1):
        P = empty((BX, 0, 0.3))
        box((0.7, 0.9, 0.08), (sx * 0.35, 0, 0), BISC, bevel=0.02).parent = P
        key(P, "rotation_euler", 1, (0, 0, 0))
        key(P, "rotation_euler", 70, (0, 0, 0))
        key(P, "rotation_euler", 84, (0, math.radians(sx * 25), 0))
        h_ = hand((sx * 0.75, -0.1, 0.0), s=0.35)
        h_.parent = P
    # reinforced beam
    RX = 40.0
    kroom(RX)
    A2, B2 = beam((RX, 0, 1.2), ghost=True)
    bars = []
    for dy in (-0.15, 0.15):
        for dz in (-0.17, 0.17):
            b = cyl(0.035, 3.9, (RX, dy, 1.2 + dz), REBAR, rot=(0, math.radians(90), 0), verts=10)
            pop_in(b, 107 + int((dy + dz) * 40) + 8, 8)
            bars.append(b)
    for k in range(9):
        t = box((0.03, 0.44, 0.44), (RX - 1.8 + k * 0.45, 0, 1.2), REBAR)
        pop_in(t, 120 + k * 2, 6)
    W2 = box((0.7, 0.7, 0.7), (RX, 0, 1.8), WEIGHT, bevel=0.03)
    key(W2, "location", 1, (RX, 0, 3.4))
    key(W2, "location", 150, (RX, 0, 3.4))
    key(W2, "location", 168, (RX, 0, 1.8))
    a1 = push_arrow((RX - 2.6, -0.4, 1.0), L=0.6, m=ARROWM)
    a1.rotation_euler = (0, 0, math.pi)
    a2 = push_arrow((RX + 2.6, -0.4, 1.0), L=0.6, m=ARROWM)
    for a in (a1, a2):
        a.scale = (0.4, 0.4, 0.4)
        pop_in(a, 176, 8)
    # finale: bridge and towers
    FX = 100.0
    box((200, 200, 0.1), (FX, 0, -0.05), CONCB)
    viaduct(FX - 40, FX + 40, y=0.0, h=6.0, every=8.0)
    rnd = random.Random(6)
    for i in range(8):
        h = rnd.uniform(14, 30)
        box((7, 7, h), (FX - 28 + i * 8, 20 + rnd.uniform(0, 6), h / 2), BLDG_G[i % 2], bevel=0.05)
    T = metro_train((FX - 30, 0.0, 7.0), ncar=4)
    key(T, "location", 191, (FX - 30, 0.0, 7.0))
    key(T, "location", N, (FX + 10, 0.0, 7.0))
    cams = cuts([(1, (1.6, -4.6, 2.2), (0, 0, 1.2), 30, (1.3, -4.3, 2.1), (0, 0, 1.2)),
                 (64, (BX + 0.6, -2.0, 1.2), (BX, 0, 0.3), 30, (BX + 0.5, -1.8, 1.1), (BX, 0, 0.3)),
                 (102, (RX + 1.6, -4.6, 2.2), (RX, 0, 1.2), 30, (RX + 1.3, -4.3, 2.1), (RX, 0, 1.2)),
                 (191, (FX - 24, -24, 4), (FX, 6, 8), 24, (FX - 20, -22, 5), (FX, 6, 8))])
    label(cams, "SNAPS", 23, 63, bad=True)
    label(cams, "LIKE A BISCUIT", 77, 101, bad=True, size=0.36)
    label(cams, "STEEL BARS", 107, 175)
    label(cams, "TAKES THE PULL", 176, 190, size=0.34)
    label(cams, "BRIDGES", 249, 269)
    label(cams, "TOWERS", 270, N)


# ================================================================ HOWRAH
HSTEEL = mat("hsteel_h", "#A8B0B6", rough=0.35, metal=0.7, noise=("#949CA2", 30))
HSTEELD = mat("hsteeld_h", "#7A8288", rough=0.4, metal=0.7)
BANKH = mat("bank_h", "#8A7E62", rough=0.95, noise=("#76694E", 8))
YTAXI = mat("ytaxi_h", "#F2C230", rough=0.35, metal=0.2)
BUSH = mat("bus_h", "#3F7FB8", rough=0.4)
PLANK = mat("plank_h", "#7A5A3A", rough=0.85, noise=("#664A2E", 25))
HULLH = mat("hull_h", "#4A3424", rough=0.8, noise=("#3A281A", 20))
MUDH = mat("mud_h", "#6E5E48", rough=0.95, noise=("#5C4E3A", 14))
CLAYH = mat("clay_h", "#B07A44", rough=0.9, noise=("#98663A", 10))
TOPSOIL = mat("topsoil_h", "#5E6E3A", rough=0.95)
CAISS = mat("caiss_h", "#C4BFB4", rough=0.8, noise=("#ADA89C", 22))
MOLTEN = mat("molten_h", "#FF8A2A", emit=8.0)
HOTRIV = mat("hotriv_h", "#FF5A1A", emit=5.0)
COOLRIV = mat("coolriv_h", "#6E767C", rough=0.4, metal=0.7)
LADLE = mat("ladle_h", "#2E2A28", rough=0.6, metal=0.4)
DIMH = mat("dim_h", "#FFD35A", emit=4.0)
RAINH = mat("rain_h", "#C8D8E8", emit=0.5, alpha=0.6)
SHIRTS_H = [mat("shirth%d" % i, c, rough=0.7) for i, c in enumerate(("#E8E4DA", "#2E5EAA", "#C8302C", "#3A7A4A"))]

HX_T = 91.4      # tower x (1 unit = 2.5 m)
HX_A = 131.0     # anchor arm end
HX_S = 34.4      # suspended span half length
HDZ = 4.0        # deck level
HY = 4.6         # truss planes


def h_top(x):
    a = abs(x)
    if a <= HX_S:
        return 15.0 - a / HX_S
    if a <= HX_T:
        t = (a - HX_S) / (HX_T - HX_S)
        return 14.0 + 16.0 * t ** 1.6
    t = (a - HX_T) / (HX_A - HX_T)
    return 30.0 - 18.0 * t ** 0.8


def howrah(ox=0.0, grow=None, traffic=False):
    """Cantilever truss bridge along x centred at ox. grow=(f0, f1) pops members in from the towers outward."""
    xs = []
    x = -HX_A
    step = 4.37
    while x <= HX_A + 0.01:
        xs.append(x)
        x += step
    xs = sorted(set([round(v, 2) for v in xs] + [-HX_T, HX_T, -HX_S, HX_S]))
    mem = []

    def add(o, xm):
        mem.append((o, xm))

    for sy in (-HY, HY):
        for i in range(len(xs) - 1):
            a, b = xs[i], xs[i + 1]
            add(seg((ox + a, sy, h_top(a)), (ox + b, sy, h_top(b)), 0.55, HSTEEL, verts=6), (a + b) / 2)
            add(seg((ox + a, sy, HDZ), (ox + b, sy, HDZ), 0.5, HSTEEL, verts=6), (a + b) / 2)
            add(seg((ox + a, sy, HDZ), (ox + a, sy, h_top(a)), 0.28, HSTEEL, verts=6), a)
            if (a < 0) == (i % 2 == 0):
                add(seg((ox + a, sy, HDZ), (ox + b, sy, h_top(b)), 0.24, HSTEEL, verts=6), (a + b) / 2)
            else:
                add(seg((ox + a, sy, h_top(a)), (ox + b, sy, HDZ), 0.24, HSTEEL, verts=6), (a + b) / 2)
        add(seg((ox + xs[-1], sy, HDZ), (ox + xs[-1], sy, h_top(xs[-1])), 0.28, HSTEEL, verts=6), xs[-1])
    for xx in xs[::2]:
        add(seg((ox + xx, -HY, h_top(xx)), (ox + xx, HY, h_top(xx)), 0.2, HSTEELD, verts=6), xx)
    for i in range(0, len(xs) - 2, 2):
        a, b = xs[i], xs[i + 2]
        add(seg((ox + a, -HY, h_top(a)), (ox + b, HY, h_top(b)), 0.12, HSTEELD, verts=6), (a + b) / 2)
    # towers: heavy legs down to the piers and cross bracing
    for tx in (-HX_T, HX_T):
        for sy in (-HY, HY):
            add(seg((ox + tx, sy, -1.0), (ox + tx, sy, 31.0), 0.9, HSTEEL, verts=8), tx)
        for z in (12, 20, 27, 31):
            add(seg((ox + tx, -HY, z), (ox + tx, HY, z), 0.35, HSTEELD, verts=6), tx)
        for z0, z1 in ((12, 20), (20, 27)):
            add(seg((ox + tx, -HY, z0), (ox + tx, HY, z1), 0.2, HSTEELD, verts=6), tx)
            add(seg((ox + tx, HY, z0), (ox + tx, -HY, z1), 0.2, HSTEELD, verts=6), tx)
        box((12, 15, 6), (ox + tx, 0, -1.0), CONCR, bevel=0.3)
    dk = [box((2 * HX_A + 30, 8.6, 0.5), (ox, 0, HDZ - 0.1), ROAD)]
    for sy in (-1, 1):
        dk.append(box((2 * HX_A + 30, 1.8, 0.3), (ox, sy * (HY + 1.2), HDZ - 0.05), CONCR))
        dk.append(box((2 * HX_A + 30, 0.08, 0.9), (ox, sy * (HY + 2.1), HDZ + 0.45), HSTEELD))
    for o in dk:
        mem.append((o, 0.0))
    if grow:
        f0, f1 = grow
        for o, xm in mem:
            a = abs(xm)
            if abs(a - HX_T) < 0.5:
                d = 0.0
            elif a > HX_T:
                d = (a - HX_T) / (HX_A - HX_T) * 0.45
            elif a > HX_S:
                d = (HX_T - a) / (HX_T - HX_S) * 0.8
            else:
                d = 0.82 + (HX_S - a) / HX_S * 0.18
            pop_in(o, int(f0 + d * (f1 - f0)), 6)
    return mem


def kolkata(ox=0.0, seed=3):
    sea_world(ox, size=900)
    for sx in (-1, 1):
        box((300, 500, 4.0), (ox + sx * (88 + 150), 0, 1.5), BANKH)
    rnd = random.Random(seed)
    for sx in (-1, 1):
        for i in range(40):
            x = ox + sx * rnd.uniform(110, 260)
            y = rnd.choice((-1, 1)) * rnd.uniform(16, 120)
            w, d, h = rnd.uniform(8, 16), rnd.uniform(8, 16), rnd.uniform(8, 30)
            if abs(x - (ox - 125)) < 28 and abs(y + 42) < 28:
                continue
            box((w, d, h), (x, y, 3.5 + h / 2), BLDG[i % 4], bevel=0.2)
    for i in range(8):
        boat((ox + rnd.uniform(-70, 70), rnd.choice((-1, 1)) * rnd.uniform(20, 90), 0.1), HULLH, rotz=rnd.uniform(-0.4, 0.4) + math.pi / 2, s=2.2, mast=False)


def taxi_jam(ox, x0, x1, f_move=None, seed=1):
    rnd = random.Random(seed)
    for lane in (-3.1, -1.0, 1.0, 3.1):
        x = x0
        while x < x1:
            k = rnd.random()
            if k < 0.15:
                o = auto_rick((ox + x, lane, HDZ + 0.15), rotz=0.0 if lane < 0 else math.pi)
            elif k < 0.25:
                o = box((5.0, 1.7, 2.2), (ox + x, lane, HDZ + 1.25), BUSH, bevel=0.2)
                x += 2.5
            else:
                o = car((ox + x, lane, HDZ + 0.15), YTAXI if k < 0.8 else CARS[rnd.randint(0, 2)], rotz=0.0 if lane < 0 else math.pi)
            if f_move:
                dx = (1 if lane < 0 else -1) * rnd.uniform(1.0, 3.0)
                key(o, "location", 1, tuple(o.location))
                key(o, "location", f_move, (o.location[0] + dx, o.location[1], o.location[2]))
            x += rnd.uniform(3.2, 4.2)


def pontoon_bridge(ox, n=18, f_open=None, f_storm=None):
    box((40, 300, 4.0), (ox - 60, 0, 1.5), BANKH)
    box((40, 300, 4.0), (ox + 60, 0, 1.5), BANKH)
    box((900, 900, 0.05), (ox, 0, 0.0), SEA)
    groups = []
    rnd = random.Random(4)
    for i in range(n):
        x = ox - 38 + i * 4.5
        P = empty((x, 0, 0))
        box((3.2, 7.0, 1.4), (0, 0, 0.4), HULLH, bevel=0.4).parent = P
        box((4.6, 5.0, 0.25), (0, 0, 1.25), PLANK, bevel=0.03).parent = P
        for sy in (-2.4, 2.4):
            box((4.6, 0.1, 0.6), (0, sy, 1.6), PLANK).parent = P
        groups.append(P)
        if f_storm:
            sway(P, f_storm, N, 3, 9, period=18 + i % 5, base=0)
            key(P, "location", f_storm, (x, 0, 0))
            key(P, "location", N, (x + rnd.uniform(-1.5, 1.5), rnd.uniform(-5, 5), 0))
            key(P, "rotation_euler", f_storm, (0, 0, 0))
    if f_open:
        mid = groups[n // 2 - 1: n // 2 + 1]
        piv = empty((ox - 38 + (n // 2 - 1) * 4.5 - 2.3, 2.5, 0))
        for P in mid:
            l = P.location.copy()
            P.parent = piv
            P.location = (l[0] - piv.location[0], l[1] - piv.location[1], 0)
        key(piv, "rotation_euler", f_open[0], (0, 0, 0))
        key(piv, "rotation_euler", f_open[1], (0, 0, math.radians(-80)))
    return groups


def man(loc, lean=0.0, shirt=None, mirror=False, arms_fwd=True):
    E = empty(loc)
    E.rotation_euler = (0, math.radians(lean), 0)
    if mirror:
        E.scale = (-1, 1, 1)
    sh = shirt or SHIRTS_H[1]
    pants = mat("pants_h", "#3A3E4A", rough=0.8)
    parts = [seg((0, -0.12, 0), (0, -0.12, 0.85), 0.08, pants), seg((0, 0.12, 0), (0, 0.12, 0.85), 0.08, pants),
             cyl(0.2, 0.62, (0, 0, 1.15), sh, verts=16), ball(0.13, (0, 0, 1.62), SKIN, seg=16)]
    th = math.radians(lean)
    d = (math.cos(th), 0, math.sin(th)) if arms_fwd else (0, 0, -1)
    for sy in (-0.24, 0.24):
        p0 = (0, sy, 1.4)
        p1 = (d[0] * 0.75, sy * 0.4, 1.4 + d[2] * 0.75)
        parts.append(seg(p0, p1, 0.06, sh))
        parts.append(ball(0.07, p1, SKIN, seg=10))
    for p in parts:
        p.parent = E
    return E


def shot_hook():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    kolkata()
    howrah()
    taxi_jam(0, -125, 60, f_move=52)
    PX = 1000.0
    pontoon_bridge(PX)
    for k in range(6):
        man((PX - 30 + k * 4.0, (k % 2) * 1.6 - 0.8, 1.5), shirt=SHIRTS_H[k % 4], arms_fwd=False)
    cams = cuts([(1, (-70, -3.0, 5.6), (-40, -1.5, 6.5), 22, (-68, -3.0, 5.6), (-40, -1.5, 6.6)),
                 (53, (-125, -42, 9), (-80, 0, 19), 22, (-121, -40, 9), (-78, 0, 19)),
                 (142, (PX - 22, -22, 6), (PX - 4, 0, 1), 26, (PX - 19, -20, 5.5), (PX - 2, 0, 1))])
    label(cams, "KOLKATA", 16, 52)
    label(cams, "1 LAKH A DAY", 60, 141)
    label(cams, "FLOATING", 214, N)


def shot_pontoon():
    sky_day(1.0, top="#4F86C0", bottom="#E4EEF4")
    PX = 0.0
    pontoon_bridge(PX, f_open=(12, 40), f_storm=114)
    S = ship((PX, -60, 0.2), rotz=math.pi / 2, s=1.6)
    key(S, "location", 1, (PX, -70, 0.2))
    key(S, "location", 26, (PX, -40, 0.2))
    key(S, "location", 70, (PX, 20, 0.2))
    rnd = random.Random(3)
    for k in range(10):
        o = car((PX - 44 - k * 3.6, -1.2 + (k % 2) * 2.4, 3.55), CARS[k % 3] if k % 3 else YTAXI, rotz=0.0, s=1.0)
    for k in range(8):
        man((PX - 44 - rnd.uniform(0, 30), rnd.uniform(-6, -3), 3.5), shirt=SHIRTS_H[k % 4], arms_fwd=False)
    w = bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"]
    s = sun_obj()
    for ff, val, se in ((113, 1.0, 3.8), (114, 0.22, 0.8)):
        w.default_value = val
        w.keyframe_insert("default_value", frame=ff)
        s.data.energy = se
        s.data.keyframe_insert("energy", frame=ff)
    for i in range(24):
        rx, ry = rnd.uniform(-20, 20), rnd.uniform(-14, 8)
        stream([(rx, ry, 20), (rx - 3, ry, 0)], 4, RAINH, t0=114 + i % 6, every=6, travel=12, r=0.07)
    cams = cuts([(1, (PX + 22, -48, 16), (PX, 0, 1), 26, (PX + 18, -44, 15), (PX, 0, 1)),
                 (66, (PX - 38, -8, 5.0), (PX - 50, 0, 4.2), 26, (PX - 39, -7.5, 4.9), (PX - 50, 0, 4.2)),
                 (114, (PX + 10, -36, 10), (PX, 0, 1), 24, (PX + 8, -33, 9), (PX, 0, 1))])
    label(cams, "SWINGS OPEN", 19, 65)
    label(cams, "HOURS STUCK", 80, 113, bad=True)
    label(cams, "STORMS", 121, N, bad=True)


def shot_cantilever():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    kolkata()
    howrah(grow=(61, 180))
    S = ship((4, -60, 0.15), rotz=math.pi / 2, s=0.8)
    key(S, "location", 1, (4, -40, 0.15))
    key(S, "location", 186, (4, 40, 0.15))
    AX = 2000.0
    box((60, 60, 0.1), (AX, 0, -0.05), BANKH)
    th = 35.0
    xa = AX - 1.58
    box((6.6, 3.0, 4.0), (AX - 4.86, 0, 2.0), CONCR, bevel=0.05)
    box((6.6, 3.0, 4.0), (AX + 4.86, 0, 2.0), CONCR, bevel=0.05)
    man((xa, 0, 4.0), lean=th, shirt=SHIRTS_H[1])
    man((2 * AX - xa, 0, 4.0), lean=-th, shirt=SHIRTS_H[2], mirror=True)
    s, c = math.sin(math.radians(th)), math.cos(math.radians(th))
    for sx in (-1, 1):
        wx = AX + sx * 7.4
        box((1.0, 1.0, 1.0), (wx, 0, 4.5), WEIGHT, bevel=0.05)
        seg((AX + sx * (1.58 - 0.9 * s), 0, 4.0 + 0.9 * c), (wx, 0, 4.9), 0.03, mat("rope_h", "#C9A45A", rough=0.9))
    for sx in (-1, 1):
        a = push_arrow((AX + sx * 3.2, -0.8, 5.6), L=0.9, m=ARROWM)
        a.scale = (0.25, 0.25, 0.25)
        a.rotation_euler = (0, 0, 0 if sx < 0 else math.pi)
        pop_in(a, 280, 8)
    dim = curve_tube([(-HX_T, -HY - 1, 34), (HX_T, -HY - 1, 34)], 0.35, DIMH)
    pop_in(dim, 357, 10)
    for sx in (-1, 1):
        t = cyl(0.3, 4.0, (sx * HX_T, -HY - 1, 34), DIMH, verts=8)
        pop_in(t, 357, 10)
    cams = cuts([(1, (-20, -45, 3), (2, -20, 4), 20, (-18, -43, 3), (2, -10, 5)),
                 (61, (-55, -75, 12), (-68, 0, 16), 20, (-52, -72, 12), (-66, 0, 16)),
                 (125, (-24, -26, 1.2), (-60, 0, 10), 22, (-20, -24, 1.2), (-60, 0, 10)),
                 (187, (AX + 1.8, -7.5, 5.8), (AX, 0, 4.7), 30, (AX + 1.3, -7.0, 5.6), (AX, 0, 4.7)),
                 (333, (0, -180, 18), (0, 0, 18), 18, (0, -172, 18), (0, 0, 18))])
    label(cams, "CLEAR RIVER", 28, 60)
    label(cams, "CANTILEVER", 100, 124)
    label(cams, "NO PIERS", 140, 186)
    label(cams, "LEANING OUT", 215, 270)
    label(cams, "HOLDING HANDS", 271, 332)
    label(cams, "457 METRES", 366, N)


def shot_caisson():
    sky_day(1.0)
    C0 = 0.0
    TX = -40.0
    # soil section, front face at y=0, slot for the caisson
    for (x0, x1) in ((-80, C0 - 5), (C0 + 5, 40)):
        w, cx = x1 - x0, (x0 + x1) / 2
        box((w, 40, 12.4), (cx, 20, -6.2), MUDH)
        box((w, 40, 8), (cx, 20, -16.4), CLAYH)
        box((w, 40, 0.3), (cx, 20, 0.0), TOPSOIL)
    box((10, 35, 12.4), (C0, 22.5, -6.2), MUDH)
    box((10, 35, 8), (C0, 22.5, -16.4), CLAYH)
    box((10, 5, 8), (C0, 2.5, -16.4), CLAYH)
    Fm = empty((C0, 2.5, -12.4))
    box((10, 5, 12.4), (0, 0, 6.2), MUDH).parent = Fm
    key(Fm, "scale", 1, (1, 1, 1))
    key(Fm, "scale", 72, (1, 1, 1))
    key(Fm, "scale", 225, (1, 1, 0.001))
    # failure: a tower leg on soft mud sinks and tilts
    T = empty((TX, 6, 0))
    box((3, 3, 0.6), (0, 0, 0.3), CONCR, bevel=0.05).parent = T
    for sy in (-0.8, 0.8):
        seg((0, sy, 0.6), (0, sy, 18), 0.4, HSTEEL, verts=6).parent = T
    for z in (5, 10, 15):
        seg((0, -0.8, z), (0, 0.8, z + 4), 0.15, HSTEELD).parent = T
    key(T, "location", 18, (TX, 6, 0))
    key(T, "location", 62, (TX, 6, -2.6))
    key(T, "rotation_euler", 18, (0, 0, 0))
    key(T, "rotation_euler", 62, (0, math.radians(-12), 0))
    puffs(lambda f: (TX, 4.2, 0.2), 24, 62, every=2, m=MUDH, r=(0.2, 0.4), drift=(0, -1.5, 0.8), spread=1.2, life=22, seed=3)
    # caisson: hollow concrete box with dredging wells, front half cut away
    K = empty((C0, 0, 0))
    outer = box((10, 10, 14), (C0, 0, 7), CAISS, bevel=0.05)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            cc = cyl(1.15, 16, (C0 + i * 3.1, j * 3.1, 7), verts=24)
            cut(outer, cc)
            cc.parent = K
    cb = box((12, 6, 16), (C0, -3.0, 7))
    cut(outer, cb)
    cb.parent = K
    outer.parent = K
    edge = box((10.2, 5.0, 0.6), (C0, 2.5, 0.3), STEELB)
    ce = box((9.0, 4.2, 1.0), (C0, 2.6, 0.3))
    cut(edge, ce)
    ce.parent = K
    edge.parent = K
    key(K, "location", 1, (C0, 0, 0))
    key(K, "location", 72, (C0, 0, 0))
    key(K, "location", 225, (C0, 0, -12.4))
    for i in (-1, 1):
        stream([(C0 + i * 3.1, 1.0, -6), (C0 + i * 3.1, 1.0, 4), (C0 + i * 3.1 + 2, 1.0, 6)], 6, MUDH, t0=80, every=4, travel=30, r=0.35, t1=225)
    for k in range(4):
        man((C0 + 6 + k * 1.2, 3 + k % 2, 0.15), shirt=SHIRTS_H[k % 4], arms_fwd=False)
    dim = empty((C0 + 6.5, -0.6, 0))
    cyl(0.12, 12.4, (0, 0, -6.2), DIMH, verts=8).parent = dim
    key(dim, "scale", 1, (1, 1, 0.001))
    key(dim, "scale", 158, (1, 1, 0.001))
    key(dim, "scale", 185, (1, 1, 1))
    cams = cuts([(1, (TX + 9, -26, 6), (TX, 3, 4), 28, (TX + 8, -24, 5), (TX, 3, 3)),
                 (71, (C0 + 5, -32, 0), (C0, 0, -4), 24, (C0 + 4, -30, -2), (C0, 0, -6)),
                 (193, (C0 + 4, -20, -11), (C0, 2, -12.5), 28, (C0 + 3.5, -18, -11), (C0, 2, -12.5))])
    label(cams, "SOFT MUD", 42, 70, bad=True)
    label(cams, "CAISSON", 124, 157)
    label(cams, "31 METRES", 158, 192)
    label(cams, "HARD CLAY", 228, N)


def i_beam(loc, L, m=HSTEEL, rotz=0.0):
    E = empty(loc)
    E.rotation_euler = (0, 0, rotz)
    for dz in (-0.25, 0.25):
        box((L, 0.5, 0.06), (0, 0, dz), m).parent = E
    box((L, 0.06, 0.5), (0, 0, 0), m).parent = E
    return E


def shot_rivets():
    sky_day(1.0)
    kroom(0.0, top=mat("yard_h", "#6E6A64", rough=0.9))
    rnd = random.Random(2)
    k = 0
    for row in range(3):
        for c in range(4):
            B = i_beam((-1.5 + c * 1.0, 0.0, 0.3 + row * 0.56), 5.0, rotz=math.radians(90))
            if k < 10:
                f = 30 + k * 4
                key(B, "location", f, tuple(B.location))
                key(B, "location", f + 10, (B.location[0] + rnd.uniform(-3, 3), B.location[1] + 8, B.location[2] + 6))
                key(B, "scale", f + 9, (1, 1, 1))
                key(B, "scale", f + 10, (0, 0, 0))
            k += 1
    # steel mill: ladle pouring molten steel
    MX = 30.0
    kroom(MX, top=mat("millfl_h", "#3A3634", rough=0.9))
    L = empty((MX - 1.2, 0, 2.6))
    lad = cyl(1.0, 1.4, (0, 0, 0), LADLE, verts=32)
    cl = cyl(0.85, 1.4, (0, 0, 0.2), verts=32)
    cut(lad, cl)
    lad.parent = L
    cl.parent = L
    lad.location = (0, 0, 0)
    cl.location = (0, 0, 0.2)
    ball(0.8, (0, 0, 0.2), MOLTEN, seg=16, squash=0.2).parent = L
    key(L, "rotation_euler", 77, (0, math.radians(20), 0))
    key(L, "rotation_euler", 95, (0, math.radians(55), 0))
    jet = curve_tube([(MX - 0.4, 0, 2.9), (MX + 0.2, 0, 2.2), (MX + 0.4, 0, 0.6)], 0.14, MOLTEN)
    pop_in(jet, 92, 4)
    box((2.0, 1.4, 0.6), (MX + 0.5, 0, 0.3), LADLE)
    box((1.8, 1.2, 0.05), (MX + 0.5, 0, 0.61), MOLTEN)
    puffs(lambda f: (MX + 0.4, 0, 0.7), 95, 148, every=1, m=SPARKR, r=(0.03, 0.06), drift=(0, -1.2, 1.5), spread=1.2, life=14, seed=5)
    # macro rivet
    RX = 60.0
    kroom(RX, top=TABLE)
    box((1.6, 1.0, 0.15), (RX - 0.3, 0, 1.0), HSTEEL, bevel=0.01)
    box((1.6, 1.0, 0.15), (RX + 0.3, 0, 1.15), HSTEEL, bevel=0.01)
    R = empty((RX, 0, 1.6))
    sh = cyl(0.09, 0.5, (0, 0, -0.25), HOTRIV, verts=16)
    hd = ball(0.15, (0, 0, 0.0), HOTRIV, seg=16, squash=0.5)
    sh.parent = R
    hd.parent = R
    key(R, "location", 149, (RX, 0, 2.6))
    key(R, "location", 165, (RX, 0, 1.33))
    tail = empty((RX, 0, 0.9))
    ball(0.15, (0, 0, 0), HOTRIV, seg=16, squash=0.5).parent = tail
    key(tail, "scale", 1, (0.5, 0.5, 1.0))
    key(tail, "scale", 180, (0.5, 0.5, 1.0))
    key(tail, "scale", 186, (1, 1, 0.8))
    Hm = empty((RX, 0, 0))
    box((0.35, 0.35, 0.3), (0, 0, 0.5), WEIGHT, bevel=0.02).parent = Hm
    cyl(0.04, 1.2, (0.7, 0, 0.5), mat("handle_h", "#8A6A44"), rot=(0, math.radians(90), 0), verts=8).parent = Hm
    for f, z in ((166, 2.5), (176, 1.4), (180, 0.17), (186, 1.0), (192, 0.25), (206, 1.4)):
        key(Hm, "location", f, (RX, 0, z))
    puffs(lambda f: (RX, 0, 0.75), 180, 196, every=1, m=SPARKR, r=(0.02, 0.04), drift=(0, -0.6, -0.1), spread=0.6, life=10, seed=8)
    # gusset plate full of rivets
    GX = 90.0
    kroom(GX, wall=HSTEELD)
    box((3.4, 0.2, 3.4), (GX, 0, 2.0), HSTEEL, bevel=0.03)
    for sx in (-1, 1):
        box((0.6, 0.6, 5), (GX + sx * 1.0, 0.4, 2.0), HSTEEL, bevel=0.02, rot=(0, math.radians(sx * 30), 0))
    for i in range(7):
        for j in range(7):
            b = ball(0.13, (GX - 1.35 + i * 0.45, -0.1, 0.65 + j * 0.45), HSTEEL, seg=12, squash=0.6)
            b.rotation_euler = (math.radians(90), 0, 0)
    FX = 800.0
    kolkata(FX)
    howrah(FX)
    taxi_jam(FX, -110, 110, seed=4)
    cams = cuts([(1, (2.5, -6.5, 3.2), (0, 0.5, 1.0), 26, (2.2, -6.0, 3.0), (0, 0.5, 1.0)),
                 (77, (MX + 1.5, -5.6, 2.4), (MX, 0, 1.4), 26, (MX + 1.2, -5.2, 2.3), (MX, 0, 1.4)),
                 (149, (RX + 0.8, -3.0, 1.6), (RX, 0, 1.1), 32, (RX + 0.7, -2.8, 1.5), (RX, 0, 1.1)),
                 (207, (GX - 1.2, -4.0, 2.2), (GX - 0.4, 0, 2.0), 30, (GX + 1.0, -3.8, 2.2), (GX + 0.4, 0, 2.0)),
                 (281, (FX - 125, -42, 9), (FX - 80, 0, 19), 22, (FX - 121, -40, 9), (FX - 78, 0, 19))])
    label(cams, "SCARCE", 56, 76, bad=True)
    label(cams, "TATA STEEL", 83, 114)
    label(cams, "23,000 TONNES", 115, 148)
    label(cams, "HOT RIVETS", 173, 206)
    label(cams, "NO NUT OR BOLT", 233, 280)


# ================================================================ STEAM ENGINES
KETTLE = mat("kettle_s", "#B8BEC4", rough=0.2, metal=0.9)
BRONZE = mat("bronze_s", "#A8743A", rough=0.35, metal=0.85, noise=("#8A5A2A", 20))
STONEW = mat("stonew_s", "#9A8E7A", rough=0.9, noise=("#857A66", 10))
MINER = mat("mine_s", "#3E3226", rough=0.95, noise=("#2E241A", 8))
COALS = mat("coal_s", "#1A1918", rough=0.5, spec=0.6)
MUDW_S = mat("mudw_s", "#5A6A5A", rough=0.15, alpha=0.85)
BEAMW = mat("beamw_s", "#7A5532", rough=0.8, noise=("#64442A", 18))
CYLH = mat("cylh_s", "#FF7A3A", emit=1.6, rough=0.4, metal=0.5)
CYLC = mat("cylc_s", "#4F84B8", emit=0.6, rough=0.4, metal=0.5)
CYLG = mat("cylg_s", "#B87333", rough=0.3, metal=0.9, alpha=0.35)
CYLG.shadow_method = "NONE"
SPRAY = mat("spray_s", "#6FC3FF", emit=1.5, alpha=0.8)
STEAMS = mat("steams_s", "#F2F4F6", rough=1.0, alpha=0.75)
STEAMS.shadow_method = "NONE"
CASE = mat("case_s", "#6E767E", rough=0.4, metal=0.7)
BLADE = mat("blade_s", "#C9CED4", rough=0.25, metal=0.9)
TOWERS = mat("tower_s", "#C9C4BA", rough=0.85, noise=("#B4AFA4", 14))
PHONE = mat("phone_s", "#1A1C20", rough=0.3, metal=0.4)
SCREEN = mat("screen_s", "#2A3A4A", emit=0.6)
BATT = mat("batt_s", "#3FD46A", emit=3.0)
WIRE = mat("wire_s", "#E8E8E8", rough=0.5)


def kettle(loc):
    x, y, z = loc
    cyl(0.36, 0.42, (x, y, z + 0.21), KETTLE, verts=48, r2=0.3)
    ball(0.3, (x, y, z + 0.42), KETTLE, seg=32, squash=0.35)
    seg((x + 0.3, y, z + 0.15), (x + 0.6, y, z + 0.5), 0.05, KETTLE, verts=12)
    curve_tube([(x - 0.22, y, z + 0.5), (x, y, z + 0.78), (x + 0.22, y, z + 0.5)], 0.03, BLACKC)
    L = empty((x, y, z + 0.52))
    cyl(0.16, 0.04, (0, 0, 0), KETTLE, verts=32).parent = L
    ball(0.04, (0, 0, 0.05), BLACKC, seg=12).parent = L
    return L, (x + 0.6, y, z + 0.5)


def rattle(L, f0, f1, base_z):
    rnd = random.Random(7)
    f = f0
    while f < f1:
        key(L, "location", f, (L.location[0], L.location[1], base_z + rnd.uniform(0.02, 0.06)))
        key(L, "rotation_euler", f, (rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), 0))
        key(L, "location", f + 2, (L.location[0], L.location[1], base_z))
        key(L, "rotation_euler", f + 2, (0, 0, 0))
        f += 4


def fire(loc, f0=1, n=6, s=1.0):
    x, y, z = loc
    for i in range(n):
        a = i * math.tau / n
        F = empty((x + 0.25 * s * math.cos(a), y + 0.25 * s * math.sin(a), z))
        flame(F, 0.0, r=0.18 * s, L=0.7 * s, f0=f0, down=False)
    for i in range(8):
        a = i * math.tau / 8
        ball(0.12 * s, (x + 0.4 * s * math.cos(a), y + 0.4 * s * math.sin(a), z + 0.05), EMBER, seg=8, squash=0.6)


def shot_hook():
    sky_day(1.0)
    kitchen(0.0)
    bz = stove(0.0, 0.0, f0=1)
    L, sp = kettle(bz)
    rattle(L, 30, N, bz[2] + 0.52)
    puffs(lambda f: sp, 20, N, every=2, m=STEAMS, r=(0.025, 0.05), drift=(0.5, 0, 0.9), spread=0.15, life=30, seed=1)
    puffs(lambda f: (bz[0], bz[1], bz[2] + 0.55), 80, 116, every=1, m=STEAMS, r=(0.015, 0.03), drift=(0, -0.3, 0.5), spread=0.25, life=18, seed=2)
    AX = 30.0
    box((20, 20, 0.1), (AX, 0, -0.05), mat("dirt_s", "#8A7458", rough=0.95, noise=("#76624A", 8)))
    for k in range(5):
        seg((AX - 0.5 + k * 0.25, -0.3, 0.05), (AX - 0.4 + k * 0.2, 0.3, 0.1), 0.06, WOODP)
    fire((AX, 0, 0.1), s=1.2)
    open_pot((AX, 0, 0.55), r=0.55, h=0.6, m=mat("terra_s", "#A8583A", rough=0.8))
    puffs(lambda f: (AX, 0, 1.2), 117, N, every=2, m=STEAMS, r=(0.1, 0.2), drift=(0, 0, 1.4), spread=0.4, life=36, seed=3)
    man((AX + 1.6, 0.8, 0.0), shirt=mat("robe_s", "#C9B48A", rough=0.9), arms_fwd=False).rotation_euler = (0, 0, math.pi)
    cams = cuts([(1, (1.3, -2.0, 1.3), (0.05, 0, 0.6), 30, (1.15, -1.8, 1.2), (0.05, 0, 0.6)),
                 (80, (-0.25, -0.75, 0.95), (-0.4, 0, 0.72), 34, (-0.22, -0.7, 0.95), (-0.4, 0, 0.75)),
                 (117, (AX + 2.2, -4.2, 2.0), (AX + 0.3, 0, 1.0), 28, (AX + 2.0, -3.8, 1.9), (AX + 0.3, 0, 1.0))])
    label(cams, "RATTLE", 36, 79)
    label(cams, "STEAM PUSH", 87, 116)
    label(cams, "NO USE", 184, N, bad=True)


def aeolipile(loc):
    x, y, z = loc
    cyl(0.55, 0.6, (x, y, z + 0.3), BRONZE, verts=40)
    ball(0.55, (x, y, z + 0.6), BRONZE, seg=32, squash=0.4)
    for sx in (-1, 1):
        seg((x + sx * 0.3, y, z + 0.7), (x + sx * 0.3, y, z + 1.5), 0.04, BRONZE)
        seg((x + sx * 0.3, y, z + 1.5), (x + sx * 0.5, y, z + 1.5), 0.04, BRONZE)
    S = empty((x, y, z + 1.5))
    ball(0.38, (0, 0, 0), BRONZE, seg=32).parent = S
    for sx in (-1, 1):
        cyl(0.05, 0.25, (sx * 0.5 * 0.0, 0, 0), BRONZE).parent = S
    noz = []
    for sz in (-1, 1):
        a = seg((0, 0, sz * 0.36), (0, 0, sz * 0.62), 0.04, BRONZE)
        a.parent = S
        b = seg((0, 0, sz * 0.62), (0, sz * 0.22, sz * 0.62), 0.04, BRONZE)
        b.parent = S
        noz.append(sz)
    cyl(0.04, 1.1, (0, 0, 0), BRONZE, rot=(0, math.radians(90), 0), verts=10).parent = S
    return S


def shot_hero():
    sky_day(0.8, top="#6E86A0", bottom="#E8D8C0")
    box((30, 30, 0.1), (0, 0, -0.05), STONEW)
    box((30, 0.6, 8), (0, 5, 4), STONEW)
    for k in range(4):
        cyl(0.35, 6, (-6 + k * 4, 4.2, 3), mat("marble_s", "#E8E0D0", rough=0.6), verts=24)
    box((1.6, 1.6, 0.5), (0, 0, 0.25), STONEW, bevel=0.03)
    fire((0, 0, 0.5), s=0.9)
    S = aeolipile((0, 0, 0.7))
    key(S, "rotation_euler", 1, (0, 0, 0))
    key(S, "rotation_euler", 200, (60, 0, 0))
    key(S, "rotation_euler", 236, (62, 0, 0))
    cx, cz = 0.0, 2.2

    def nz_pos(f, sz):
        a = 60 * min(f, 200) / 200.0 if f <= 200 else 60 + 2 * min(1, (f - 200) / 36.0)
        yy, zz = sz * 0.22, sz * 0.62
        ca, sa = math.cos(a), math.sin(a)
        return (cx, yy * ca - zz * sa, cz + yy * sa + zz * ca)

    for sz in (-1, 1):
        puffs(lambda f, sz=sz: nz_pos(f, sz), 1, 206, every=1, m=STEAMS, r=(0.015, 0.035), drift=(0, 0, 0.4), spread=0.25, life=14, seed=4 + sz)
    stone = box((0.4, 0.4, 0.3), (1.6, 0, 0.15), STONEW, bevel=0.05)
    rope = seg((0.55, 0, 2.2), (1.6, 0, 0.3), 0.015, mat("rope_s", "#C9A45A", rough=0.9))
    pop_in(rope, 165, 6)
    pop_in(stone, 165, 6)
    cams = cuts([(1, (2.6, -5.0, 2.4), (0, 0, 1.7), 28, (2.3, -4.6, 2.3), (0, 0, 1.7)),
                 (101, (0.9, -1.9, 2.5), (0, 0, 2.2), 32, (0.8, -1.7, 2.5), (0, 0, 2.2)),
                 (160, (2.4, -3.8, 1.6), (0.8, 0, 1.3), 28, (2.2, -3.5, 1.5), (0.8, 0, 1.3))])
    label(cams, "HERO'S BALL", 47, 100)
    label(cams, "STEAM JETS", 125, 159)
    label(cams, "JUST A TOY", 194, N, bad=True)


def cylinder_cut(loc, piston_keys=None, hot=None):
    """Cutaway engine cylinder (back half), piston keyed by [(f, z)]."""
    x, y, z = loc
    c = cyl(0.62, 2.2, (x, y, z + 1.1), CYLG, verts=40)
    cyl(0.66, 0.08, (x, y, z), IRONC, verts=40)
    P = empty((x, y, z))
    cyl(0.58, 0.25, (0, 0, 0), IRONC, verts=40).parent = P
    seg((0, 0, 0.1), (0, 0, 2.2), 0.06, IRONC).parent = P
    if piston_keys:
        for f, pz in piston_keys:
            key(P, "location", f, (x, y, z + pz))
    return P


def steam_fill(c, r, h, f0, f1, f_gone, n=40, seed=0):
    x, y, z = c
    rnd = random.Random(seed)
    for i in range(n):
        b = ball(rnd.uniform(0.08, 0.14), (x + rnd.uniform(-r, r) * 0.8, y + rnd.uniform(-r, r) * 0.5, z + rnd.uniform(0.1, h)), STEAMS, seg=8)
        fi = f0 + int((f1 - f0) * i / n)
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", fi, (0, 0, 0))
        key(b, "scale", fi + 4, (1, 1, 1))
        key(b, "scale", f_gone + rnd.randint(0, 12), (1, 1, 1))
        key(b, "scale", f_gone + 16, (0, 0, 0))


def shot_newcomen():
    sky_day(1.0, top="#6E8AA8", bottom="#DCE0E4")
    # flooding coal mine section
    box((30, 8, 12), (0, 6.5, -2), MINER)
    box((30, 3.5, 3), (0, 0.75, 3.1), MINER)
    box((30, 3.5, 6), (0, 0.75, -4.6), MINER)
    for k in range(5):
        seg((-6 + k * 3, -0.7, -1.5), (-6 + k * 3, -0.7, 1.5), 0.12, BEAMW)
        seg((-6 + k * 3 - 0.0, -0.7, 1.5), (-6 + k * 3, 2.2, 1.5), 0.12, BEAMW)
    for k in range(6):
        ball(0.3, (-3 + k * 0.9, 1.2, -1.4), COALS, seg=8, squash=0.7)
    for k in range(3):
        point_light((-4 + k * 4, 0.5, 1.2), 30)
    W = empty((0, 0.8, -1.6))
    box((14, 3.4, 3.2), (0, 0, 1.6), MUDW_S).parent = W
    key(W, "scale", 1, (1, 1, 0.05))
    key(W, "scale", 69, (1, 1, 0.55))
    stream([(-7, 0.5, 1.6), (-6.5, 0.5, -1.0)], 8, SPRAY, t0=1, every=3, travel=10, r=0.06, t1=69)
    # engine house with rocking beam
    EX = 40.0
    box((40, 40, 0.1), (EX, 0, -0.05), mat("grass_s", "#6E8A4A", rough=0.95))
    box((3.4, 3.4, 6.5), (EX - 2.2, 1.5, 3.25), BRICKC, bevel=0.05)
    cyl(0.5, 9, (EX - 3.4, 3.0, 4.5), BRICKC, verts=16)
    box((4, 1.2, 1.4), (EX - 2.2, -0.6, 0.7), BRICKC)
    fire((EX - 2.2, -1.4, 0.2), s=0.6)
    cyl(0.9, 1.4, (EX - 2.2, -0.6, 2.0), COPPER, verts=32)
    cyl(0.55, 2.2, (EX - 2.2, -0.6, 3.8), IRONC, verts=32)
    B = empty((EX, -0.6, 7.0))
    box((7.0, 0.5, 0.6), (0, 0, 0), BEAMW, bevel=0.04).parent = B
    seg((-3.3, 0, 0), (-3.3, 0, -2.0), 0.05, IRONC).parent = B
    seg((3.3, 0, 0), (3.3, 0, -7.2), 0.06, IRONC).parent = B
    box((0.6, 0.6, 7.0), (EX, -0.6, 3.5), BRICKC)
    f = 1
    k = 0
    while f < N:
        key(B, "rotation_euler", f, (0, math.radians(8 if k % 2 else -8), 0))
        f += 30
        k += 1
    box((1.2, 1.2, 0.8), (EX + 3.3, -0.6, 0.4), STONEW)
    seg((EX + 3.3, -0.6, 0.6), (EX + 4.6, -0.6, 0.6), 0.15, IRONC)
    stream([(EX + 4.6, -0.6, 0.6), (EX + 5.2, -0.6, 0.0)], 10, WATERT, t0=358, every=2, travel=10, r=0.12)
    # cutaway cylinder: steam in, cold spray, air pushes piston down
    CX = 80.0
    kroom(CX)
    cylinder_cut((CX, 0, 0.2), piston_keys=[(1, 1.9), (290, 1.9), (340, 0.35)])
    steam_fill((CX, 0, 0.2), 0.55, 1.6, 187, 200, 232, seed=2)
    for i in range(6):
        a = i * math.tau / 6
        stream([(CX, 0, 0.3), (CX + 0.5 * math.cos(a), 0.5 * math.sin(a), 1.4)], 4, SPRAY, t0=210 + i, every=4, travel=10, r=0.04, t1=245)
    for sx in (-0.35, 0.35):
        A = push_arrow((CX + sx, -0.2, 3.3), L=0.5, m=ARROWM)
        A.rotation_euler = (0, math.radians(90), 0)
        A.scale = (0.3, 0.3, 0.3)
        pop_in(A, 296, 6)
        key(A, "location", 296, (CX + sx, -0.2, 3.3))
        key(A, "location", 340, (CX + sx, -0.2, 1.8))
    cams = cuts([(1, (4, -9, 1.2), (0, 0.8, -0.5), 26, (3.5, -8.4, 1.1), (0, 0.8, -0.6)),
                 (70, (EX + 9, -16, 5), (EX, 0, 3.8), 26, (EX + 8, -14.5, 4.8), (EX, 0, 3.8)),
                 (187, (CX + 0.9, -4.6, 1.6), (CX, 0, 1.1), 30, (CX + 0.8, -4.3, 1.5), (CX, 0, 1.1)),
                 (251, (CX - 0.9, -4.4, 2.2), (CX, 0, 1.3), 30, (CX - 0.8, -4.1, 2.1), (CX, 0, 1.3)),
                 (358, (EX + 9, -13, 3), (EX + 3, 0, 2.0), 26, (EX + 8, -12, 3), (EX + 3, 0, 2.0))])
    label(cams, "FLOODING", 41, 69, bad=True)
    label(cams, "1712", 76, 124)
    label(cams, "STEAM IN", 168, 186)
    label(cams, "COLD SPRAY", 218, 250)
    label(cams, "AIR PUSHES", 306, 357)
    label(cams, "WATER OUT", 375, N)


def coal_cone(loc, r, h, n=0):
    x, y, z = loc
    cyl(r, h, (x, y, z + h / 2), COALS, verts=24, r2=0.05)
    rnd = random.Random(int(r * 100))
    for i in range(int(40 * r)):
        a, d = rnd.uniform(0, math.tau), rnd.uniform(0, r)
        ball(rnd.uniform(0.06, 0.12), (x + d * math.cos(a), y + d * math.sin(a), z + h * (1 - d / r) * 0.95), COALS, seg=8)


def shot_watt():
    sky_day(1.0)
    kroom(0.0)
    hotc = cyl(0.64, 2.2, (0, 0, 1.3), CYLH, verts=40)
    coldc = cyl(0.64, 2.2, (0, 0, 1.3), CYLC, verts=40)
    for k, f in enumerate((1, 20, 40, 60)):
        vis(hotc, f, f + 10)
        vis(coldc, f + 10, f + 20)
    box((1.6, 1.2, 0.5), (0, 0, 0.0), BRICKC)
    fire((0, -0.7, 0.0), s=0.5)
    coal_cone((1.8, -0.4, 0.0), 0.6, 0.5)
    rnd = random.Random(3)
    for i in range(14):
        b = ball(0.08, (1.8, -0.4, 0.5), COALS, seg=8)
        f = 30 + i * 4
        key(b, "location", f, (1.8, -0.4, 0.5))
        key(b, "location", f + 10, (0.2, -0.7, 0.2))
        key(b, "scale", 1, (0, 0, 0))
        key(b, "scale", f - 1, (0, 0, 0))
        key(b, "scale", f, (1, 1, 1))
        key(b, "scale", f + 10, (0, 0, 0))
    # Watt: hot cylinder + separate condenser in cold water
    WX = 30.0
    kroom(WX)
    cyl(0.64, 2.2, (WX - 0.8, 0, 1.3), CYLH, verts=40)
    box((1.6, 1.2, 0.5), (WX - 0.8, 0, 0.0), BRICKC)
    fire((WX - 0.8, -0.7, 0.0), s=0.5)
    curve_tube([(WX - 0.8, 0, 0.3), (WX - 0.8, -0.1, 0.15), (WX + 0.4, -0.1, 0.15), (WX + 1.1, -0.1, 0.5)], 0.08, COPPER)
    box((1.3, 1.0, 1.2), (WX + 1.1, 0, 0.6), GLASST)
    box((1.25, 0.95, 1.0), (WX + 1.1, 0, 0.5), WATERT)
    box((0.5, 0.5, 0.8), (WX + 1.1, -0.1, 0.55), mat("cond_s", "#4F84B8", rough=0.3, metal=0.7))
    stream([(WX - 0.8, -0.1, 0.4), (WX + 0.4, -0.1, 0.15), (WX + 1.1, -0.1, 0.5)], 10, STEAMS, t0=120, every=3, travel=20, r=0.06)
    # comparison piles
    PX = 60.0
    kroom(PX)
    coal_cone((PX - 1.0, 0, 0.0), 1.2, 1.0)
    coal_cone((PX + 1.2, 0, 0.0), 0.6, 0.5)
    pop_in(text3d("NEWCOMEN", (PX - 1.0, -1.4, 0.05), size=0.22, m=LBAD, rot=(math.radians(60), 0, 0)), 251, 6)
    pop_in(text3d("WATT", (PX + 1.2, -1.4, 0.05), size=0.22, m=LGOOD, rot=(math.radians(60), 0, 0)), 251, 6)
    cams = cuts([(1, (2.6, -5.4, 2.4), (0.4, 0, 1.0), 26, (2.3, -5.0, 2.3), (0.4, 0, 1.0)),
                 (91, (WX + 1.6, -5.4, 2.4), (WX + 0.2, 0, 0.9), 26, (WX + 1.3, -5.0, 2.3), (WX + 0.2, 0, 0.9)),
                 (183, (WX - 0.1, -2.8, 1.8), (WX - 0.8, 0, 1.3), 30, (WX - 0.2, -2.6, 1.7), (WX - 0.8, 0, 1.3)),
                 (251, (PX + 0.4, -5.2, 2.4), (PX, 0, 0.5), 28, (PX + 0.3, -4.8, 2.2), (PX, 0, 0.5))])
    label(cams, "WASTED COAL", 61, 90, bad=True)
    label(cams, "JAMES WATT", 97, 151)
    label(cams, "SEPARATE BOX", 152, 182)
    label(cams, "STAYS HOT", 203, 250)
    label(cams, "1/4 THE COAL", 255, N)


def shot_turbine():
    sky_day(1.0)
    kroom(0.0, wall=WALLX)
    R = empty((0, 0, 1.4))
    cyl(0.12, 4.0, (0, 0, 0), BLADE, rot=(0, math.radians(90), 0), verts=16).parent = R
    for d in range(6):
        dx = -1.5 + d * 0.6
        rr = 0.5 + d * 0.08
        cyl(0.25, 0.1, (dx, 0, 0), CASE, rot=(0, math.radians(90), 0), verts=24).parent = R
        for b in range(14):
            a = b * math.tau / 14
            bl = box((0.16, 0.03, rr), (dx, (0.25 + rr / 2) * math.cos(a), (0.25 + rr / 2) * math.sin(a)), BLADE, rot=(a - math.pi / 2, 0, 0))
            bl.parent = R
    spin(R, 0, 6, 1, N)
    cs = cyl(1.4, 4.2, (0, 0.0, 1.4), CASE, rot=(0, math.radians(90), 0), verts=40)
    cb = box((5, 3, 3), (0, -1.5, 1.4))
    cut(cs, cb)
    stream([(-2.4, -0.2, 1.4), (2.4, -0.2, 1.6)], 30, STEAMS, t0=1, every=2, travel=30, r=0.07)
    # power station and power lines
    PX = 40.0
    box((200, 200, 0.1), (PX, 0, -0.05), mat("grass_t", "#7A8A5A", rough=0.95))
    for k in range(2):
        t = cyl(3.0, 9.0, (PX - 4 + k * 7, 6, 4.5), TOWERS, verts=40, r2=2.0)
        puffs((PX - 4 + k * 7, 6, 9.2), 63, 142, every=2, m=STEAMS, r=(0.8, 1.4), drift=(1.0, 0, 4), spread=1, life=40, seed=k)
    box((6, 5, 4), (PX + 8, -2, 2), CONCR, bevel=0.1)
    cyl(0.5, 12, (PX + 10, -1, 6), CONCR, verts=16)
    for i in range(4):
        x = PX + 14 + i * 8
        seg((x, -4, 0), (x, -4, 7), 0.15, CASE)
        seg((x - 1, -4, 6.5), (x + 1, -4, 6.5), 0.1, CASE)

    def line(u):
        return (PX + 14 + 24 * u, -4, 6.4 - 0.5 * math.sin(u * math.pi * 3) ** 2)
    curve_tube([line(i / 20) for i in range(21)], 0.04, WIRE)
    energy_dots(line, 80, 142, n=20)
    # phone charging
    HX = 120.0
    kroom(HX, top=TABLE)
    box((0.8, 1.6, 0.08), (HX, 0, 0.04), PHONE, bevel=0.03)
    box((0.7, 1.45, 0.01), (HX, 0, 0.085), SCREEN)
    B = empty((HX - 0.15, -0.2, 0.09))
    box((0.3, 0.6, 0.01), (0.15, 0, 0), BATT).parent = B
    key(B, "scale", 1, (0.15, 1, 1))
    key(B, "scale", 150, (0.15, 1, 1))
    key(B, "scale", 230, (1, 1, 1))
    box((0.34, 0.66, 0.008), (HX, -0.2, 0.087), mat("battframe_s", "#E8E8E8", emit=1.0))
    curve_tube([(HX, 0.8, 0.04), (HX + 0.3, 1.8, 0.02), (HX + 1.5, 3.5, 0.02), (HX + 2.0, 5.9, 0.6)], 0.025, WIRE)
    box((0.5, 0.1, 0.5), (HX + 2.0, 5.95, 0.6), mat("socket_s", "#E8E4DA", rough=0.4))
    energy_dots(lambda u: (HX + 2.0 - 1.7 * u, 5.9 - 5.0 * u, 0.6 - 0.55 * u), 150, N, n=16, seed=3)
    cams = cuts([(1, (1.8, -4.6, 2.4), (0, 0, 1.3), 26, (1.5, -4.2, 2.3), (0, 0, 1.3)),
                 (63, (PX - 10, -26, 4), (PX + 6, 2, 6), 24, (PX - 9, -24, 4), (PX + 7, 2, 6)),
                 (143, (HX + 0.6, -1.9, 1.4), (HX + 0.1, 0.2, 0.1), 30, (HX + 0.5, -1.7, 1.3), (HX + 0.1, 0.2, 0.1))])
    label(cams, "TURBINES", 41, 62)
    label(cams, "ELECTRICITY", 92, 142)
    label(cams, "FROM STEAM", 172, N)


# ================================================================ GTA 6 (generic open-world stand-ins only)
CARP = mat("carp_g", "#E8455A", rough=0.25, metal=0.4)
SHADES = mat("shades_g", "#141416", rough=0.1, metal=0.6)
SHIRTG = mat("shirtg_g", "#2FC4B2", rough=0.7)
SKING = mat("sking_g", "#D9A27A", rough=0.6)
ASPH = mat("asph_g", "#3A3D42", rough=0.75)
SIDEW = mat("sidew_g", "#C9C2B4", rough=0.85)
DASH = mat("dash_g", "#F2E6B0", rough=0.6)
CHEAPB = mat("cheap_g", "#6E7278", rough=0.95)
BLURB = mat("blur_g", "#B8A898", rough=1.0, noise=("#8A7E72", 0.6))
GRIDM = mat("grid_g", "#FFD24A", emit=4.0)
LOADM = mat("load_g", "#3FD4FF", emit=2.5, alpha=0.5)
LOADM.shadow_method = "NONE"
GREYT = mat("greyt_g", "#5A5E66", rough=0.9)
DATAB = mat("datab_g", "#FF8A3A", emit=1.2, alpha=0.55)
DATAB.shadow_method = "NONE"
DATAS = mat("datas_g", "#3FE07A", emit=1.5, alpha=0.7)
CONW = mat("conw_g", "#F2F2F0", rough=0.3)
CONB = mat("conb_g", "#1A1C20", rough=0.3, metal=0.3)
PCB = mat("pcb_g", "#1E6A3A", rough=0.5, noise=("#185A30", 40))
CHIP = mat("chip_g", "#141416", rough=0.3)
GOLDT = mat("goldt_g", "#E8B84A", rough=0.3, metal=0.9)
FAC = [facade("fac%d_g" % i, glass=c, scale=(6, 6, 14)) for i, c in enumerate(("#6F94B4", "#E8C9A0", "#9FC4D8", "#D8A890"))]
PALMG = mat("palmg_g", "#3E8A4A", rough=0.7)


def vis_ranges(o, ranges):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    for a, b in ranges:
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=max(1, a - 1))
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=max(1, a))
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=b)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=b + 1)


def convertible(loc, rotz=0.0):
    C = empty(loc)
    C.rotation_euler = (0, 0, rotz)
    parts = [box((3.6, 1.7, 0.55), (0, 0, 0.55), CARP, bevel=0.22),
             box((1.0, 1.72, 0.3), (1.2, 0, 0.75), CARP, bevel=0.12),
             box((0.06, 1.5, 0.45), (0.45, 0, 1.0), GLASST, rot=(0, math.radians(-25), 0)),
             box((0.9, 1.4, 0.15), (-0.5, 0, 0.82), mat("seat_g", "#E8D8C0", rough=0.6), bevel=0.05)]
    for dx in (-1.15, 1.15):
        for dy in (-0.8, 0.8):
            parts.append(cyl(0.34, 0.25, (dx, dy, 0.34), TYRE, rot=(math.radians(90), 0, 0), verts=16))
            parts.append(cyl(0.18, 0.27, (dx, dy, 0.34), GOLDT, rot=(math.radians(90), 0, 0), verts=12))
    parts += [cyl(0.24, 0.5, (-0.4, 0.35, 1.1), SHIRTG, verts=16),
              ball(0.24, (-0.4, 0.35, 1.58), SKING, seg=16),
              box((0.06, 0.38, 0.1), (-0.18, 0.35, 1.62), SHADES, bevel=0.03),
              ball(0.22, (-0.45, 0.35, 1.68), mat("hair_g", "#2A1E16", rough=0.8), seg=12, squash=0.6),
              seg((-0.3, 0.6, 1.25), (0.3, 0.45, 1.05), 0.06, SKING)]
    for k in range(2):
        parts.append(box((0.04, 1.6, 0.02), (1.81, 0, 0.5 + k * 0.15), mat("grille_g", "#C9CED4", metal=0.9, rough=0.2)))
    for dy in (-0.6, 0.6):
        parts.append(box((0.03, 0.3, 0.12), (1.82, dy, 0.6), HEADL))
    for p in parts:
        p.parent = C
    return C


def building(x, y, w, d, h, seed, cheap=False, blur=False):
    if cheap:
        return [box((w, d, h), (x, y, h / 2), CHEAPB)]
    if blur:
        return [box((w, d, h), (x, y, h / 2), BLURB)]
    m = FAC[seed % 4]
    out = [box((w, d, h), (x, y, h / 2), m, bevel=0.1),
           box((w + 0.3, d + 0.3, 0.3), (x, y, h + 0.15), CONCR),
           box((w * 0.4, d * 0.4, 0.8), (x, y, h + 0.6), CONCR, bevel=0.05)]
    return out


def tile_objs(cx, cy, seed, T=10.0):
    rnd = random.Random(seed)
    objs = []
    objs.append(box((T - 0.4, T - 0.4, 0.15), (cx, cy, 0.08), SIDEW))
    for qx in (-1, 1):
        for qy in (-1, 1):
            if rnd.random() < 0.85:
                w, d = rnd.uniform(2.4, 3.6), rnd.uniform(2.4, 3.6)
                h = rnd.uniform(3, 12)
                objs += building(cx + qx * 2.3, cy + qy * 2.3, w, d, h, rnd.randint(0, 9))
            else:
                p0 = len(bpy.data.objects)
                palm((cx + qx * 2.3, cy + qy * 2.3, 0.15), s=0.9, seed=rnd.randint(0, 99))
                objs += list(bpy.data.objects)[p0:]
    return objs


def city_grid(n=8, T=10.0, ox=0.0, oy=0.0):
    box((n * T + 20, n * T + 20, 0.1), (ox, oy, -0.05), ASPH)
    tiles = {}
    for i in range(n):
        for j in range(n):
            cx, cy = ox + (i - n / 2 + 0.5) * T, oy + (j - n / 2 + 0.5) * T
            box((T - 0.4, T - 0.4, 0.05), (cx, cy, 0.03), GREYT)
            tiles[(i, j)] = (cx, cy, tile_objs(cx, cy, i * 31 + j))
    return tiles


def grid_lines(n=8, T=10.0, ox=0.0, oy=0.0, f0=1, f1=None):
    L = []
    for k in range(n + 1):
        a = (k - n / 2) * T
        L.append(box((n * T, 0.25, 0.25), (ox, oy + a, 0.3), GRIDM))
        L.append(box((0.25, n * T, 0.25), (ox + a, oy, 0.3), GRIDM))
    for i, o in enumerate(L):
        pop_in(o, f0 + i, 6)
        if f1:
            vis(o, 1, f1)
    return L


def stream_tiles(tiles, car_x, f_a, f_b, R=13.0, all_until=None, ahead=0.0):
    """Show a tile only while the car (moving in x along y=0 from car_x(f)) is within R of it."""
    for (i, j), (cx, cy, objs) in tiles.items():
        ranges = []
        if all_until:
            ranges.append((1, all_until - 1))
        inside = False
        st = None
        for f in range(f_a, f_b + 1):
            dx = cx - car_x(f)
            near = abs(dx - ahead) < R and abs(cy) < R
            if near and not inside:
                st, inside = f, True
            if not near and inside:
                ranges.append((st, f - 1))
                inside = False
        if inside:
            ranges.append((st, f_b))
        for o in objs:
            vis_ranges(o, ranges)


def data_cube(loc, s, m, txt=None):
    c = box((s, s, s), (loc[0], loc[1], loc[2] + s / 2), m, bevel=0.05 * s)
    if txt:
        t = text3d(txt, (loc[0], loc[1] - s / 2 - 0.02, loc[2] + s / 2), size=s * 0.25, m=LGOOD)
        return c, t
    return c, None


def console(loc):
    x, y, z = loc
    box((0.45, 1.1, 1.3), (x - 0.25, y, z + 0.65), CONW, bevel=0.08)
    box((0.12, 1.12, 1.3), (x, y, z + 0.65), CONB, bevel=0.02)
    box((0.45, 1.1, 1.3), (x + 0.25, y, z + 0.65), CONW, bevel=0.08)
    box((0.02, 0.06, 0.06), (x, y - 0.57, z + 0.3), mat("led_g", "#3FA8FF", emit=4.0))


def shot_hook():
    sunset(0.9)
    box((400, 400, 0.05), (0, 0, -0.02), SEA)
    box((200, 40, 0.3), (0, 18, 0.1), SANDP)
    box((200, 8, 0.12), (0, 0, 0.06), ASPH)
    for k in range(-12, 13):
        box((1.6, 0.15, 0.02), (k * 4.0, 0, 0.13), DASH)
        palm((k * 8.0, 5.5, 0.1), s=1.6, seed=k + 20)
    rnd = random.Random(2)
    for k in range(-10, 11):
        building(k * 9.0, 26 + rnd.uniform(0, 6), 6, 6, rnd.uniform(8, 26), k + 10)
    C = convertible((-20, -1.8, 0.12))
    key(C, "location", 1, (-20, -1.8, 0.12))
    key(C, "location", 78, (10, -1.8, 0.12))
    # data cubes vs console
    DX = 200.0
    box((40, 40, 0.1), (DX, 0, -0.05), mat("floor_g", "#3A3634", rough=0.6))
    box((40, 0.2, 20), (DX, 8, 8), WALLX)
    box((3.0, 1.4, 0.5), (DX, 0, 0.25), WOODP, bevel=0.04)
    console((DX - 0.6, 0, 0.5))
    small, st = data_cube((DX + 0.6, 0, 0.5), 0.35, DATAS, "16 GB")
    big, bt = data_cube((DX + 1.5, 2.6, 0.0), 4.2, DATAB, "210 GB")
    for o in (big, bt):
        pop_in(o, 36, 10)
    for o in (small, st):
        pop_in(o, 129, 8)
    # whole state from above
    SX = 600.0
    box((600, 600, 0.05), (SX, 0, -0.02), SEA)
    land = terrain("state_g", lambda x, y: max(-0.5, 1.2 - ((x - SX) ** 2 / 3200 + y * y / 900) + nz(x, y, 0.08, 0.6)), SX - 80, SX + 80, -50, 50, 2.0,
                   mats=[mat("lgreen_g", "#6E9A4A", rough=0.9), SANDP, ROCKA])
    for k in range(30):
        x, y = SX + rnd.uniform(-50, 50), rnd.uniform(-20, 20)
        h = rnd.uniform(1, 5)
        box((1.5, 1.5, h), (x, y, 1.0 + h / 2), FAC[k % 4])
    cams = cuts([(1, (-26, -8, 2.0), (-20, -1.8, 1.0), 28, (4, -8, 2.0), (10, -1.8, 1.0)),
                 (79, (DX - 2.4, -6.5, 2.6), (DX + 0.6, 1.5, 1.8), 26, (DX - 2.0, -6.0, 2.5), (DX + 0.6, 1.5, 1.8)),
                 (193, (SX - 40, -90, 70), (SX, 0, 0), 30, (SX - 30, -80, 64), (SX, 0, 0))])
    label(cams, "210 GB", 36, 78)
    label(cams, "ONLY 16 GB", 129, 192, bad=True)
    label(cams, "WHOLE STATE?", 239, N)


def shot_cup():
    sky_day(1.0)
    box((40, 40, 0.1), (0, 0, -0.05), mat("floor_g2", "#3A3634", rough=0.6))
    box((40, 0.2, 20), (0, 8, 8), WALLX)
    box((3.0, 1.4, 0.5), (0, 0, 0.25), WOODP, bevel=0.04)
    console((0, 0, 0.5))
    BE = empty((0.8, 1.0, 4.0))
    box((3.0, 3.0, 3.0), (0, 0, 1.5), DATAB, bevel=0.1).parent = BE
    key(BE, "location", 1, (0.8, 1.0, 4.0))
    key(BE, "location", 40, (0.2, 0.3, 1.2))
    key(BE, "scale", 40, (1, 1, 1))
    key(BE, "scale", 60, (0.8, 0.8, 1.15))
    key(BE, "scale", 70, (1.1, 1.1, 0.85))
    key(BE, "scale", 86, (1.0, 1.0, 1.0))
    err = box((0.6, 0.02, 0.4), (-0.6, -0.6, 1.4), mat("err_g", "#FF3A3A", emit=4.0))
    pop_in(err, 60, 4)
    # bucket into tiny cup
    KX = 30.0
    kroom(KX, top=TABLE)
    B = bucket(0.6, 0.8, BUCK, full=True)
    B.location = (KX - 0.8, 0, 1.6)
    key(B, "rotation_euler", 87, (0, 0, 0))
    key(B, "rotation_euler", 110, (0, math.radians(70), 0))
    cup = cyl(0.18, 0.28, (KX + 0.2, 0, 0.14), mat("cup_g", "#E8E4DA", rough=0.3), verts=32)
    cut(cup, cyl(0.16, 0.3, (KX + 0.2, 0, 0.17), verts=32))
    stream([(KX - 0.2, 0, 1.9), (KX + 0.1, 0, 1.2), (KX + 0.2, 0, 0.3)], 20, WATERP, t0=105, every=1, travel=12, r=0.07)
    P = empty((KX + 0.2, 0, 0.005))
    cyl(1.0, 0.01, (0, 0, 0), WATERP, verts=32).parent = P
    key(P, "scale", 1, (0.01, 0.01, 1))
    key(P, "scale", 120, (0.01, 0.01, 1))
    key(P, "scale", N, (1.3, 1.0, 1))
    drops(lambda f: (KX + 0.2, 0, 0.3), 118, N, every=1, seed=2, spread=0.5, fall=0.3)
    cams = cuts([(1, (2.4, -6.0, 2.8), (0, 0.5, 1.4), 26, (2.0, -5.5, 2.6), (0, 0.5, 1.4)),
                 (87, (KX + 1.6, -3.6, 1.4), (KX, 0, 0.7), 28, (KX + 1.4, -3.2, 1.3), (KX, 0, 0.6))])
    label(cams, "WON'T FIT", 62, 86, bad=True)
    label(cams, "TINY CUP", 148, N, bad=True)


def car_x_tiles(f):
    t = max(0.0, min(1.0, (f - 87) / (254 - 87.0)))
    return -35 + 70 * t


def shot_tiles():
    sunset(0.9)
    tiles = city_grid()
    grid_lines(f0=51)
    stream_tiles(tiles, car_x_tiles, 87, 156, R=13.0, all_until=87)
    ring = empty((0, 0, 0.35))
    for k in range(4):
        a = k * math.pi / 2
        b = box((26, 0.4, 0.15), (13 * math.cos(a), 13 * math.sin(a), 0), LOADM)
        b.rotation_euler = (0, 0, a + math.pi / 2)
        b.parent = ring
    vis(ring, 87, 157)
    C = convertible((-35, 0, 0.12))
    for f in (1, 87, 156):
        key(C, "location", f, (car_x_tiles(f), 0, 0.12), ease=False)
        key(ring, "location", f, (car_x_tiles(f), 0, 0.35), ease=False)
    # torch at night
    TX = 500.0
    set_night(157)
    box((60, 60, 0.1), (TX, 0, -0.05), mat("grassn_g", "#3E5A34", rough=0.95))
    box((4, 60, 0.06), (TX, 0, 0.03), ASPH)
    for k in range(12):
        box((0.15, 1.2, 0.02), (TX, -3 + k * 3, 0.07), DASH)
        palm((TX + 3.5 * (1 if k % 2 else -1), -3 + k * 3, 0.05), s=1.2, seed=k)
    man((TX, -6, 0.05), shirt=SHIRTG, arms_fwd=True).rotation_euler = (0, 0, math.radians(90))
    seg((TX - 0.1, -5.2, 1.45), (TX - 0.1, -4.9, 1.5), 0.06, BLACKC)
    ld = bpy.data.lights.new("torch_g", "SPOT")
    ld.energy = 2500
    ld.spot_size = math.radians(35)
    ld.color = (1.0, 0.9, 0.7)
    lo = bpy.data.objects.new("torch_g", ld)
    bpy.context.scene.collection.objects.link(lo)
    lo.location = (TX - 0.1, -4.9, 1.5)
    lo.rotation_euler = (math.radians(78), 0, 0)
    cams = cuts([(1, (-48, -48, 40), (0, 0, 0), 30, (-44, -44, 38), (0, 0, 0)),
                 (87, (-60, -22, 22), (-35, 0, 0), 28, (-31, -22, 22), (-6, 0, 0)),
                 (157, (TX + 2.6, -11, 2.4), (TX, -2, 0.8), 28, (TX + 2.3, -10, 2.3), (TX, -2, 0.8))])
    label(cams, "TILES", 67, 86)
    label(cams, "AROUND YOU", 113, 156)
    label(cams, "LIKE A TORCH", 170, N)


def shot_lod():
    sunset(0.9)
    box((60, 300, 0.1), (0, 100, -0.05), SANDP)
    box((8, 300, 0.12), (0, 100, 0.06), ASPH)
    for k in range(40):
        box((0.15, 1.6, 0.02), (0, k * 4.0, 0.13), DASH)
    C = convertible((-1.8, 0, 0.12), rotz=math.radians(90))
    key(C, "location", 1, (-1.8, 0, 0.12))
    key(C, "location", N, (-1.8, 60, 0.12))
    rnd = random.Random(4)
    for k in range(10):
        for sx in (-1, 1):
            y = 30 + k * 9.0
            w, d, h = 6, 6, rnd.uniform(8, 22)
            x = sx * 9
            cheap = building(x, y, w, d, h, k, cheap=True)
            full = building(x, y, w, d, h, k + sx)
            f_swap = max(2, min(N, int(1 + (y - 40) / 60.0 * (N - 1))))
            if k < 2:
                f_swap = 85
            for o in cheap:
                vis(o, 1, f_swap)
            for o in full:
                vis(o, f_swap, N + 1)
    cams = cuts([(1, (-1.2, -8, 2.6), (-1.5, 40, 6), 30, (-1.2, 5, 2.6), (-1.5, 50, 6)),
                 (85, (-6, 10, 2.0), (6, 34, 8), 26, (-6, 24, 2.2), (6, 46, 9))])
    label(cams, "CHEAP BLOCKS", 58, 84, bad=True)
    label(cams, "DETAIL", 101, N)


def shot_ssd():
    sky_day(1.0)
    kroom(0.0, top=TABLE)
    box((1.6, 4.4, 0.06), (0, 0, 0.03), PCB, bevel=0.01)
    for k in range(4):
        box((1.0, 0.7, 0.08), (0, -1.4 + k * 0.85, 0.1), CHIP, bevel=0.02)
    box((1.0, 0.25, 0.07), (0, 2.1, 0.07), GOLDT)
    for k in range(5):
        x = -0.4 + k * 0.2
        curve_tube([(x, -1.6, 0.065), (x, 1.9, 0.065)], 0.008, GOLDT)
        energy_dots(lambda u, x=x: (x, -1.6 + 3.6 * u, 0.09), 20 + k * 3, 98, n=8, seed=k)
    # tiles ahead load early
    GX = 300.0
    tiles = city_grid(ox=GX)
    stream_tiles(tiles, lambda f: GX + car_x_tiles(87 + (f - 99) * 1.2), 99, 195, R=11.0, ahead=8.0)
    C = convertible((GX - 35, 0, 0.12))
    key(C, "location", 99, (GX + car_x_tiles(87), 0, 0.12), ease=False)
    key(C, "location", 195, (GX + car_x_tiles(87 + 96 * 1.2), 0, 0.12), ease=False)
    # too fast: blurry pop-in
    FX = 1000.0
    box((60, 400, 0.1), (FX, 150, -0.05), SANDP)
    box((8, 400, 0.12), (FX, 150, 0.06), ASPH)
    for k in range(80):
        box((0.15, 1.6, 0.02), (FX, k * 4.0, 0.13), DASH)
    C2 = convertible((FX - 1.8, 0, 0.12), rotz=math.radians(90))
    key(C2, "location", 196, (FX - 1.8, 0, 0.12), ease=False)
    key(C2, "location", 322, (FX - 1.8, 240, 0.12), ease=False)
    rnd = random.Random(6)
    for k in range(24):
        for sx in (-1, 1):
            y = 20 + k * 10.0
            h = rnd.uniform(8, 22)
            f_car = 196 + int((y - 6) / 240.0 * 126)
            blur = building(FX + sx * 9, y, 6, 6, h, k, blur=True)
            full = building(FX + sx * 9, y, 6, 6, h, k + sx)
            fs = max(197, min(322, f_car))
            for o in blur:
                vis(o, 1, fs)
            for o in full:
                vis(o, fs, N + 1)
    # finale cruise
    sunset(0.9)
    cams = cuts([(1, (1.4, -2.6, 1.6), (0, 0.2, 0.05), 28, (1.2, -2.3, 1.5), (0, 0.4, 0.05)),
                 (99, (GX - 50, -24, 26), (GX - 22, 0, 0), 28, (GX + 15, -24, 26), (GX + 43, 0, 0)),
                 (196, (FX - 3.5, -7, 2.2), (FX - 1.8, 10, 2.0), 30, (FX - 3.5, 233, 2.2), (FX - 1.8, 250, 2.0)),
                 (323, (FX + 3, 222, 1.6), (FX - 1.8, 240, 1.0), 28, (FX + 2.5, 224, 1.6), (FX - 1.8, 240, 1.0))])
    label(cams, "5.5 GB/S", 48, 98)
    label(cams, "LOADED AHEAD", 123, 195)
    label(cams, "TOO FAST", 208, 285, bad=True)
    label(cams, "POP-IN", 286, 322, bad=True)


# ================================================================ ARTEMIS III ROLLOUT (1 unit = 2 m)
FOAM = mat("foam_a3", "#D9782E", rough=0.85, noise=("#C2642A", 20))
WHITER = mat("whiter_a3", "#F2F2F0", rough=0.5)
BELL = mat("bell_a3", "#4A4E54", rough=0.35, metal=0.8)
CRAWL = mat("crawl_a3", "#8E959C", rough=0.5, metal=0.5)
TREAD = mat("tread_a3", "#3A3C40", rough=0.6, metal=0.6)
TOWERR = mat("towerr_a3", "#9AA0A6", rough=0.5, metal=0.6)
MLBASE = mat("mlbase_a3", "#7A8088", rough=0.6, metal=0.4)
GRAVEL = mat("gravel_a3", "#B8AC98", rough=1.0, noise=("#8E8270", 60))
GRASSF = mat("grassf_a3", "#7A9A5A", rough=0.95, noise=("#6A8A4A", 6))
VABW = mat("vabw_a3", "#E8E6E2", rough=0.7)
LH2 = mat("lh2_a3", "#7FD4FF", emit=1.8, alpha=0.7)
LH2.shadow_method = "NONE"
FROST = mat("frost_a3", "#F4F8FA", rough=0.9)
JACKM = mat("jack_a3", "#D8DCE0", rough=0.15, metal=0.95)
OKG = mat("okg_a3", "#3FE07A", emit=4.0)
BADR = mat("badr_a3", "#FF3A3A", emit=4.0)
FRIDGE = mat("fridge_a3", "#E8ECEE", rough=0.3, metal=0.2)


def sls(loc, s=1.0):
    """Generic SLS-like moon rocket (orange core, two white boosters). Base at loc, about 49 units tall."""
    x, y, z = loc
    R = empty(loc)
    p = [cyl(2.1, 32.5, (0, 0, 2.5 + 16.25), FOAM, verts=48),
         cyl(2.1, 0.4, (0, 0, 2.3), BELL, verts=48),
         cyl(1.25, 3.5, (0, 0, 36.5), WHITER, verts=40, r2=1.25),
         cyl(2.1, 1.2, (0, 0, 35.3), WHITER, verts=48, r2=1.3),
         cyl(1.25, 2.4, (0, 0, 39.4), mat("orion_a3", "#C9CED4", rough=0.4, metal=0.6), verts=40, r2=0.6),
         cyl(0.6, 2.4, (0, 0, 41.8), WHITER, verts=24, r2=0.25),
         cyl(0.15, 4.0, (0, 0, 44.6), WHITER, verts=12, r2=0.05)]
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        p.append(cyl(0.45, 1.6, (0.9 * math.cos(a), 0.9 * math.sin(a), 1.4), BELL, verts=20, r2=0.25))
    for sy in (-1, 1):
        p += [cyl(0.92, 27, (0, sy * 3.1, 2.5 + 13.5), WHITER, verts=32),
              cyl(0.92, 3.0, (0, sy * 3.1, 31.5), WHITER, verts=32, r2=0.1),
              cyl(1.0, 2.0, (0, sy * 3.1, 1.5), BELL, verts=24, r2=0.7)]
        for zz in (8, 16, 24):
            p.append(cyl(0.95, 0.3, (0, sy * 3.1, zz), mat("band_a3", "#2A2C30", rough=0.5), verts=32))
    for o in p:
        o.parent = R
    R.scale = (s, s, s)
    return R


def crawler(loc):
    """Crawler-transporter with mobile launcher. Returns (crawler empty, platform empty, list of jacks)."""
    C = empty(loc)
    parts = [box((20, 17, 2.0), (0, 0, 3.0), CRAWL, bevel=0.1),
             box((2.0, 1.6, 1.4), (10.6, 7.6, 3.6), CRAWL, bevel=0.1),
             box((1.9, 1.5, 0.5), (10.6, 7.6, 4.0), WIN)]
    tracks = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            for dy in (-1.0, 1.0):
                T = empty((sx * 7.0, sy * 6.0 + dy, 0))
                T.parent = C
                tb = box((5.0, 1.6, 1.8), (0, 0, 0.9), TREAD, bevel=0.3)
                tb.parent = T
                tb.location = (0, 0, 0.9)
                for k in range(10):
                    sh = box((0.4, 1.7, 0.15), (-2.25 + k * 0.5, 0, 0.05), BELL)
                    sh.parent = T
                    sh.location = (-2.25 + k * 0.5, 0, 0.05)
                tracks.append(T)
            box((3.0, 3.6, 1.2), (sx * 7.0, sy * 6.0, 2.0), CRAWL, bevel=0.1).parent = C
    for o in parts:
        o.parent = C
    jacks = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            j = cyl(0.5, 1.0, (sx * 8.0, sy * 6.5, 4.5), JACKM, verts=20)
            j.parent = C
            jacks.append(j)
    P = empty((0, 0, 5.0))
    P.parent = C
    ml = [box((25, 20, 4.0), (0, 0, 2.0), MLBASE, bevel=0.1),
          box((4.6, 4.6, 4.2), (0, 0, 2.0), BELL)]
    for o in ml:
        o.parent = P
    # lattice tower beside the rocket
    tx, ty = 0.0, 8.0
    for cx in (-2, 2):
        for cy in (-2, 2):
            seg((tx + cx, ty + cy, 4.0), (tx + cx, ty + cy, 60.0), 0.25, TOWERR, verts=6).parent = P
    for zz in range(6, 60, 4):
        for (a, b) in (((-2, -2), (2, -2)), ((2, -2), (2, 2)), ((2, 2), (-2, 2)), ((-2, 2), (-2, -2))):
            seg((tx + a[0], ty + a[1], zz), (tx + b[0], ty + b[1], zz), 0.12, TOWERR, verts=6).parent = P
            seg((tx + a[0], ty + a[1], zz), (tx + b[0], ty + b[1], zz + 4), 0.08, TOWERR, verts=6).parent = P
    for zz in (20, 34, 40):
        box((1.0, 6.0, 0.6), (0, 3.0, zz), TOWERR).parent = P
    return C, P, jacks, tracks


def florida(x=0.0, size=600):
    sky_day(1.0, top="#4F86C0", bottom="#E8EEF2")
    box((size, size, 0.1), (x, 0, -0.05), GRASSF)
    box((24, size, 0.12), (x, 0, 0.02), GRAVEL)
    box((8, size, 0.14), (x, 0, 0.03), mat("median_a3", "#7A9A5A", rough=0.95))


def vab(loc):
    x, y, z = loc
    box((60, 50, 80), (x, y, z + 40), VABW, bevel=0.3)
    box((22, 0.5, 70), (x, y - 25.2, z + 35), mat("door_a3", "#2A2C30", rough=0.6))
    box((30, 0.6, 10), (x - 10, y - 25.3, z + 66), mat("flag_a3", "#3A5AA8", rough=0.6))


def shot_hook():
    sky_day(1.0)
    kroom(0.0, top=TABLE)
    F = empty((0, 0, 0))
    box((0.8, 0.7, 1.8), (0, 0, 0.95), FRIDGE, bevel=0.06).parent = F
    box((0.03, 0.05, 0.5), (0.41, -0.2, 1.3), CHIP).parent = F
    for sx in (-1, 1):
        m_ = man((sx * 0.75, -0.2, 0.0), shirt=SHIRTS_H[(sx + 1) // 2 + 1], arms_fwd=True)
        if sx > 0:
            m_.scale = (-1, 1, 1)
    sway(F, 1, 56, 4, 10, period=20)
    # rollout from the assembly building
    RX = 300.0
    florida(RX)
    vab((RX, 60, 0))
    C, P, J, T = crawler((RX, 0, 0))
    sls((RX, 0, 9.0))
    key(C, "location", 57, (RX, 30, 0))
    key(C, "location", N, (RX, -10, 0))
    # vs a 20-storey building
    BX = 600.0
    florida(BX)
    sls((BX - 6, 0, 0))
    box((14, 14, 30), (BX + 10, 0, 15), FAC[0], bevel=0.1)
    for k in range(1, 20):
        box((14.2, 14.2, 0.15), (BX + 10, 0, k * 1.5), CONCR)
    cams = cuts([(1, (2.2, -4.2, 1.6), (0, 0, 1.0), 28, (1.9, -3.8, 1.5), (0, 0, 1.0)),
                 (57, (RX + 18, -40, 2.0), (RX, 10, 24), 22, (RX + 16, -38, 2.0), (RX, 0, 24)),
                 (159, (BX + 2, -95, 20), (BX + 2, 0, 22), 30, (BX + 2, -90, 20), (BX + 2, 0, 22)),
                 (230, (RX - 60, -120, 30), (RX, 0, 22), 26, (RX - 55, -112, 28), (RX, -5, 22))])
    label(cams, "FRIDGE", 18, 56, bad=True)
    label(cams, "MOON ROCKET", 103, 158)
    label(cams, "20 STOREYS", 185, 229)
    label(cams, "DEC 28", 236, 309)
    label(cams, "ARTEMIS III", 310, N)


def shot_topple():
    florida(0)
    C, P, J, T = crawler((0, 0, 0))
    Rk = empty((0, 0, 9.0))
    r = sls((0, 0, 0))
    r.parent = Rk
    key(C, "rotation_euler", 45, (0, 0, 0))
    key(C, "rotation_euler", 80, (math.radians(4), 0, 0))
    key(Rk, "rotation_euler", 1, (0, 0, 0))
    key(Rk, "rotation_euler", 45, (0, 0, 0))
    key(Rk, "rotation_euler", 88, (math.radians(6), 0, 0))
    key(Rk, "rotation_euler", 140, (math.radians(70), 0, 0))
    key(Rk, "location", 88, (0, 0, 9.0))
    key(Rk, "location", 140, (0, -3, 7.0))
    puffs(lambda f: (0, -40, 0.5), 138, N, every=1, m=DUSTA, r=(1.0, 2.0), drift=(0, -6, 4), spread=8, life=24, seed=2)
    cams = cuts([(1, (40, -60, 10), (0, 0, 22), 26, (38, -56, 10), (0, 0, 22)),
                 (89, (60, -30, 8), (0, -20, 14), 22, (58, -32, 8), (0, -26, 10))])
    label(cams, "TILTS", 55, 88, bad=True)
    label(cams, "TOPPLE", 121, N, bad=True)


def shot_crawler():
    florida(0)
    C, P, J, T = crawler((0, 0, 0))
    sls((0, 0, 9.0))
    key(C, "location", 1, (0, 10, 0), ease=False)
    key(C, "location", N, (0, -6, 0), ease=False)
    # parking lot of cars for scale
    LX = 40.0
    box((60, 60, 0.05), (LX + 20, 0, 0.03), ROAD)
    rnd = random.Random(3)
    for i in range(14):
        for j in range(16):
            car((LX + i * 3.2, -24 + j * 3.0, 0.06), CARS[(i + j) % 3], s=0.5)
    # macro track shoes
    for Tk in T:
        for ch in Tk.children:
            if ch.dimensions.z < 0.2:
                key(ch, "location", 160, tuple(ch.location))
                key(ch, "location", 236, (ch.location[0] + 0.5, ch.location[1], ch.location[2]), ease=False)
    W = man((14, -13, 0.1), shirt=SHIRTS_H[2], arms_fwd=False)
    W.rotation_euler = (0, 0, math.radians(-90))
    key(W, "location", 237, (14, -13, 0.1), ease=False)
    key(W, "location", N, (14, -28, 0.1), ease=False)
    cams = cuts([(1, (50, -50, 12), (0, 0, 14), 24, (46, -48, 12), (0, 0, 14)),
                 (83, (80, -70, 40), (30, 0, 2), 26, (76, -66, 38), (30, 0, 2)),
                 (160, (13, -12, 1.6), (7, -6, 1.0), 28, (12.6, -11.6, 1.6), (7, -6.5, 1.0)),
                 (237, (24, -26, 2.5), (10, -14, 4), 26, (24, -33, 2.5), (10, -20, 4))])
    label(cams, "CRAWLER", 40, 82)
    label(cams, "2,000 CARS", 126, 159)
    label(cams, "8 TRACKS", 184, 236)
    label(cams, "1.6 KM/H", 255, 305)
    label(cams, "WALKING PACE", 306, N, bad=True)


def shot_level():
    sky_day(1.0, top="#4F86C0", bottom="#E8EEF2")
    sl = math.radians(5)
    box((400, 400, 0.1), (0, 0, -0.05), GRASSF)
    ramp = box((30, 120, 1.0), (0, 40, 0), GRAVEL)
    ramp.rotation_euler = (sl, 0, 0)
    C, P, J, T = crawler((0, 0, 0))
    r = sls((0, 0, 0))
    r.parent = P
    r.location = (0, 0, 4.0)
    C.rotation_euler = (sl, 0, 0)
    P.rotation_euler = (-sl, 0, 0)
    key(C, "location", 1, (0, -20, -1.2), ease=False)
    key(C, "location", 50, (0, -8, -0.15), ease=False)
    # jacks macro
    JX = 200.0
    kroom(JX, wall=WALLX, top=mat("deck_a3", "#6E747A", rough=0.6, metal=0.4))
    box((4, 2, 0.4), (JX, 0, 2.6), MLBASE)
    for k, dx in enumerate((-1.2, 1.2)):
        cyl(0.35, 1.2, (JX + dx, 0, 0.6), CRAWL, verts=24)
        rodE = empty((JX + dx, 0, 1.2))
        cyl(0.22, 1.2, (0, 0, 0.6), JACKM, verts=24).parent = rodE
        key(rodE, "scale", 51, (1, 1, 0.6 if k == 0 else 1.0))
        key(rodE, "scale", 123, (1, 1, 1.0 if k == 0 else 0.6))
    bub = box((1.2, 0.2, 0.15), (JX, -1.05, 2.6), GLASST)
    ball(0.05, (JX, -1.1, 2.62), OKG, seg=10)
    # waiter with a tray
    WX = 400.0
    kroom(WX)
    for k in range(5):
        box((4, 0.8, 0.3 * (k + 1)), (WX, -2 + k * 0.8, 0.15 * (k + 1)), WOODP)
    Wt = man((WX, -2, 0.3), shirt=WHITER, arms_fwd=True)
    Wt.rotation_euler = (0, 0, math.radians(90))
    tray = empty((WX, -1.25, 1.75))
    cyl(0.35, 0.03, (0, 0, 0), ALUM, verts=32).parent = tray
    for k in range(3):
        g = cyl(0.05, 0.18, (-0.15 + k * 0.15, 0, 0.1), GLASSM, verts=16)
        g.parent = tray
    for f, (y, z) in ((124, (-2, 0.3)), (190, (1.2, 1.5))):
        key(Wt, "location", f, (WX, y, z))
        key(tray, "location", f, (WX, y + 0.75, z + 1.45))
    # crawlerway of river rock
    box((12, 200, 0.1), (0, -50, 0.01), GRAVEL)
    rnd = random.Random(8)
    for i in range(500):
        ball(rnd.uniform(0.04, 0.1), (rnd.uniform(-4, 4), rnd.uniform(-60, -40), 0.05), mat("rock%d_a3" % (i % 3), ("#C9BCA4", "#A89A84", "#E0D6C4")[i % 3], rough=0.9), seg=6, squash=0.6)
    cams = cuts([(1, (45, -40, 6), (0, -5, 12), 24, (43, -38, 6), (0, -3, 12)),
                 (51, (JX + 2.4, -4.4, 2.0), (JX, 0, 1.4), 28, (JX + 2.0, -4.0, 1.9), (JX, 0, 1.4)),
                 (124, (WX + 3.0, -4.5, 2.2), (WX, -0.5, 1.4), 28, (WX + 3.0, -2.5, 2.8), (WX, 0.8, 2.2)),
                 (191, (6, -64, 3), (0, -30, 6), 26, (3, -62, 1.2), (0, -45, 0.2))])
    label(cams, "RAMP", 15, 50)
    label(cams, "JACKS", 68, 123)
    label(cams, "LIKE A TRAY", 137, 190)
    label(cams, "6.4 KM", 198, 256)
    label(cams, "RIVER ROCK", 257, N)


def shot_tank():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    box((400, 400, 0.1), (0, 0, -0.05), GRASSF)
    box((60, 60, 6), (0, 0, 3), CONCR)
    C, P, J, T = crawler((0, 0, -0.5))
    vis(C, 1, 2)
    P2 = empty((0, 0, 6.0))
    box((25, 20, 4.0), (0, 0, 8.0), MLBASE, bevel=0.1)
    sls((0, 0, 10.0))
    for cx in (-2, 2):
        for cy in (-2, 2):
            seg((cx, 8 + cy, 10.0), (cx, 8 + cy, 66.0), 0.25, TOWERR, verts=6)
    for zz in range(12, 66, 4):
        seg((-2, 6, zz), (2, 6, zz), 0.12, TOWERR, verts=6)
        seg((-2, 10, zz), (2, 10, zz), 0.12, TOWERR, verts=6)
    puffs(lambda f: (0, -2.2, 30), 20, N, every=2, m=STEAMS, r=(0.4, 0.8), drift=(0, -4, -2), spread=1.5, life=30, seed=1)
    # cutaway tank filling
    KX = 200.0
    kroom(KX)
    shell = cyl(1.0, 3.0, (KX, 0, 1.5), FOAM, verts=40)
    cb = box((3, 2, 4), (KX, -1.0, 1.5))
    cut(shell, cb)
    L = empty((KX, 0, 0.05))
    cyl(0.95, 2.9, (0, 0, 1.45), LH2, verts=40).parent = L
    key(L, "scale", 1, (1, 1, 0.02))
    key(L, "scale", 65, (1, 1, 0.02))
    key(L, "scale", 145, (1, 1, 0.9))
    fr = cyl(1.03, 3.0, (KX, 0.02, 1.5), FROST, verts=40)
    cut(fr, box((3, 2, 4), (KX, -0.95, 1.5)))
    vis(fr, 110, N + 1)
    puffs(lambda f: (KX + 0.3, -0.5, 3.1), 90, 145, every=2, m=STEAMS, r=(0.08, 0.15), drift=(0.3, -0.6, 0.8), spread=0.3, life=24, seed=3)
    # leak check joint
    VX = 400.0
    kroom(VX)
    seg((VX - 2, 0, 1.2), (VX - 0.2, 0, 1.2), 0.25, JACKM, verts=24)
    seg((VX + 0.2, 0, 1.2), (VX + 2, 0, 1.2), 0.25, JACKM, verts=24)
    cyl(0.4, 0.4, (VX, 0, 1.2), BELL, rot=(0, math.radians(90), 0), verts=24)
    puffs(lambda f: (VX, -0.35, 1.3), 146, 190, every=1, m=STEAMS, r=(0.03, 0.06), drift=(0, -0.8, 0.3), spread=0.15, life=14, seed=4)
    bad = ball(0.08, (VX, -0.45, 1.7), BADR, seg=12)
    vis(bad, 150, 196)
    good = ball(0.08, (VX, -0.45, 1.7), OKG, seg=12)
    vis(good, 196, N + 1)
    cams = cuts([(1, (40, -70, 12), (0, 0, 28), 26, (36, -66, 12), (0, 0, 28)),
                 (65, (KX + 2.2, -5.0, 2.2), (KX, 0, 1.5), 28, (KX + 1.9, -4.6, 2.1), (KX, 0, 1.5)),
                 (146, (VX + 1.2, -3.0, 1.6), (VX, 0, 1.2), 30, (VX + 1.0, -2.7, 1.5), (VX, 0, 1.2)),
                 (234, (-30, -55, 6), (0, 0, 28), 24, (-27, -52, 6), (0, 0, 28))])
    label(cams, "AT THE PAD", 15, 64)
    label(cams, "-253°C", 91, 145)
    label(cams, "LEAK CHECK", 146, 233)


# ================================================================ SCREENX (original cartoon hero only)
HALLW = mat("hallw_x", "#1E2028", rough=0.9)
SEATR = mat("seatr_x", "#8A1E2A", rough=0.7, noise=("#701822", 20))
CARPET = mat("carpet_x", "#2A1E2A", rough=0.95, noise=("#3A2838", 30))
SKYE = mat("skye_x", "#3A6AB8", emit=1.6)
SKYE2 = mat("skye2_x", "#E89A5A", emit=1.4)
CITYE = mat("citye_x", "#1A2238", emit=0.5)
WINE = mat("wine_x", "#FFD27A", emit=4.0)
HEROS = mat("heros_x", "#F28C28", emit=2.5)
HEROC = mat("heroc_x", "#1FB8A8", emit=2.5)
HEROK = mat("herok_x", "#F2C9A0", emit=2.0)
GHOSTX = mat("ghostx_x", "#6E86B8", emit=0.6, alpha=0.35)
GHOSTX.shadow_method = "NONE"
BEAM = mat("beam_x", "#CFE4FF", emit=0.5, alpha=0.05)
BEAM.shadow_method = "NONE"
GRIDX = mat("gridx_x", "#FFD24A", emit=3.0)
SCREENB = mat("screenb_x", "#0E1014", rough=0.9)
HX0, HX1, SY, SZ0, SZ1 = -9.0, 9.0, 29.8, 1.5, 9.1   # front screen bounds
WALLX0 = 12.0


def hall():
    box((24.4, 32, 0.2), (0, 15, -0.1), CARPET)
    for sx in (-1, 1):
        box((0.2, 32, 11), (sx * (WALLX0 + 0.1), 15, 5.5), HALLW)
    box((24.4, 0.2, 11), (0, 30.1, 5.5), HALLW)
    box((24.4, 32, 0.2), (0, 15, 11), HALLW)
    box((HX1 - HX0, 0.05, SZ1 - SZ0), (0, SY + 0.1, (SZ0 + SZ1) / 2), SCREENB)
    for r in range(7):
        y, z = 18 - r * 2.0, r * 0.45
        box((22, 2.0, 0.45), (0, y, z - 0.22 + 0.45), CARPET)
        for k in range(-9, 10):
            box((0.9, 0.8, 0.5), (k * 1.1, y, z + 0.7), SEATR, bevel=0.08)
            box((0.9, 0.2, 1.0), (k * 1.1, y - 0.45, z + 1.2), SEATR, bevel=0.08)


def seated(x, y, z, shirt):
    b = cyl(0.22, 0.6, (x, y, z + 1.1), shirt, verts=12)
    ball(0.18, (x, y, z + 1.6), SKIN, seg=12)
    return b


def put(kind, s, z, w, h, m, wall="front"):
    """Place a flat item on a projection surface. s = horizontal coordinate (front: x; side walls: distance from the screen corner)."""
    if wall == "front":
        return box((w, 0.04, h), (s, SY - 0.02 - 0.01 * kind, z), m)
    sx = -1 if wall == "left" else 1
    return box((0.04, w, h), (sx * (WALLX0 - 0.02 - 0.01 * kind), SY - 2.5 - s, z), m)


def movie(wall="front", s0=-9.0, s1=9.0, seed=1, ghost=False):
    """Generic sunset city skyline image on a surface. Returns created objects."""
    out = []
    rnd = random.Random(seed)
    out.append(put(0, (s0 + s1) / 2, (SZ0 + SZ1) / 2 + 1.5, s1 - s0, (SZ1 - SZ0) * 0.55, GHOSTX if ghost else SKYE, wall))
    out.append(put(0, (s0 + s1) / 2, SZ0 + 1.5, s1 - s0, 3.0, GHOSTX if ghost else SKYE2, wall))
    s = s0
    while s < s1 - 0.4:
        w, h = rnd.uniform(0.6, 1.6), rnd.uniform(1.0, 4.5)
        out.append(put(1, s + w / 2, SZ0 + h / 2, w * 0.92, h, GHOSTX if ghost else CITYE, wall))
        if not ghost:
            for k in range(int(h / 0.6)):
                if rnd.random() < 0.5:
                    out.append(put(2, s + w / 2 + rnd.uniform(-w / 4, w / 4), SZ0 + 0.4 + k * 0.6, 0.12, 0.16, WINE, wall))
        s += w
    return out


def hero(loc, s=1.0, wall="front", fly=True):
    """Original cartoon caped hero, flat on the screen plane (front)."""
    H = empty(loc)
    y = 0.0
    parts = [box((1.4 * s, 0.04, 0.5 * s), (0, y, 0), HEROS),
             box((0.42 * s, 0.04, 0.42 * s), (0.9 * s, y, 0.05 * s), HEROK),
             box((0.2 * s, 0.04, 0.12 * s), (1.0 * s, y - 0.01, 0.1 * s), mat("mask_x", "#1A1A1A", emit=0.2)),
             box((1.2 * s, 0.04, 0.6 * s), (-0.7 * s, y + 0.01, 0.25 * s), HEROC, rot=(0, math.radians(-15), 0)),
             box((0.7 * s, 0.04, 0.16 * s), (1.2 * s, y, -0.15 * s), HEROS, rot=(0, math.radians(20), 0))]
    for p in parts:
        p.parent = H
    return H


def projector(loc, aim):
    box((1.0, 1.2, 0.6), loc, mat("proj_x", "#3A3E44", rough=0.4, metal=0.5), bevel=0.05)
    p1 = Vector(loc)
    tgt = Vector(aim)
    d = tgt - p1
    c = cyl(0.1, d.length, tuple((p1 + tgt) / 2), BEAM, verts=24, r2=None)
    c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    cone = cyl(0.12, d.length, tuple((p1 + tgt) / 2), BEAM, verts=24, r2=4.0)
    cone.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
    return cone


def side_walls(f_on, seed=3):
    objs = []
    for wall in ("left", "right"):
        objs += movie(wall, 0.0, 18.0, seed=seed + (wall == "right"))
    for o in objs:
        vis(o, f_on, N + 1)
    return objs


def shot_hook():
    hall()
    for o in movie():
        pass
    H = hero((0, SY - 0.06, 5.5), s=2.2)
    key(H, "location", 1, (-6, SY - 0.06, 4.0))
    key(H, "location", N, (5, SY - 0.06, 7.0))
    side_walls(165)
    for r in range(1, 5):
        for k in (-5, -2, 1, 4, 7):
            seated(k * 1.1, 18 - r * 2.0 + 0.1, r * 0.45, SHIRTS_H[(r + k) % 4])
    cams = cuts([(1, (2.0, 6.0, 4.6), (0, 30, 5), 26, (1.6, 7.0, 4.6), (0, 30, 5)),
                 (56, (0, 19, 5.5), (0, 30, 5.5), 30, (0, 20, 5.5), (0, 30, 5.5)),
                 (123, (0, 12, 4.0), (0, 30, 5.0), 14, (0, 12.5, 4.0), (0, 30, 5.0)),
                 (229, (-3, 13, 2.8), (-12, 22, 5), 22, (-2, 13.5, 2.8), (12, 22, 5))])
    label(cams, "DOOMSDAY", 16, 55)
    label(cams, "SCREENX", 102, 122)
    label(cams, "SIDE WALLS", 197, 228, size=0.8)
    label(cams, "HOW?", 252, N)


def shot_crop():
    hall()
    movie()
    ghost = movie("front", -20, -9, seed=7, ghost=True) + movie("front", 9, 20, seed=8, ghost=True)
    for o in ghost:
        o.location.y -= 0.3
        vis(o, 1, 115)
    H = hero((0, SY - 0.06, 5.5), s=2.2)
    key(H, "location", 1, (-3, SY - 0.06, 6.0))
    key(H, "location", 110, (8.5, SY - 0.06, 6.5))
    key(H, "location", N, (14, SY - 0.06, 7.0))
    W2 = hero((0, SY - 0.4, 4.0), s=2.0)
    key(W2, "location", 1, (-16, SY - 0.4, 4.0))
    vis(W2, 1, 115)
    cams = cuts([(1, (0, 4, 5.5), (0, 30, 5.5), 22, (0, 5, 5.5), (0, 30, 5.5)),
                 (115, (0, 8, 5.5), (0, 30, 5.5), 24, (0, 9, 5.5), (0, 30, 5.5))])
    label(cams, "LIKE A WINDOW", 45, 114)
    label(cams, "CUT OFF", 115, N, bad=True)


def shot_walls():
    hall()
    movie()
    hero((2, SY - 0.06, 6.0), s=2.2)
    beams = [projector((0, 1.5, 8.5), (0, SY, 5.5)),
             projector((-3, 1.5, 8.5), (-WALLX0, 19, 5.5)),
             projector((3, 1.5, 8.5), (WALLX0, 19, 5.5))]
    for b in beams[1:]:
        pop_in(b, 40, 10)
    side_walls(64)
    cams = cuts([(1, (1.6, -1.0, 10.2), (-1, 24, 5.0), 16, (1.6, -0.5, 10.1), (-1, 24, 5.0)),
                 (93, (0, 12, 3.6), (0, 30, 5.0), 12, (0, 12.5, 3.6), (0, 30, 5.2))])
    label(cams, "PROJECTORS", 26, 92)
    label(cams, "270°", 135, N)


def shot_warp():
    hall()
    movie()
    G = []
    for k in range(10):
        s = k * 2.0
        E = empty((-WALLX0 + 0.05, SY - 2.5 - s, 5.0))
        box((0.04, 0.08, 6.0), (0, 0, 0), GRIDX).parent = E
        key(E, "scale", 1, (1, 1, 1))
        key(E, "scale", 69, (1, 1, 1))
        key(E, "scale", 95, (1, 1, 1 + 0.5 * k / 9))
        G.append(E)
    for z in (2.0, 5.0, 8.0):
        E = empty((-WALLX0 + 0.05, SY - 2.5 - 9.0, 5.0))
        b = box((0.04, 18.0, 0.08), (0, 0, z - 5.0), GRIDX)
        b.parent = E
        key(E, "rotation_euler", 69, (0, 0, 0))
        key(E, "rotation_euler", 95, (math.radians((z - 5.0) * 1.6), 0, 0))
    cams = cuts([(1, (4, 8, 6), (-12, 22, 5), 24, (3.5, 8.5, 6), (-12, 22, 5)),
                 (98, (0, 12, 3.6), (-12, 18, 5), 20, (0, 12.2, 3.6), (-12, 18, 5))])
    label(cams, "ANGLED", 29, 68, bad=True)
    label(cams, "STRETCHED", 69, 97)
    label(cams, "LOOKS STRAIGHT", 113, N)


def film_cam(loc, rotz):
    C = empty(loc)
    C.rotation_euler = (0, 0, rotz)
    for o in (box((0.5, 0.9, 0.5), (0, 0, 0), mat("camb_x", "#2A2C30", rough=0.4, metal=0.4), bevel=0.05),
              cyl(0.18, 0.4, (0, 0.6, 0), mat("lens_x", "#141416", rough=0.1, metal=0.6), rot=(math.radians(90), 0, 0), verts=24),
              box((0.08, 0.06, 0.06), (0.2, -0.46, 0.15), BADR)):
        o.parent = C
    return C


def shot_source():
    # film set
    sky_day(1.0)
    kroom(0.0, wall=mat("backdrop_x", "#4A7AB8", rough=0.9), top=mat("setfl_x", "#5A5650", rough=0.8))
    rnd = random.Random(3)
    for k in range(9):
        h = rnd.uniform(1.5, 4.0)
        box((1.2, 0.2, h), (-6 + k * 1.5, 5.8, h / 2), mat("prop%d_x" % (k % 3), ("#2A3248", "#3A4258", "#22283A")[k % 3], rough=0.8))
    actor = man((0, 2.0, 0.0), shirt=HEROS, arms_fwd=False)
    seg((-0.25, 2.15, 1.45), (0.25, 2.15, 1.45), 0.03, HEROC)
    cape = box((0.6, 0.04, 1.0), (0, 2.25, 1.0), HEROC)
    for j in range(3):
        for i in range(2):
            pass
    rig = empty((0, -2.5, 1.4))
    seg((0, -2.5, 0), (0, -2.5, 1.2), 0.04, CHIP)
    for k, a in enumerate((-50, 0, 50)):
        c = film_cam((0.0, 0, 0), math.radians(a))
        c.parent = rig
        c.location = (0.55 * math.sin(math.radians(a)) * 0, 0, 0.0)
        pop_in(c, 105 + k * 6, 6)
    for a in (-50, 0, 50):
        d = Vector((math.sin(math.radians(-a)), math.cos(math.radians(-a)), 0))
        cone = cyl(0.05, 3.0, tuple(Vector((0, -2.5, 1.4)) + d * 1.5), BEAM, verts=16, r2=0.8)
        cone.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        pop_in(cone, 122, 8)
    # VFX artist desk with a wide monitor
    VX = 60.0
    kroom(VX, wall=WALLX, top=TABLE)
    box((2.4, 1.0, 0.08), (VX, 1.0, 0.9), WOODP, bevel=0.02)
    for sx, w in ((-1, 1.0), (0, 1.4), (1, 1.0)):
        m = box((w, 0.05, 0.8), (VX + sx * 1.2, 1.4, 1.5), SCREENB, rot=(0, 0, math.radians(-sx * 25)))
        img = box((w * 0.94, 0.02, 0.74), (VX + sx * 1.2, 1.37 - (0.12 if sx else 0) * 0, 1.5), SKYE if sx == 0 else SKYE2, rot=(0, 0, math.radians(-sx * 25)))
        img.location.y -= 0.03
        if sx:
            pop_in(img, 228 + (sx + 1) * 6, 8)
    seated(VX - 1.6, -0.6, -0.3, SHIRTS_H[1])
    # back to the cinema
    CX = 200.0
    bpy_ofs = []
    cams = cuts([(1, (1.2, -2.0, 1.5), (0, 2, 1.2), 30, (1.0, -1.6, 1.5), (0, 2, 1.2)),
                 (79, (-2.2, -5.2, 2.2), (0, 0.5, 1.3), 22, (-2.0, -4.8, 2.1), (0, 0.5, 1.3)),
                 (179, (VX + 0.3, -1.6, 1.6), (VX, 1.3, 1.45), 24, (VX + 0.2, -1.3, 1.6), (VX, 1.3, 1.45))])
    label(cams, "EXTRA PICTURE", 17, 78)
    label(cams, "3 CAMERAS", 122, 178)
    label(cams, "VFX ARTISTS", 217, N)


# ================================================================ HEAT SHIELD (space)
HULL = mat("hull_h", "#D9DDE2", rough=0.45, metal=0.3, noise=("#C4C9CF", 40))
SHLD = mat("shld_h", "#7A5534", rough=0.9, noise=("#5A3C22", 30))
CHARM = mat("char_h", "#1E1612", rough=1.0, noise=("#3A2618", 50))
AVC = mat("avc_h", "#B8925E", rough=0.9, noise=("#9E7A48", 60))
HONEY = mat("honey_h", "#8A6A40", rough=0.8)
PLASMA = mat("plasma_h", "#FF5A00", emit=9.0, alpha=0.7)
PLASMA.shadow_method = "NONE"
PLASMA2 = mat("plasma2_h", "#FFB020", emit=10.0, alpha=0.5)
PLASMA2.shadow_method = "NONE"
SHOCKM = mat("shock_h", "#FFB45A", emit=3.0, alpha=0.25)
SHOCKM.shadow_method = "NONE"
AIRB = mat("air_h", "#7FC8FF", emit=1.5)
FLOWM = mat("flow_h", "#9FD8FF", emit=2.0)
EARTH = mat("earth_h", "#2A5EA8", rough=0.6, noise=("#3E8A4A", 3))
ATMO = mat("atmo_h", "#5F98FF", emit=0.8, alpha=0.12)
ATMO.shadow_method = "NONE"
STREAK = mat("streak_h", "#FFFFFF", emit=3.0)
HOTM = mat("hotm_h", "#FF3A10", emit=5.0)
GLASSP = mat("glassp_h", "#9FB8C8", rough=0.1, alpha=0.3)
GLASSP.shadow_method = "NONE"
SWEAT = mat("sweat_h", "#9FD8FF", rough=0.05, metal=0.2)
SUIT = mat("suit_h", "#E8E4DA", rough=0.7)
WINM = mat("win_h", "#14181E", rough=0.1, metal=0.5)


def capsule(loc, cutaway=False, s=1.0):
    """Generic crew capsule: blunt heat shield at local -Z, nose at +Z."""
    C = empty(loc)
    body = cyl(1.0 * s, 1.3 * s, (0, 0, 0.65 * s), HULL, verts=48, r2=0.42 * s)
    body.parent = C
    top = cyl(0.42 * s, 0.25 * s, (0, 0, 1.42 * s), HULL, verts=32)
    top.parent = C
    sh = ball(1.08 * s, (0, 0, 0.02 * s), SHLD, seg=40, squash=0.22)
    sh.parent = C
    for a in (35, 145):
        w = box((0.22 * s, 0.05 * s, 0.18 * s), (0.6 * s * math.cos(math.radians(a)), -0.6 * s * math.sin(math.radians(a)) - 0.02, 0.95 * s), WINM, rot=(math.radians(-25), 0, math.radians(-a + 90)))
        w.parent = C
    for z in (0.35, 0.8, 1.2):
        r = 1.0 - (1.0 - 0.42) * z / 1.3
        t = torus(r * s + 0.005, 0.012 * s, (0, 0, z * s), mat("seam_h", "#A9AEB5", rough=0.5))
        t.parent = C
    return C


def plasma_shell(C, f0, f1, s=1.0):
    E = empty((0, 0, 0))
    E.parent = C
    a = ball(1.45 * s, (0, 0, -0.15 * s), PLASMA, seg=32, squash=0.45)
    b = ball(1.2 * s, (0, 0, -0.05 * s), PLASMA2, seg=32, squash=0.35)
    for o in (a, b):
        o.parent = E
    key(E, "scale", 1, (0.01, 0.01, 0.01))
    key(E, "scale", f0, (0.01, 0.01, 0.01))
    key(E, "scale", f1, (1, 1, 1))
    return E


def streaks(n, f0, f1, cx=0.0, cy=0.0, R=6.0, z0=-14, z1=14, seed=0, m=STREAK, L=1.5):
    rnd = random.Random(seed)
    for i in range(n):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(1.6, R)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        o = cyl(0.015, L, (x, y, z0), m, verts=6)
        ph = rnd.uniform(0, 1)
        per = rnd.randint(14, 24)
        f = f0 - int(ph * per)
        while f < f1:
            key(o, "location", f, (x, y, z0), ease=False)
            key(o, "location", f + per - 1, (x, y, z1), ease=False)
            f += per


def earth(z=-80.0, x=0.0, y=40.0):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#0A1430")
    ball(70, (x, y, z), EARTH, seg=64)
    ball(71.2, (x, y, z), ATMO, seg=64)


def bike_pump(loc):
    P = empty(loc)
    parts = [box((0.9, 0.35, 0.06), (0, 0, 0.03), mat("pbase_h", "#2A2C30", rough=0.5), bevel=0.02),
             cyl(0.11, 1.5, (0, 0, 0.8), mat("pbar_h", "#C8302C", rough=0.35, metal=0.4), verts=32),
             cyl(0.04, 0.2, (0, 0, 1.6), STEELB, verts=12)]
    for p in parts:
        p.parent = P
    Hd = empty((0, 0, 1.75))
    Hd.parent = P
    for o in (cyl(0.025, 1.2, (0, 0, -0.55), STEELB, verts=12),
              cyl(0.06, 0.8, (0, 0, 0.0), mat("grip_h", "#1A1A1A", rough=0.8), rot=(0, math.radians(90), 0), verts=16)):
        o.parent = Hd
    return P, Hd


def bike_wheel(loc, R=1.3):
    W = empty(loc)
    t = torus(R, 0.09, (0, 0, 0), mat("tyre_h", "#1C1C1E", rough=0.9), rot=(math.radians(90), 0, 0))
    rim = torus(R - 0.1, 0.03, (0, 0, 0), STEELB, rot=(math.radians(90), 0, 0))
    hub = cyl(0.08, 0.15, (0, 0, 0), STEELB, rot=(math.radians(90), 0, 0))
    for o in (t, rim, hub):
        o.parent = W
    for k in range(18):
        a = k * math.pi / 9
        sp = seg((0, 0, 0), ((R - 0.1) * math.cos(a), 0, (R - 0.1) * math.sin(a)), 0.008, STEELB, verts=4)
        sp.parent = W
    return W


def pump_cycle(Hd, f0, f1, per=20, top=1.75, bot=1.0):
    f = f0
    while f < f1:
        key(Hd, "location", f, (0, 0, top))
        key(Hd, "location", f + per // 2, (0, 0, bot))
        f += per


def shot_pump():
    sky_day(0.9)
    kroom(0.0, wall=mat("gar_h", "#6A6E74", rough=0.9), top=mat("garfl_h", "#8A8580", rough=0.9, noise=("#6E6A66", 20)))
    P, Hd = bike_pump((0, 1.0, 0.0))
    pump_cycle(Hd, 1, N, per=22)
    W = bike_wheel((2.4, 1.6, 1.4))
    curve_tube([(0.0, 1.0, 0.35), (0.6, 0.9, 0.1), (1.6, 1.3, 0.25), (2.4, 1.55, 0.2)], 0.025, mat("hose_h", "#1A1A1A", rough=0.8))
    glow = cyl(0.125, 1.2, (0, 1.0, 0.7), mat("pglow_h", "#FF5A1A", emit=2.5, alpha=0.4), verts=32)
    glow.data.materials[0].shadow_method = "NONE"
    pop_in(glow, 66, 10)
    for k in range(4):
        wv = curve_tube([(0.25 + 0.05 * k, 0.95, 0.4 + 0.3 * k), (0.4, 0.95, 0.55 + 0.3 * k), (0.3, 0.95, 0.7 + 0.3 * k)], 0.012, HOTM)
        pop_in(wv, 70 + 3 * k, 6)
    # cutaway barrel (separate set)
    CX = 30.0
    kroom(CX, wall=mat("gar2_h", "#3A3E44", rough=0.9), top=mat("garfl2_h", "#5A5550", rough=0.9))
    cyl(0.5, 3.0, (CX, 1.0, 1.6), GLASSP, verts=48)
    pist = empty((CX, 1.0, 2.6))
    for o in (cyl(0.47, 0.15, (0, 0, 0), mat("pist_h", "#3A3A3E", rough=0.4, metal=0.6), verts=40),
              cyl(0.06, 2.0, (0, 0, 1.05), STEELB, verts=12)):
        o.parent = pist
    key(pist, "location", 86, (CX, 1.0, 2.9))
    key(pist, "location", 128, (CX, 1.0, 0.9))
    Air = empty((CX, 1.0, 0.2))
    rnd = random.Random(4)
    for i in range(60):
        b = ball(0.06, (rnd.uniform(-0.38, 0.38), rnd.uniform(-0.38, 0.38), rnd.uniform(0.05, 2.5)), AIRB, seg=8)
        b.parent = Air
    key(Air, "scale", 86, (1, 1, 1))
    key(Air, "scale", 128, (1, 1, 0.25))
    hot = ball(0.45, (CX, 1.0, 0.5), mat("hotair_h", "#FF6A1A", emit=3.0, alpha=0.45), seg=24, squash=0.6)
    hot.data.materials[0].shadow_method = "NONE"
    pop_in(hot, 112, 14)
    cams = cuts([(1, (3.0, -4.5, 2.2), (1.2, 1.2, 1.0), 30, (2.6, -4.0, 2.0), (1.2, 1.2, 1.0)),
                 (42, (0.9, -1.6, 1.3), (0, 1.0, 1.1), 40, (0.8, -1.4, 1.25), (0, 1.0, 1.1)),
                 (86, (CX + 0.4, -3.8, 1.8), (CX, 1.0, 1.5), 34, (CX + 0.3, -3.4, 1.6), (CX, 1.0, 1.2))])
    label(cams, "BICYCLE PUMP", 17, 41, size=0.8)
    label(cams, "WARM", 70, 85, bad=True)
    label(cams, "SQUEEZE = HEAT", 100, N)


def shot_fall():
    space_sky(0.5)
    earth()
    C = capsule((0, 0, 0))
    C.rotation_euler = (math.radians(12), 0, 0)
    streaks(40, 80, N, seed=2)
    pl = plasma_shell(C, 160, 275)
    # air molecules piling up under the shield
    rnd = random.Random(8)
    for i in range(70):
        x, y = rnd.uniform(-1.0, 1.0), rnd.uniform(-1.0, 1.0)
        b = ball(0.05, (x, y, -6), AIRB, seg=8)
        f = 150 + rnd.randint(0, 50)
        key(b, "location", 1, (x, y, -8))
        key(b, "location", f, (x, y, -6))
        key(b, "location", f + 25, (x * 1.1, y * 1.1, -0.45 - rnd.uniform(0, 0.15)))
        hide_at(b, 262)
    # bare pointed metal object (melts)
    MX = 40.0
    tip = empty((MX, 0, 0))
    cone = cyl(0.6, 2.4, (0, 0, 0), mat("bare_h", "#B8BEC6", rough=0.25, metal=1.0), verts=40, r2=0.02)
    cone.rotation_euler = (math.radians(180), 0, 0)
    cone.parent = tip
    hotcap = cyl(0.36, 0.95, (0, 0, -0.75), HOTM, verts=40, r2=0.02)
    hotcap.rotation_euler = (math.radians(180), 0, 0)
    hotcap.parent = tip
    pop_in(hotcap, 352, 10)
    key(tip, "scale", 352, (1, 1, 1))
    key(tip, "scale", N, (1, 1, 0.55))
    sparks = [ball(0.04, (MX, 0, -1.2), HOTM, seg=6) for _ in range(30)]
    for i, b in enumerate(sparks):
        f = 356 + i
        key(b, "location", 1, (MX, 0, -1.2))
        key(b, "location", f, (MX, 0, -1.0))
        key(b, "location", f + 12, (MX + rnd.uniform(-1.5, 1.5), rnd.uniform(-0.5, 0.5), rnd.uniform(0.5, 2.5)))
    streaks(30, 350, N, cx=MX, seed=5)
    big = ball(0.7, (MX, 0, -1.5), PLASMA, seg=24, squash=0.5)
    pop_in(big, 350, 12)
    cams = cuts([(1, (14, -26, 6), (0, 0, -6), 40, (12, -22, 5), (0, 0, -4)),
                 (80, (2.6, -5.2, 1.6), (0, 0, 0.3), 34, (2.4, -4.8, 1.2), (0, 0, 0.3)),
                 (150, (3.5, -5.5, -3.2), (0, 0, -0.6), 30, (3.2, -5.0, -2.8), (0, 0, -0.4)),
                 (292, (1.8, -4.8, -0.6), (0, 0, 0.0), 28, (1.6, -4.4, -0.4), (0, 0, 0.0)),
                 (350, (MX + 2.2, -5.0, -0.4), (MX, 0, -0.4), 30, (MX + 2.0, -4.6, -0.3), (MX, 0, -0.4))])
    label(cams, "MOON RETURN", 24, 79)
    label(cams, "40,000 KM/H", 85, 149)
    label(cams, "NO WAY OUT", 179, 264)
    label(cams, "GLOWING", 265, 291, bad=True)
    label(cams, "1000s OF °C", 293, 349, bad=True)
    label(cams, "MELTS", 368, N, bad=True)


def shock_arc(R=1.9, zc=-0.2, squash=0.55):
    o = ball(R, (0, 0, zc), SHOCKM, seg=40, squash=squash)
    cutter = box((6, 6, 6), (0, 0, zc + 3.0), None)
    return o, cutter


def shot_blunt():
    space_sky(0.5)
    earth()
    R = empty((0, 0, 0))
    C = capsule((0, 0, 0))
    C.parent = R
    key(R, "rotation_euler", 1, (math.radians(180), 0, 0))
    key(R, "rotation_euler", 22, (math.radians(180), 0, 0))
    key(R, "rotation_euler", 56, (0, 0, 0))
    streaks(40, 1, N, seed=3)
    pl = plasma_shell(C, 56, 74)
    # shock wave standing off in front
    S = empty((0, 0, -0.9))
    sh = ball(2.0, (0, 0, 0.6), SHOCKM, seg=48, squash=0.5)
    sh.parent = S
    key(S, "scale", 1, (0.01, 0.01, 0.01))
    key(S, "scale", 118, (0.01, 0.01, 0.01))
    key(S, "scale", 134, (1, 1, 1))
    gap = box((0.02, 0.02, 0.02), (0, 0, 0), None)
    # flow lines bending around the shock
    for k in range(-5, 6):
        if k == 0:
            continue
        x = k * 0.42
        side = 1 if k > 0 else -1
        pts = [(x, -0.02 * k, -6), (x, -0.02 * k, -2.2), (x + side * (2.2 - abs(x) * 0.3), 0, -0.4), (x + side * 2.6, 0, 3.5)]
        t = curve_tube(pts, 0.025, FLOWM)
        pop_in(t, 165 + abs(k) * 3, 8)
    for k in range(10):
        a = k * math.pi / 5
        b = ball(0.06, (0, 0, -6), AIRB, seg=8)
        x = 2.0 * math.cos(a)
        y = 2.0 * math.sin(a)
        f = 175 + k * 6
        key(b, "location", 1, (x * 0.3, y * 0.3, -6))
        key(b, "location", f, (x * 0.3, y * 0.3, -6))
        key(b, "location", f + 20, (x * 0.3, y * 0.3, -1.6))
        key(b, "location", f + 40, (x * 1.4, y * 1.4, 1.5))
    cams = cuts([(1, (4.6, -6.5, 1.2), (0, 0, 0.2), 30, (4.2, -6.0, 1.0), (0, 0, 0.2)),
                 (74, (0.0, -7.5, -0.8), (0, 0, -0.4), 32, (0.0, -7.0, -0.7), (0, 0, -0.4)),
                 (165, (2.5, -8.0, -2.4), (0, 0, -0.5), 26, (2.2, -7.4, -2.0), (0, 0, -0.3))])
    label(cams, "WIDE END", 38, 73, size=1.0)
    label(cams, "BLUNT", 81, 117)
    label(cams, "SHOCK WAVE", 118, 164)
    label(cams, "HOT AIR AWAY", 199, N)


def shot_char():
    sky_day(0.3, top="#1A1012", bottom="#3A1A10")
    # macro slab of heat shield: metal back, honeycomb filled with ablator, char on top (outer face up)
    W, D = 6.0, 3.0
    box((W, D, 0.25), (0, 0, 0.125), mat("struct_h", "#8E949C", rough=0.35, metal=0.8))
    box((W, D, 1.2), (0, 0, 0.85), AVC, bevel=0.01)
    for i in range(13):
        box((0.04, D + 0.02, 1.2), (-W / 2 + 0.25 + i * 0.46, 0, 0.85), HONEY)
    for j in range(7):
        box((W + 0.02, 0.04, 1.2), (0, -D / 2 + 0.2 + j * 0.44, 0.85), HONEY)
    Ch = empty((0, 0, 1.46))
    cb = box((W + 0.04, D + 0.04, 1.0), (0, 0, -0.5), CHARM, bevel=0.01)
    cb.parent = Ch
    key(Ch, "scale", 1, (1, 1, 0.02))
    key(Ch, "scale", 100, (1, 1, 0.02))
    key(Ch, "scale", 135, (1, 1, 0.3))
    # outer face slowly wears down
    key(Ch, "location", 135, (0, 0, 1.46))
    key(Ch, "location", 160, (0, 0, 1.36))
    PC = mat("plasmac_h", "#FF5A00", emit=2.2, alpha=0.75)
    PC.shadow_method = "NONE"
    pl = box((W * 1.6, D * 1.6, 0.6), (0, 2.0, 4.6), PC)
    pl2 = box((W * 1.6, D * 1.6, 0.3), (0, 2.0, 4.2), PC)
    for o in (pl, pl2):
        z0 = o.location.z
        key(o, "location", 1, (0, 2.0, z0 - 1.3))
        key(o, "location", 190, (0, 2.0, z0 - 1.3))
        key(o, "location", 232, (0, 2.0, z0))
    point_light((0, -1.0, 3.0), 150)
    rnd = random.Random(11)
    for i in range(26):
        x, y = rnd.uniform(-2.6, 2.6), rnd.uniform(-1.2, 1.2)
        fl = box((0.18, 0.14, 0.05), (x, y, 1.45), CHARM)
        f = 128 + rnd.randint(0, 25)
        key(fl, "location", 1, (x, y, 1.42))
        key(fl, "location", f, (x, y, 1.42))
        key(fl, "location", f + 22, (x + rnd.uniform(-0.6, 0.6), y, 3.2))
        key(fl, "rotation_euler", f, (0, 0, 0))
        key(fl, "rotation_euler", f + 22, (rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0))
        hide_at(fl, f + 22)
    gas = mat("gas_h", "#C8B8A8", rough=1.0, alpha=0.6)
    gas.shadow_method = "NONE"
    for k, x in enumerate((-2.2, -1.1, 0.0, 1.1, 2.2)):
        puffs((x, -0.4, 1.4), 160, 240, every=5, m=gas, r=(0.12, 0.25), drift=(0, 0, 1.8), life=30, seed=k)
    for k, x in enumerate((-1.6, 0.0, 1.6)):
        ar = empty((x, -1.0, 2.8))
        a1 = cyl(0.05, 0.9, (0, 0, 0), HOTM, verts=12)
        a2 = cyl(0.14, 0.25, (0, 0, -0.55), HOTM, verts=16, r2=0.0)
        a2.rotation_euler = (math.radians(180), 0, 0)
        for o in (a1, a2):
            o.parent = ar
        pop_in(ar, 66, 8)
        key(ar, "location", 194, (x, -1.0, 2.8))
        key(ar, "rotation_euler", 194, (0, 0, 0))
        key(ar, "rotation_euler", 212, (math.radians(180), 0, 0))
        key(ar, "location", 230, (x, -1.0, 3.6))
        hide_at(ar, 240)
    # sweat analogy (own set)
    SX = 60.0
    sky_day(0.3, top="#1A1012", bottom="#3A1A10")
    box((10, 10, 0.2), (SX, 2, -0.1), mat("track_h", "#B84A30", rough=0.9, noise=("#9A3A26", 20)))
    box((14, 0.2, 8), (SX, 7, 3.5), mat("sun_wall_h", "#E8B86A", emit=0.6))
    man((SX, 1.0, 0.0), shirt=SHIRTS_H[2], arms_fwd=False)
    for i in range(14):
        dx, dz = rnd.uniform(-0.2, 0.2), rnd.uniform(1.25, 1.75)
        d = ball(0.03, (SX + dx, 0.82, dz), SWEAT, seg=8, squash=1.3)
        pop_in(d, 244 + i, 4)
    wisp = mat("wisp_h", "#F0F0F0", rough=1.0, alpha=0.4)
    wisp.shadow_method = "NONE"
    puffs((SX, 0.85, 1.7), 262, N, every=4, m=wisp, r=(0.03, 0.06), drift=(0, -0.2, 0.8), spread=0.2, life=24, seed=7)
    cams = cuts([(1, (2.4, -7.5, 1.4), (0, 0, 1.6), 30, (2.1, -7.0, 1.3), (0, 0, 1.6)),
                 (87, (1.2, -4.2, 0.8), (0, 0, 0.9), 40, (1.0, -3.9, 0.8), (0, 0, 0.9)),
                 (152, (-2.4, -7.2, 1.6), (0, 0, 2.0), 30, (-2.1, -6.6, 1.5), (0, 0, 2.1)),
                 (240, (SX + 0.9, -2.4, 1.6), (SX, 1.0, 1.45), 40, (SX + 0.8, -2.2, 1.6), (SX, 1.0, 1.45))])
    label(cams, "BURNS SLOWLY", 52, 86)
    label(cams, "CHARS", 112, 151)
    label(cams, "GAS PUSHES", 194, 239)
    label(cams, "LIKE SWEAT", 259, N)


def shot_cabin():
    space_sky(0.5)
    earth()
    C = capsule((0, 0, 0), s=2.0)
    pl = plasma_shell(C, 1, 2, s=2.0)
    streaks(40, 1, N, R=9, seed=9)
    # cutaway: hide front half by a cutter on the body pieces, add the interior
    CX = 40.0
    box((3.4, 0.08, 2.6), (CX, 1.0, 1.3), mat("bulk_h", "#C8CCD2", rough=0.6))
    cyl(1.9, 0.2, (CX, 0, 0.0), SHLD, verts=48)
    box((3.6, 0.1, 0.25), (CX, -0.3, 0.12), CHARM)
    for k, x in enumerate((-0.7, 0.7)):
        box((0.7, 0.8, 0.12), (CX + x, 0.1, 0.6), mat("seat_h", "#2A2C30", rough=0.6))
        box((0.7, 0.12, 0.9), (CX + x, 0.5, 1.0), mat("seatb_h", "#2A2C30", rough=0.6))
        seated(CX + x, 0.25, -0.5, SUIT)
        ball(0.2, (CX + x, 0.25, 1.1), GLASSP, seg=16)
    box((1.2, 0.05, 0.5), (CX, 0.92, 1.8), mat("panel_h", "#1A2A3A", emit=0.8))
    point_light((CX, -0.6, 2.0), 200, color=(0.9, 0.95, 1.0))
    for i in range(12):
        x = CX + (i - 6) * 0.32
        g = box((0.3, 0.3, 0.3), (x, -0.8, -0.6), PLASMA)
    cams = cuts([(1, (6.5, -9.0, -1.5), (0, 0, 0.8), 30, (6.0, -8.2, -1.2), (0, 0, 0.8)),
                 (48, (CX + 0.4, -4.8, 1.3), (CX, 0.3, 0.9), 30, (CX + 0.3, -4.4, 1.25), (CX, 0.3, 0.9))])
    label(cams, "1000s OF °C", 1, 47, bad=True)
    label(cams, "ROOM TEMP", 54, 98)
    label(cams, "FOLLOW", 99, N)


# ================================================================ SAND DUNES (trending: Dune: Part Three; no film imagery)
DSAND = mat("dsand_d", "#E0B27A", rough=0.95, noise=("#C89660", 8))
DSAND2 = mat("dsand2_d", "#D6A46A", rough=0.95, noise=("#BE8A52", 10))
DSHADE = mat("dshade_d", "#C08A52", rough=0.95, noise=("#A87440", 8))
GRAIN = mat("grain_d", "#E8C08A", rough=0.7)
GRAINH = mat("grainh_d", "#FFD27A", emit=1.2)
SEA = mat("sea_d", "#2E7FA8", rough=0.15, metal=0.1, noise=("#4A9AC0", 2))
LEGM = mat("leg_d", "#C68A60", rough=0.6)
SHORTS = mat("shorts_d", "#2E5EAA", rough=0.7)
ROADM = mat("road_d", "#3A3A3E", rough=0.85)
LANEM = mat("lane_d", "#F2F2F2", emit=0.4)
SUGAR = mat("sugar_d", "#F6F4EE", rough=0.4)
SPOON = mat("spoon_d", "#D9DDE2", rough=0.15, metal=1.0)
TABLED = mat("tabled_d", "#6A4A32", rough=0.6, noise=("#5A3C28", 12))
ANGLEM = mat("angle_d", "#FF4A3A", emit=3.0)
WINDD = mat("windd_d", "#FFFFFF", emit=1.5, alpha=0.6)
WINDD.shadow_method = "NONE"
TAN15, TAN33 = math.tan(math.radians(15)), math.tan(math.radians(33))


def barchan(cx, H=6.0, W=14.0, horn=6.0):
    """Height function of a crescent dune; wind blows toward +x."""
    def h(x, y):
        u = (y / W) ** 2
        if u >= 1.0:
            return 0.0
        hh = H * (1 - u)
        crest = cx + horn * u
        if x <= crest:
            return max(0.0, hh - (crest - x) * TAN15)
        return max(0.0, hh - (x - crest) / (0.9 + 0.1 * (1 - u)) * TAN33 * (1 + 2 * u))
    return h


def desert(fn_list, x0, x1, y0, y1, step=0.5, name="desert", ripple=True):
    def f(x, y):
        z = max([g(x, y) for g in fn_list] + [0.0])
        if ripple:
            z += 0.05 * math.sin(x * 2.2 + 0.6 * math.sin(y * 0.4))
        return z + nz(x, y, 0.08, 0.25)
    return terrain(name, f, x0, x1, y0, y1, step, snow=99, steep=0.42, mats=[DSAND, DSAND, DSAND])


def hop_grain(pts, f0, per, r=0.07, m=GRAIN, trail=None):
    """Grain hopping through a list of landing points (x, y, z), one hop every `per` frames."""
    b = ball(r, pts[0], m, seg=10)
    f = f0
    key(b, "location", 1, pts[0], ease=False)
    key(b, "location", f0, pts[0], ease=False)
    for a, c in zip(pts, pts[1:]):
        L = math.dist(a[:2], c[:2])
        top = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2, max(a[2], c[2]) + 0.35 * L)
        key(b, "location", f + per // 2, top, ease=False)
        key(b, "location", f + per, c, ease=False)
        if trail is not None:
            t = curve_tube([a, top, c], 0.012, trail)
            pop_in(t, f + 2, 4)
            pop_out(t, f + per + 8, 4)
        f += per
    return b


def shot_beach():
    sky_day(1.1, top="#6FA8DC", bottom="#F4E2C0")
    sun = sun_obj()
    sun.rotation_euler = (math.radians(55), 0, math.radians(-30))
    # open desert set
    desert([barchan(0, 9, 18, 8), barchan(-34, 6, 13, 5), barchan(28, 5.5, 11, 4)], -70, 50, -40, 50, step=0.4)
    wind_lines(0, 1, 160, n=20, z0=1, z1=8, y=-14, seed=1)
    # crest spray on the main dune
    for k in range(6):
        puffs((7 + k * 0.2, -4 + k * 1.6, 6.8), 120, 160, every=6, m=mat("spray_d", "#E8C890", rough=1, alpha=0.5), r=(0.1, 0.25), drift=(3, 0, 0.5), life=26, seed=k)
    # beach set
    BX = 200.0
    terrain("beach", lambda x, y: 0.04 * math.sin(x * 3 + y * 0.6) + nz(x, y, 0.2, 0.1), BX - 15, BX + 15, -10, 25, 0.25, snow=99, steep=9, mats=[DSAND, DSAND, DSAND])
    box((120, 80, 0.05), (BX, 60, -0.05), SEA)
    for sx in (-0.13, 0.13):
        cyl(0.055, 0.95, (BX + sx, 2, 0.5), LEGM, verts=24, r2=0.085)
        ball(0.07, (BX + sx, 2, 0.5), LEGM, seg=12, squash=1.3)
        ball(0.09, (BX + sx, 1.96, 0.04), LEGM, seg=16, squash=0.45).scale.y = 1.8
        cyl(0.11, 0.3, (BX + sx, 2, 1.1), SHORTS, verts=24)
    rnd = random.Random(3)
    for i in range(70):
        y, z = 2 + rnd.uniform(-1.2, 1.2), rnd.uniform(0.03, 0.6)
        b = ball(rnd.uniform(0.012, 0.022), (BX - 6, y, z), GRAIN, seg=6)
        per = rnd.randint(16, 26)
        f = 150 - rnd.randint(0, per)
        while f < N:
            key(b, "location", f, (BX - 4, y, z), ease=False)
            key(b, "location", f + per - 1, (BX + 4, y, z + rnd.uniform(-0.1, 0.1)), ease=False)
            f += per
    for k in range(6):
        hit = ball(0.03, (BX - 0.1, 1.92, 0.3 + 0.08 * k), ANGLEM, seg=8)
        pop_in(hit, 186 + 3 * k, 3)
        pop_out(hit, 196 + 3 * k, 3)
    cams = cuts([(1, (-22, -48, 9), (0, 0, 3), 30, (-18, -46, 8.5), (2, 0, 3)),
                 (68, (22, -24, 4.5), (2, 0, 3.5), 28, (24, -21, 4.5), (2, 0, 3.5)),
                 (161, (BX - 1.2, -0.3, 0.5), (BX, 2, 0.45), 34, (BX - 1.0, -0.1, 0.48), (BX, 2, 0.45)),
                 (251, (BX - 2.2, 0.6, 0.12), (BX + 1, 2, 0.1), 38, (BX - 2.0, 0.7, 0.12), (BX + 1, 2, 0.1))])
    label(cams, "DUNE: PART 3", 1, 67)
    label(cams, "THEY MOVE", 134, 160)
    label(cams, "STINGS", 186, 250, bad=True)
    label(cams, "HOW?", 262, N)


def grain_bed(x0, x1, y0, y1, n, seed=0, r=(0.05, 0.08)):
    rnd = random.Random(seed)
    vs = []
    for i in range(n):
        b = ball(rnd.uniform(*r), (rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0.0, 0.05)), random.Random(i).choice([GRAIN, DSAND, DSAND2]), seg=8)
        vs.append(b)
    return vs


def shot_hop():
    sky_day(1.0, top="#6FA8DC", bottom="#F4E2C0")
    box((40, 30, 0.2), (0, 0, -0.1), DSAND)
    grain_bed(-6, 8, -2, 3, 700, seed=2)
    wind_lines(0, 1, N, n=14, z0=0.5, z1=2.5, y=2.0, seed=3, speed=2.0)
    # lifted grain falls back
    g = ball(0.08, (-2, 0, 0.05), GRAINH, seg=10)
    key(g, "location", 20, (-2, 0, 0.05))
    key(g, "location", 36, (-1.2, 0, 1.2))
    key(g, "location", 56, (0.2, 0, 1.0))
    key(g, "location", 76, (0.8, 0, 0.06))
    trailm = mat("trail_d", "#FFE2A0", emit=2.0, alpha=0.7)
    trailm.shadow_method = "NONE"
    rnd = random.Random(5)
    for k in range(6):
        y = -1.2 + k * 0.5
        x = -5 + rnd.uniform(0, 1)
        pts = [(x + 1.3 * j + rnd.uniform(-0.2, 0.2), y, 0.06) for j in range(7)]
        hop_grain(pts, 85 + k * 4, 18, m=GRAINH, trail=trailm)
    # knock-on: grain lands and splashes 3 others up
    hop_grain([(-1.0, 0.5, 0.06), (0.6, 0.5, 0.06)], 158, 14, r=0.09, m=GRAINH, trail=trailm)
    for j in range(4):
        hop_grain([(0.6 + 0.1 * j, 0.45 + 0.05 * j, 0.05), (1.2 + 0.4 * j, 0.3 + 0.2 * j, 0.05), (2.2 + 0.5 * j, 0.2 + 0.25 * j, 0.05)], 172 + j, 14, r=0.07, m=GRAINH, trail=trailm)
    cams = cuts([(1, (-0.8, -4.5, 0.9), (-0.6, 0, 0.5), 38, (-0.6, -4.2, 0.9), (-0.4, 0, 0.5)),
                 (83, (1.0, -6.0, 1.4), (0, 0, 0.4), 32, (1.4, -5.6, 1.3), (0.4, 0, 0.4)),
                 (158, (0.4, -3.0, 0.7), (0.9, 0.4, 0.2), 36, (0.6, -2.8, 0.7), (1.3, 0.4, 0.2))])
    label(cams, "TOO HEAVY", 26, 82, bad=True)
    label(cams, "HOP", 106, 157)
    label(cams, "KNOCK ON", 165, N)


def dune_section(cx=0.0, H=4.0, y0=-3.0, y1=3.0, extra=0.0, m=DSAND):
    """Straight-crested dune cross-section built as one mesh (wind toward +x)."""
    Lw, Ls = H / TAN15, H / TAN33
    prof = [(cx - Lw - 2, 0), (cx - Lw, 0), (cx, H), (cx + Ls, 0), (cx + Ls + 2, 0)]
    v = []
    for (x, z) in prof:
        v += [(x, y0, z), (x, y1, z)]
    v += [(prof[0][0], y0, -0.5), (prof[-1][0], y0, -0.5), (prof[0][0], y1, -0.5), (prof[-1][0], y1, -0.5)]
    n = len(prof)
    f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)]
    a, b, c, d = 2 * n, 2 * n + 1, 2 * n + 2, 2 * n + 3
    f.append(tuple([a] + [2 * i for i in range(n)] + [b]))
    f.append(tuple([c, d] + [2 * i + 1 for i in reversed(range(n))]))
    return mesh_obj("dsec", v, f, [m])


def shot_climb():
    sky_day(1.0, top="#6FA8DC", bottom="#F4E2C0")
    box((80, 40, 0.2), (0, 0, -0.1), DSAND2)
    H = 4.0
    dune_section(0.0, H)
    wind_lines(0, 1, N, n=16, z0=1, z1=7, y=-5.5, seed=2)
    trailm = mat("trail_c", "#FFE2A0", emit=2.0, alpha=0.7)
    trailm.shadow_method = "NONE"
    rnd = random.Random(9)
    Lw = H / TAN15
    for k in range(10):
        y = rnd.uniform(-2.5, 2.5)
        xs = [-Lw + 1 + j * (Lw - 1) / 6 for j in range(7)]
        pts = [(x, y, max(0.0, H - (0 - x) * TAN15) + 0.08) for x in xs]
        hop_grain(pts, 20 + k * 6, 14, r=0.12, m=GRAINH, trail=trailm)
    # pile at the top grows
    P = empty((0, 0, H))
    pile = cyl(1.0, 0.6, (0, 0, 0.3), DSAND, verts=4, r2=0.02)
    pile.rotation_euler = (0, 0, math.radians(45))
    pile.scale = (1.0, 2.0, 1.0)
    pile.parent = P
    key(P, "scale", 1, (0.01, 1, 0.01))
    key(P, "scale", 90, (0.4, 1, 0.4))
    key(P, "scale", N, (1, 1, 1))
    cams = cuts([(1, (-9, -12, 3.5), (-6, 0, 1.6), 30, (-8, -11, 3.4), (-5, 0, 1.6)),
                 (82, (2.0, -9.5, 5.2), (0, 0, 4.0), 34, (2.2, -9.0, 5.0), (0, 0, 4.0))])
    label(cams, "GENTLE SLOPE", 53, 81)
    label(cams, "PILES UP", 97, N)


def sugar_heap(loc, f0, f1):
    E = empty(loc)
    c = cyl(1.0, 1.0, (0, 0, 0.5), SUGAR, verts=40, r2=0.03)
    c.parent = E
    key(E, "scale", 1, (0.05, 0.05, 0.05))
    key(E, "scale", f0, (0.05, 0.05, 0.05))
    key(E, "scale", f1, (0.6, 0.6, 0.4))
    return E


def shot_slip():
    sky_day(1.0, top="#6FA8DC", bottom="#F4E2C0")
    box((80, 40, 0.2), (0, 0, -0.1), DSAND2)
    H = 4.0
    dune_section(0.0, H)
    # over-steep cornice at the crest
    C = empty((0, 0, H))
    pr = [(-1.2, 0.0), (0.0, 0.0), (1.0, -0.15), (-0.2, 0.8)]
    v = [(x, y, z) for (x, z) in pr for y in (-2.8, 2.8)]
    f = [(0, 2, 4, 6), (1, 7, 5, 3), (0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6), (6, 7, 1, 0)]
    corn = mesh_obj("corn", v, f, [DSAND])
    corn.parent = C
    key(C, "location", 1, (0, 0, H))
    key(C, "location", 148, (0.2, 0, H))
    key(C, "location", 182, (H / TAN33 * 0.85, 0, 0.5))
    key(C, "rotation_euler", 148, (0, 0, 0))
    key(C, "rotation_euler", 182, (0, math.radians(33), 0))
    rnd = random.Random(4)
    for i in range(50):
        y = rnd.uniform(-2.6, 2.6)
        b = ball(rnd.uniform(0.06, 0.12), (0.4, y, H), GRAIN, seg=8)
        f = 150 + rnd.randint(0, 20)
        key(b, "location", 1, (0.4, y, H - 0.05))
        key(b, "location", f, (0.4, y, H - 0.05))
        d = rnd.uniform(0.6, 1.0)
        key(b, "location", f + 26, (0.4 + d * H / TAN33, y, (1 - d) * H + 0.1))
    dust = mat("dust_d", "#E8C890", rough=1, alpha=0.45)
    dust.shadow_method = "NONE"
    for k in range(4):
        puffs((3.0, -2 + k * 1.3, 1.6), 160, 210, every=6, m=dust, r=(0.3, 0.6), drift=(1.0, 0, 0.8), life=30, seed=k)
    # angle marker on the slip face
    Ls = H / TAN33
    seg((Ls, -3.05, 0.02), (0, -3.05, H), 0.05, ANGLEM)
    seg((Ls, -3.05, 0.02), (Ls - 2.2, -3.05, 0.02), 0.05, ANGLEM)
    # sugar heap set
    SX = 60.0
    box((14, 10, 0.4), (SX, 0, -0.2), TABLED, bevel=0.03)
    box((30, 0.2, 12), (SX, 5, 5), mat("kwall_d", "#4A5462", rough=0.9))
    sugar_heap((SX, 0, 0.0), 205, N)
    sp = empty((SX - 0.3, 0, 1.7))
    for o in (ball(0.35, (0, 0, 0), SPOON, seg=20, squash=0.35), cyl(0.05, 2.0, (-1.1, 0, 0.25), SPOON, rot=(0, math.radians(75), 0), verts=12)):
        o.parent = sp
    sp.rotation_euler = (0, math.radians(-25), 0)
    for i in range(60):
        b = ball(0.03, (SX - 0.1, rnd.uniform(-0.05, 0.05), 1.55), SUGAR, seg=6)
        f = 205 + (i % 30) * 3
        key(b, "location", 1, (SX - 0.1, 0, 1.55))
        key(b, "location", f, (SX - 0.1, 0, 1.55), ease=False)
        key(b, "location", f + 8, (SX, 0, 0.4 * min(1.0, (f - 205) / 84) + 0.05), ease=False)
        a = rnd.uniform(0, 6.28)
        rr = 0.6 * min(1.0, (f - 205) / 84) + 0.05
        key(b, "location", f + 16, (SX + rr * math.cos(a), rr * math.sin(a), 0.05))
    cams = cuts([(1, (6.5, -12, 6.0), (0.5, 0, 3.6), 32, (6.0, -11, 5.8), (0.5, 0, 3.6)),
                 (71, (Ls * 0.5, -10, 1.8), (Ls * 0.4, 0, 1.6), 34, (Ls * 0.5, -9.5, 1.8), (Ls * 0.4, 0, 1.6)),
                 (145, (9, -10, 4.5), (2, 0, 2.2), 30, (8.5, -9.4, 4.3), (2, 0, 2.0)),
                 (205, (SX + 0.9, -2.8, 1.1), (SX, 0, 0.5), 40, (SX + 0.8, -2.5, 1.05), (SX, 0, 0.5))])
    label(cams, "TOO STEEP", 50, 70, bad=True)
    label(cams, "30-35°", 89, 144)
    label(cams, "COLLAPSES", 150, 204, bad=True)
    label(cams, "LIKE SUGAR", 226, N)


def shot_walk():
    sky_day(1.1, top="#6FA8DC", bottom="#F4E2C0")
    sun = sun_obj()
    sun.rotation_euler = (math.radians(55), 0, math.radians(-30))
    D = terrain("walker", lambda x, y: barchan(0, 6, 14, 6)(x, y) - 0.3, -30, 30, -22, 22, 0.4, snow=99, steep=9, mats=[DSAND, DSAND, DSAND])
    terrain("flat", lambda x, y: 0.03 * math.sin(x * 2.2) + nz(x, y, 0.08, 0.04), -60, 90, -50, 50, 1.0, snow=99, steep=9, mats=[DSAND, DSAND, DSAND])
    key(D, "location", 1, (0, 0, 0))
    key(D, "location", 117, (0, 0, 0))
    key(D, "location", N, (26, 0, 0))
    # road ahead gets buried
    RX = 29.0
    box((4.0, 90, 0.08), (RX, 0, 0.0), ROADM)
    for k in range(-11, 12):
        box((0.15, 1.8, 0.02), (RX, k * 4.0, 0.05), LANEM)
    car((RX - 1, -30, 0.0), mat("car_d", "#C8302C", rough=0.3, metal=0.4), rotz=math.radians(90))
    # back-to-front arrows (sand moving over the crest)
    arrm = mat("arr_d", "#FFD24A", emit=2.5)
    for k, y in enumerate((-5, 0, 5)):
        A = empty((-14, y, 1.5))
        A.parent = D
        curve_tube([(-14, y, 2.4), (-6, y, 6.0), (2, y, 7.0), (6, y, 3.0)], 0.12, arrm).parent = D
        pop_in(D.children[-1], 20 + 6 * k, 10)
        pop_out(D.children[-1], 112, 6)
    for k in range(5):
        puffs(lambda f, k=k: (D.location.x + 6.5, -6 + 3 * k, 6.2), 150, 290, every=8, m=mat("spray_w", "#E8C890", rough=1, alpha=0.5), r=(0.15, 0.3), drift=(3, 0, 0.6), life=24, seed=k)
    wind_lines(10, 1, N, n=18, z0=1, z1=10, y=-16, seed=4)
    cams = cuts([(1, (-24, -26, 14), (0, 0, 3), 28, (-22, -24, 13), (0, 0, 3)),
                 (117, (8, -52, 18), (16, 0, 2), 30, (12, -50, 17), (20, 0, 2)),
                 (236, (RX + 10, -20, 5), (RX - 4, 0, 2), 28, (RX + 9, -18, 4.8), (RX - 3, 0, 2)),
                 (296, (RX + 14, -34, 10), (RX - 6, 0, 2), 26, (RX + 13, -32, 10), (RX - 6, 0, 2))])
    label(cams, "BACK TO FRONT", 28, 116)
    label(cams, "CREEPS", 148, 193)
    label(cams, "100 M A YEAR", 194, 235)
    label(cams, "ROAD BURIED", 258, 295, bad=True)
    label(cams, "FOLLOW", 300, N)


# ================================================================ KOLKATA UNDERWATER METRO
RIVW = mat("rivw_k", "#3F7FA8", rough=0.1, alpha=0.55)
RIVW.shadow_method = "NONE"
RIVTOP = mat("rivtop_k", "#5A8FB0", rough=0.08, metal=0.1)
LSAND = mat("lsand_k", "#B8A278", rough=0.95, noise=("#9E8862", 12))
CLAYK = mat("clayk_k", "#8E5E36", rough=0.9, noise=("#7A4E2C", 10))
CLAYK2 = mat("clayk2_k", "#7A4E2C", rough=0.9, noise=("#6A4224", 14))
SEGC = mat("segc_k", "#B8B4AA", rough=0.75, noise=("#A29E94", 25))
SEGC2 = mat("segc2_k", "#A8A49A", rough=0.75, noise=("#949086", 25))
GASK = mat("gask_k", "#1E1E20", rough=0.6)
WATERK = mat("waterk_k", "#4FA8E0", rough=0.05, emit=0.4, alpha=0.8)
WATERK.shadow_method = "NONE"
ARROWK = mat("arrowk_k", "#FF4A3A", emit=3.0)
ARROWG = mat("arrowg_k", "#FFD24A", emit=3.0)
SPONGE = mat("sponge_k", "#F2D24A", rough=0.9, noise=("#D8B830", 40))
BED_Z, SAND_Z, CLAY_Z = -6.0, -9.0, -60.0


def river_section(x0, x1, tz, r=1.6, ox=0.0, depth=10.0):
    """Cut-open river cross-section along x (camera looks toward +y). Tunnel axis at (y=0, z=tz)."""
    L = x1 - x0
    cx = ox + (x0 + x1) / 2
    blocks = [box((L, depth, -BED_Z), (cx, depth / 2, BED_Z / 2), RIVW),
              box((L, depth, SAND_Z - BED_Z), (cx, depth / 2, (BED_Z + SAND_Z) / 2), LSAND),
              box((L, depth, SAND_Z - CLAY_Z), (cx, depth / 2, (SAND_Z + CLAY_Z) / 2), CLAYK)]
    blocks[1].scale.z = abs(blocks[1].scale.z)
    box((L, 0.05, 0.4), (cx, depth / 2, 0.0), RIVTOP)
    for k in range(9):
        box((L, 0.02, 0.06), (cx, -0.01, SAND_Z - 1.6 * (k + 1)), CLAYK2)
    rnd = random.Random(2)
    for i in range(220):
        ball(rnd.uniform(0.08, 0.16), (cx + rnd.uniform(-L / 2, L / 2), -0.02, rnd.uniform(SAND_Z + 0.2, BED_Z - 0.1)), random.Random(i).choice([LSAND, DSAND, DSAND2]), seg=8)
    hole = cyl(r + 0.35, L + 2, (cx, 0, tz), None, rot=(0, math.radians(90), 0), verts=48)
    hole.hide_render = True
    hole.display_type = "WIRE"
    for b in blocks[1:]:
        cut(b, hole)
    if tz > BED_Z - (r + 0.35):
        cut(blocks[0], hole)
    # tunnel lining, cut open at the front
    tube = cyl(r + 0.3, L, (cx, 0, tz), SEGC, rot=(0, math.radians(90), 0), verts=48)
    inner = cyl(r, L + 1, (cx, 0, tz), None, rot=(0, math.radians(90), 0), verts=48)
    front = box((L + 2, 4, 2 * r + 2), (cx, -2.0, tz), None)
    for c in (inner, front):
        c.hide_render = True
        c.display_type = "WIRE"
    cut(tube, inner)
    cut(tube, front)
    for k in range(int(L / 1.5)):
        t = torus(r + 0.02, 0.03, (ox + x0 + 0.75 + k * 1.5, 0, tz), GASK, rot=(0, math.radians(90), 0))
        cut(t, front)
    box((L, 2.2, 0.15), (cx, 0.9, tz - r + 0.4), mat("tfloor_k", "#5A554E", rough=0.9))
    # banks at both ends
    for sx in (-1, 1):
        box((30, depth, 70), (cx + sx * (L / 2 + 15), depth / 2, -35 + 3), BANKH)
    return tube


def shot_hook():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    kolkata()
    howrah()
    taxi_jam(0, -125, 60, f_move=None)
    SX = 3000.0
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    river_section(-40, 40, -14.0, ox=SX)
    T = metro_train((SX - 50, 0.9, -14.0 - 1.6 + 0.48), ncar=4)
    key(T, "location", 70, (SX - 42, 0.9, -13.12), ease=False)
    key(T, "location", N, (SX + 30, 0.9, -13.12), ease=False)
    for k in range(5):
        point_light((SX - 32 + k * 16, 0.6, -13.0), 60, color=(1.0, 0.9, 0.7))
    cams = cuts([(1, (-72, -9.0, 9.0), (-40, -1.5, 6.5), 22, (-70, -9.0, 9.0), (-40, -1.5, 6.6)),
                 (70, (SX - 16, -24, -4), (SX + 4, 0, -11), 24, (SX - 14, -23, -4.5), (SX + 6, 0, -11.5)),
                 (185, (SX + 2, -8.5, -12.4), (SX + 8, 1, -13.2), 28, (SX + 4, -8, -12.5), (SX + 10, 1, -13.2))])
    label(cams, "STUCK?", 1, 69, bad=True)
    label(cams, "UNDER RIVER", 138, 184)
    label(cams, "45 SECONDS", 227, N, size=0.9)


def drip_stream(x, z_top, z_bot, f0, f1, n=40, seed=0, y=0.3, spread=0.6):
    rnd = random.Random(seed)
    for i in range(n):
        b = ball(rnd.uniform(0.07, 0.12), (x, y, z_top), WATERK, seg=8)
        per = rnd.randint(10, 16)
        dx = rnd.uniform(-spread, spread)
        f = f0 + rnd.randint(0, per)
        key(b, "location", 1, (x + dx, y, z_top), ease=False)
        hide_at(b, 1) if f0 > 1 else None
        while f < f1:
            key(b, "location", f, (x + dx, y, z_top), ease=False)
            key(b, "location", f + per - 1, (x + dx * 1.3, y, z_bot), ease=False)
            f += per
        vis(b, f0, f1 + 1)


def shot_leak():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    tz = -7.6
    river_section(-30, 30, tz, r=1.3)
    # flood: water rises in the tunnel
    W = empty((0, 0.2, tz - 1.3 + 0.25))
    wb = box((60, 2.4, 1.0), (0, 0, 0.5), WATERK)
    wb.parent = W
    key(W, "scale", 1, (1, 1, 0.01))
    key(W, "scale", 190, (1, 1, 0.01))
    key(W, "scale", N, (1, 1, 2.1))
    for k, x in enumerate((-6, -1, 4)):
        drip_stream(x, tz + 1.1, tz - 1.0, 185, N, n=30, seed=k)
    # seeping water through the sand (macro)
    rnd = random.Random(7)
    for i in range(40):
        x = rnd.uniform(-4, 4)
        b = ball(0.07, (x, -0.06, BED_Z), WATERK, seg=8)
        f = 65 + rnd.randint(0, 40)
        key(b, "location", 1, (x, -0.06, BED_Z - 0.1))
        key(b, "location", f, (x, -0.06, BED_Z - 0.1))
        key(b, "location", f + 45, (x + rnd.uniform(-0.5, 0.5), -0.06, tz + 1.4))
    cams = cuts([(1, (-12, -20, -2), (2, 0, -7.5), 24, (-10, -19, -2.5), (3, 0, -7.5)),
                 (65, (0.5, -9.5, -6.8), (0, 0, -7.4), 32, (0.4, -9.0, -6.9), (0, 0, -7.6)),
                 (150, (-6, -9.5, -6.5), (0, 0.5, -8.2), 26, (-5.5, -9.0, -6.6), (0, 0.5, -8.2))])
    label(cams, "RISKY", 46, 64, bad=True)
    label(cams, "LEAKY SAND", 116, 149, bad=True)
    label(cams, "FLOODS", 207, N, bad=True)


def shot_clay():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    tz = -15.0
    river_section(-30, 30, tz)
    # dimension marker riverbed -> tunnel crown
    x = 6.0
    seg((x, -0.3, BED_Z), (x, -0.3, tz + 1.95), 0.07, ARROWG)
    for zz in (BED_Z, tz + 1.95):
        seg((x - 0.6, -0.3, zz), (x + 0.6, -0.3, zz), 0.07, ARROWG)
    # water blocked at the clay top: drops stop
    rnd = random.Random(3)
    for i in range(30):
        xx = rnd.uniform(-5, 5)
        b = ball(0.08, (xx, -0.06, BED_Z), WATERK, seg=8)
        f = 135 + rnd.randint(0, 30)
        key(b, "location", 1, (xx, -0.06, BED_Z - 0.2))
        key(b, "location", f, (xx, -0.06, BED_Z - 0.2))
        key(b, "location", f + 25, (xx, -0.06, SAND_Z + 0.15))
    # clay pot analogy
    PX = 80.0
    box((10, 8, 0.4), (PX, 0, -0.2), TABLED, bevel=0.03)
    box((30, 0.2, 12), (PX, 5, 5), mat("kwall_k", "#4A5462", rough=0.9))
    pot = cyl(0.8, 1.2, (PX, 0, 0.6), CLAYK, verts=48, r2=0.6)
    inner = cyl(0.7, 1.2, (PX, 0, 0.75), None, verts=48, r2=0.52)
    inner.hide_render = True
    cut(pot, inner)
    torus(0.6, 0.06, (PX, 0, 1.2), CLAYK)
    cyl(0.6, 0.04, (PX, 0, 1.05), WATERK, verts=40)
    box((1.2, 1.2, 0.02), (PX, 0, 0.01), mat("dry_k", "#9A7A5A", rough=0.95))
    cams = cuts([(1, (-12, -24, -4), (3, 0, -11), 24, (-10, -23, -4.5), (4, 0, -11.5)),
                 (48, (8.5, -14, -9.5), (5, 0, -10.5), 30, (8.2, -13.4, -9.6), (5, 0, -10.6)),
                 (126, (-2, -12, -7.6), (0, 0, -8.6), 30, (-1.8, -11.5, -7.7), (0, 0, -8.8)),
                 (195, (PX + 1.4, -4.0, 1.8), (PX, 0, 0.8), 34, (PX + 1.2, -3.6, 1.7), (PX, 0, 0.8))])
    label(cams, "DEEPER", 30, 47)
    label(cams, "13 M+", 64, 125)
    label(cams, "CLAY BLOCKS", 144, 194)
    label(cams, "CLAY POT", 208, N)


def shot_tbm():
    sky_day(1.0, top="#4F86C0", bottom="#F2DCC0")
    tz = -15.0
    r = 1.6
    # tunnel only behind the machine: section from -30 to the face
    river_section(-30, 30, tz)
    face = box((40, 10, 3.9), (22.0, 1.0, tz), CLAYK)
    face.scale.y = 1.0
    T = tbm((0, 0, tz - r), rotz=math.radians(-90), f_spin=(1, None), r=r)
    key(T, "location", 1, (-2, 0, tz - r))
    key(T, "location", N, (4, 0, tz - r))
    key(face, "location", 1, (22.0 - 2 + 2, 1.0, tz))
    key(face, "location", N, (22.0 + 4 + 2, 1.0, tz))
    face.location.x = 22.0
    # pressure arrows at the face: machine pushes, soil pushes back
    for k, dz in enumerate((-1.0, 0.0, 1.0)):
        A = empty((2.4, -1.9, tz + dz))
        A.parent = T
        a1 = cyl(0.07, 1.0, (0, 0, 0), ARROWG, rot=(0, math.radians(90), 0), verts=12)
        a2 = cyl(0.18, 0.3, (0.6, 0, 0), ARROWG, rot=(0, math.radians(90), 0), verts=16, r2=0.0)
        for o in (a1, a2):
            o.parent = A
        A.location = (-1.9, 2.4 + 0.0, r + dz) if False else A.location
        pop_in(A, 100 + 3 * k, 8)
    for k, dz in enumerate((-1.0, 0.0, 1.0)):
        B = empty((7.4, -1.9, tz + dz))
        B.parent = T
        b1 = cyl(0.07, 1.0, (0, 0, 0), ARROWK, rot=(0, math.radians(90), 0), verts=12)
        b2 = cyl(0.18, 0.3, (-0.6, 0, 0), ARROWK, rot=(0, math.radians(-90), 0), verts=16, r2=0.0)
        for o in (b1, b2):
            o.parent = B
        pop_in(B, 112 + 3 * k, 8)
    for k in range(4):
        point_light((-24 + k * 7, 0.6, tz + 0.6), 50, color=(1.0, 0.85, 0.6))
    cams = cuts([(1, (-6, -24, -11), (0, 0, -14.5), 28, (-4, -23, -11.5), (2, 0, -14.5)),
                 (69, (3.0, -7.5, -14.2), (2.0, 0, -14.6), 30, (3.4, -7.0, -14.2), (2.6, 0, -14.6)),
                 (97, (8, -12, -12), (3.5, 0, -14.8), 28, (8.5, -11.5, -12.2), (4.2, 0, -14.8))])
    label(cams, "2 MACHINES", 7, 68)
    label(cams, "CHEWS", 69, 96)
    label(cams, "PUSHES BACK", 109, 167)
    label(cams, "NO CAVE-IN", 168, N)


def ring_seg(x, a0, a1, R0=1.6, R1=1.9, w=1.4, m=SEGC, n=12):
    v, f = [], []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        for R in (R0, R1):
            for dx in (-w / 2, w / 2):
                v.append((dx, R * math.cos(a), R * math.sin(a)))
    for i in range(n):
        b = i * 4
        q = [b + k for k in range(4)]
        nq = [b + 4 + k for k in range(4)]
        f += [(q[0], q[1], nq[1], nq[0]), (q[2], nq[2], nq[3], q[3]), (q[0], nq[0], nq[2], q[2]), (q[1], q[3], nq[3], nq[1])]
    f += [(0, 2, 3, 1), (4 * n, 4 * n + 1, 4 * n + 3, 4 * n + 2)]
    o = mesh_obj("rseg", v, f, [m])
    o.location.x = x
    return o


def shot_rings():
    sky_day(0.6, top="#2A3442", bottom="#4A5462")
    box((40, 40, 0.2), (0, 0, -2.2), mat("tfl_r", "#3A3A3E", rough=0.9))
    # ring assembly: 6 segments, previous rings already built behind
    for k in range(5):
        for j in range(6):
            ring_seg(-1.5 * (k + 1), j * math.pi / 3 + 0.01, (j + 1) * math.pi / 3 - 0.01, m=SEGC if (j + k) % 2 else SEGC2)
    for j in range(6):
        a0, a1 = j * math.pi / 3 + 0.01, (j + 1) * math.pi / 3 - 0.01
        s = ring_seg(0.0, a0, a1, m=SEGC if j % 2 else SEGC2)
        am = (a0 + a1) / 2
        E = empty((0, 0, 0))
        s.parent = E
        f = 27 + j * 9
        key(E, "location", 1, (0.0, 1.5 * math.cos(am), 1.5 * math.sin(am)))
        key(E, "location", f, (0.0, 1.5 * math.cos(am), 1.5 * math.sin(am)))
        key(E, "location", f + 8, (0, 0, 0))
        vis(E, f, N + 1)
        s.hide_render = False
    point_light((3, 0, 0), 120, color=(1.0, 0.9, 0.75))
    # macro joint with swelling gasket
    JX = 40.0
    box((2.0, 1.6, 1.2), (JX - 1.06, 0, 0), SEGC, bevel=0.03)
    box((2.0, 1.6, 1.2), (JX + 1.06, 0, 0), SEGC2, bevel=0.03)
    G = empty((JX, -0.6, 0))
    gs = box((0.12, 0.2, 1.1), (0, 0, 0), GASK, bevel=0.03)
    gs.parent = G
    key(G, "scale", 1, (0.6, 1, 1))
    key(G, "scale", 159, (0.6, 1, 1))
    key(G, "scale", 185, (1.0, 1.6, 1))
    rnd = random.Random(5)
    for i in range(20):
        z = rnd.uniform(-0.5, 0.5)
        b = ball(0.05, (JX, -1.6, z), WATERK, seg=8)
        f = 130 + i * 2
        key(b, "location", 1, (JX, -1.6, z))
        key(b, "location", f, (JX, -1.6, z))
        key(b, "location", f + 20, (JX, -0.75, z))
        hide_at(b, 200)
    # sponge analogy
    SX = 80.0
    box((10, 8, 0.4), (SX, 0, -0.2), TABLED, bevel=0.03)
    box((30, 0.2, 12), (SX, 5, 5), mat("kwall_r", "#4A5462", rough=0.9))
    cyl(1.2, 0.12, (SX, 0, 0.06), WATERK, verts=40)
    S = empty((SX, 0, 0.12))
    sb = box((1.0, 0.7, 0.3), (0, 0, 0.15), SPONGE, bevel=0.05)
    sb.parent = S
    key(S, "scale", 212, (1, 1, 1))
    key(S, "scale", 240, (1.25, 1.25, 1.6))
    # finished tunnel under river with the train
    RX = 3000.0
    river_section(-40, 40, -14.0, ox=RX)
    T = metro_train((RX - 30, 0.9, -13.12), ncar=4)
    key(T, "location", 291, (RX - 30, 0.9, -13.12), ease=False)
    key(T, "location", N, (RX + 30, 0.9, -13.12), ease=False)
    for k in range(5):
        point_light((RX - 32 + k * 16, 0.6, -13.0), 60, color=(1.0, 0.9, 0.7))
    cams = cuts([(1, (5.5, -2.4, 1.2), (-1.0, 0, 0), 26, (5.0, -2.2, 1.1), (-1.0, 0, 0)),
                 (112, (JX + 0.6, -3.6, 0.9), (JX, 0, 0), 36, (JX + 0.5, -3.3, 0.8), (JX, 0, 0)),
                 (212, (SX + 1.6, -3.6, 1.6), (SX, 0, 0.3), 34, (SX + 1.4, -3.3, 1.5), (SX, 0, 0.3)),
                 (291, (RX - 16, -24, -4), (RX + 4, 0, -11), 24, (RX - 14, -23, -4.5), (RX + 6, 0, -11.5))])
    label(cams, "6 PIECES", 43, 111)
    label(cams, "SWELLS SHUT", 159, 211)
    label(cams, "LIKE A SPONGE", 225, 290)
    label(cams, "INDIA'S FIRST", 295, 354)
    label(cams, "FOLLOW", 355, N)


# ================================================================ FIREWORKS (trending: New Year)
FWC = {"red": mat("fwr_f", "#FF2A18", emit=9.0), "green": mat("fwg_f", "#2AFF4A", emit=8.0),
       "gold": mat("fwy_f", "#FFB020", emit=9.0), "blue": mat("fwb_f", "#2A5AFF", emit=10.0),
       "white": mat("fww_f", "#FFFFFF", emit=10.0), "yellow": mat("fwye_f", "#FFE020", emit=9.0)}
FWRGB = {"red": (1.0, 0.2, 0.1), "green": (0.2, 1.0, 0.3), "gold": (1.0, 0.7, 0.2), "blue": (0.2, 0.35, 1.0),
         "white": (1, 1, 1), "yellow": (1.0, 0.9, 0.2)}
NIGHTW = mat("nightw_f", "#0E1220", rough=0.9)
WINF = mat("winf_f", "#FFD27A", emit=3.0)
PAPER = mat("paper_f", "#B88A52", rough=0.9, noise=("#9E7444", 20))
POWDER = mat("powder_f", "#1A1A1C", rough=1.0, noise=("#2A2A2C", 40))
PELLET = mat("pellet_f", "#5A5650", rough=1.0, noise=("#4A4640", 30))
TUBEF = mat("tubef_f", "#3A4A3A", rough=0.7)
BLUEFL = mat("bluefl_f", "#3A7AFF", emit=6.0, alpha=0.8)
BLUEFL.shadow_method = "NONE"
YELFL = mat("yelfl_f", "#FFC020", emit=8.0, alpha=0.85)
YELFL.shadow_method = "NONE"
SPARKF = mat("spark_f", "#FFE8A0", emit=10.0)


def night_sky(strength=0.12):
    sky_day(strength, top="#05081A", bottom="#1A2240")


def skyline(ox=0.0, oy=60.0, n=26, seed=3, w=120.0):
    rnd = random.Random(seed)
    x = ox - w / 2
    while x < ox + w / 2:
        bw, h = rnd.uniform(4, 9), rnd.uniform(10, 45)
        y = oy + rnd.uniform(-6, 6)
        box((bw, 6, h), (x + bw / 2, y, h / 2), NIGHTW)
        for k in range(int(h / 2.2)):
            for j in range(int(bw / 1.6)):
                if rnd.random() < 0.35:
                    box((0.6, 0.05, 0.8), (x + 0.8 + j * 1.6, y - 3.03, 1.5 + k * 2.2), WINF)
        x += bw + rnd.uniform(0.5, 2.5)
    box((400, 400, 0.2), (ox, oy, -0.1), mat("ground_f", "#0A0C12", rough=0.9))


def fw_burst(c, f0, color, n=70, R=9.0, life=46, seed=0, trail=2, light=True):
    rnd = random.Random(seed)
    m = FWC[color]
    for i in range(n):
        u, v = rnd.uniform(-1, 1), rnd.uniform(0, 2 * math.pi)
        d = Vector((math.sqrt(1 - u * u) * math.cos(v), math.sqrt(1 - u * u) * math.sin(v), u))
        rr = R * rnd.uniform(0.85, 1.0)
        for t in range(trail + 1):
            b = ball(0.16 * (1 - 0.3 * t), c, m, seg=6)
            fs = f0 + 2 * t
            key(b, "scale", 1, (0, 0, 0))
            key(b, "scale", fs, (0, 0, 0))
            key(b, "scale", fs + 1, (1, 1, 1))
            key(b, "location", fs, c)
            p = Vector(c) + d * rr
            key(b, "location", fs + 14, tuple(p))
            key(b, "location", fs + life, tuple(p + Vector((0, 0, -2.5))))
            key(b, "scale", fs + life - 10, (0.8, 0.8, 0.8))
            key(b, "scale", fs + life, (0, 0, 0))
    if light:
        L = bpy.data.lights.new("fwl", "POINT")
        L.color = FWRGB[color]
        L.shadow_soft_size = 2.0
        o = bpy.data.objects.new("fwl", L)
        bpy.context.collection.objects.link(o)
        o.location = c
        for f, e in ((1, 0), (f0, 0), (f0 + 3, 60000), (f0 + 30, 15000), (f0 + life, 0)):
            L.energy = e
            L.keyframe_insert("energy", frame=f)


def rocket_trail(x, y, z0, z1, f0, f1, m=SPARKF):
    b = ball(0.12, (x, y, z0), m, seg=6)
    key(b, "location", 1, (x, y, z0 - 50))
    key(b, "location", f0, (x, y, z0))
    key(b, "location", f1, (x, y, z1))
    hide_at(b, f1 + 1)
    for k in range(6):
        s = ball(0.06, (x, y, z0), m, seg=6)
        key(s, "location", 1, (x, y, z0 - 50))
        key(s, "location", f0 + k, (x, y, z0))
        key(s, "location", f1 + k, (x, y, z1 - 0.5 * k))
        hide_at(s, f1 + k + 1)


def shot_hook():
    night_sky()
    skyline()
    for k in range(5):
        man((-4 + k * 2.0, -2.0, 0.0), shirt=SHIRTS_H[k % 4], arms_fwd=False)
    shows = [(70, "gold", (-14, 50, 38)), (151, "red", (6, 50, 42)), (168, "green", (-10, 55, 48)), (188, "gold", (14, 52, 36)), (24, "blue", (12, 58, 46))]
    for k, (f, col, c) in enumerate(shows):
        rocket_trail(c[0], c[1], 0, c[2], f - 22, f)
        fw_burst(c, f, col, R=16, n=90, seed=k)
    cams = cuts([(1, (0, -16, 3.0), (0, 60, 30), 26, (0, -15, 3.0), (0, 60, 32)),
                 (89, (6, -8, 1.6), (-2, 0, 1.6), 30, (5.5, -7.4, 1.6), (-2, 0, 1.6)),
                 (145, (-6, -2, 2.0), (2, 50, 40), 22, (-6, -1.5, 2.0), (4, 50, 41))])
    label(cams, "NEW YEAR", 66, 88)
    label(cams, "HOW?", 128, 144)
    label(cams, "RED? GREEN?", 151, N)


def burner(x, y, z, r=0.5, m=BLUEFL, n=24, h=0.35):
    out = []
    for i in range(n):
        a = i * 2 * math.pi / n
        c = cyl(0.06, h, (x + r * math.cos(a), y + r * math.sin(a), z + h / 2), m, verts=10, r2=0.0)
        out.append(c)
    return out


def shot_flame():
    sky_day(0.4, top="#1A1E26", bottom="#2A2E36")
    box((12, 10, 0.9), (0, 1.0, -0.45), COUNTER, bevel=0.02)
    box((14, 0.1, 6), (0, 6.0, 2.0), mat("ktile_f", "#3E5A6A", rough=0.4, noise=("#4E6A7A", 30)))
    box((2.4, 1.6, 0.14), (0, 0, 0.07), BLACKC, bevel=0.03)
    torus(0.5, 0.06, (0, 0, 0.2), ALUMD)
    cyl(0.3, 0.06, (0, 0, 0.2), BLACKC, verts=32)
    for d in (-0.45, 0.45):
        box((1.4, 0.06, 0.06), (0, d, 0.42), BLACKC)
        box((0.06, 1.4, 0.06), (d, 0, 0.42), BLACKC)
    blue = burner(0, 0, 0.22)
    yel = burner(0, 0, 0.22, m=YELFL, h=0.42)
    for o in blue:
        vis_ranges(o, [(1, 100), (150, N + 1)])
    for o in yel:
        vis_ranges(o, [(100, 150)])
    point_light((0, 0, 0.6), 30, color=(0.3, 0.5, 1.0))
    # salt from a spoon
    sp = empty((0.2, -0.1, 1.6))
    for o in (ball(0.18, (0, 0, 0), STEELB, seg=16, squash=0.35), cyl(0.03, 1.0, (0.55, 0, 0.12), STEELB, rot=(0, math.radians(75), 0), verts=10)):
        o.parent = sp
    sp.rotation_euler = (0, math.radians(30), 0)
    rnd = random.Random(2)
    for i in range(40):
        b = ball(0.025, (0.1, -0.1, 1.5), mat("salt_f", "#F4F4F0", rough=0.4), seg=6)
        f = 70 + i
        key(b, "location", 1, (0.1, -0.1, 1.5))
        key(b, "location", f, (0.1, -0.1, 1.5))
        key(b, "location", f + 10, (0.1 + rnd.uniform(-0.3, 0.3), -0.1 + rnd.uniform(-0.3, 0.3), 0.3))
        hide_at(b, f + 11)
    cams = cuts([(1, (1.6, -3.0, 1.4), (0, 0, 0.5), 32, (1.4, -2.7, 1.3), (0, 0, 0.5)),
                 (68, (0.9, -1.8, 0.7), (0, 0, 0.45), 40, (0.8, -1.6, 0.65), (0, 0, 0.45)),
                 (126, (-1.4, -2.4, 1.0), (0, 0, 0.5), 34, (-1.2, -2.2, 0.95), (0, 0, 0.5))])
    label(cams, "SALT", 21, 67)
    label(cams, "YELLOW!", 105, 125)
    label(cams, "OWN COLOUR", 176, N)


def pellet_glow(loc, color, f0, s=0.35):
    p = ball(s, loc, PELLET, seg=16)
    g = ball(s * 1.2, loc, FWC[color], seg=16)
    pop_in(g, f0, 6)
    L = bpy.data.lights.new("pl", "POINT")
    L.color = FWRGB[color]
    o = bpy.data.objects.new("pl", L)
    bpy.context.collection.objects.link(o)
    o.location = (loc[0], loc[1] - 0.6, loc[2] + 0.4)
    for f, e in ((1, 0), (f0, 0), (f0 + 4, 120)):
        L.energy = e
        L.keyframe_insert("energy", frame=f)
    puffs((loc[0], loc[1], loc[2] + s), f0 + 2, N, every=5, m=SMK, r=(0.03, 0.07), drift=(0, 0, 0.8), spread=0.1, life=20, seed=int(loc[0] * 10) % 97)
    return p


def shot_stars():
    sky_day(0.2, top="#10141C", bottom="#1A1E26")
    box((14, 10, 0.4), (0, 0, -0.2), mat("lab_f", "#2A2C30", rough=0.6))
    box((30, 0.2, 12), (0, 5, 5), mat("labw_f", "#1E222A", rough=0.9))
    names = [("red", 1), ("green", 39), ("yellow", 66), ("blue", 101)]
    for k, (col, f) in enumerate(names):
        pellet_glow((-2.1 + k * 1.4, 0, 0.35), col, f)
    # heap of stars
    HX = 40.0
    box((14, 10, 0.4), (HX, 0, -0.2), mat("lab2_f", "#2A2C30", rough=0.6))
    box((30, 0.2, 12), (HX, 5, 5), mat("labw2_f", "#1E222A", rough=0.9))
    rnd = random.Random(4)
    for i in range(80):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 1.2)
        z = 0.12 + (1.2 - r) * 0.5 + rnd.uniform(0, 0.1)
        ball(0.12, (HX + r * math.cos(a), r * math.sin(a), z), PELLET, seg=10)
    point_light((HX + 1, -2, 2.5), 200, color=(1.0, 0.85, 0.7))
    cams = cuts([(1, (-2.1, -3.0, 0.9), (-2.1, 0, 0.4), 40, (-1.9, -2.8, 0.85), (-1.9, 0, 0.4)),
                 (39, (-0.7, -3.0, 0.9), (-0.7, 0, 0.4), 40, (-0.5, -2.8, 0.85), (-0.5, 0, 0.4)),
                 (66, (0.7, -3.0, 0.9), (0.7, 0, 0.4), 40, (0.9, -2.8, 0.85), (0.9, 0, 0.4)),
                 (101, (0.0, -5.5, 1.6), (0.0, 0, 0.5), 34, (0.0, -5.0, 1.5), (0.0, 0, 0.5)),
                 (132, (HX + 1.6, -3.4, 1.8), (HX, 0, 0.4), 34, (HX + 1.4, -3.0, 1.7), (HX, 0, 0.4))])
    label(cams, "STRONTIUM", 1, 38)
    label(cams, "BARIUM", 39, 65)
    label(cams, "SODIUM", 66, 100)
    label(cams, "COPPER", 101, 131)
    label(cams, "STARS", 196, N)


def shell_model(loc, cutaway=True, R=1.0, seed=1):
    S = empty(loc)
    sh = ball(R, (0, 0, 0), PAPER, seg=32)
    sh.parent = S
    if cutaway:
        c = box((2.5 * R, 2.5 * R, 2.5 * R), (0, -1.25 * R, 0), None)
        c.parent = S
        c.hide_render = True
        c.display_type = "WIRE"
        cut(sh, c)
        inner = ball(R * 0.92, (0, 0, 0), None, seg=32)
        inner.parent = S
        inner.hide_render = True
        inner.display_type = "WIRE"
        cut(sh, inner)
    rnd = random.Random(seed)
    cols = ["red", "green", "gold", "blue"]
    for i in range(34):
        u, v = rnd.uniform(-1, 1), rnd.uniform(0, math.pi)
        rr = R * rnd.uniform(0.55, 0.8)
        p = (rr * math.sqrt(1 - u * u) * math.cos(v), rr * math.sqrt(1 - u * u) * math.sin(v) * 0.2 + 0.05, rr * u)
        b = ball(0.12 * R, p, mat("st_%s" % cols[i % 4], {"red": "#B83A2A", "green": "#3A9A4A", "gold": "#C89A3A", "blue": "#3A5AB8"}[cols[i % 4]], rough=0.9), seg=10)
        b.parent = S
    bc = ball(0.35 * R, (0, 0.05, 0), POWDER, seg=16)
    bc.parent = S
    fz = cyl(0.04 * R, 0.6 * R, (0, 0.05, R * 0.75), mat("fuse_f", "#6A4A2A", rough=0.9), verts=8)
    fz.parent = S
    return S


def shot_shell():
    sky_day(0.25, top="#10141C", bottom="#1A1E26")
    box((14, 10, 0.4), (0, 0, -1.4), mat("lab3_f", "#2A2C30", rough=0.6))
    box((30, 0.2, 12), (0, 5, 4), mat("labw3_f", "#1E222A", rough=0.9))
    S = shell_model((0, 0, 0))
    point_light((1.5, -2.5, 1.5), 150, color=(1.0, 0.85, 0.7))
    # mortar tube cutaway with lift charge
    MX = 40.0
    box((20, 20, 0.2), (MX, 0, -0.1), mat("grass_f", "#1E2A1A", rough=0.95))
    tube = cyl(0.85, 4.0, (MX, 0, 2.0), TUBEF, verts=40)
    ti = cyl(0.75, 4.2, (MX, 0, 2.1), None, verts=40)
    tc = box((3, 2, 5), (MX, -1.0, 2.0), None)
    for c in (ti, tc):
        c.hide_render = True
        c.display_type = "WIRE"
        cut(tube, c)
    lift = cyl(0.72, 0.3, (MX, 0, 0.25), POWDER, verts=32)
    hide_at(lift, 108)
    S2 = shell_model((MX, 0, 1.1), cutaway=False, R=0.7, seed=3)
    key(S2, "location", 1, (MX, 0, 1.1))
    key(S2, "location", 108, (MX, 0, 1.1))
    key(S2, "location", 128, (MX, 0, 30))
    flash = ball(0.6, (MX, 0, 0.45), FWC["gold"], seg=16)
    vis(flash, 108, 116)
    puffs((MX, 0, 4.0), 110, 150, every=3, m=SMK, r=(0.3, 0.6), drift=(0, 0, 2.5), life=30)
    # climbing shell in the night sky with fuse sparks
    CX = 120.0
    night_sky()
    skyline(ox=CX, oy=60)
    S3 = shell_model((CX, 0, 8), cutaway=False, R=0.7, seed=5)
    key(S3, "location", 155, (CX, 20, 12))
    key(S3, "location", N, (CX, 20, 24))
    for k in range(30):
        b = ball(0.04, (CX, 20, 12), SPARKF, seg=6)
        f = 155 + k * 2
        z = 12 + 12 * (f - 155) / (N - 155)
        key(b, "location", 1, (CX, 20, -50))
        key(b, "location", f, (CX, 20, z + 0.5))
        key(b, "location", f + 8, (CX + random.Random(k).uniform(-0.8, 0.8), 20, z - 0.5))
        hide_at(b, f + 9)
    cams = cuts([(1, (0.8, -4.2, 0.6), (0, 0, 0.1), 34, (0.6, -3.9, 0.55), (0, 0, 0.1)),
                 (76, (MX + 1.8, -5.5, 2.2), (MX, 0, 1.6), 30, (MX + 1.6, -5.0, 2.4), (MX, 0, 2.2)),
                 (155, (CX + 5, 6, 10), (CX, 20, 16), 30, (CX + 5, 6, 14), (CX, 20, 21))])
    label(cams, "STARS INSIDE", 43, 75)
    label(cams, "LIFT CHARGE", 80, 154)
    label(cams, "FUSE BURNS", 169, N)


def shot_burst():
    night_sky()
    skyline(ox=0, oy=60)
    # cutaway shell at the top, fuse spark reaching the burst charge
    C = (0, 20, 30)
    S = shell_model(C, cutaway=True, R=1.0, seed=7)
    spark = ball(0.08, (0, 20.05, 31.0), SPARKF, seg=8)
    key(spark, "location", 1, (0, 20.05, 31.05))
    key(spark, "location", 58, (0, 20.05, 30.35))
    hide_at(S, 89)
    hide_at(spark, 89)
    fw_burst(C, 89, "red", n=40, R=10, seed=1, light=True)
    fw_burst(C, 92, "gold", n=30, R=8, seed=2, light=False)
    for k, (f, col, c) in enumerate([(160, "green", (-18, 70, 50)), (172, "blue", (14, 72, 46)), (186, "gold", (-2, 80, 60)), (200, "red", (24, 76, 56))]):
        rocket_trail(c[0], c[1], 0, c[2], f - 20, f)
        fw_burst(c, f, col, R=11, seed=10 + k)
    cams = cuts([(1, (1.8, 15.2, 31.0), (0, 20, 30.2), 36, (1.6, 15.6, 30.9), (0, 20, 30.2)),
                 (89, (6, -6, 24), (0, 20, 30), 26, (5, -5, 24), (0, 20, 30)),
                 (165, (0, -20, 6), (0, 60, 40), 22, (0, -19, 6), (0, 60, 42))])
    label(cams, "BURST CHARGE", 58, 88)
    label(cams, "PERFECT BALL", 138, 164)
    label(cams, "EACH COLOUR", 187, N)


def shot_blue():
    sky_day(0.2, top="#10141C", bottom="#1A1E26")
    box((14, 10, 0.4), (0, 0, -0.2), mat("lab4_f", "#2A2C30", rough=0.6))
    box((30, 0.2, 12), (0, 5, 5), mat("labw4_f", "#1E222A", rough=0.9))
    ball(0.4, (0, 0, 0.4), PELLET, seg=16)
    gb = ball(0.6, (0, 0, 0.4), FWC["blue"], seg=16)
    gw = ball(0.6, (0, 0, 0.4), FWC["white"], seg=16)
    vis(gb, 1, 60)
    vis(gw, 60, 166)
    E = empty((0, 0, 0.4))
    gw.parent = E
    gw.location = (0, 0, 0)
    key(E, "scale", 58, (1, 1, 1))
    key(E, "scale", 80, (1.2, 1.2, 1.2))
    flames = burner(0, 0, 0.6, r=0.25, m=FWC["blue"], n=10, h=0.6)
    for o in flames:
        vis(o, 1, 58)
    flw = burner(0, 0, 0.6, r=0.3, m=FWC["white"], n=12, h=1.0)
    for o in flw:
        vis(o, 58, 166)
    L = bpy.data.lights.new("bl", "POINT")
    o = bpy.data.objects.new("bl", L)
    bpy.context.collection.objects.link(o)
    o.location = (0, -0.8, 1.0)
    for f, c, e in ((1, (0.2, 0.35, 1.0), 150), (57, (0.2, 0.35, 1.0), 150), (60, (1, 1, 1), 300)):
        L.color = c
        L.energy = e
        L.keyframe_insert("color", frame=f)
        L.keyframe_insert("energy", frame=f)
    # thermometer bar rising red
    T = empty((1.4, 0, 0.1))
    tb = box((0.12, 0.12, 1.0), (0, 0, 0.5), mat("therm_f", "#FF3A1A", emit=3.0))
    tb.parent = T
    box((0.2, 0.16, 1.3), (1.4, 0.02, 0.75), mat("thg_f", "#9FB8C8", alpha=0.3))
    key(T, "scale", 39, (1, 1, 0.3))
    key(T, "scale", 60, (1, 1, 1.25))
    # finale: city with bursts
    FX = 200.0
    night_sky()
    skyline(ox=FX, oy=60)
    for k, (f, col, c) in enumerate([(160, "blue", (FX - 12, 70, 50)), (170, "gold", (FX + 10, 72, 56)), (180, "red", (FX - 2, 80, 62)), (192, "green", (FX + 20, 76, 46))]):
        rocket_trail(c[0], c[1], 0, c[2], f - 18, f)
        fw_burst(c, f, col, R=11, seed=20 + k)
    cams = cuts([(1, (0.6, -3.2, 0.9), (0.3, 0, 0.6), 34, (0.5, -3.0, 0.9), (0.3, 0, 0.6)),
                 (91, (-0.6, -4.0, 1.0), (0.3, 0, 0.7), 34, (-0.5, -3.8, 1.0), (0.3, 0, 0.7)),
                 (166, (FX, -18, 6), (FX, 60, 42), 22, (FX, -17, 6), (FX, 60, 44))])
    label(cams, "HARDEST", 19, 51)
    label(cams, "TOO HOT", 52, 90, bad=True)
    label(cams, "FADES TO WHITE", 135, 165, bad=True)
    label(cams, "FOLLOW", 170, N)


# ================================================================ MOON ICE (space)
MOONM = mat("moon_m", "#9A9894", rough=0.95, noise=("#7E7C78", 6))
MOONS = mat("moons_m", "#8A8884", rough=0.95, noise=("#6E6C68", 12))
ICEM = mat("ice_m", "#CFEFFF", rough=0.1, alpha=0.75, emit=0.3)
FROST = mat("frost_m", "#CFE6F2", rough=0.4, emit=0.12)
MOLM = mat("mol_m", "#7FD0FF", emit=2.5)
WINDM = mat("wind_m", "#FFE07A", emit=4.0)
SATG = mat("satg_m", "#D9A43A", rough=0.3, metal=0.9)
SATP = mat("satp_m", "#1A2A5A", rough=0.2, metal=0.5)
FRIDGE = mat("fridge_m", "#E8EAEC", rough=0.3)
EARTHA = mat("eartha_m", "#7FB8FF", emit=1.2, alpha=0.18)
EARTHA.shadow_method = "NONE"


def dark_space(strength=0.3):
    space_sky(strength)
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#05070E")
    ramp.color_ramp.elements[1].color = lin("#020308")


def crater_fn(craters, noise_a=0.15):
    def f(x, y):
        z = nz(x, y, 0.15, noise_a) + nz(x, y, 0.6, noise_a * 0.3, 3.0)
        for cx, cy, R, d in craters:
            r = math.hypot(x - cx, y - cy)
            if r < R:
                z -= d * (1 - (r / R) ** 2)
            z += 0.18 * d * math.exp(-((r - R) / (0.25 * R)) ** 2)
        return z
    return f


def low_sun(elev=4.0, azim=-60.0, energy=6.0):
    s = sun_obj()
    s.rotation_euler = (math.radians(90 - elev), 0, math.radians(azim))
    s.data.energy = energy
    return s


def shot_glass():
    sky_day(1.2, top="#6FA8DC", bottom="#F4E2C0")
    box((10, 8, 0.4), (0, 0, -0.2), mat("tableg_m", "#B88A5A", rough=0.6, noise=("#9E7444", 15)), bevel=0.03)
    box((30, 0.2, 12), (0, 6, 5), mat("wallg_m", "#E8D8B8", rough=0.9))
    g = cyl(0.45, 1.3, (0, 0, 0.65), GLASSP, verts=48)
    W = empty((0, 0, 0.05))
    w = cyl(0.42, 1.0, (0, 0, 0.5), WATERK, verts=48)
    w.parent = W
    key(W, "scale", 1, (1, 1, 1.0))
    key(W, "scale", 100, (1, 1, 0.25))
    wisp = mat("wispg_m", "#FFFFFF", rough=1.0, alpha=0.35)
    wisp.shadow_method = "NONE"
    puffs(lambda f: (0, 0, 0.05 + 1.0 * max(0.25, 1 - 0.75 * f / 100)), 10, 100, every=4, m=wisp, r=(0.05, 0.12), drift=(0, 0, 1.4), spread=0.25, life=30)
    # airless Moon in space
    MX = 400.0
    ball(6, (MX, 30, 0), MOONM, seg=64)
    box((300, 1, 300), (MX, 60, 0), mat("void_m", "#000000", rough=1.0))
    for k in range(40):
        rr = random.Random(k)
        a, b = rr.uniform(0, 6.28), rr.uniform(-1, 1)
        p = (MX + 6.01 * math.sqrt(1 - b * b) * math.cos(a), 30 + 6.01 * math.sqrt(1 - b * b) * math.sin(a), 6.01 * b)
        ball(rr.uniform(0.3, 0.9), p, MOONS, seg=16, squash=0.2).rotation_euler = (math.acos(b), 0, a + math.pi / 2)
    cams = cuts([(1, (1.2, -3.6, 1.6), (0, 0, 0.7), 34, (1.0, -3.3, 1.5), (0, 0, 0.6)),
                 (102, (MX - 4, 10, 3), (MX, 30, 0), 30, (MX - 3.5, 11, 2.8), (MX, 30, 0))])
    label(cams, "DRIES UP", 80, 101, bad=True)
    label(cams, "NO AIR", 151, 188)
    label(cams, "ICE?", 189, N)


def molecule_orbit(c, R, f0, f1, escape=False, seed=0, n=24):
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        d = Vector((math.cos(a), 0, math.sin(a)))
        b = ball(0.08, c, MOLM, seg=8)
        f = f0 + rnd.randint(0, 20)
        base = Vector(c) + d * R
        key(b, "location", 1, tuple(base))
        key(b, "location", f, tuple(base))
        if escape:
            key(b, "location", f + 50, tuple(Vector(c) + d * (R + 6 + rnd.uniform(0, 3))))
        else:
            while f < f1:
                h = rnd.uniform(0.6, 1.2)
                side = Vector((-d.z, 0, d.x)) * rnd.uniform(-0.5, 0.5)
                key(b, "location", f + 8, tuple(base + d * h + side))
                key(b, "location", f + 16, tuple(base + side * 2))
                base = base + side * 2
                f += 16


def shot_air():
    dark_space()
    EX, MX = 0.0, 14.0
    ball(4.0, (EX, 0, 0), EARTH, seg=64)
    ball(4.8, (EX, 0, 0), EARTHA, seg=48)
    molecule_orbit((EX, 0, 0), 4.05, 8, N, seed=1, n=40)
    ball(1.1, (MX, 0, 0), MOONM, seg=48)
    molecule_orbit((MX, 0, 0), 1.12, 200, N, escape=True, seed=2, n=24)
    # thick arrows of gravity
    for k, (c, R, s) in enumerate(((EX, 4.0, 1.0), (MX, 1.1, 0.35))):
        for a in (0.6, 2.4):
            p = Vector((c + (R + 1.3) * math.cos(a), -0.5, (R + 1.3) * math.sin(a)))
            q = Vector((c + (R + 0.2) * math.cos(a), -0.5, (R + 0.2) * math.sin(a)))
            o = seg(tuple(p), tuple(q), 0.08 * s + 0.02, ARROWG)
            pop_in(o, 89 if k == 0 else 157, 8)
    cams = cuts([(1, (2.6, -7.0, 3.2), (2.0, 0, 3.0), 34, (2.4, -6.6, 3.1), (2.0, 0, 3.0)),
                 (64, (0, -16, 1), (0, 0, 0), 30, (0, -15, 1), (0, 0, 0)),
                 (138, (MX, -7, 0.5), (MX, 0, 0), 32, (MX, -6.6, 0.5), (MX, 0, 0)),
                 (212, (MX - 1, -14, 2), (MX + 2, 0, 1), 26, (MX - 1, -14, 2), (MX + 3, 0, 2))])
    label(cams, "ZIP FAST", 24, 63)
    label(cams, "HELD IN", 102, 137)
    label(cams, "6x WEAKER", 176, 211, bad=True)
    label(cams, "DRIFTED OFF", 233, N, bad=True)


def shot_sun():
    dark_space()
    low_sun(elev=35, azim=-40, energy=7.0)
    terrain("moonsurf", crater_fn([(8, 10, 5, 1.5), (-10, 16, 7, 2.0), (2, -4, 2, 0.5)]), -30, 30, -20, 40, 0.3, snow=99, steep=9, mats=[MOONM, MOONM, MOONM])
    I = empty((0, 0, 0.1))
    ib = box((0.9, 0.9, 0.7), (0, 0, 0.35), ICEM, bevel=0.12)
    ib.parent = I
    key(I, "scale", 1, (1, 1, 1))
    key(I, "scale", 86, (1, 1, 1))
    key(I, "scale", N, (0.2, 0.2, 0.15))
    vap = mat("vap_m", "#DFF4FF", rough=1.0, alpha=0.25)
    vap.shadow_method = "NONE"
    puffs((0, 0, 0.6), 86, N, every=2, m=vap, r=(0.03, 0.07), drift=(0.6, 0.4, 3.5), spread=0.4, life=26)
    cams = cuts([(1, (1.8, -3.6, 1.2), (0, 0, 0.4), 34, (1.6, -3.3, 1.1), (0, 0, 0.4)),
                 (86, (-1.4, -3.0, 0.7), (0, 0, 0.9), 30, (-1.3, -2.8, 0.7), (0, 0, 1.2))])
    label(cams, "NO MELTING", 57, 85)
    label(cams, "VAPOUR", 121, 137, bad=True, size=1.0)
    label(cams, "ESCAPES", 138, N, bad=True)


def shot_crater():
    dark_space()
    low_sun(elev=3.0, azim=-90, energy=8.0)
    # globe with axis
    GX = 300.0
    M = empty((GX, 0, 0))
    g = ball(3.0, (0, 0, 0), MOONM, seg=64)
    g.parent = M
    ax = cyl(0.05, 8.5, (0, 0, 0), ARROWG, verts=12)
    ax.parent = M
    M.rotation_euler = (0, math.radians(1.5), 0)
    key(M, "rotation_euler", 1, (0, math.radians(1.5), 0))
    key(M, "rotation_euler", 60, (0, math.radians(1.5), math.radians(40)))
    # polar crater landscape
    terrain("pole", crater_fn([(0, 12, 9, 4.0), (-16, 26, 6, 2.5), (14, 30, 7, 3.0)], 0.2), -40, 40, -10, 50, 0.35, snow=99, steep=9, mats=[MOONM, MOONM, MOONM])
    for i in range(120):
        rr = random.Random(i)
        a, r = rr.uniform(0, 6.28), rr.uniform(0, 5)
        x, y = r * math.cos(a), 12 + r * math.sin(a)
        box((0.18, 0.18, 0.03), (x, y, -4.0 * (1 - (r / 9) ** 2) + 0.03), FROST)
    cams = cuts([(1, (GX + 1, -12, 1), (GX, 0, 0), 30, (GX + 1, -11.5, 1), (GX, 0, 0)),
                 (61, (-20, -14, 8), (0, 14, -1), 24, (-18, -13, 7.5), (0, 14, -1)),
                 (120, (6, 2, 3.5), (0, 12, -3), 26, (5.5, 2.5, 3.2), (0, 12, -3.2)),
                 (218, (1.5, 9.0, -2.4), (0, 12, -3.8), 30, (1.4, 9.3, -2.5), (0, 12, -3.8))])
    label(cams, "BARELY TILTED", 28, 60, size=1.0)
    label(cams, "POLES", 75, 119)
    label(cams, "NEVER SUNLIT", 120, 217)
    label(cams, "-170°C", 228, N)


def shot_trap():
    dark_space()
    low_sun(elev=3.0, azim=-90, energy=8.0)
    terrain("pole2", crater_fn([(0, 12, 9, 4.0)], 0.2), -40, 40, -10, 50, 0.35, snow=99, steep=9, mats=[MOONM, MOONM, MOONM])
    # comet streak
    cm = ball(0.4, (-40, 30, 30), FROST, seg=16)
    key(cm, "location", 1, (-40, 40, 30))
    key(cm, "location", 34, (-4, 18, 0.5))
    hide_at(cm, 35)
    tail = curve_tube([(-40, 40, 30), (-22, 29, 15), (-4, 18, 0.5)], 0.12, mat("tail_m", "#BFE8FF", emit=2.5, alpha=0.5))
    vis(tail, 12, 36)
    # solar wind
    for i in range(30):
        rr = random.Random(i)
        y, z = rr.uniform(0, 24), rr.uniform(0.5, 8)
        b = ball(0.06, (-40, y, z), WINDM, seg=6)
        f = 60 + rr.randint(0, 20)
        key(b, "location", 1, (-40, y, z))
        key(b, "location", f, (-40, y, z), ease=False)
        key(b, "location", f + 20, (20, y, z * 0.2), ease=False)
        hide_at(b, f + 21)
    trailm = mat("trail_m", "#9FE0FF", emit=2.0, alpha=0.7)
    trailm.shadow_method = "NONE"
    # molecules hopping toward the crater and freezing
    f_h = crater_fn([(0, 12, 9, 4.0)], 0.2)
    for k in range(8):
        y = 9 + k * 0.8
        xs = [-18 + 2.4 * j for j in range(7)] + [-1.5 + 0.2 * k]
        pts = [(x, y, f_h(x, y) + 0.1) for x in xs]
        hop_grain(pts, 87 + k * 3, 9, r=0.2, m=MOLM, trail=trailm)
        fr = box((0.3, 0.3, 0.06), pts[-1], FROST)
        pop_in(fr, 87 + k * 3 + 9 * 7 + 4, 6)
    # freezer analogy
    FX = 200.0
    sky_day(0.5, top="#1A1E26", bottom="#2A2E36")
    box((12, 10, 0.2), (FX, 0, -0.1), mat("kfl_m", "#6A6A6E", rough=0.8))
    box((30, 0.2, 12), (FX, 3, 5), mat("kwall_m", "#4A5462", rough=0.9))
    body = box((1.6, 1.4, 2.2), (FX, 1.0, 1.1), FRIDGE, bevel=0.05)
    inner = box((1.4, 1.3, 2.0), (FX, 0.9, 1.1), None)
    inner.hide_render = True
    cut(body, inner)
    for i in range(10):
        box((0.2, 0.2, 0.2), (FX - 0.4 + (i % 4) * 0.25, 1.0, 0.3 + (i // 4) * 0.25), FROST, bevel=0.03)
    D = hinge_door(FX - 0.8, 0.28, 1.6, 2.2, FRIDGE)
    key(D, "rotation_euler", 1, (0, 0, math.radians(-100)))
    key(D, "rotation_euler", 240, (0, 0, math.radians(-100)))
    key(D, "rotation_euler", 258, (0, 0, 0))
    cams = cuts([(1, (-10, -6, 6), (-4, 18, 1), 24, (-9, -5.5, 5.8), (-4, 18, 1)),
                 (63, (-30, -2, 4), (-10, 14, 3), 26, (-29, -1, 4), (-9, 14, 3)),
                 (87, (-12, 3, 2.6), (-6, 11, 0), 26, (-9, 4, 2.2), (-2, 12, -1.5)),
                 (208, (FX + 1.2, -4.0, 1.8), (FX, 0.8, 1.1), 32, (FX + 1.0, -3.6, 1.7), (FX, 0.8, 1.1))])
    label(cams, "COMETS", 19, 62)
    label(cams, "SOLAR WIND", 63, 86)
    label(cams, "TRAPPED", 154, 207)
    label(cams, "FREEZER", 221, N)


def orbiter(loc):
    S = empty(loc)
    for o in (box((0.8, 0.8, 0.8), (0, 0, 0), SATG, bevel=0.04),
              box((2.4, 0.04, 0.8), (1.6, 0, 0), SATP),
              cyl(0.2, 0.3, (0, 0, -0.55), STEELB, verts=16)):
        o.parent = S
    return S


def shot_proof():
    dark_space()
    low_sun(elev=20, azim=-60, energy=5.0)
    M = ball(5.0, (0, 0, 0), MOONM, seg=64)
    for k in range(50):
        rr = random.Random(k)
        a, b = rr.uniform(0, 6.28), rr.uniform(-1, 1)
        p = (5.01 * math.sqrt(1 - b * b) * math.cos(a), 5.01 * math.sqrt(1 - b * b) * math.sin(a), 5.01 * b)
        ball(rr.uniform(0.2, 0.7), p, MOONS, seg=16, squash=0.2).rotation_euler = (math.acos(b), 0, a + math.pi / 2)
    P = empty((0, 0, 0))
    S = orbiter((0, -6.5, 1.0))
    S.parent = P
    key(P, "rotation_euler", 1, (0, 0, math.radians(-30)), ease=False)
    key(P, "rotation_euler", 69, (0, 0, math.radians(20)), ease=False)
    # icons: water, air, fuel
    IX = 100.0
    drop = ball(0.5, (IX - 2.2, 0, 1.0), WATERK, seg=32, squash=1.3)
    pop_in(drop, 125, 8)
    o2 = empty((IX, 0, 1.0))
    for dx in (-0.3, 0.3):
        ball(0.35, (dx, 0, 0), mat("o2_m", "#E8F4FF", rough=0.2, alpha=0.6), seg=24).parent = o2
    pop_in(o2, 141, 8)
    Rk, _ = rocket(h=2.0, r=0.2)
    Rk.location = (IX + 2.2, 0, 0)
    pop_in(Rk, 161, 8)
    ice = box((1.2, 1.2, 0.8), (IX, 0, -1.6), ICEM, bevel=0.15)
    point_light((IX, -3, 2), 300, color=(0.9, 0.95, 1.0))
    cams = cuts([(1, (6, -12, 3), (0, -4, 0.5), 30, (5, -11, 3), (0, -4, 0.5)),
                 (70, (IX, -9, 0.4), (IX, 0, 0.0), 30, (IX, -8.5, 0.4), (IX, 0, 0.0)),
                 (190, (6, -13, 5), (0, 0, 0), 26, (6.5, -12, 5), (0, 0, 0))])
    label(cams, "CHANDRAYAAN-1", 13, 69, size=0.36)
    label(cams, "ICE", 85, 126)
    label(cams, "WATER AIR FUEL", 127, 193)
    label(cams, "FOLLOW", 194, N)


# ================================================================ earlypress (controller that feels your press early)
PADB = mat("padb_e", "#23262C", rough=0.35, noise=("#1A1C21", 40))
PADG = mat("padg_e", "#3A3E46", rough=0.4)
BTNG = mat("btng_e", "#F2B634", rough=0.3, emit=0.15)
BTNC = mat("btnc_e", "#6E747E", rough=0.35)
BTNGH = mat("btngh_e", "#F2B634", rough=0.2, alpha=0.35)
BTNGH.shadow_method = "NONE"
PCBM = mat("pcb_e", "#1F6B3A", rough=0.5, noise=("#185A30", 30))
TRACE = mat("trace_e", "#E0B04A", rough=0.25, metal=0.9)
CARB = mat("carb_e", "#151515", rough=0.6)
RUBG = mat("rub_e", "#5A6068", rough=0.6, alpha=0.4)
RUBG.shadow_method = "NONE"
HOUS = mat("hous_e", "#2E323A", rough=0.45)
MAGR = mat("magr_e", "#D83A30", rough=0.3, metal=0.3)
MAGB = mat("magb_e", "#2F6FD8", rough=0.3, metal=0.3)
CHIP = mat("chip_e", "#0E0F12", rough=0.3)
FIELD = mat("field_e", "#6FE6FF", emit=3.0, alpha=0.7)
FIELD.shadow_method = "NONE"
SPARK = mat("spark_e", "#BFF4FF", emit=12.0)
SIGG = mat("sig_e", "#FFD24A", emit=8.0)
SIGR = mat("sigr_e", "#FF4A3A", emit=8.0)
SCRN = mat("scrn_e", "#2A3550", emit=0.6)
GRASS_E = mat("grass_e", "#5DBB3F", rough=0.7)
DIRT_E = mat("dirt_e", "#9A6436", rough=0.85, noise=("#7E4F28", 10))
HERO_E = mat("hero_e", "#FF8A2A", rough=0.45)
EYEW = mat("eyew_e", "#FFFFFF", rough=0.3)
EYEK = mat("eyek_e", "#101010", rough=0.3)
CABLE = mat("cable_e", "#15171A", rough=0.5)
GOALW = mat("goalw_e", "#F4F4F4", rough=0.4)
PITCH = mat("pitch_e", "#3E8E3A", rough=0.8, noise=("#367E33", 6))


def gamepad(loc, s=1.0, gold=True):
    """Generic game controller (no brand shapes): body, grips, d-pad, sticks, plain round buttons."""
    G = empty(loc)
    parts = [box((3.2 * s, 1.5 * s, 0.5 * s), (0, 0, 0), PADB, bevel=0.22 * s)]
    for dx in (-1.25, 1.25):
        g = cyl(0.42 * s, 1.1 * s, (dx * s, -0.75 * s, -0.3 * s), PADB, rot=(math.radians(60), 0, math.radians(-12 if dx < 0 else 12)), verts=32, r2=0.34 * s)
        parts.append(g)
    parts.append(box((0.55 * s, 0.18 * s, 0.1 * s), (-1.0 * s, 0.15 * s, 0.28 * s), PADG, bevel=0.03 * s))
    parts.append(box((0.18 * s, 0.55 * s, 0.1 * s), (-1.0 * s, 0.15 * s, 0.28 * s), PADG, bevel=0.03 * s))
    for dx in (-0.45, 0.45):
        parts.append(cyl(0.22 * s, 0.25 * s, (dx * s, -0.35 * s, 0.32 * s), PADG, verts=24))
        parts.append(cyl(0.26 * s, 0.06 * s, (dx * s, -0.35 * s, 0.46 * s), PADG, verts=24))
    btns = {}
    for name, (dx, dy) in {"top": (1.0, 0.45), "left": (0.72, 0.17), "right": (1.28, 0.17), "jump": (1.0, -0.11)}.items():
        m = BTNG if (name == "jump" and gold) else BTNC
        b = cyl(0.13 * s, 0.12 * s, (dx * s, dy * s, 0.3 * s), m, verts=24, bevel=0.02 * s)
        btns[name] = b
        parts.append(b)
    for p in parts:
        p.parent = G
    return G, btns


def thumb(loc, s=1.0, rot=(0, 0, 0)):
    T = empty(loc)
    t = cyl(0.42 * s, 2.4 * s, (0, -1.1 * s, 0.0), SKIN, rot=(math.radians(80), 0, 0), verts=24)
    tip = ball(0.42 * s, (0, 0.05 * s, -0.2 * s), SKIN, seg=24, squash=0.9)
    nail = box((0.5 * s, 0.5 * s, 0.05 * s), (0, -0.15 * s, 0.22 * s), mat("nail_e", "#E8B8A0", rough=0.3), bevel=0.08 * s)
    for o in (t, tip, nail):
        o.parent = T
    T.rotation_euler = rot
    return T


def button_rig(x, magnet=False, contacts=True, ghost_cap=False):
    """Big cut-open key switch. Returns (C cap empty, D dome empty). Key C z from 0 (up) to -0.35 (bottom)."""
    box((3.4, 2.2, 0.2), (x, 0.4, 0.0), PCBM, bevel=0.02)
    if contacts:
        for dx in (-0.25, 0.25):
            box((0.22, 1.2, 0.03), (x + dx, 0.2, 0.115), TRACE)
    if magnet:
        box((0.6, 0.6, 0.16), (x, 0.0, 0.18), CHIP, bevel=0.02)
        for k in range(4):
            box((0.06, 0.2, 0.03), (x - 0.22 + 0.15 * k, -0.38, 0.11), TRACE)
    # housing plate with hole, cut open toward the camera (-y)
    plate = box((3.2, 2.0, 0.22), (x, 0.4, 1.35), HOUS, bevel=0.03)
    hole = cyl(0.98, 1.0, (x, 0.0, 1.35), None, verts=48)
    hole.hide_render = True
    cut(plate, hole)
    front = box((4, 2.0, 4), (x, -1.0, 1.0), None)
    front.hide_render = True
    cut(plate, front)
    box((3.2, 0.2, 1.4), (x, 1.3, 0.75), HOUS, bevel=0.03)
    C = empty((x, 0, 0))
    capm = BTNGH if ghost_cap else BTNG
    cap = cyl(0.9, 0.7, (0, 0, 1.75), capm, verts=48, bevel=0.08)
    stem = cyl(0.22, 0.9, (0, 0, 1.0), BTNGH if ghost_cap else BTNC, verts=24)
    parts = [cap, stem]
    if contacts:
        parts.append(cyl(0.42, 0.08, (0, 0, 0.52), CARB, verts=32))
    if magnet:
        parts.append(cyl(0.2, 0.14, (0, 0, 0.65), MAGR, verts=24))
        parts.append(cyl(0.2, 0.14, (0, 0, 0.51), MAGB, verts=24))
        for a in range(4):
            for r in (0.55, 0.85):
                pts = []
                for i in range(25):
                    t = math.pi * i / 24
                    pts.append((r * math.sin(t), 0, 0.58 + (0.65 + r * 0.4) * math.cos(t)))
                lp = curve_tube(pts, 0.018, FIELD)
                F = empty((0, 0, 0))
                lp.parent = F
                F.rotation_euler = (0, 0, math.radians(45 * a + 22))
                F.parent = C
    for p in parts:
        p.parent = C
    D = empty((x, 0, 0.12))
    dome = ball(0.72, (0, 0, 0.0), RUBG, seg=32, squash=0.75)
    dome.parent = D
    return C, D


def press(C, D, f0, f1, depth=0.35, hold=None, up=None):
    key(C, "location", f0, (C.location.x, 0, 0))
    key(C, "location", f1, (C.location.x, 0, -depth))
    key(D, "scale", f0, (1, 1, 1))
    key(D, "scale", f1, (1.15, 1.15, 0.45))
    if up:
        key(C, "location", up - 6, (C.location.x, 0, -depth))
        key(C, "location", up, (C.location.x, 0, 0))
        key(D, "scale", up - 6, (1.15, 1.15, 0.45))
        key(D, "scale", up, (1, 1, 1))


def blob_hero(loc):
    H = empty(loc)
    parts = [ball(0.5, (0, 0, 0.55), HERO_E, seg=32, squash=1.05)]
    for dy in (-0.18, 0.18):
        parts.append(ball(0.14, (0.38, dy, 0.72), EYEW, seg=16))
        parts.append(ball(0.07, (0.5, dy, 0.73), EYEK, seg=12))
        parts.append(ball(0.16, (0.05, dy * 1.4, 0.1), EYEK, seg=12, squash=0.6))
    for p in parts:
        p.parent = H
    H.rotation_euler = (0, 0, math.radians(-90))
    H.scale = (1.5, 1.5, 1.5)
    return H


def game_world(X):
    """Platform level with a pit at X+8..X+11."""
    for x0, x1 in ((X - 10, X + 8), (X + 11, X + 26)):
        box((x1 - x0, 4, 0.5), ((x0 + x1) / 2, 0, -0.25), GRASS_E, bevel=0.08)
        box((x1 - x0, 4, 6), ((x0 + x1) / 2, 0, -3.5), DIRT_E)
    for k in range(10):
        rr = random.Random(k + 50)
        ball(rr.uniform(3, 6), (X - 10 + k * 4, 14 + rr.uniform(0, 4), -2), mat("hill_e%d" % (k % 2), ["#7FCB5A", "#69B44A"][k % 2], rough=0.9), seg=24, squash=0.7)
    for k in range(6):
        c = ball(0.3, (X - 2 + k * 2.2, 0, 1.4), mat("coin_e", "#FFD24A", rough=0.2, metal=0.8, emit=0.4), seg=16, squash=0.3)
        c.rotation_euler = (math.radians(90), 0, 0)
        key(c, "rotation_euler", 1, (math.radians(90), 0, 0), ease=False)
        key(c, "rotation_euler", N, (math.radians(90), 0, math.radians(4 * N)), ease=False)


def run_hero(H, X, f0, f_edge, jump_ok, f_end):
    """Run from X-4 to the pit edge (X+8) by f_edge; then fall in, or jump across."""
    sp = 12.0 / max(1, f_edge - f0)
    f = f0
    while f < f_edge:
        x = X - 4 + sp * (f - f0)
        key(H, "location", f, (x, 0, 0.0))
        key(H, "location", f + 3, (x + sp * 3, 0, 0.18))
        f += 6
    key(H, "location", f_edge, (X + 8, 0, 0.0))
    if jump_ok:
        key(H, "location", f_edge + 10, (X + 9.6, 0, 2.2))
        key(H, "location", f_edge + 20, (X + 11.8, 0, 0.0))
        key(H, "location", f_end, (X + 15, 0, 0.0))
    else:
        key(H, "location", f_edge + 6, (X + 9.0, 0, -0.4))
        key(H, "location", f_edge + 26, (X + 9.4, 0, -8.0))


def tv_room(X):
    box((40, 30, 0.2), (X, 0, -0.1), mat("rug_e", "#5A4A42", rough=0.95, noise=("#4A3C35", 20)))
    box((40, 0.3, 20), (X, 9, 8), WALLX)
    point_light((X - 3, -3, 5), 400, color=(1.0, 0.85, 0.7), flicker=False)


def shot_hook():
    sky_day(1.1, top="#5AA8F0", bottom="#CFEAFF")
    tv_room(0)
    G, b = gamepad((0, 0, 1.0), s=1.0)
    G.rotation_euler = (math.radians(20), 0, 0)
    bj = b["jump"]
    T = thumb((1.0, -0.21, 1.9), s=0.45, rot=(math.radians(-25), 0, math.radians(60)))
    key(T, "location", 1, (1.0, -0.21, 1.9))
    key(T, "location", 10, (1.0, -0.21, 1.47))
    key(T, "location", 16, (1.0, -0.21, 1.44))
    key(T, "location", 40, (1.0, -0.21, 1.44))
    # game level
    GX = 300.0
    game_world(GX)
    H = blob_hero((GX - 4, 0, 0))
    run_hero(H, GX, 1, 54, False, N)
    cams = cuts([(1, (2.6, -3.2, 2.6), (0.8, 0, 1.2), 34, (2.4, -3.0, 2.5), (0.9, 0, 1.2)),
                 (36, (GX + 4, -9, 3.0), (GX + 7, 0, 0.6), 30, (GX + 5, -8.5, 2.6), (GX + 9, 0, -0.6)),
                 (110, (-2.0, -4.0, 3.0), (0.6, 0, 1.0), 30, (-1.8, -3.6, 2.8), (0.6, 0, 1.0))])
    label(cams, "JUMP!", 12, 35)
    label(cams, "FELL IN", 55, 109, bad=True)
    label(cams, "IN TIME?", 112, N, bad=True)


def shot_switch():
    sky_day(0.5, top="#1A1E26", bottom="#2A2E36")
    box((40, 0.3, 20), (0, 6, 8), WALLX)
    box((40, 30, 0.2), (0, 0, -0.3), mat("bench_e", "#3A3634", rough=0.7))
    C, D = button_rig(0)
    press(C, D, 25, 158, up=None)
    sp = ball(0.12, (0, -0.2, 0.15), SPARK, seg=12)
    vis(sp, 159, 170)
    point_light((0, -0.4, 0.3), 0, color=(0.7, 0.95, 1.0), flicker=False)
    pl = [o for o in bpy.context.scene.objects if o.type == "LIGHT"][-1]
    key(pl.data, "energy", 158, 0.0, ease=False)
    key(pl.data, "energy", 160, 120.0, ease=False)
    key(pl.data, "energy", 175, 0.0)
    cams = cuts([(1, (3.4, -6.2, 3.0), (0, 0.2, 0.9), 32, (3.0, -5.8, 2.8), (0, 0.2, 0.9)),
                 (88, (1.4, -3.4, 0.6), (0, 0.2, 0.3), 32, (1.2, -3.1, 0.55), (0, 0.2, 0.25))])
    label(cams, "NOT YET", 40, 87, bad=True)
    label(cams, "BOTTOM ONLY", 92, 152)
    label(cams, "CLICK", 160, N)


def shot_frames():
    sky_day(0.5, top="#14181F", bottom="#20252E")
    box((80, 0.3, 30), (0, 6, 8), WALLX)
    box((80, 30, 0.2), (0, 0, -2.2), mat("floor_f", "#2A2C30", rough=0.7))
    S = empty((0, 0, 0))
    key(S, "location", 1, (-2, 0, 0), ease=False)
    key(S, "location", N, (-19, 0, 0), ease=False)
    target = None
    for i in range(24):
        x = i * 1.5
        fr = box((1.3, 0.12, 2.0), (x, 0, 0), PADG, bevel=0.04)
        isg = (i == 9)
        sc = box((1.1, 0.04, 1.6), (x, -0.08, 0), mat("fs_g", "#FFD24A", emit=2.5) if isg else SCRN)
        fr.parent = S
        sc.parent = S
        t = text3d(str(i + 1), (x, -0.12, -1.3), size=0.35, m=mat("fnum_e", "#C8CCD4", emit=0.5))
        t.parent = S
        if isg:
            target = x
    # "now" line
    box((0.035, 0.05, 2.6), (0, -0.3, 0), mat("now_e", "#FFFFFF", emit=1.5))
    # the late signal: arrives at the now line after the gold frame has passed
    sig = ball(0.18, (0, -0.4, -2.6), SIGR, seg=16)
    key(sig, "location", 1, (0, -0.4, -6.0))
    key(sig, "location", 150, (0, -0.4, -6.0))
    key(sig, "location", 210, (0, -0.4, -0.2))
    cams = cuts([(1, (0, -9, 0.4), (0, 0, 0), 30, (0, -8.6, 0.4), (0, 0, 0)),
                 (86, (0.4, -3.2, 0.3), (0, 0, 0), 32, (0.4, -3.0, 0.3), (0, 0, 0)),
                 (133, (2.5, -6.0, -1.0), (0, 0, -1.0), 30, (2.2, -5.6, -0.8), (0, 0, -0.5))])
    label(cams, "60 FPS", 16, 85)
    label(cams, "17 ms EACH", 86, 132)
    label(cams, "FEW ms LATE", 165, 212, bad=True)
    label(cams, "MISSED", 213, N, bad=True)


def gauge(x, z0, h):
    box((0.5, 0.3, h + 0.2), (x, 0, z0 + h / 2), HOUS, bevel=0.04)
    F = empty((x, -0.12, z0))
    f = box((0.36, 0.1, h), (0, 0, h / 2), mat("gfill_e", "#FFD24A", emit=2.5))
    f.parent = F
    return F


def shot_magnet():
    sky_day(0.5, top="#1A1E26", bottom="#2A2E36")
    box((60, 0.3, 20), (0, 6, 8), WALLX)
    box((60, 30, 0.2), (0, 0, -0.3), mat("bench_m", "#3A3634", rough=0.7))
    C, D = button_rig(0, magnet=True, contacts=False, ghost_cap=True)
    F = gauge(2.4, 0.2, 2.2)
    seq = [(1, 0.0), (130, 0.0), (175, 0.12), (200, 0.12), (235, 0.3), (255, 0.3), (285, 0.05)]
    for f, d in seq:
        key(C, "location", f, (0, 0, -d))
        key(D, "scale", f, (1 + 0.43 * d, 1 + 0.43 * d, 1 - 1.57 * d))
        key(F, "scale", f, (1, 1, max(0.02, d / 0.35)))
    # controller close-up first
    PX = 200.0
    tv_room(PX)
    G, b = gamepad((PX, 0, 1.0), s=1.0)
    G.rotation_euler = (math.radians(20), 0, 0)
    gl = ball(0.25, (PX + 1.0, -0.05, 1.45), mat("glow_m", "#6FE6FF", emit=3.0, alpha=0.5), seg=16)
    pop_in(gl, 60, 8)
    cams = cuts([(1, (PX + 2.4, -3.0, 2.5), (PX + 0.8, 0, 1.2), 32, (PX + 2.1, -2.6, 2.3), (PX + 0.9, 0, 1.25)),
                 (64, (2.6, -6.0, 2.2), (0.4, 0.2, 0.8), 30, (2.3, -5.6, 2.1), (0.4, 0.2, 0.8)),
                 (186, (4.4, -6.2, 1.6), (1.4, 0.2, 1.0), 30, (4.2, -5.9, 1.5), (1.4, 0.2, 1.0))])
    label(cams, "SONY PATENT", 20, 63)
    label(cams, "MAGNET", 64, 120)
    label(cams, "SENSOR", 124, 185)
    label(cams, "HOW FAR", 198, N)


def dots_graph(x0, z0, pts, m, f0, df=3):
    for i, (u, v) in enumerate(pts):
        d = ball(0.07, (x0 + u, -1.0, z0 + v), m, seg=8)
        pop_in(d, f0 + i * df, 4)


def man_keeper(loc, m):
    K = empty(loc)
    parts = [box((0.6, 0.35, 1.0), (0, 0, 1.4), m, bevel=0.1),
             ball(0.26, (0, 0, 2.15), SKIN, seg=16),
             cyl(0.11, 0.9, (-0.18, 0, 0.45), mat("shorts_k", "#1A1A1A"), verts=12),
             cyl(0.11, 0.9, (0.18, 0, 0.45), mat("shorts_k", "#1A1A1A"), verts=12),
             cyl(0.09, 0.9, (-0.55, 0, 1.75), m, rot=(0, math.radians(-50), 0), verts=12),
             cyl(0.09, 0.9, (0.55, 0, 1.75), m, rot=(0, math.radians(50), 0), verts=12),
             ball(0.12, (-0.9, 0, 2.05), mat("glove_k", "#F2B634"), seg=12),
             ball(0.12, (0.9, 0, 2.05), mat("glove_k", "#F2B634"), seg=12)]
    for p in parts:
        p.parent = K
    return K


def shot_predict():
    sky_day(0.9, top="#5AA8F0", bottom="#CFEAFF")
    box((80, 0.3, 20), (0, 6, 8), WALLX)
    box((80, 30, 0.2), (0, 0, -0.3), mat("bench_p", "#3A3634", rough=0.7))
    # right rig: real press, speeding up
    CR, DR = button_rig(4.0, magnet=True, contacts=False, ghost_cap=True)
    for f, d in ((1, 0), (68, 0), (88, 0.03), (100, 0.1), (110, 0.25), (114, 0.35), (130, 0.35)):
        key(CR, "location", f, (4.0, 0, -d), ease=False)
        key(DR, "scale", f, (1 + 0.43 * d, 1 + 0.43 * d, 1 - 1.57 * d), ease=False)
    TR = thumb((4.0, -0.6, 3.4), s=0.8, rot=(math.radians(-20), 0, 0))
    key(TR, "location", 68, (4.0, -0.6, 3.4))
    for f, d in ((88, 0.03), (100, 0.1), (110, 0.25), (114, 0.35)):
        key(TR, "location", f, (4.0, -0.6, 3.4 - 1.2 * (0.35 - 0.35) - d - 0.95), ease=False)
    key(TR, "location", 80, (4.0, -0.6, 2.45))
    dots_graph(5.8, 0.4, [(i * 0.12, 2.2 * (i / 14) ** 2.2) for i in range(15)], SIGG, 70)
    # left rig: resting thumb hovering
    CL, DL = button_rig(-4.0, magnet=True, contacts=False, ghost_cap=True)
    TL_ = thumb((-4.0, -0.6, 2.5), s=0.8, rot=(math.radians(-20), 0, 0))
    for i, f in enumerate(range(1, N, 12)):
        dz = 0.04 * math.sin(i * 1.7)
        key(TL_, "location", f, (-4.0, -0.6, 2.47 + dz))
        key(CL, "location", f, (-4.0, 0, min(0.0, dz - 0.03)))
    dots_graph(-2.2, 0.4, [(i * 0.12, 0.15 + 0.05 * math.sin(i * 1.7)) for i in range(15)], SIGR, 132)
    # goalkeeper analogy
    GX = 300.0
    box((60, 60, 0.1), (GX, 0, -0.05), PITCH)
    for dx in (-3.6, 3.6):
        cyl(0.1, 2.6, (GX + dx, 4, 1.3), GOALW, verts=12)
    cyl(0.1, 7.3, (GX, 4, 2.6), GOALW, rot=(0, math.radians(90), 0), verts=12)
    K = man_keeper((GX, 3.6, 0), mat("kshirt", "#2F8FE0", rough=0.6))
    key(K, "location", 1, (GX, 3.6, 0))
    key(K, "location", 255, (GX, 3.6, 0))
    key(K, "location", 280, (GX - 2.6, 3.6, 0.6))
    key(K, "rotation_euler", 255, (0, 0, 0))
    key(K, "rotation_euler", 280, (0, math.radians(-60), 0))
    kick = man((GX + 1.5, -9, 0), lean=0.2, shirt=mat("kick_s", "#E0402F", rough=0.6))
    key(kick, "location", 189, (GX + 2.0, -11, 0))
    key(kick, "location", 268, (GX + 0.6, -6.2, 0))
    bl = ball(0.22, (GX, -5.5, 0.22), GOALW, seg=16)
    key(bl, "location", 268, (GX, -5.5, 0.22))
    key(bl, "location", 290, (GX - 3.0, 3.6, 1.0))
    cams = cuts([(1, (7.5, -7.0, 3.2), (-0.5, 0.3, 1.0), 28, (7.1, -6.6, 3.0), (-0.5, 0.3, 1.0)),
                 (64, (7.0, -6.0, 2.6), (4.8, 0, 1.4), 30, (6.6, -5.6, 2.5), (4.8, 0, 1.4)),
                 (130, (-1.2, -6.0, 2.6), (-3.2, 0, 1.4), 30, (-1.0, -5.6, 2.5), (-3.2, 0, 1.4)),
                 (189, (GX - 2.5, -12, 2.4), (GX - 0.5, 1.0, 1.3), 30, (GX - 2.3, -11, 2.3), (GX - 0.8, 1.0, 1.3))])
    label(cams, "TINY AI", 14, 63)
    label(cams, "SPEEDS UP", 87, 129)
    label(cams, "JUST RESTING", 135, 188, bad=True)
    label(cams, "READS AHEAD", 202, 257)
    label(cams, "MOVES EARLY", 263, N)


def tv_menu(X):
    """TV with a settings menu; the Game Mode toggle flips on at f_on (returns knob, pill)."""
    tv_room(X)
    box((5.6, 0.3, 3.3), (X, 2.0, 2.6), PADB, bevel=0.06)
    box((5.3, 0.05, 3.0), (X, 1.83, 2.6), mat("tvs_e", "#1C2433", emit=0.8))
    box((0.5, 0.5, 0.9), (X, 2.2, 0.55), PADB)
    for k in range(3):
        box((3.0, 0.03, 0.42), (X - 0.6, 1.79, 3.6 - k * 0.75), mat("menu_e", "#3A4660", emit=0.8))
    hl = box((3.0, 0.03, 0.42), (X - 0.6, 1.78, 3.6 - 3 * 0.75), mat("menuh_e", "#4E6FA8", emit=1.2))
    pill = box((0.9, 0.03, 0.4), (X + 1.6, 1.76, 3.6 - 3 * 0.75), mat("pill_off", "#5A5F68", emit=0.6), bevel=0.15)
    pon = box((0.9, 0.03, 0.4), (X + 1.6, 1.755, 3.6 - 3 * 0.75), mat("pill_on", "#FFD24A", emit=2.5), bevel=0.15)
    knob = ball(0.17, (X + 1.35, 1.72, 3.6 - 3 * 0.75), EYEW, seg=16)
    return knob, pon


def shot_early():
    sky_day(1.1, top="#5AA8F0", bottom="#CFEAFF")
    tv_room(0)
    G, b = gamepad((-2.0, -0.5, 0.3), s=0.9)
    G.rotation_euler = (math.radians(10), 0, math.radians(15))
    console((1.4, 1.2, 0.0))
    pts = [(-1.6, 0.4, 0.3), (-0.8, 1.0, 0.05), (0.2, 1.3, 0.05), (1.15, 1.2, 0.3)]
    curve_tube(pts, 0.05, CABLE)
    sg = ball(0.13, pts[0], SIGG, seg=16)
    vis(sg, 22, 61)
    for i, p in enumerate(pts):
        key(sg, "location", 22 + i * 12, p, ease=False)
    T = thumb((-1.09, -0.41, 1.2), s=0.45, rot=(math.radians(-25), 0, math.radians(60)))
    key(T, "location", 1, (-1.09, -0.41, 1.2))
    key(T, "location", 80, (-1.09, -0.41, 0.8))
    # cut-open switch: the old click still confirms
    BX = 200.0
    box((40, 0.3, 20), (BX, 6, 8), WALLX)
    box((40, 30, 0.2), (BX, 0, -0.3), mat("bench_e2", "#3A3634", rough=0.7))
    C, D = button_rig(BX, magnet=True, contacts=True, ghost_cap=True)
    press(C, D, 100, 122)
    sp = ball(0.12, (BX, -0.2, 0.15), SPARK, seg=12)
    vis(sp, 123, 135)
    # tip 1: TV Game Mode
    TX = 600.0
    knob, pon = tv_menu(TX)
    key(knob, "location", 212, (TX + 1.35, 1.72, 1.35))
    key(knob, "location", 220, (TX + 1.85, 1.72, 1.35))
    vis(pon, 218, 99999)
    # tip 2: play wired (plug slides into the console)
    WX = 800.0
    tv_room(WX)
    console((WX, 1.0, 0.0))
    P = empty((WX - 0.6, -1.2, 0.3))
    box((0.16, 0.5, 0.12), (0, 0, 0), PADG, bevel=0.03).parent = P
    box((0.1, 0.18, 0.06), (0, 0.32, 0), TRACE).parent = P
    curve_tube([(WX - 0.6, -1.45, 0.3), (WX - 0.9, -2.5, 0.1), (WX - 2.0, -4.0, 0.05)], 0.05, CABLE)
    key(P, "location", 242, (WX - 0.6, -1.4, 0.3))
    key(P, "location", 254, (WX - 0.6, 0.15, 0.3))
    # game: this time the hero clears the pit
    GX = 400.0
    game_world(GX)
    H = blob_hero((GX - 4, 0, 0))
    run_hero(H, GX, 230, 284, True, N)
    cams = cuts([(1, (0.0, -5.2, 2.6), (-0.2, 0.6, 0.5), 30, (-0.2, -4.8, 2.4), (-0.2, 0.6, 0.5)),
                 (87, (BX + 3.4, -6.2, 3.0), (BX, 0.2, 0.9), 32, (BX + 3.0, -5.8, 2.8), (BX, 0.2, 0.9)),
                 (182, (TX + 1.2, -5.6, 2.4), (TX + 0.8, 2.0, 2.3), 30, (TX + 1.4, -5.0, 2.3), (TX + 1.2, 2.0, 2.0)),
                 (242, (WX + 2.2, -3.0, 1.6), (WX - 0.3, 0.2, 0.4), 30, (WX + 2.0, -2.7, 1.5), (WX - 0.3, 0.4, 0.4)),
                 (269, (GX + 4, -10, 3.0), (GX + 7, 0, 0.8), 30, (GX + 8, -10, 3.0), (GX + 11, 0, 0.8))])
    label(cams, "SENT EARLY", 29, 86)
    label(cams, "ONLY A PATENT", 95, 181)
    label(cams, "GAME MODE", 212, 241)
    label(cams, "PLAY WIRED", 242, 268)
    label(cams, "FOLLOW", 269, N)


# ================================================================ consoleheat (why GTA 6 makes your console loud)
CSW = mat("csw_h", "#EDEFF1", rough=0.35)
CSB = mat("csb_h", "#16181C", rough=0.4)
CSG = mat("csg_h", "#E8ECF0", rough=0.2, alpha=0.22)
CSG.shadow_method = "NONE"
VENT = mat("vent_h", "#0A0B0D", rough=0.6)
CHIPH = mat("chiph_h", "#202226", rough=0.3)
HOTC = mat("hotc_h", "#FF5A1F", emit=0.01)
COPPER = mat("copper_h", "#C8743A", rough=0.3, metal=0.9)
FANM = mat("fan_h", "#2A2D33", rough=0.4)
HOTA = mat("hota_h", "#FF5A3A", emit=3.0, alpha=0.75)
HOTA.shadow_method = "NONE"
COLDA = mat("colda_h", "#5AC8FF", emit=3.0, alpha=0.75)
COLDA.shadow_method = "NONE"
DUSTM = mat("dust_h", "#9A968E", rough=1.0)
CAB = mat("cab_h", "#6B4A30", rough=0.6, noise=("#5A3D27", 14))
CARP = mat("carp_h", "#8A3A3A", rough=1.0)
TVSCR = mat("tvscr_h", "#2A3466", emit=1.0, noise=("#4A3A7A", 2))
RINGR = mat("ringr_h", "#FF6A4A", emit=2.5, alpha=0.6)
RINGR.shadow_method = "NONE"


def heat_key(m, pairs):
    node = m.node_tree.nodes.get("Principled BSDF")
    for f, v in pairs:
        node.inputs["Emission Strength"].default_value = v
        node.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)


def box_console(loc, s=1.0, ghost=False):
    """Generic games console slab (not any real design): white plates, black core, vent slots on the sides and back."""
    C = empty(loc)
    w, d, h = 3.0 * s, 2.0 * s, 0.8 * s
    plate = CSG if ghost else CSW
    parts = [box((w, d, 0.18 * s), (0, 0, h / 2 - 0.09 * s), plate, bevel=0.06 * s),
             box((w, d, 0.18 * s), (0, 0, -h / 2 + 0.09 * s), plate, bevel=0.06 * s)]
    if not ghost:
        parts.append(box((w - 0.1 * s, d - 0.1 * s, h - 0.36 * s), (0, 0, 0), CSB, bevel=0.02 * s))
    for k in range(9):
        z = -0.18 * s + k * 0.045 * s
        for x in (-w / 2 - 0.005 * s, w / 2 + 0.005 * s):
            parts.append(box((0.02 * s, d * 0.7, 0.02 * s), (x, 0, z), VENT))
        parts.append(box((w * 0.75, 0.02 * s, 0.02 * s), (0, d / 2 + 0.005 * s, z), VENT))
    parts.append(box((0.08 * s, 0.02 * s, 0.03 * s), (w * 0.38, -d / 2 - 0.01 * s, -0.05 * s), mat("led_h", "#3FA8FF", emit=4.0)))
    for p in parts:
        p.parent = C
    return C


def console_guts(c, s=1.0):
    """Chip + copper heat sink + fan inside a ghost console at c. Returns fan empty."""
    x, y, z = c
    box((2.8 * s, 1.8 * s, 0.05 * s), (x, y, z - 0.25 * s), PCBM)
    box((0.6 * s, 0.6 * s, 0.08 * s), (x - 1.0 * s, y, z - 0.19 * s), CHIPH, bevel=0.02 * s)
    box((0.4 * s, 0.4 * s, 0.02 * s), (x - 1.0 * s, y, z - 0.145 * s), HOTC)
    point_light((x - 1.0 * s, y - 0.2 * s, z), 0, color=(1.0, 0.4, 0.15), flicker=False)
    for k in range(6):
        box((0.04 * s, 0.9 * s, 0.3 * s), (x - 0.45 * s + k * 0.09 * s, y, z + 0.02 * s), COPPER)
    F = empty((x + 0.7 * s, y, z))
    for k in range(7):
        a = k * math.tau / 7
        b = box((0.3 * s, 0.1 * s, 0.015 * s), (0.18 * s * math.cos(a), 0.18 * s * math.sin(a), 0), FANM, rot=(math.radians(25), 0, a))
        b.parent = F
    hub = cyl(0.09 * s, 0.1 * s, (0, 0, 0), FANM, verts=24)
    hub.parent = F
    torus(0.38 * s, 0.025 * s, (x + 0.7 * s, y, z), FANM)
    return F


def tv_set(X):
    tv_room(X)
    box((7.0, 1.6, 0.9), (X, 1.0, 0.45), CAB, bevel=0.04)
    box((5.2, 0.25, 3.0), (X, 1.6, 3.0), PADB, bevel=0.05)
    box((5.0, 0.05, 2.8), (X, 1.45, 3.0), TVSCR)
    for k in range(9):
        rr = random.Random(k)
        h = rr.uniform(0.3, 0.9)
        box((0.45, 0.02, h), (X - 2.2 + k * 0.55, 1.41, 1.6 + h / 2), mat("sky_h", "#141020", emit=0.2))
        for j in range(3):
            box((0.07, 0.01, 0.07), (X - 2.3 + k * 0.55 + rr.uniform(0, 0.2), 1.39, 1.7 + rr.uniform(0, h - 0.15)), mat("win_t", "#FFC860", emit=3.0))


def shot_hook():
    sky_day(0.4, top="#1A1E26", bottom="#2A2E36")
    tv_set(0)
    C = box_console((1.6, 0.9, 1.3), s=0.8)
    for f0 in (90, 92):
        sound_rings((1.6, 0.9, 1.35), 88, N, R0=1.4, every=8)
        break
    puffs((1.6 + 1.25, 0.9, 1.35), 90, N, every=3, m=HOTA, r=(0.03, 0.07), drift=(1.4, 0.2, 0.9), spread=0.2, life=24)
    cams = cuts([(1, (-1.5, -7.5, 2.6), (0.5, 0.9, 1.9), 30, (-1.2, -7.0, 2.5), (0.6, 0.9, 1.8)),
                 (70, (3.6, -2.4, 1.8), (1.8, 0.9, 1.3), 30, (3.4, -2.2, 1.7), (1.8, 0.9, 1.3)),
                 (134, (0.6, -6.5, 2.0), (1.0, 0.9, 1.4), 30, (0.8, -6.0, 1.9), (1.2, 0.9, 1.4))])
    label(cams, "GTA 6", 14, 69)
    label(cams, "JET ENGINE?", 103, 133, bad=True)
    label(cams, "2 FIXES", 167, N)


def shot_heat():
    sky_day(0.4, top="#1A1E26", bottom="#2A2E36")
    box((40, 0.3, 20), (0, 6, 8), WALLX)
    box((40, 30, 0.2), (0, 0, -1.0), mat("bench_h", "#3A3634", rough=0.7))
    box_console((0, 0, 0), s=1.5, ghost=True)
    F = console_guts((0, 0, 0), s=1.5)
    heat_key(HOTC, [(1, 0.0), (40, 0.3), (110, 6.0), (N, 8.0)])
    pl = [o for o in bpy.context.scene.objects if o.type == "LIGHT"][-1]
    key(pl.data, "energy", 40, 0.0)
    key(pl.data, "energy", 110, 60.0)
    key(F, "rotation_euler", 1, (0, 0, 0), ease=False)
    key(F, "rotation_euler", 137, (0, 0, 6 * math.tau), ease=False)
    key(F, "rotation_euler", N, (0, 0, 36 * math.tau), ease=False)
    stream([(-2.6, -0.6, 0.0), (-1.2, -0.2, 0.15), (1.0, 0.0, 0.15), (2.8, 0.0, 0.15)], 14, HOTA, t0=108, every=5, travel=24, r=0.1)
    cams = cuts([(1, (3.0, -5.4, 3.4), (0, 0, 0), 30, (2.8, -5.0, 3.2), (0, 0, 0)),
                 (80, (-1.0, -2.6, 1.4), (-1.5, 0, -0.2), 30, (-1.1, -2.4, 1.3), (-1.5, 0, -0.2)),
                 (137, (1.4, -2.2, 1.9), (1.05, 0, 0), 30, (1.3, -2.0, 1.8), (1.05, 0, 0)),
                 (205, (4.2, -5.0, 2.4), (0.3, 0, 0), 30, (4.0, -4.6, 2.3), (0.3, 0, 0))])
    label(cams, "WORKING HARD", 34, 79)
    label(cams, "HEAT", 98, 136, bad=True)
    label(cams, "FAN SPEEDS UP", 155, 204)
    label(cams, "NORMAL", 214, N)


def cabinet(c, w=4.4, d=3.0, h=2.0):
    x, y, z = c
    box((w, d, 0.12), (x, y, z), CAB, bevel=0.02)
    box((w, d, 0.12), (x, y, z + h), CAB, bevel=0.02)
    box((0.12, d, h), (x - w / 2, y, z + h / 2), CAB, bevel=0.02)
    box((0.12, d, h), (x + w / 2, y, z + h / 2), CAB, bevel=0.02)
    box((w, 0.12, h), (x, y + d / 2, z + h / 2), CAB, bevel=0.02)


def shot_trap():
    sky_day(0.4, top="#1A1E26", bottom="#2A2E36")
    tv_room(0)
    cabinet((0, 0.6, 0.0), w=3.4, d=2.4, h=1.7)
    C = box_console((0, 0.6, 0.55), s=0.9)
    loop = [(1.45, 0.6, 0.55), (1.6, 0.0, 1.0), (1.0, -0.2, 1.35), (-1.0, -0.2, 1.35), (-1.6, 0.0, 1.0), (-1.45, 0.6, 0.55)]
    for i in range(14):
        b = ball(0.09, loop[0], HOTA, seg=8)
        f = 84 + i * 5
        key(b, "scale", 1, (0, 0, 0))
        while f < N:
            key(b, "scale", f - 1, (0, 0, 0))
            key(b, "scale", f, (1, 1, 1))
            for k, p in enumerate(loop):
                key(b, "location", f + k * 6, p, ease=False)
            key(b, "scale", f + 30, (1, 1, 1))
            key(b, "scale", f + 31, (0, 0, 0))
            f += 70
    sound_rings((0, 0.6, 0.6), 100, 180, R0=1.6, every=8)
    # runner in a room with the windows shut
    RX = 300.0
    box((30, 30, 0.2), (RX, 0, -0.1), mat("rfl_h", "#5A4A42", rough=0.9))
    box((30, 0.3, 12), (RX, 5, 6), WALLX)
    for dx in (-2.5, 2.5):
        box((2.0, 0.1, 2.4), (RX + dx, 4.8, 3.2), mat("win_h", "#9FC8E8", emit=0.6))
        box((2.2, 0.15, 0.12), (RX + dx, 4.75, 3.2), CAB)
        box((0.12, 0.15, 2.6), (RX + dx, 4.75, 3.2), CAB)
    M = man((RX, 1.0, 0), lean=12, shirt=mat("run_s", "#2F8FE0", rough=0.6))
    for i, f in enumerate(range(181, N + 1, 6)):
        key(M, "location", f, (RX, 1.0, 0.12 if i % 2 else 0.0))
    haze = mat("haze_h", "#FF6A4A", emit=1.0, alpha=0.18)
    haze.shadow_method = "NONE"
    puffs((RX, 1.5, 3.0), 181, N, every=3, m=haze, r=(0.1, 0.22), drift=(0.0, 0.0, 0.5), spread=3.5, life=30)
    cams = cuts([(1, (2.4, -6.0, 2.2), (0, 0.6, 0.6), 30, (2.2, -5.6, 2.1), (0, 0.6, 0.6)),
                 (77, (0.5, -4.2, 1.1), (0, 0.5, 0.95), 30, (0.4, -3.9, 1.1), (0, 0.5, 0.95)),
                 (181, (RX + 3.0, -7.5, 2.6), (RX, 2.0, 1.8), 30, (RX + 2.6, -7.0, 2.5), (RX, 2.0, 1.8))])
    label(cams, "TIGHT CABINET", 50, 76, bad=True)
    label(cams, "NO ESCAPE", 104, 138, bad=True)
    label(cams, "LOOPS BACK", 139, 180, bad=True)
    label(cams, "WINDOWS SHUT", 233, N, bad=True)


def gap_rod(p, q):
    o = seg(p, q, 0.055, mat("gap_h", "#FFD24A", emit=2.5))
    return o


def shot_space():
    sky_day(0.5, top="#1A1E26", bottom="#2A2E36")
    tv_room(0)
    box((6.0, 3.0, 0.12), (0, 0.6, 0.0), CAB, bevel=0.02)
    box_console((0, 0.6, 0.46), s=0.9)
    rods = [gap_rod((-1.4, 0.6, 0.45), (-2.4, 0.6, 0.45)), gap_rod((1.4, 0.6, 0.45), (2.4, 0.6, 0.45)),
            gap_rod((0, 1.5, 0.45), (0, 2.5, 0.45)), gap_rod((0, 0.6, 0.85), (0, 0.6, 1.85))]
    for k, r in enumerate(rods):
        pop_in(r, 66 + k * 8, 6)
    stream([(-3.2, 0.2, 0.4), (-1.5, 0.4, 0.45)], 8, COLDA, t0=20, every=6, travel=18, r=0.05)
    stream([(1.5, 0.6, 0.45), (3.4, 0.9, 1.4)], 8, HOTA, t0=24, every=6, travel=18, r=0.05)
    # thick carpet blocking the bottom
    KX = 300.0
    box((30, 30, 0.2), (KX, 0, -0.1), WALLX)
    rnd = random.Random(4)
    box((8, 8, 0.12), (KX, 0, 0.06), CARP)
    for i in range(1100):
        x, y = KX + rnd.uniform(-3, 3), rnd.uniform(-2.5, 2.5)
        ball(rnd.uniform(0.06, 0.09), (x, y, 0.2), CARP, seg=6, squash=1.6)
    K = box_console((KX, 0, 0.62), s=0.9)
    key(K, "location", 136, (KX, 0, 0.62))
    key(K, "location", 150, (KX, 0, 0.42))
    cams = cuts([(1, (3.6, -6.4, 3.0), (0, 0.6, 0.6), 30, (3.3, -6.0, 2.9), (0, 0.6, 0.6)),
                 (60, (2.0, -5.4, 3.4), (0, 0.9, 0.7), 28, (1.8, -5.0, 3.3), (0, 0.9, 0.7)),
                 (136, (KX + 2.4, -4.2, 1.6), (KX, 0, 0.4), 30, (KX + 2.2, -3.9, 1.5), (KX, 0, 0.4))])
    label(cams, "SONY SAYS", 25, 59)
    label(cams, "10 cm", 66, 105)
    label(cams, "EVERY SIDE", 106, 135)
    label(cams, "NO CARPETS", 163, N, bad=True)


def shot_dust():
    sky_day(0.5, top="#1A1E26", bottom="#2A2E36")
    box((40, 0.3, 20), (0, 6, 8), WALLX)
    box((40, 30, 0.2), (0, 0, -0.75), mat("bench_d", "#3A3634", rough=0.7))
    C = box_console((0, 0, 0), s=1.6)
    C.rotation_euler = (0, 0, math.radians(90))
    # the vents now face -y (the camera); dust clumps on them
    rnd = random.Random(7)
    clumps = []
    for i in range(40):
        x, z = rnd.uniform(-1.0, 1.0), rnd.uniform(-0.3, 0.1)
        d = ball(rnd.uniform(0.05, 0.12), (x, -2.45, z), DUSTM, seg=10, squash=0.6)
        clumps.append((x, d))
    # power plug at the back, pulled out
    P = empty((1.9, 1.0, -0.1))
    box((0.4, 0.25, 0.2), (0, 0, 0), PADB, bevel=0.04).parent = P
    curve_tube([(2.1, 1.0, -0.1), (3.0, 1.2, -0.5), (4.0, 2.0, -0.7)], 0.05, CABLE)
    key(P, "location", 105, (1.9, 1.0, -0.1))
    key(P, "location", 120, (2.5, 1.0, -0.1))
    # vacuum nozzle sweeps the vent and the dust vanishes as it passes
    V = empty((-1.4, -2.8, -0.1))
    cyl(0.16, 0.5, (0, 0, 0), mat("vac_h", "#3A3E46", rough=0.4), rot=(math.radians(90), 0, 0), verts=24).parent = V
    curve_tube([(-1.4, -3.05, -0.1), (-1.6, -4.0, 0.6), (-2.5, -5.5, 1.6)], 0.08, mat("hose_h", "#2A2D33", rough=0.5))
    key(V, "location", 164, (-1.3, -2.8, -0.1))
    key(V, "location", N - 10, (1.2, -2.8, -0.1))
    for x, d in clumps:
        f = 164 + int((x + 1.3) / 2.5 * (N - 174))
        pop_out(d, max(165, f), 4)
    stream([(-0.6, -4.0, -0.1), (-0.3, -2.6, -0.1)], 6, COLDA, t0=30, every=10, travel=14, r=0.04)
    cams = cuts([(1, (1.8, -5.6, 1.4), (0, -2.4, -0.1), 30, (1.6, -5.2, 1.3), (0, -2.4, -0.1)),
                 (63, (0.4, -3.6, 0.2), (0, -2.45, -0.1), 32, (0.3, -3.4, 0.2), (0, -2.45, -0.1)),
                 (105, (4.0, -0.6, 1.2), (2.0, 1.0, -0.1), 30, (3.8, -0.4, 1.1), (2.0, 1.0, -0.1)),
                 (147, (1.0, -6.0, 0.8), (0, -2.45, -0.1), 30, (0.8, -5.6, 0.7), (0, -2.45, -0.1))])
    label(cams, "DUST", 24, 62, bad=True)
    label(cams, "CLOGGED", 63, 104, bad=True)
    label(cams, "UNPLUG FIRST", 105, 146)
    label(cams, "VACUUM", 164, N)


def shot_cool():
    sky_day(0.4, top="#1A1E26", bottom="#2A2E36")
    tv_set(0)
    C = box_console((1.6, 0.9, 1.3), s=0.8)
    stream([(-0.8, 0.6, 1.3), (0.4, 0.9, 1.3)], 8, COLDA, t0=1, every=6, travel=16, r=0.05)
    stream([(2.8, 0.9, 1.3), (4.4, 1.3, 2.2)], 8, HOTA, t0=20, every=6, travel=16, r=0.05)
    cams = cuts([(1, (3.8, -3.4, 2.0), (1.6, 0.9, 1.3), 30, (3.6, -3.1, 1.9), (1.6, 0.9, 1.3)),
                 (49, (-1.5, -7.5, 2.6), (0.5, 0.9, 1.9), 30, (-1.2, -7.0, 2.5), (0.6, 0.9, 1.8))])
    label(cams, "COOL IN", 9, 24)
    label(cams, "HOT OUT", 25, 48, bad=True)
    label(cams, "QUIET", 83, 100)
    label(cams, "FOLLOW", 101, N)


# ================================================================ nyjam (why New Year messages won't send at midnight)
PHB = mat("phb_n", "#121418", rough=0.3, metal=0.4)
PHS = mat("phs_n", "#0E1626", emit=0.8)
BUBG = mat("bubg_n", "#3FD46A", emit=1.6)
BUBW = mat("bubw_n", "#E8ECF2", emit=1.2)
LOADM = mat("load_n", "#FFFFFF", emit=3.0)
TOWM = mat("tow_n", "#B8BEC6", rough=0.35, metal=0.8)
PANM = mat("pan_n", "#E6E8EA", rough=0.4)
BEAMG = mat("beamg_n", "#5AC8FF", emit=3.0, alpha=0.6)
BEAMG.shadow_method = "NONE"
BEAMR = mat("beamr_n", "#FF4A3A", emit=3.0, alpha=0.6)
BEAMR.shadow_method = "NONE"
PIPEB = mat("pipeb_n", "#5AC8FF", rough=0.1, alpha=0.3, emit=0.4)
PIPEB.shadow_method = "NONE"
PIPER = mat("piper_n", "#FF6A4A", rough=0.1, alpha=0.3, emit=0.4)
PIPER.shadow_method = "NONE"
BRAKE = mat("brake_n", "#FF2A18", emit=6.0)
CARC = [mat("car_n%d" % i, c, rough=0.35, metal=0.4) for i, c in enumerate(["#C83A30", "#2F6FD8", "#E8E8E8", "#3A3E46", "#F2B634"])]
ROOF = mat("roof_n", "#2A2C32", rough=0.8)


def phone(loc, s=1.0, rot=(0, 0, 0), bubble=None, loader=False, f_load=1):
    """Generic smartphone facing -y. Returns (P, bubble_obj, loader_empty)."""
    P = empty(loc)
    parts = [box((0.75 * s, 0.08 * s, 1.55 * s), (0, 0, 0), PHB, bevel=0.08 * s),
             box((0.68 * s, 0.02 * s, 1.45 * s), (0, -0.045 * s, 0), PHS, bevel=0.04 * s)]
    bo = None
    if bubble:
        bo = box((0.45 * s, 0.02 * s, 0.16 * s), (0.08 * s, -0.06 * s, -0.25 * s), bubble, bevel=0.05 * s)
        parts.append(bo)
    L = None
    if loader:
        L = empty((0, -0.065 * s, -0.5 * s))
        L.parent = P
        for k in range(8):
            a = k * math.tau / 8
            b = ball(0.022 * s * (0.5 + k / 14), (0.07 * s * math.cos(a), 0, 0.07 * s * math.sin(a)), LOADM, seg=8)
            b.parent = L
        key(L, "rotation_euler", f_load, (0, 0, 0), ease=False)
        key(L, "rotation_euler", N, (0, -0.5 * (N - f_load) / 30 * math.tau, 0), ease=False)
    for p in parts:
        p.parent = P
    P.rotation_euler = rot
    return P, bo, L


def cell_tower(loc, h=14.0):
    x, y, z = loc
    for dx, dy in ((-0.6, -0.6), (0.6, -0.6), (0.6, 0.6), (-0.6, 0.6)):
        seg((x + dx * 1.8, y + dy * 1.8, z), (x + dx * 0.5, y + dy * 0.5, z + h), 0.08, TOWM)
    for k in range(1, 8):
        t = k / 8
        r = 1.8 * (1 - t) + 0.5 * t
        zz = z + h * t
        for (a, b) in (((-0.6, -0.6), (0.6, -0.6)), ((0.6, -0.6), (0.6, 0.6)), ((0.6, 0.6), (-0.6, 0.6)), ((-0.6, 0.6), (-0.6, -0.6))):
            seg((x + a[0] * r, y + a[1] * r, zz), (x + b[0] * r, y + b[1] * r, zz), 0.04, TOWM)
    for k in range(3):
        a = k * math.tau / 3 - math.pi / 2
        o = box((0.5, 0.15, 1.6), (x + 0.75 * math.cos(a), y + 0.75 * math.sin(a), z + h - 0.6), PANM, bevel=0.04)
        o.rotation_euler = (0, 0, a + math.pi / 2)
    ball(0.12, (x, y, z + h + 0.3), mat("towl_n", "#FF2A18", emit=6.0), seg=12)
    return (x, y, z + h - 0.6)


def beam(p, q, m, f_on, f_off=None):
    mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, max(p[2], q[2]) * 0.8 + 1.0)
    o = curve_tube([p, mid, q], 0.04, m)
    vis(o, f_on, f_off or 99999)
    return o


def rooftop(X=0.0):
    night_sky(0.12)
    skyline(ox=X, oy=60.0, seed=5)
    box((30, 30, 0.3), (X, 0, -0.15), ROOF)
    box((30, 0.4, 1.0), (X, 8, 0.5), ROOF)


def road(X, lanes=4, L=80):
    box((L, lanes * 3.2 + 1, 0.1), (X, 0, 0.0), ROADM)
    for k in range(1, lanes):
        y = -lanes * 1.6 + k * 3.2
        for j in range(int(L / 4)):
            box((1.6, 0.15, 0.02), (X - L / 2 + j * 4, y, 0.06), LANEM)


def shot_hook():
    rooftop(0)
    M = man((0, 2.0, 0.15), shirt=mat("nyshirt", "#2F8FE0", rough=0.6))
    P, b, L = phone((0.6, -0.4, 1.7), s=0.5, rot=(math.radians(-15), 0, math.radians(10)), bubble=BUBG, loader=True, f_load=61)
    PX = 200.0
    P2, b2, L2 = phone((PX, 0, 1.5), s=1.6, bubble=BUBG, loader=True, f_load=61)
    point_light((PX, -2.0, 2.0), 40, color=(0.6, 0.7, 1.0), flicker=False)
    for k, (c, f) in enumerate(((-14, 6), (12, 18), (2, 34), (-8, 52), (16, 70))):
        fw_burst((c, 55, 26 + (k % 3) * 4), f, ["gold", "red", "green", "blue", "white"][k], n=60, R=8, seed=k)
    cams = cuts([(1, (3.0, -6.5, 1.6), (0, 6, 6), 26, (2.8, -6.0, 1.6), (0, 6, 7)),
                 (48, (PX + 0.6, -3.6, 1.7), (PX, 0, 1.4), 30, (PX + 0.4, -3.2, 1.6), (PX, 0, 1.3))])
    label(cams, "12:00", 8, 47)
    label(cams, "SENDING...", 61, 127, bad=True)
    label(cams, "STUCK", 128, N, bad=True)


def car_flow(X, y, n, f0, f1, speed, seed=0, jam=False):
    rnd = random.Random(seed)
    cars = []
    for i in range(n):
        x0 = X - 36 + i * (72 / n) + rnd.uniform(-1, 1)
        C = car((x0, y, 0.05), CARC[(i + seed) % 5], s=1.2)
        if jam:
            for dy in (-0.3, 0.3):
                o = box((0.04, 0.2, 0.1), (-1.22, dy * 1.2, 0.6), BRAKE)
                o.parent = C
            key(C, "location", f0, (x0, y, 0.05))
            key(C, "location", f1, (x0 + 1.0, y, 0.05))
        else:
            key(C, "location", f0, (x0, y, 0.05), ease=False)
            key(C, "location", f1, (x0 + speed * (f1 - f0), y, 0.05), ease=False)
        cars.append(C)
    return cars


def shot_tower():
    sky_day(0.5, top="#0A1030", bottom="#2A3560")
    box((300, 300, 0.1), (0, 0, -0.05), mat("grass_n", "#2E4A2E", rough=0.9))
    top = cell_tower((0, 20, 0), h=16)
    P, b, L = phone((-1.0, -2.0, 1.4), s=0.6, bubble=BUBG)
    beam((-1.0, -2.0, 1.9), top, BEAMG, 20)
    for k in range(6):
        rr = random.Random(k)
        q = (rr.uniform(-12, 12), rr.uniform(4, 14), 1.2)
        phone(q, s=0.5)
        beam(q, top, BEAMG, 88 + k * 4)
    RX = 300.0
    road(RX)
    for j, y in enumerate((-4.8, -1.6, 1.6, 4.8)):
        car_flow(RX, y, 6, 1, N, 0.07, seed=j)
    cams = cuts([(1, (2.4, -6.5, 1.8), (-0.5, 6, 6), 26, (2.2, -6.0, 2.2), (-0.2, 10, 9)),
                 (71, (8, 6, 2.0), (0, 20, 12), 24, (7.5, 6.5, 2.2), (0, 20, 13)),
                 (163, (RX - 6, -12, 6), (RX + 2, 0, 0.5), 30, (RX - 3, -12, 6), (RX + 5, 0, 0.5))])
    label(cams, "TOWER", 54, 130)
    label(cams, "FEW CHANNELS", 141, 162, bad=True)
    label(cams, "LIKE LANES", 172, N)


def shot_jam():
    night_sky(0.15)
    box((300, 300, 0.1), (0, 0, -0.05), mat("plaza_n", "#24262C", rough=0.8))
    top = cell_tower((0, 22, 0), h=16)
    rnd = random.Random(3)
    for k in range(40):
        q = (rnd.uniform(-14, 14), rnd.uniform(-4, 12), 1.2)
        phone(q, s=0.45, rot=(0, 0, rnd.uniform(-0.4, 0.4)))
        beam(q, top, BEAMG, 25 + k, 90)
        beam(q, top, BEAMR, 90)
    for k, (c, f) in enumerate(((-12, 4), (10, 14), (0, 30))):
        fw_burst((c, 60, 30), f, ["gold", "red", "white"][k], n=50, R=8, seed=k + 9)
    RX = 300.0
    road(RX)
    for j, y in enumerate((-4.8, -1.6, 1.6, 4.8)):
        car_flow(RX, y, 14, 1, N, 0.0, seed=j, jam=True)
    point_light((RX, -6, 6), 300, color=(1.0, 0.8, 0.6), flicker=False)
    cams = cuts([(1, (6, -14, 4), (0, 10, 6), 26, (5.5, -13, 4.5), (0, 12, 8)),
                 (88, (-3, -6, 1.6), (2, 10, 6), 26, (-2.6, -5.6, 1.7), (2, 12, 8)),
                 (123, (RX - 10, -14, 7), (RX + 2, 0, 0.5), 30, (RX - 8, -13, 6.6), (RX + 3, 0, 0.5))])
    label(cams, "SAME SECOND", 60, 87, bad=True)
    label(cams, "JAMMED", 104, 122, bad=True)
    label(cams, "WAITING", 143, N, bad=True)


def photo_card(loc, s=1.0):
    P = empty(loc)
    parts = [box((0.9 * s, 0.03 * s, 0.7 * s), (0, 0, 0), mat("pcard_n", "#F4F4F4", rough=0.5), bevel=0.02 * s),
             box((0.8 * s, 0.02 * s, 0.6 * s), (0, -0.02 * s, 0), mat("psky_n", "#5AA8F0", emit=0.8))]
    m = mat("pmtn_n", "#3E8E3A", emit=0.6)
    for dx, h in ((-0.18, 0.3), (0.12, 0.42)):
        c = cyl(0.22 * s, 0.02 * s, (dx * s, -0.035 * s, -0.3 * s + h * s * 0.5), m, rot=(math.radians(90), 0, 0), verts=3)
        parts.append(c)
    parts.append(ball(0.07 * s, (0.25 * s, -0.035 * s, 0.17 * s), mat("psun_n", "#FFD24A", emit=2.0), seg=12))
    for p in parts:
        p.parent = P
    return P


def pipe_flow(p, q, r, n, m, f0, travel, every):
    for i in range(n):
        b = ball(r, p, m, seg=8)
        f = f0 + i * every
        key(b, "scale", 1, (0, 0, 0))
        while f < N:
            key(b, "scale", f - 1, (0, 0, 0))
            key(b, "scale", f, (1, 1, 1))
            key(b, "location", f, p, ease=False)
            key(b, "location", f + travel, q, ease=False)
            key(b, "scale", f + travel, (1, 1, 1))
            key(b, "scale", f + travel + 1, (0, 0, 0))
            f += n * every


def shot_upload():
    sky_day(0.5, top="#0A1030", bottom="#2A3560")
    box((60, 0.3, 30), (0, 12, 10), mat("bgw_n", "#1A2040", rough=0.9))
    box((60, 30, 0.1), (0, 0, -0.05), mat("plaza_u", "#24262C", rough=0.8))
    P, b, L = phone((0, 0, 1.4), s=1.6, loader=True, f_load=1)
    ph = photo_card((0, -0.12, 1.75), s=1.0)
    # two pipes from the phone (bottom) up to a tower-side hub
    TX = 100.0
    box((1.4, 1.4, 1.4), (TX, 0, 9.0), PANM, bevel=0.1)
    phone((TX, 0, 1.4), s=1.2)
    cyl(0.8, 6.6, (TX - 1.4, 0, 5.0), PIPEB, verts=32)
    cyl(0.2, 6.6, (TX + 1.4, 0, 5.0), PIPER, verts=16)
    pipe_flow((TX - 1.4, 0, 8.3), (TX - 1.4, 0, 1.7), 0.35, 16, BEAMG, 70, 30, 2)
    pipe_flow((TX + 1.4, 0, 1.7), (TX + 1.4, 0, 8.3), 0.08, 3, BEAMR, 155, 90, 30)
    pc = photo_card((TX + 1.4, -0.6, 2.3), s=1.0)
    cams = cuts([(1, (0.8, -4.2, 2.0), (0, 0, 1.5), 30, (0.6, -3.8, 1.9), (0, 0, 1.5)),
                 (68, (TX + 1, -13, 5.2), (TX, 0, 5.0), 30, (TX + 1, -12.4, 5.1), (TX, 0, 5.0)),
                 (155, (TX + 4.5, -6.5, 3.0), (TX + 1.4, 0, 3.0), 30, (TX + 4.0, -6.0, 3.4), (TX + 1.4, 0, 3.6))])
    label(cams, "EVEN WORSE", 46, 67, bad=True)
    label(cams, "DOWNLOAD", 117, 154)
    label(cams, "UPLOAD", 160, 202, bad=True)
    label(cams, "NARROWEST", 203, N, bad=True)


def router(loc):
    x, y, z = loc
    box((1.6, 1.0, 0.3), (x, y, z + 0.15), PADB, bevel=0.08)
    for dx in (-0.6, 0.6):
        cyl(0.05, 1.0, (x + dx, y + 0.4, z + 0.8), PADB, verts=12)
    for k in range(4):
        box((0.06, 0.02, 0.04), (x - 0.45 + k * 0.3, y - 0.51, z + 0.15), mat("rled_n", "#3FD46A", emit=4.0))


def shot_tips():
    sky_day(0.5, top="#0A1030", bottom="#2A3560")
    box((60, 0.3, 30), (0, 12, 10), mat("bgw_t", "#1A2040", rough=0.9))
    box((900, 30, 0.1), (300, 0, -0.05), mat("plaza_t", "#24262C", rough=0.8))
    # tip 1: send early, the clock reads five to midnight and the bubble zips through
    clockface((-2.2, 1.0, 2.6), 1, 2, 0.0, R=0.9)
    hm = box((0.06, 0.03, 0.5), (-2.2, 0.85, 2.85), PADB)
    mm = box((0.04, 0.03, 0.75), (-2.2, 0.83, 2.6 + 0.3), PADB)
    mm.location = (-2.2 - 0.18, 0.83, 3.2)
    mm.rotation_euler = (0, math.radians(-30), 0)
    P, b, L = phone((0.6, 0, 1.4), s=1.2, bubble=BUBG)
    sb = box((0.5, 0.05, 0.18), (0.7, -0.1, 1.1), BUBG, bevel=0.05)
    key(sb, "location", 30, (0.7, -0.1, 1.1))
    key(sb, "location", 60, (3.5, 4, 6.0))
    # tip 2: a plain text slips through a narrow lane, a photo doesn't
    TX = 200.0
    cyl(0.18, 6.0, (TX, 0, 3.0), PIPER, verts=16, rot=(0, 0, 0))
    tb = box((0.3, 0.06, 0.16), (TX, -0.05, 0.2), BUBG, bevel=0.04)
    key(tb, "location", 100, (TX, -0.05, 0.2))
    key(tb, "location", 140, (TX, -0.05, 6.2))
    pc = photo_card((TX + 0.9, -0.2, 0.5), s=1.0)
    pc.rotation_euler = (0, math.radians(-20), 0)
    # tip 3: photos go over Wi-Fi
    WX = 400.0
    router((WX, 1.0, 0.0))
    for k in range(3):
        t = torus(0.6 + k * 0.45, 0.04, (WX, 0.8, 0.9), mat("wifi_n", "#5AC8FF", emit=3.0), rot=(math.radians(90), 0, 0))
        pop_in(t, 186 + k * 6, 6)
    P3, b3, L3 = phone((WX + 2.4, 0, 1.4), s=1.2)
    p3 = photo_card((WX + 2.4, -0.15, 1.6), s=0.6)
    key(p3, "location", 200, (WX + 2.4, -0.15, 1.6))
    key(p3, "location", 228, (WX + 0.2, 0.6, 2.8))
    cams = cuts([(1, (0.0, -6.5, 2.2), (-0.6, 0.5, 2.0), 30, (0.2, -6.0, 2.2), (-0.4, 0.5, 2.0)),
                 (81, (TX + 2.2, -6.0, 2.4), (TX + 0.6, 0, 1.8), 30, (TX + 2.0, -5.6, 2.8), (TX + 0.4, 0, 2.6)),
                 (176, (WX + 1.4, -6.2, 2.0), (WX + 1.2, 0.5, 1.4), 30, (WX + 1.2, -5.8, 2.0), (WX + 1.2, 0.5, 1.5))])
    label(cams, "SEND EARLY", 61, 80)
    label(cams, "PLAIN TEXT", 93, 175)
    label(cams, "PHOTOS ON WI-FI", 192, N, size=0.38)


def shot_end():
    rooftop(0)
    man((-1.2, 2.0, 0.15), shirt=mat("nyshirt", "#2F8FE0", rough=0.6))
    man((1.2, 2.0, 0.15), shirt=mat("nyshirt2", "#E0402F", rough=0.6), mirror=True)
    for k, (c, f) in enumerate(((-12, 1), (10, 8), (0, 16), (-6, 28), (14, 36), (4, 46))):
        fw_burst((c, 55, 24 + (k % 3) * 5), f, ["gold", "red", "green", "blue", "white", "gold"][k], n=60, R=9, seed=k + 20)
    cams = cuts([(1, (0, -9, 1.6), (0, 10, 8), 26, (0, -8.5, 1.8), (0, 10, 9))])
    label(cams, "HAPPY 2027", 2, 30)
    label(cams, "FOLLOW", 31, N)


# ================================================================ bestseat (best cinema seat for Avengers: Doomsday)
SPKM = mat("spk_b", "#16171B", rough=0.5)
CONEM = mat("cone_b", "#3A3D44", rough=0.4, metal=0.3)
SNDG = mat("sndg_b", "#FFD24A", emit=3.0, alpha=0.7)
SNDG.shadow_method = "NONE"
SNDR = mat("sndr_b", "#FF4A3A", emit=3.0, alpha=0.7)
SNDR.shadow_method = "NONE"
LINER = mat("liner_b", "#FF4A3A", emit=3.0)
LINEG = mat("lineg_b", "#FFD24A", emit=3.0)
SEATG = mat("seatg_b", "#FFD24A", emit=1.8)


def row_z(r):
    return r * 0.45


def viewer(x, r, shirt, tilt=0.0):
    """Seated viewer in row r (0 = front). Returns head empty for tilting."""
    y, z = 18 - r * 2.0 + 0.1, row_z(r)
    cyl(0.22, 0.6, (x, y, z + 1.1), shirt, verts=12)
    Hd = empty((x, y, z + 1.42))
    ball(0.18, (0, 0, 0.18), SKIN, seg=12).parent = Hd
    ball(0.05, (0, 0.17, 0.2), EYEK, seg=8).parent = Hd
    Hd.rotation_euler = (tilt, 0, 0)
    return Hd


def speaker(loc, rotz=0.0, s=1.0):
    S = empty(loc)
    for o in (box((0.9 * s, 0.5 * s, 1.4 * s), (0, 0, 0), SPKM, bevel=0.05 * s),
              cyl(0.3 * s, 0.05 * s, (0, 0.26 * s, -0.25 * s), CONEM, rot=(math.radians(90), 0, 0), verts=24),
              cyl(0.15 * s, 0.05 * s, (0, 0.26 * s, 0.35 * s), CONEM, rot=(math.radians(90), 0, 0), verts=24)):
        o.parent = S
    S.rotation_euler = (0, 0, rotz)
    return S


SPK_POS = [((-7, 29.0, 1.0), math.pi), ((0, 29.0, 1.0), math.pi), ((7, 29.0, 1.0), math.pi),
           ((-11.6, 20, 6), -math.pi / 2), ((-11.6, 10, 6), -math.pi / 2), ((11.6, 20, 6), math.pi / 2), ((11.6, 10, 6), math.pi / 2),
           ((-6, 29.6, 10.0), math.pi), ((6, 29.6, 10.0), math.pi)]


def cinema(hero_move=True):
    hall()
    movie()
    H = hero((0, SY - 0.06, 5.5), s=2.2)
    if hero_move:
        key(H, "location", 1, (-6, SY - 0.06, 4.0))
        key(H, "location", N, (5, SY - 0.06, 7.0))
    for p, rz in SPK_POS[:7]:
        speaker(p, rz)
    point_light((0, 14, 9), 120, color=(0.7, 0.75, 1.0), flicker=False)
    for r in range(0, 7):
        for k in (-7, -4, -1, 2, 5, 8):
            if (r, k) in ((0, -1), (3, -9), (4, -1)):
                continue
            seated(k * 1.1, 18 - r * 2.0 + 0.1, row_z(r), SHIRTS_H[(r + k) % 4])


def shot_hook():
    cinema()
    Hd = viewer(0.0, 0, mat("vsh_b", "#2F8FE0", rough=0.6))
    key(Hd, "rotation_euler", 67, (0, 0, 0))
    key(Hd, "rotation_euler", 85, (math.radians(35), 0, 0))
    cams = cuts([(1, (2.0, 4.0, 5.2), (0, 30, 5.0), 26, (1.6, 5.0, 5.0), (0, 30, 5.0)),
                 (67, (2.0, 21.8, 2.4), (0, 18.2, 2.2), 30, (1.8, 21.5, 2.4), (0, 18.2, 2.3)),
                 (117, (0.0, 8.0, 4.3), (0, 30, 5.2), 26, (0.0, 8.4, 4.3), (0, 30, 5.2))])
    label(cams, "DOOMSDAY", 11, 66)
    label(cams, "FRONT ROW", 67, 99, bad=True)
    label(cams, "SORE NECK", 100, 116, bad=True)
    label(cams, "BEST SEAT?", 133, N)


def shot_close():
    cinema()
    Hd = viewer(0.0, 0, mat("vsh_b", "#2F8FE0", rough=0.6))
    eye = (0.0, 18.2, 1.6)
    for x in (HX0, HX1):
        o = seg(eye, (x, SY - 0.1, 3.0), 0.05, LINER)
        pop_in(o, 42, 8)
    for z in (SZ1,):
        o = seg(eye, (0, SY - 0.1, z), 0.05, LINER)
        pop_in(o, 143, 8)
    key(Hd, "rotation_euler", 120, (0, 0, math.radians(-25)))
    key(Hd, "rotation_euler", 135, (0, 0, math.radians(25)))
    key(Hd, "rotation_euler", 150, (math.radians(35), 0, 0))
    key(Hd, "rotation_euler", N, (math.radians(40), 0, 0))
    cams = cuts([(1, (0.0, 12.5, 10.0), (0, 22, 0.5), 18, (0.0, 13.0, 10.0), (0, 22.5, 0.5)),
                 (101, (3.4, 20.6, 2.3), (0, 18.2, 2.4), 28, (3.2, 20.4, 2.3), (0, 18.2, 2.5))])
    label(cams, "TOO WIDE", 42, 100, bad=True)
    label(cams, "LOOKING UP", 143, 185, bad=True)
    label(cams, "3 HOURS", 186, N, bad=True)


def sound_to(p, q, m, f0, n=6, r=0.12, travel=24, every=5):
    pipe_flow(p, q, r, n, m, f0, travel, every)


def shot_sound():
    cinema()
    C = (0.0, 18 - 4 * 2.0 + 0.1, row_z(4) + 1.4)
    for k, (p, rz) in enumerate(SPK_POS[:7]):
        sound_rings(p, 36 + k * 3, N, R0=0.7, every=12)
        sound_to(p, C, SNDG, 78 + k * 2)
    seat = box((0.9, 0.8, 0.5), (0.0, 18 - 4 * 2.0, row_z(4) + 0.7), SEATG, bevel=0.08)
    pop_in(seat, 99, 8)
    cams = cuts([(1, (-9.5, 3.0, 8.5), (0, 18, 2.5), 20, (-9.0, 3.5, 8.3), (0, 18, 2.5)),
                 (90, (3.5, 4.5, 6.0), (0, 12, 2.0), 26, (3.2, 5.0, 5.8), (0, 12, 2.0))])
    label(cams, "SURROUND", 47, 89)
    label(cams, "BLEND", 125, N)


def shot_side():
    cinema()
    X = -9.9
    Hd = viewer(X, 3, mat("vsh_b", "#2F8FE0", rough=0.6))
    C = (X, 18 - 3 * 2.0 + 0.1, row_z(3) + 1.5)
    near = SPK_POS[4][0]
    sound_rings(near, 40, N, R0=1.0, every=6)
    sound_to(near, C, SNDR, 45, n=10, r=0.22, travel=12, every=2)
    for p, rz in SPK_POS[5:7]:
        sound_to(p, C, SNDG, 60, n=3, r=0.06, travel=40, every=12)
    cams = cuts([(1, (-6.5, 8.0, 4.0), (-10.5, 13.0, 2.6), 26, (-6.8, 8.4, 4.0), (-10.5, 13.0, 2.6)),
                 (100, (X + 0.1, 12.0, row_z(3) + 1.8), (2.0, 30, 5.0), 24, (X + 0.1, 12.2, row_z(3) + 1.8), (2.0, 30, 5.0))])
    label(cams, "TOO LOUD", 55, 99, bad=True)
    label(cams, "STRETCHED", 123, N, bad=True)


def shot_best():
    cinema()
    y, z = 18 - 4 * 2.0, row_z(4)
    seat = box((0.9, 0.8, 0.5), (0.0, y, z + 0.7), SEATG, bevel=0.08)
    box((0.9, 0.2, 1.0), (0.0, y - 0.45, z + 1.2), SEATG, bevel=0.08)
    point_light((0.0, y, z + 2.5), 60, color=(1.0, 0.8, 0.3), flicker=False)
    ar = cyl(0.3, 0.8, (0, y, z + 3.0), SEATG, verts=3, rot=(math.radians(90), 0, 0))
    ar.rotation_euler = (math.radians(90), math.radians(90), 0)
    key(ar, "location", 20, (0, y, z + 3.2))
    key(ar, "location", 40, (0, y, z + 2.6))
    key(ar, "location", 60, (0, y, z + 3.2))
    # thirds markers along the aisle wall
    for k in range(4):
        b = box((0.08, 0.4, 0.4), (-11.7, SY - k * (SY - 6) / 3, 0.6), SEATG if k == 2 else LINEG)
        pop_in(b, 63 + k * 8, 6)
    cams = cuts([(1, (-8.0, 2.0, 8.0), (0, 12, 1.5), 22, (-7.5, 2.4, 7.8), (0, 12, 1.5)),
                 (115, (0.0, y - 0.1, z + 1.75), (0, 30, 5.3), 26, (0.0, y + 0.2, z + 1.75), (0, 30, 5.3))])
    label(cams, "MIDDLE", 20, 62)
    label(cams, "2/3 BACK", 63, 114)
    label(cams, "IMAX EXPERT", 128, N)


def shot_end():
    cinema()
    cams = cuts([(1, (0.0, 9.0, 3.8), (0, 30, 5.3), 24, (0.0, 9.6, 3.8), (0, 30, 5.3))])
    label(cams, "ENJOY", 2, 34)
    label(cams, "FOLLOW", 35, N)


# ================================================================ coldphone (why your iPhone dies in the cold)
BATG = mat("batg_c", "#3FD46A", emit=3.0)
BATR = mat("batr_c", "#FF3A2A", emit=3.0)
BATY = mat("baty_c", "#FFC83A", emit=3.0)
BATO = mat("bato_c", "#E8ECF2", emit=1.5)
SCRB = mat("scrb_c", "#020203", rough=0.2)
SCRL = mat("scrl_c", "#1C3A6A", emit=1.2)
ANODE = mat("anode_c", "#2C2F35", rough=0.7, noise=("#1E2024", 40))
CATH = mat("cath_c", "#B87333", rough=0.35, metal=0.8, noise=("#8A5426", 30))
SEPM = mat("sep_c", "#DDE6F0", rough=0.3, alpha=0.35)
SEPM.shadow_method = "NONE"
ELEC = mat("elec_c", "#5AC8FF", rough=0.1, alpha=0.12, emit=0.2)
ELEC.shadow_method = "NONE"
CASEM = mat("case_c", "#9AA3AE", rough=0.3, metal=0.9)
IONM = mat("ion_c", "#FFD24A", emit=5.0)
IONC = mat("ionc_c", "#9FD8FF", emit=2.5)
FROST = mat("frost_c", "#CFEFFF", rough=0.2, alpha=0.18, emit=0.15)
FROST.shadow_method = "NONE"
ICEC = mat("icec_c", "#E6F7FF", rough=0.1, alpha=0.8, emit=0.8)
ICEC.shadow_method = "NONE"
JACK = mat("jack_c", "#2F6FD8", rough=0.7)
SNOWG = mat("snowg_c", "#E9EEF3", rough=0.9)
HONEY = mat("honey_c", "#E8A020", rough=0.1, alpha=0.85, emit=0.6)
JARM = mat("jar_c", "#DDE6F0", rough=0.05, alpha=0.25)
JARM.shadow_method = "NONE"
FRIDGE = mat("fridge_c", "#EEF1F4", rough=0.3)
FRIN = mat("frin_c", "#C8DDF0", emit=0.8)
COIL = mat("coil_c", "#FF5A1A", emit=8.0)
HEATB = mat("heatb_c", "#3A3D44", rough=0.4, metal=0.6)
WARMG = mat("warmg_c", "#FF8A3A", emit=2.0, alpha=0.35)
WARMG.shadow_method = "NONE"
WIREM = mat("wire_c", "#FFD24A", emit=2.0)
WALLC = mat("wallc_c", "#4A5878", rough=0.9)
TOGG = mat("togg_c", "#3FD46A", emit=1.5)
TOGK = mat("togk_c", "#FFFFFF", emit=1.0)


def iphone(loc, s=1.0, rot=(0, 0, 0), frac=0.3, fill=BATR, f_off=None, f_on=None, frost=False):
    """Generic phone facing -y with a big battery icon on screen. Screen black from f_off; back on at f_on."""
    P = empty(loc)
    parts = [box((0.75 * s, 0.08 * s, 1.55 * s), (0, 0, 0), PHB, bevel=0.09 * s),
             box((0.68 * s, 0.02 * s, 1.47 * s), (0, -0.045 * s, 0), SCRL, bevel=0.05 * s),
             box((0.18 * s, 0.01 * s, 0.04 * s), (0, -0.058 * s, 0.66 * s), SCRB, bevel=0.015 * s)]
    W, H, z0, y0 = 0.46 * s, 0.22 * s, 0.05 * s, -0.062 * s
    t = 0.022 * s
    for (sx, sz, x, z) in ((W, t, 0, z0 + H / 2), (W, t, 0, z0 - H / 2), (t, H, -W / 2, z0), (t, H, W / 2, z0)):
        parts.append(box((sx, 0.01 * s, sz), (x, y0, z), BATO))
    parts.append(box((0.03 * s, 0.01 * s, 0.09 * s), (W / 2 + 0.03 * s, y0, z0), BATO))
    F = empty((-W / 2 + 0.03 * s, y0 - 0.002 * s, z0))
    F.parent = P
    fb = box((W - 0.06 * s, 0.01 * s, H - 0.06 * s), ((W - 0.06 * s) / 2, 0, 0), fill)
    fb.parent = F
    F.scale = (max(frac, 0.001), 1, 1)
    blk = box((0.7 * s, 0.02 * s, 1.49 * s), (0, -0.075 * s, 0), SCRB, bevel=0.05 * s)
    parts.append(blk)
    if f_off:
        vis(blk, f_off, f_on or 999999)
    else:
        vis(blk, 999990, 999999)
    if frost:
        rnd = random.Random(7)
        for k in range(26):
            x, z = rnd.uniform(-0.36, 0.36) * s, rnd.uniform(-0.75, 0.75) * s
            c = box((rnd.uniform(0.03, 0.09) * s, 0.01 * s, rnd.uniform(0.03, 0.09) * s), (x, -0.09 * s, z), ICEC)
            c.rotation_euler = (0, rnd.uniform(0, 3), 0)
            parts.append(c)
    for p in parts:
        p.parent = P
    P.rotation_euler = rot
    return P, F, fb


def fill_to(F, f0, f1, a, b):
    key(F, "scale", f0, (max(a, 0.001), 1, 1))
    key(F, "scale", f1, (max(b, 0.001), 1, 1))


def cell(loc, frost=False):
    """Cut-open battery cell: graphite (left) | separator | metal oxide (right). Returns ion z/x extents."""
    x, y, z = loc
    box((5.4, 2.2, 0.25), (x, y, z - 1.7), CASEM, bevel=0.06)
    box((5.4, 2.2, 0.25), (x, y, z + 1.7), CASEM, bevel=0.06)
    box((0.25, 2.2, 3.65), (x - 2.83, y, z), CASEM, bevel=0.06)
    box((0.25, 2.2, 3.65), (x + 2.83, y, z), CASEM, bevel=0.06)
    box((1.2, 2.0, 3.15), (x - 2.0, y, z), ANODE, bevel=0.04)
    box((1.2, 2.0, 3.15), (x + 2.0, y, z), CATH, bevel=0.04)
    for k in range(7):
        box((1.25, 2.05, 0.05), (x - 2.0, y, z - 1.35 + k * 0.45), mat("anl_c", "#3A3E46", rough=0.6))
        box((1.25, 2.05, 0.05), (x + 2.0, y, z - 1.35 + k * 0.45), mat("cal_c", "#D08A48", rough=0.3, metal=0.8))
    box((0.06, 2.0, 3.15), (x, y, z), SEPM)
    box((2.8, 2.0, 3.15), (x, y + 0.02, z), ELEC)
    cyl(0.25, 0.4, (x - 2.0, y, z + 2.0), CASEM, verts=16)
    cyl(0.25, 0.4, (x + 2.0, y, z + 2.0), CATH, verts=16)
    if frost:
        box((5.8, 2.6, 4.1), (x, y + 0.2, z), FROST, bevel=0.2)
        rnd = random.Random(3)
        for k in range(40):
            px = x + rnd.uniform(-2.8, 2.8)
            pz = z + rnd.choice((-1, 1)) * rnd.uniform(1.6, 2.05)
            c = box((rnd.uniform(0.1, 0.3), 0.08, rnd.uniform(0.1, 0.35)), (px, y - 1.25, pz), ICEC)
            c.rotation_euler = (0, rnd.uniform(0, 3), 0)


def ion_flow(loc, n, period, f_on=1, m=IONM, seed=0, still=False):
    """Ions crossing from the left slab to the right slab, looping every `period` frames."""
    x, y, z = loc
    rnd = random.Random(seed)
    for i in range(n):
        zz = z + rnd.uniform(-1.3, 1.3)
        yy = y - 1.05 + rnd.uniform(0, 0.15)
        b = ball(0.11, (x - 1.4, yy, zz), m, seg=10)
        if still:
            b.location = (x + rnd.uniform(-1.3, 1.3), yy, zz)
            continue
        s0 = f_on - int(rnd.uniform(0, period))
        key(b, "location", s0, (x - 1.5, yy, zz), ease=False)
        key(b, "location", s0 + period, (x + 1.5, yy, zz + rnd.uniform(-0.2, 0.2)), ease=False)
        for fc in b.animation_data.action.fcurves:
            fc.modifiers.new("CYCLES")


HOUSEC = [mat("hc%d_c" % i, c, rough=0.85) for i, c in enumerate(("#C9B8A0", "#B8C2CC", "#D6C6A8"))]


def winter(X=0.0):
    sky_day(0.7, top="#8FA6C0", bottom="#E8EEF4")
    box((80, 80, 0.2), (X, 10, -0.1), SNOWG)
    rnd = random.Random(4)
    for k in range(9):
        house((X - 24 + k * 6 + rnd.uniform(-1, 1), 22 + rnd.uniform(-2, 2), 0), 5.6, rnd.uniform(4.5, 8.5),
              HOUSEC[k % 3], seed=k)
    for k in range(5):
        x = X - 14 + k * 7
        cyl(0.25, 3.0, (x, 12, 1.5), mat("trunk_c", "#5A4636", rough=0.9), verts=10)
        ball(1.4, (x, 12, 3.6), mat("treec_c", "#5C7A68", rough=0.9), seg=14)
        ball(1.0, (x, 12, 4.4), SNOWG, seg=12, squash=0.6)
    snowfall(X, 2, 0, 18, 10, 9, 220, seed=1)


def breath(loc, f0, f1):
    puffs(loc, f0, f1, every=24, m=mat("breath_c", "#F4F8FC", emit=0.3, alpha=0.35), r=(0.03, 0.07), drift=(0.5, 0, 0.15), spread=0.03, life=24)


def lab(X=0.0):
    sky_day(0.3, top="#0A1020", bottom="#1E2A40")
    box((60, 0.3, 40), (X, 8, 10), WALLC)
    box((60, 30, 0.2), (X, 0, -0.1), mat("labf_c", "#262B34", rough=0.6))
    point_light((X - 3, -4, 5), 300, color=(1.0, 0.95, 0.9), flicker=False)
    point_light((X + 4, -3, 2), 120, color=(0.6, 0.8, 1.0), flicker=False)
    point_light((X, 4, 6), 400, color=(0.6, 0.7, 1.0), radius=3.0, flicker=False)


def shot_hook():
    winter(0)
    M = man((0, 1.0, 0.0), shirt=JACK)
    ball(0.14, (0, 1.0, 1.72), mat("cap_c", "#C83A30", rough=0.9), seg=12, squash=0.7)
    iphone((0.8, 1.0, 1.45), s=0.3, rot=(0, 0, math.radians(90)), frac=0.3, fill=BATR, f_off=64)
    breath((0.32, 1.0, 1.58), 1, 60)
    PX = 200.0
    lab(PX)
    P, F, fb = iphone((PX, 0, 1.5), s=1.6, frac=0.3, fill=BATR, f_off=64, frost=False)
    point_light((PX, -3, 2.5), 60, color=(0.8, 0.85, 1.0), flicker=False)
    snowfall(PX, -1.2, 0, 4, 2, 4, 60, seed=2)
    CX = 400.0
    lab(CX)
    cell((CX, 2, 2.0), frost=True)
    ion_flow((CX, 2, 2.0), 14, 600, seed=1, m=IONC, still=True)
    point_light((CX - 2, -3, 4), 200, color=(0.7, 0.85, 1.0), flicker=False)
    cams = cuts([(1, (3.2, -1.0, 1.7), (0.4, 1.0, 1.35), 30, (2.8, -0.6, 1.65), (0.4, 1.0, 1.35)),
                 (50, (PX + 0.5, -4.6, 1.5), (PX, 0, 1.25), 30, (PX + 0.3, -4.2, 1.5), (PX, 0, 1.2)),
                 (130, (CX + 2.5, -7.5, 3.2), (CX, 2, 1.6), 28, (CX + 2.0, -7.0, 3.0), (CX, 2, 1.6))])
    label(cams, "iPHONE", 9, 49)
    label(cams, "30%", 50, 63, bad=True)
    label(cams, "DEAD", 66, 129, bad=True)
    label(cams, "FROZEN?", 146, N, bad=True)


def shot_ions():
    lab()
    cell((0, 2, 2.0))
    ion_flow((0, 2, 2.0), 22, 40, seed=2)
    PX = 200.0
    lab(PX)
    P, F, fb = iphone((PX, 0, 1.6), s=1.6, frac=0.8, fill=BATG)
    point_light((PX, -3, 2.5), 60, color=(0.9, 0.9, 1.0), flicker=False)
    # back of phone opened: battery slab glowing behind
    cams = cuts([(1, (-1.5, -7.0, 2.6), (0, 2, 1.7), 28, (-0.8, -6.4, 2.4), (0, 2, 1.7)),
                 (75, (2.6, -4.6, 2.2), (0.2, 1.0, 1.4), 30, (2.2, -4.2, 2.2), (0.2, 1.0, 1.4)),
                 (170, (PX + 0.6, -4.6, 1.6), (PX, 0, 1.35), 30, (PX + 0.4, -4.2, 1.6), (PX, 0, 1.3))])
    label(cams, "BATTERY", 20, 74)
    label(cams, "LITHIUM IONS", 88, 169)
    label(cams, "POWER", 186, N)
    fill_to(F, 170, 200, 0.75, 0.8)


def honey_jar(loc, f0, f1):
    x, y, z = loc
    J = empty(loc)
    for o in (cyl(0.5, 1.1, (0, 0, 0), JARM, verts=24), cyl(0.47, 0.75, (0, 0, -0.15), HONEY, verts=24)):
        o.parent = J
    J.rotation_euler = (0, math.radians(105), 0)
    S = empty((x + 0.55, y, z - 0.02))
    st = cyl(0.07, 1.0, (0, 0, -0.5), HONEY, verts=12)
    st.parent = S
    key(S, "scale", 1, (1, 1, 0.02))
    key(S, "scale", f0, (1, 1, 0.02))
    key(S, "scale", f1, (1, 1, 0.5))
    return J


def shot_cold():
    lab()
    cell((0, 2, 2.0), frost=True)
    ion_flow((0, 2, 2.0), 16, 400, seed=3, m=IONC)
    HX = 200.0
    lab(HX)
    box((3.4, 0.2, 5.0), (HX, 4.0, 2.5), FRIN)
    for dx in (-1.6, 1.6):
        box((0.2, 2.6, 5.0), (HX + dx, 2.8, 2.5), FRIDGE, bevel=0.06)
    for zz in (0.1, 4.9):
        box((3.4, 2.6, 0.2), (HX, 2.8, zz), FRIDGE, bevel=0.06)
    for zz in (1.4, 2.7):
        box((3.0, 2.4, 0.06), (HX, 2.8, zz), mat("shelf_c", "#E6F2FF", alpha=0.6, emit=0.5))
    point_light((HX, 2.4, 4.4), 80, color=(0.8, 0.9, 1.0), flicker=False)
    honey_jar((HX - 0.6, 2.4, 3.3), 52, 150)
    ball(0.11, (HX + 0.0, 2.4, 2.78), HONEY, seg=12, squash=0.6)
    point_light((HX, -2, 3.5), 120, color=(0.75, 0.85, 1.0), flicker=False)
    PX = 400.0
    lab(PX)
    P, F, fb = iphone((PX, 0, 1.6), s=1.6, frac=0.3, fill=BATR, f_off=167, frost=True)
    point_light((PX, -3, 2.5), 60, color=(0.7, 0.85, 1.0), flicker=False)
    snowfall(PX, -1.2, 0, 4, 2, 4, 60, seed=4)
    cams = cuts([(1, (2.4, -5.6, 2.6), (0.2, 1.5, 1.6), 30, (2.0, -5.2, 2.5), (0.2, 1.5, 1.6)),
                 (52, (HX + 0.9, -1.6, 3.5), (HX - 0.2, 2.4, 2.9), 30, (HX + 0.7, -1.3, 3.4), (HX - 0.2, 2.4, 2.85)),
                 (95, (PX + 0.6, -4.6, 1.6), (PX, 0, 1.35), 30, (PX + 0.4, -4.2, 1.6), (PX, 0, 1.3))])
    label(cams, "SLOW", 32, 51, bad=True)
    label(cams, "HONEY", 59, 94)
    label(cams, "NOT ENOUGH", 126, 166, bad=True)
    label(cams, "SHUTS OFF", 169, N, bad=True)


def shot_back():
    lab()
    cell((0, 2, 2.0), frost=True)
    ion_flow((0, 2, 2.0), 22, 600, seed=4, m=IONC, still=True)
    PX = 200.0
    lab(PX)
    P, F, fb = iphone((PX, 0, 1.6), s=1.6, frac=0.3, fill=BATG, f_off=1, f_on=96)
    for k in range(3):
        t = torus(1.6 + k * 0.35, 0.03, (PX, 0.3, 1.6), WARMG, rot=(math.radians(90), 0, 0))
        pop_in(t, 60 + k * 8, 10)
    L = point_light((PX - 1.5, -2.5, 1.4), 1, color=(1.0, 0.55, 0.25), flicker=False)
    for f, e in ((55, 1), (95, 260)):
        L.data.energy = e
        L.data.keyframe_insert("energy", frame=f)
    point_light((PX, -3, 2.8), 40, color=(0.9, 0.9, 1.0), flicker=False)
    fill_to(F, 96, 120, 0.05, 0.3)
    cams = cuts([(1, (-1.6, -6.8, 2.6), (0, 2, 1.7), 28, (-1.0, -6.3, 2.4), (0, 2, 1.7)),
                 (50, (PX + 0.6, -4.8, 1.7), (PX, 0, 1.35), 30, (PX + 0.4, -4.3, 1.6), (PX, 0, 1.3))])
    label(cams, "STILL THERE", 27, 49)
    label(cams, "WARMS UP", 109, N)


def heater(loc):
    x, y, z = loc
    box((2.2, 0.8, 2.6), (x, y + 0.4, z + 1.3), HEATB, bevel=0.1)
    for k in range(4):
        cyl(0.09, 1.8, (x, y - 0.05, z + 0.6 + k * 0.5), COIL, rot=(0, math.radians(90), 0), verts=12)
    for k in range(9):
        cyl(0.025, 2.6, (x - 1.0 + k * 0.25, y - 0.15, z + 1.3), mat("grill_c", "#B8BEC6", metal=0.9, rough=0.3), verts=6)
    point_light((x, y - 1.0, z + 1.4), 150, color=(1.0, 0.4, 0.15), flicker=True)


def shot_tips():
    winter(0)
    M = man((0, 1.0, 0.0), shirt=JACK)
    ball(0.14, (0, 1.0, 1.72), mat("cap_c", "#C83A30", rough=0.9), seg=12, squash=0.7)
    box((0.03, 0.02, 0.6), (0.205, 1.0, 1.15), mat("zip_c", "#1A3A80", rough=0.6))
    P, F, fb = iphone((0.8, 1.0, 1.45), s=0.3, rot=(0, 0, math.radians(90)), frac=0.3, fill=BATR)
    key(P, "location", 22, (0.8, 1.0, 1.45))
    key(P, "location", 44, (0.1, 1.0, 1.2))
    key(P, "scale", 43, (1, 1, 1))
    key(P, "scale", 46, (0.001, 0.001, 0.001))
    L0 = point_light((0.45, 1.0, 1.2), 1, color=(1.0, 0.55, 0.25), flicker=False)
    for f, e in ((44, 0.5), (56, 25)):
        L0.data.energy = e
        L0.data.keyframe_insert("energy", frame=f)
    PX = 200.0
    lab(PX)
    P2, F2, fb2 = iphone((PX, 0, 1.6), s=1.6, frac=0.3, fill=BATR)
    fb2y = box((0.46 * 1.6 - 0.06 * 1.6, 0.01 * 1.6, 0.22 * 1.6 - 0.06 * 1.6), ((0.46 * 1.6 - 0.06 * 1.6) / 2, -0.003, 0), BATY)
    fb2y.parent = F2
    vis(fb2y, 110, 999999)
    tg = box((0.36, 0.02, 0.18), (PX, -0.13, 0.9), TOGG, bevel=0.08)
    vis(tg, 104, 999999)
    tk = ball(0.08, (PX - 0.09, -0.16, 0.9), TOGK, seg=12)
    key(tk, "location", 104, (PX - 0.09, -0.16, 0.9))
    key(tk, "location", 112, (PX + 0.09, -0.16, 0.9))
    point_light((PX, -3, 2.5), 60, color=(0.9, 0.9, 1.0), flicker=False)
    HX = 400.0
    lab(HX)
    heater((HX, 1.5, 0))
    P3, F3, fb3 = iphone((HX + 0.3, -0.4, 1.4), s=0.8, rot=(0, 0, math.radians(15)), frac=0.3, fill=BATR)
    xm = mat("xm_c", "#FF2A18", emit=5.0)
    for a in (45, -45):
        b = box((2.6, 0.08, 0.28), (HX + 0.3, -1.0, 1.4), xm, bevel=0.05, rot=(0, math.radians(a), 0))
        pop_in(b, 170, 6)
    cams = cuts([(1, (2.6, -0.6, 1.5), (0.2, 1.0, 1.2), 30, (2.3, -0.3, 1.45), (0.2, 1.0, 1.2)),
                 (90, (PX + 0.6, -4.6, 1.6), (PX, 0, 1.3), 30, (PX + 0.4, -4.2, 1.5), (PX, 0, 1.25)),
                 (133, (HX + 2.4, -6.0, 2.0), (HX + 0.2, 0.6, 1.25), 28, (HX + 2.0, -5.5, 1.9), (HX + 0.2, 0.6, 1.25))])
    label(cams, "INNER POCKET", 37, 89)
    label(cams, "LOW POWER", 109, 132)
    label(cams, "NO HEATER", 170, N, bad=True)


def shot_end():
    winter(0)
    M = man((0, 1.0, 0.0), shirt=JACK)
    ball(0.14, (0, 1.0, 1.72), mat("cap_c", "#C83A30", rough=0.9), seg=12, squash=0.7)
    iphone((0.8, 1.0, 1.45), s=0.3, rot=(0, 0, math.radians(90)), frac=0.9, fill=BATG)
    breath((0.32, 1.0, 1.58), 1, N)
    cams = cuts([(1, (3.2, -1.0, 1.7), (0.4, 1.0, 1.35), 30, (2.8, -0.6, 1.65), (0.4, 1.0, 1.35))])
    label(cams, "STAY WARM", 8, 24)
    label(cams, "FOLLOW", 25, N)


# ================================================================ waphoto (why WhatsApp makes New Year photos blurry)
PAL = ["#0E1630", "#1A2450", "#FFD24A", "#FF4A3A", "#5AC8FF", "#E0A47A", "#1A1010", "#F4F4F4", "#E03A8A", "#8A7030", "#8A6A5A", "#5A3A7A", "#3A2A40", "#B07A60"]
PALM = [mat("pal%d_w" % i, c, rough=0.5, emit=1.3) for i, c in enumerate(PAL)]
PALRGB = [tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5)) for c in PAL]
WAG = mat("wag_w", "#1F8F5A", emit=1.0)
WABUB = mat("wabub_w", "#D6F5C0", emit=0.9)
WABG = mat("wabg_w", "#10181C", emit=0.6)
UIW = mat("uiw_w", "#F2F4F6", emit=1.2)
UIG = mat("uig_w", "#8A949E", emit=0.8)
UIROW = mat("uirow_w", "#1C252B", emit=0.6)
HDOFF = mat("hdoff_w", "#2A3238", emit=0.6)
DOCP = mat("docp_w", "#8A5AE0", emit=1.8)
PAPER = mat("paper_w", "#F4F4F0", rough=0.6, emit=0.4)
GLASSF = mat("glassf_w", "#9FD8FF", rough=0.05, alpha=0.22, emit=0.3)
GLASSF.shadow_method = "NONE"
LENSM = mat("lens_w", "#05070A", rough=0.05, metal=0.6)
LRING = mat("lring_w", "#8A9098", rough=0.25, metal=0.9)


def pic(u, v):
    """The sample New Year selfie: a friend in a party hat under a firework. Returns palette index."""
    if math.hypot(u - 0.28, v - 0.44) < 0.03 or math.hypot(u - 0.42, v - 0.44) < 0.03:
        return 6
    d = math.hypot(u - 0.35, v - 0.36)
    if 0.1 < d < 0.135 and v < 0.33:
        return 6
    if d < 0.22:
        return 5
    if math.hypot(u - 0.35, v - 0.87) < 0.035:
        return 7
    if 0.56 < v < 0.86 and abs(u - 0.35) < (0.86 - v) * 0.5:
        return 8 if int(v * 20) % 2 else 2
    r = math.hypot(u - 0.72, v - 0.74)
    if r < 0.045:
        return 7
    if r < 0.26:
        a = (math.atan2(v - 0.74, u - 0.72) / math.tau * 14) % 1.0
        if a < 0.35:
            return 2 if r < 0.16 else 3
    h = (math.sin(u * 91.7 + v * 47.3) * 43758.5) % 1.0
    if h < 0.03 and v > 0.5:
        return 4
    return 0 if v > 0.45 else 1


def grid(loc, n, W, name, gap=0.06, H=None):
    """n x n pixel picture W wide on the xz plane facing -y, one mesh with a palette material per face."""
    H = H or W
    x0, z0 = loc[0] - W / 2, loc[2] - H / 2
    cw, ch = W / n, H / n
    vs, fs, mi = [], [], []
    k = 4
    for i in range(n):
        for j in range(n):
            acc = [0, 0, 0]
            for a in range(k):
                for b in range(k):
                    c = PALRGB[pic((i + (a + 0.5) / k) / n, (j + (b + 0.5) / k) / n)]
                    acc = [acc[t] + c[t] for t in range(3)]
            acc = [t / (k * k) for t in acc]
            best = min(range(len(PAL)), key=lambda q: sum((PALRGB[q][t] - acc[t]) ** 2 for t in range(3)))
            g = gap * cw / 2
            xa, xb = x0 + i * cw + g, x0 + (i + 1) * cw - g
            za, zb = z0 + j * ch + g, z0 + (j + 1) * ch - g
            b0 = len(vs)
            vs += [(xa, loc[1], za), (xa, loc[1], zb), (xb, loc[1], zb), (xb, loc[1], za)]
            fs.append((b0, b0 + 1, b0 + 2, b0 + 3))
            mi.append(best)
    me = bpy.data.meshes.new(name)
    me.from_pydata(vs, [], fs)
    for m in PALM:
        me.materials.append(m)
    for p, q in zip(me.polygons, mi):
        p.material_index = q
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o


def wa_phone(loc, s=1.0, rot=(0, 0, 0), back=False):
    P = empty(loc)
    parts = [box((0.75 * s, 0.08 * s, 1.55 * s), (0, 0, 0), PHB, bevel=0.09 * s),
             box((0.68 * s, 0.02 * s, 1.47 * s), (0, -0.045 * s, 0), WABG, bevel=0.05 * s),
             box((0.18 * s, 0.01 * s, 0.04 * s), (0, -0.058 * s, 0.66 * s), SCRB, bevel=0.015 * s)]
    if back:
        parts.append(box((0.36 * s, 0.03 * s, 0.4 * s), (-0.14 * s, 0.05 * s, 0.5 * s), PHB, bevel=0.06 * s))
        for (dx, dz) in ((-0.22, 0.6), (-0.22, 0.4), (-0.06, 0.5)):
            parts.append(cyl(0.075 * s, 0.03 * s, (dx * s, 0.07 * s, dz * s), LRING, rot=(math.radians(90), 0, 0), verts=24))
            parts.append(cyl(0.055 * s, 0.032 * s, (dx * s, 0.075 * s, dz * s), LENSM, rot=(math.radians(90), 0, 0), verts=24))
    for p in parts:
        p.parent = P
    P.rotation_euler = rot
    return P


def on(P, o):
    """Parent screen content o (built in phone-local coords around the origin) to phone P."""
    o.parent = P
    return o


def ui_text(P, s, txt, x, z, size, m=UIW, align="CENTER"):
    t = text3d(txt, (x * s, -0.064 * s, z * s), size=size * s, m=m, rot=(math.radians(90), 0, 0), extrude=0.002 * s)
    t.data.align_x = align
    t.parent = P
    return t


def chat_screen(P, s, photo_n=None, name="c"):
    """Generic green chat app: header, one sent photo bubble. Returns the photo grid object(s)."""
    on(P, box((0.68 * s, 0.01 * s, 0.16 * s), (0, -0.058 * s, 0.62 * s), WAG))
    on(P, ball(0.045 * s, (-0.25 * s, -0.064 * s, 0.6 * s), UIG, seg=12))
    ui_text(P, s, "Friends 2027", -0.18, 0.585, 0.07, align="LEFT")
    on(P, box((0.56 * s, 0.01 * s, 0.6 * s), (0.04 * s, -0.06 * s, 0.05 * s), WABUB, bevel=0.03 * s))
    on(P, box((0.6 * s, 0.01 * s, 0.1 * s), (0, -0.06 * s, -0.66 * s), UIROW, bevel=0.04 * s))
    return [on(P, grid((0.04 * s, -0.068 * s, 0.06 * s), n, 0.5 * s, "%s%d" % (name, n))) for n in (photo_n or (32,))]


def finger(loc, f_tap, frm=(0.6, -1.2, -0.6)):
    F = empty(loc)
    for o in (ball(0.11, (0, 0, 0), SKIN, seg=16, squash=1.2), seg((0, 0, 0), (0.1, -0.2, -1.2), 0.1, SKIN)):
        o.parent = F
    x, y, z = loc
    key(F, "location", 1, (x + frm[0], y + frm[1], z + frm[2]))
    key(F, "location", f_tap - 10, (x + frm[0] * 0.3, y - 0.35, z + frm[2] * 0.3))
    key(F, "location", f_tap, (x, y - 0.02, z))
    key(F, "location", f_tap + 8, (x, y - 0.3, z))
    key(F, "location", f_tap + 30, (x + frm[0], y + frm[1], z + frm[2]))
    return F


def party(X=0.0, n0=0):
    rooftop(X)
    for k, (c, f) in enumerate(((-14, 2), (12, 16), (2, 30), (-8, 48), (16, 66), (-2, 84), (9, 102), (-12, 120))):
        fw_burst((X + c, 55, 24 + (k % 3) * 5), f + n0, ["gold", "red", "green", "blue", "white", "gold", "red", "blue"][k], n=60, R=8, seed=k + n0)


def selfie_man(loc, shirt):
    M = man(loc, shirt=shirt)
    M.rotation_euler = (0, 0, math.pi / 2)
    return M


def shot_hook():
    party(0)
    selfie_man((0, 2.0, 0.15), mat("nyshirt", "#2F8FE0", rough=0.6))
    P0 = wa_phone((0, 2.78, 1.62), s=0.32, rot=(math.radians(-8), 0, 0))
    on(P0, grid((0, -0.065 * 0.32, 0), 32, 0.62 * 0.32, "pv32", H=1.3 * 0.32))
    PX = 200.0
    lab(PX)
    P = wa_phone((PX, 0, 1.6), s=1.6)
    g32, g8 = chat_screen(P, 1.6, (32, 8), name="hk")
    vis(g32, 1, 79)
    vis(g8, 79, 999999)
    CX = 400.0
    lab(CX)
    P2 = wa_phone((CX, 0, 1.6), s=1.6, rot=(0, 0, math.pi), back=True)
    point_light((CX + 1.5, 2.5, 3.0), 120, color=(1.0, 0.95, 0.9), flicker=False)
    cams = cuts([(1, (0.55, 1.0, 1.95), (0, 10, 2.9), 28, (0.5, 1.2, 1.95), (0, 10, 3.0)),
                 (49, (PX + 0.5, -4.6, 1.75), (PX, 0, 1.4), 30, (PX + 0.3, -4.0, 1.7), (PX, 0, 1.4)),
                 (97, (CX + 1.4, -4.4, 2.6), (CX, 0, 2.0), 30, (CX + 1.0, -3.8, 2.5), (CX, 0, 2.0))])
    label(cams, "NEW YEAR", 22, 48)
    label(cams, "BLURRY", 80, 96, bad=True)
    label(cams, "CAMERA OK", 117, N)


def shot_squeeze():
    lab(0)
    B = empty((-3.2, 1.0, 2.0))
    gb = grid((0, 0, 0), 32, 2.6, "sq32")
    gb.parent = B
    box((2.75, 0.04, 2.75), (0, 0.03, 0), PAPER).parent = B
    key(B, "location", 43, (-3.2, 1.0, 2.0))
    key(B, "location", 100, (-0.6, 1.0, 2.0))
    key(B, "scale", 60, (1, 1, 1))
    key(B, "scale", 100, (0.18, 0.18, 0.18))
    vis(gb, 1, 101)
    for o in B.children:
        vis(o, 1, 101)
    cyl(1.9, 2.4, (0.2, 1.0, 2.0), GLASSF, rot=(0, math.radians(90), 0), verts=40, r2=0.45)
    cyl(0.45, 1.0, (1.9, 1.0, 2.0), GLASSF, rot=(0, math.radians(90), 0), verts=32)
    for k in range(5):
        t = torus(1.9 - k * 0.36, 0.03, (-1.0 + k * 0.6, 1.0, 2.0), mat("frg_w", "#5AC8FF", emit=2.0), rot=(0, math.radians(90), 0))
    S = empty((1.6, 1.0, 2.0))
    gs = grid((0, 0, 0), 8, 0.7, "sq8")
    gs.parent = S
    box((0.76, 0.03, 0.76), (0, 0.02, 0), PAPER).parent = S
    for o in S.children:
        vis(o, 104, 999999)
    key(S, "location", 104, (1.6, 1.0, 2.0))
    key(S, "location", 150, (3.4, 1.0, 2.2))
    cams = cuts([(1, (-2.2, -3.2, 2.6), (-3.2, 1.0, 1.85), 30, (-2.0, -2.8, 2.5), (-3.0, 1.0, 1.85)),
                 (61, (0.8, -6.8, 2.8), (0.4, 1.0, 1.8), 30, (1.2, -6.2, 2.7), (1.0, 1.0, 1.8))])
    label(cams, "SAVE DATA", 15, 42)
    label(cams, "SHRINKS", 43, 60, bad=True)
    label(cams, "SQUEEZED", 112, 151, bad=True)
    label(cams, "SMALLER FILE", 152, N, bad=True)


def shot_pixels():
    lab(0)
    g32 = grid((0, 1.0, 2.0), 32, 4.0, "px32", gap=0.12)
    g16 = grid((0, 1.0, 2.0), 16, 4.0, "px16", gap=0.08)
    g8 = grid((0, 1.0, 2.0), 8, 4.0, "px8", gap=0.05)
    vis(g32, 1, 132)
    vis(g16, 132, 151)
    vis(g8, 151, 999999)
    box((4.3, 0.05, 4.3), (0, 1.05, 2.0), mat("pxbk_w", "#05070A"))
    X = 200.0
    lab(X)
    box((2.6, 1.8, 1.0), (X, 1.4, 0.5), mat("copier_w", "#C9CED4", rough=0.4), bevel=0.08)
    box((2.0, 0.06, 0.08), (X, 0.45, 0.95), mat("copyl_w", "#9FE0FF", emit=6.0))
    for k, (n, z, f) in enumerate(((32, 3.9, 205), (16, 2.75, 222), (8, 1.6, 240))):
        S = empty((X + (k - 1) * 0.35, 0.6, z))
        box((1.15, 0.03, 1.0), (0, 0.02, 0), PAPER).parent = S
        grid((0, 0, 0), n, 0.95, "pc%d" % n, H=0.85).parent = S
        for o in S.children:
            pop_in(o, f, 6)
    cams = cuts([(1, (0.4, -6.2, 2.4), (0, 1.0, 1.9), 30, (0.2, -3.2, 2.2), (-0.3, 1.0, 1.95)),
                 (105, (0.3, -7.2, 2.3), (0, 1.0, 1.9), 30, (0.1, -7.0, 2.3), (0, 1.0, 1.9)),
                 (198, (X + 1.2, -5.0, 3.2), (X, 0.6, 2.6), 30, (X + 1.0, -4.6, 3.1), (X, 0.6, 2.6))])
    label(cams, "TINY DOTS", 49, 79)
    label(cams, "PIXELS", 80, 104)
    label(cams, "MERGED", 120, 168, bad=True)
    label(cams, "BIGGER DOTS", 169, 197, bad=True)
    label(cams, "PHOTOCOPY", 212, N, bad=True)


def shot_hd():
    lab(0)
    s = 2.0
    P = wa_phone((0, 0, 1.6), s=s)
    on(P, grid((0, -0.062 * s, -0.02 * s), 32, 0.66 * s, "hd32", H=1.1 * s))
    on(P, box((0.68 * s, 0.01 * s, 0.14 * s), (0, -0.06 * s, 0.63 * s), UIROW))
    hb0 = on(P, box((0.16 * s, 0.01 * s, 0.08 * s), (0.18 * s, -0.064 * s, 0.63 * s), HDOFF, bevel=0.02 * s))
    hb1 = on(P, box((0.16 * s, 0.01 * s, 0.08 * s), (0.18 * s, -0.065 * s, 0.63 * s), LGOOD, bevel=0.02 * s))
    vis(hb1, 34, 999999)
    vis(hb0, 1, 34)
    ui_text(P, s, "HD", 0.18, 0.615, 0.055, m=mat("hdtx_w", "#FFFFFF", emit=2.0)).location.y = -0.072 * s
    on(P, ball(0.07 * s, (0.26 * s, -0.064 * s, -0.66 * s), WAG, seg=16))
    finger((0.18 * s, -0.2, 1.6 + 0.63 * s), 33)
    X = 200.0
    lab(X)
    P2 = wa_phone((X, 0, 1.6), s=s)
    on(P2, box((0.68 * s, 0.01 * s, 0.14 * s), (0, -0.06 * s, 0.63 * s), UIROW))
    ui_text(P2, s, "Settings", -0.28, 0.61, 0.07, align="LEFT")
    rows = ["Account", "Chats", "Notifications", "Storage and data", "Help"]
    for k, r in enumerate(rows):
        z = 0.42 - k * 0.13
        rb = on(P2, box((0.62 * s, 0.01 * s, 0.11 * s), (0, -0.06 * s, z * s), UIROW, bevel=0.02 * s))
        ui_text(P2, s, r, -0.27, z - 0.02, 0.052, align="LEFT")
        if r.startswith("Storage"):
            hl = ui_text(P2, s, r, -0.27, z - 0.02, 0.052, m=LGOOD, align="LEFT")
            hl.location.y = -0.072 * s
            pop_in(hl, 175, 6)
    on(P2, box((0.62 * s, 0.01 * s, 0.4 * s), (0, -0.06 * s, -0.46 * s), mat("uipan_w", "#24313A", emit=0.7), bevel=0.03 * s))
    ui_text(P2, s, "Media upload quality", -0.27, -0.32, 0.045, m=UIG, align="LEFT")
    for k, (r, z) in enumerate((("Standard", -0.44), ("HD quality", -0.56))):
        ui_text(P2, s, r, -0.17, z - 0.02, 0.05, align="LEFT")
        on(P2, torus(0.03 * s, 0.006 * s, (-0.22 * s, -0.064 * s, z * s), UIG, rot=(math.radians(90), 0, 0)))
    d0 = on(P2, ball(0.02 * s, (-0.22 * s, -0.066 * s, -0.44 * s), UIW, seg=10))
    d1 = on(P2, ball(0.02 * s, (-0.22 * s, -0.066 * s, -0.56 * s), LGOOD, seg=10))
    vis(d0, 1, 140)
    vis(d1, 140, 999999)
    finger((X - 0.22 * s, -0.2, 1.6 - 0.56 * s), 139)
    cams = cuts([(1, (0.7, -5.2, 2.6), (0.15, 0, 2.3), 30, (0.6, -4.4, 2.7), (0.2, 0, 2.5)),
                 (93, (X + 0.4, -4.4, 1.9), (X, 0, 1.45), 30, (X + 0.3, -3.9, 1.6), (X, 0, 1.15))])
    label(cams, "TAP HD", 36, 92)
    label(cams, "HD QUALITY", 122, 174)
    label(cams, "SETTINGS", 175, N)


def doc_icon(loc, s=1.0):
    D = empty(loc)
    for o in (box((0.5 * s, 0.03 * s, 0.65 * s), (0, 0, 0), PAPER, bevel=0.02 * s),
              box((0.14 * s, 0.035 * s, 0.14 * s), (0.18 * s, -0.005 * s, 0.26 * s), mat("fold_w", "#C9CCD0", rough=0.6), rot=(0, math.radians(45), 0))):
        o.parent = D
    for k in range(4):
        box((0.3 * s, 0.035 * s, 0.03 * s), (-0.04 * s, -0.01 * s, 0.1 * s - k * 0.1 * s), UIG).parent = D
    return D


def shot_doc():
    lab(0)
    s = 2.0
    P = wa_phone((0, 0, 1.6), s=s)
    chat_screen(P, s, (32,), name="dc")
    on(P, box((0.62 * s, 0.01 * s, 0.42 * s), (0, -0.07 * s, -0.36 * s), mat("menu_w", "#24313A", emit=0.8), bevel=0.04 * s))
    icons = [("Document", DOCP), ("Camera", mat("ic1_w", "#E0407A", emit=1.6)), ("Gallery", mat("ic2_w", "#4A7AE0", emit=1.6)),
             ("Audio", mat("ic3_w", "#E07A2A", emit=1.6)), ("Location", mat("ic4_w", "#2AB070", emit=1.6)), ("Contact", mat("ic5_w", "#2A9AE0", emit=1.6))]
    for k, (nm, m) in enumerate(icons):
        x, z = -0.2 + (k % 3) * 0.2, -0.27 - (k // 3) * 0.19
        ic = on(P, cyl(0.06 * s, 0.01 * s, (x * s, -0.078 * s, z * s), m, rot=(math.radians(90), 0, 0), verts=24))
        t = ui_text(P, s, nm, x, z - 0.095, 0.03)
        t.location.y = -0.078 * s
        if k == 0:
            ring = on(P, torus(0.075 * s, 0.008 * s, (x * s, -0.08 * s, z * s), LGOOD, rot=(math.radians(90), 0, 0)))
            pop_in(ring, 38, 6)
    finger((-0.2 * s, -0.25, 1.6 - 0.27 * s), 40)
    X = 200.0
    lab(X)
    P2 = wa_phone((X, 0, 1.6), s=s)
    on(P2, box((0.68 * s, 0.01 * s, 0.16 * s), (0, -0.058 * s, 0.62 * s), WAG))
    ui_text(P2, s, "Friends 2027", -0.18, 0.585, 0.07, align="LEFT")
    bub = on(P2, box((0.56 * s, 0.01 * s, 0.22 * s), (0.04 * s, -0.06 * s, 0.3 * s), WABUB, bevel=0.03 * s))
    di = doc_icon((X - 0.12 * s, -0.14 * s, 1.6 + 0.3 * s), s=0.28 * s)
    tx = ui_text(P2, s, "IMG_2027.jpg", 0.12, 0.285, 0.045, m=mat("doctx_w", "#1A2A20", emit=0.3))
    for o in (bub, tx):
        pop_in(o, 66, 6)
    for o in di.children:
        pop_in(o, 66, 6)
    full = on(P2, grid((0, -0.07 * s, -0.25 * s), 32, 0.62 * s, "dfull", gap=0.03))
    pop_in(full, 98, 8)
    point_light((X, -3, 2.6), 40, color=(0.9, 0.9, 1.0), flicker=False)
    cams = cuts([(1, (0.5, -5.2, 0.9), (0.0, 0, 1.1), 30, (0.4, -4.6, 0.9), (0.0, 0, 1.1)),
                 (65, (X + 0.5, -5.8, 1.9), (X, 0, 1.45), 30, (X + 0.3, -5.2, 1.8), (X, 0, 1.4))])
    label(cams, "DOCUMENT", 40, 64)
    label(cams, "ORIGINAL", 101, N)


def shot_end():
    party(0, n0=0)
    man((-1.2, 2.0, 0.15), shirt=mat("nyshirt", "#2F8FE0", rough=0.6))
    man((1.2, 2.0, 0.15), shirt=mat("nyshirt2", "#E0402F", rough=0.6), mirror=True)
    cams = cuts([(1, (0, -4.2, 1.6), (0, 10, 5.5), 26, (0, -3.8, 1.7), (0, 10, 6))])
    label(cams, "HAPPY 2027", 2, 30)
    label(cams, "FOLLOW", 31, N)


# ================================================================ drift (why a PS5 controller moves on its own)
WIPER = mat("wiper_d", "#D8DDE2", rough=0.2, metal=1.0)
TRACKM = mat("track_d", "#1A1A1C", rough=0.55, noise=("#0E0E10", 60))
WORNM = mat("worn_d", "#7A7468", rough=0.9, noise=("#5A554C", 40))
DUSTM = mat("dust_d", "#A89A86", rough=1.0)
PANELM = mat("panel_d", "#0E1622", emit=0.5)
GRIDM = mat("gridm_d", "#3A5A7A", emit=1.2)
DOTG = mat("dotg_d", "#3FD46A", emit=4.0)
DOTR = mat("dotr_d", "#FF3A2A", emit=4.0)
TABLE = mat("table_d", "#6A4A32", rough=0.6, noise=("#58402C", 20))
SCALEW = mat("scalew_d", "#E8EAEC", rough=0.3)
STEEL = mat("steel_d", "#B8BEC6", rough=0.2, metal=0.95)
LCD = mat("lcd_d", "#0A1410", emit=0.3)
REDTX = mat("redtx_d", "#FF3A2A", emit=4.0)
CARDB = mat("cardb_d", "#B8895A", rough=0.85, noise=("#A07448", 20))
BARM = mat("bar_d", "#3A86FF", emit=3.0)
BARBG = mat("barbg_d", "#2A3240", emit=0.5)


def sensor_rig(X=0.0, worn=False):
    """Cut-open stick sensor: the stick tilts on pivot Q; a metal wiper arm hanging below it slides over a carbon strip."""
    box((4.2, 2.6, 0.25), (X, 0.4, -0.15), PCBM, bevel=0.03)
    for dx in (-1.6, 1.6):
        box((0.2, 1.6, 1.6), (X + dx, 0.6, 0.75), HOUS, bevel=0.04)
    cyl(0.12, 3.4, (X, 0.6, 1.4), STEEL, rot=(0, math.radians(90), 0), verts=16)
    pts = []
    for i in range(21):
        a = math.radians(-42 + 84 * i / 20)
        pts.append((X + 1.25 * math.sin(a), 0.0, 1.4 - 1.25 * math.cos(a)))
    curve_tube(pts, 0.09, TRACKM)
    for p in pts[::4]:
        box((0.05, 0.3, 0.05), (p[0], 0.2, p[2] - 0.12), TRACE)
    if worn:
        for k, (a, L) in enumerate(((-6, 0.35), (2, 0.5), (9, 0.3))):
            aa = math.radians(a)
            o = box((L * 0.5, 0.2, 0.05), (X + 1.27 * math.sin(aa), -0.02, 1.4 - 1.27 * math.cos(aa)), WORNM, rot=(0, -aa, 0))
    Q = empty((X, 0.0, 1.4))
    arm = box((0.12, 0.08, 1.2), (0, 0, -0.62), WIPER, bevel=0.03)
    tip = ball(0.12, (0, 0, -1.2), WIPER, seg=16)
    shaft = cyl(0.14, 1.6, (0, 0, 0.8), PADG, verts=20)
    cap = cyl(0.5, 0.22, (0, 0, 1.65), PADG, verts=40, bevel=0.06)
    rim = torus(0.45, 0.06, (0, 0, 1.77), PADB)
    hub = ball(0.22, (0, 0, 0), PADG, seg=20)
    for o in (arm, tip, shaft, cap, rim, hub):
        o.parent = Q
    return Q


def tilt(Q, pairs):
    for f, deg in pairs:
        key(Q, "rotation_euler", f, (0, math.radians(deg), 0))


def readout(loc, s=1.0):
    """Little position screen: crosshair and a dot. Returns the dot."""
    x, y, z = loc
    box((1.4 * s, 0.1 * s, 1.4 * s), (x, y, z), PANELM, bevel=0.05 * s)
    box((1.2 * s, 0.02 * s, 0.03 * s), (x, y - 0.06 * s, z), GRIDM)
    box((0.03 * s, 0.02 * s, 1.2 * s), (x, y - 0.06 * s, z), GRIDM)
    torus(0.25 * s, 0.012 * s, (x, y - 0.06 * s, z), GRIDM, rot=(math.radians(90), 0, 0))
    return ball(0.09 * s, (x, y - 0.09 * s, z), DOTG, seg=16)


def dot_follow(D, loc, s, pairs, k=-0.018):
    x, y, z = loc
    for f, deg in pairs:
        key(D, "location", f, (x + k * deg * s * -1, y - 0.09 * s, z))


def table_set(X=0.0):
    tv_room(X)
    box((6, 3.5, 0.2), (X, 0.5, 0.9), TABLE, bevel=0.04)
    for dx in (-2.7, 2.7):
        for dy in (-1.0, 2.0):
            box((0.2, 0.2, 0.9), (X + dx, dy, 0.45), TABLE)


def kitchen_scale(loc):
    x, y, z = loc
    box((2.4, 2.0, 0.35), (x, y, z + 0.18), SCALEW, bevel=0.12)
    cyl(1.0, 0.06, (x, y + 0.15, z + 0.4), STEEL, verts=48, bevel=0.02)
    box((0.9, 0.06, 0.28), (x, y - 1.0, z + 0.2), LCD, bevel=0.03)
    t = text3d("0.150 kg", (x, y - 1.04, z + 0.2), size=0.16, m=REDTX, rot=(math.radians(90), 0, 0), extrude=0.005)
    return t


def shot_hook():
    table_set(0)
    G, b = gamepad((0, 0.3, 1.32), s=0.6)
    G.rotation_euler = (0, 0, math.radians(8))
    LS = G.children[-1]
    GX = 200.0
    sky_day(1.0, top="#5AA8F0", bottom="#CFEAFF")
    game_world(GX)
    H = blob_hero((GX - 4, 0, 0))
    sp = 12.0 / (90 - 42)
    for f in range(42, 91, 4):
        key(H, "location", f, (GX - 4 + sp * (f - 42), 0, 0.0))
    key(H, "location", 95, (GX + 9.0, 0, -0.4))
    key(H, "location", 115, (GX + 9.4, 0, -8.0))
    MX = 400.0
    table_set(MX)
    G2, b2 = gamepad((MX, 0.3, 1.32), s=1.0)
    stick = [o for o in G2.children if o.type == "MESH" and abs(o.location.x + 0.45) < 0.01 and o.location.z > 0.4][0]
    for f in range(101, N, 6):
        stick.location.x = -0.45 + (0.02 if (f // 6) % 2 else 0.0)
        stick.keyframe_insert("location", frame=f)
    cams = cuts([(1, (1.3, -3.4, 2.7), (0, 0.3, 1.2), 30, (1.1, -3.0, 2.6), (0, 0.3, 1.2)),
                 (42, (GX - 3, -9, 2.6), (GX - 2.5, 0, 1.2), 30, (GX + 7, -9, 2.6), (GX + 8.5, 0, 0.2)),
                 (101, (MX - 0.2, -1.7, 2.5), (MX - 0.45, 0.0, 1.6), 30, (MX - 0.3, -1.5, 2.3), (MX - 0.45, 0.0, 1.6))])
    label(cams, "GTA 6", 9, 41)
    label(cams, "WALKING", 43, 100, bad=True)
    label(cams, "HANDS OFF", 101, 138, bad=True)
    label(cams, "STICK DRIFT", 148, N, bad=True)


TILT_IN = [(1, 0), (70, 0), (95, 28), (125, -28), (160, 18), (195, -10), (230, 0), (250, 0)]


def lab_bench(X=0.0):
    lab(X)
    box((10, 6, 0.3), (X, 1.0, -0.45), mat("bench_d", "#2A2E36", rough=0.5))


def shot_inside():
    lab_bench(0)
    Q = sensor_rig(0)
    tilt(Q, TILT_IN)
    D = readout((2.9, 0.4, 2.0), s=1.0)
    dot_follow(D, (2.9, 0.4, 2.0), 1.0, TILT_IN)
    cams = cuts([(1, (2.2, -6.0, 3.6), (0.3, 0.3, 1.6), 30, (1.8, -5.4, 3.4), (0.3, 0.3, 1.6)),
                 (70, (0.9, -2.3, 0.6), (0.0, 0.0, 0.2), 32, (0.6, -2.0, 0.6), (0.0, 0.0, 0.2)),
                 (134, (1.6, -7.2, 2.8), (1.2, 0.3, 1.6), 30, (1.4, -6.8, 2.7), (1.2, 0.3, 1.6))])
    label(cams, "SENSOR", 48, 69)
    label(cams, "CONTACT", 83, 117)
    label(cams, "STRIP", 118, 133)
    label(cams, "POSITION", 168, N)


def shot_wear():
    lab_bench(0)
    Q = sensor_rig(0, worn=True)
    tilt(Q, [(1, 0), (N, 0)])
    rnd = random.Random(5)
    for k in range(26):
        a = math.radians(rnd.uniform(-14, 14))
        r = rnd.uniform(1.12, 1.32)
        x, z = 1.3 * math.sin(a), 1.4 - r * math.cos(a)
        d = ball(rnd.uniform(0.025, 0.06), (x, -0.12, z + 1.5), DUSTM, seg=8)
        f0 = 60 + k
        key(d, "location", 1, (x, -0.12, z + 1.5))
        key(d, "location", f0, (x, -0.12, z + 1.5))
        key(d, "location", f0 + 14, (x, -0.12, z))
        vis(d, f0, 999999)
    D = readout((2.9, 0.4, 2.0), s=1.0)
    D.location = (2.9 + 0.22, 0.4 - 0.09, 2.0)
    for f in range(94, 170, 8):
        D.location.x = 2.9 + 0.2 + (0.04 if (f // 8) % 2 else 0)
        D.keyframe_insert("location", frame=f)
    D.data.materials[0] = DOTR
    SX = 200.0
    table_set(SX)
    kitchen_scale((SX, 0.3, 1.0))
    cams = cuts([(1, (0.9, -2.3, 0.6), (0.0, 0.0, 0.2), 32, (0.7, -2.0, 0.65), (0.0, 0.0, 0.2)),
                 (94, (1.6, -7.2, 2.8), (1.2, 0.3, 1.6), 30, (1.4, -6.8, 2.7), (1.2, 0.3, 1.6)),
                 (169, (SX + 1.2, -3.4, 2.4), (SX, 0.0, 1.2), 30, (SX + 1.0, -3.0, 2.2), (SX, -0.3, 1.2))])
    label(cams, "WORN", 34, 61, bad=True)
    label(cams, "DUST", 63, 93, bad=True)
    label(cams, "AT REST", 107, 145)
    label(cams, "STILL PUSHED", 146, 168, bad=True)
    label(cams, "EMPTY?", 236, N, bad=True)


def shot_reset():
    tv_set(0)
    C = box_console((1.6, 0.9, 1.3), s=0.8)
    led = [o for o in C.children if o.data.materials and o.data.materials[0].name == "led_h"]
    for o in led:
        vis(o, 1, 28)
    GX = 200.0
    table_set(GX)
    G, b = gamepad((GX, 0.3, 1.45), s=1.0)
    G.rotation_euler = (math.pi, 0, 0)
    hole = cyl(0.05, 0.05, (GX, 0.3, 1.71), mat("hole_d", "#030303"), verts=16)
    pin = empty((GX + 0.0, 0.3, 3.0))
    cyl(0.018, 1.0, (0, 0, 0.5), STEEL, verts=10).parent = pin
    ball(0.06, (0, 0, 1.0), mat("pinh_d", "#E03A3A", rough=0.3), seg=12).parent = pin
    key(pin, "location", 61, (GX + 0.6, 0.0, 3.0))
    key(pin, "location", 90, (GX, 0.3, 1.82))
    key(pin, "location", 97, (GX, 0.3, 1.66))
    key(pin, "location", 178, (GX, 0.3, 1.66))
    key(pin, "location", 190, (GX + 0.6, 0.0, 3.0))
    for k in range(5):
        t = text3d(str(k + 1), (GX - 0.45, -0.1, 2.2), size=0.5, m=LGOOD, rot=(math.radians(55), 0, math.radians(30)), extrude=0.03)
        vis(t, 100 + k * 16, 100 + k * 16 + 15 if k < 4 else 195)
    UX = 400.0
    tv_room(UX)
    box((5.6, 0.3, 3.3), (UX, 2.0, 2.6), PADB, bevel=0.06)
    box((5.3, 0.05, 3.0), (UX, 1.83, 2.6), mat("tvs_e", "#1C2433", emit=0.8))
    box((0.5, 0.5, 0.9), (UX, 2.2, 0.55), PADB)
    box((4.0, 0.03, 0.3), (UX, 1.79, 2.3), BARBG, bevel=0.1)
    B = empty((UX - 1.95, 1.77, 2.3))
    box((3.9, 0.03, 0.22), (1.95, 0, 0), BARM, bevel=0.08).parent = B
    key(B, "scale", 196, (0.02, 1, 1))
    key(B, "scale", 250, (1.0, 1, 1))
    text3d("UPDATING", (UX, 1.78, 3.0), size=0.42, m=UIW, rot=(math.radians(90), 0, 0), extrude=0.01)
    cams = cuts([(1, (3.8, -4.2, 2.0), (1.4, 0.9, 1.3), 30, (3.4, -3.8, 1.9), (1.4, 0.9, 1.3)),
                 (61, (GX + 1.6, -2.6, 3.4), (GX, 0.3, 1.8), 30, (GX + 1.3, -2.3, 3.2), (GX + 0.2, 0.3, 1.8)),
                 (195, (UX + 0.8, -5.5, 2.6), (UX, 1.8, 2.4), 30, (UX + 0.6, -5.0, 2.6), (UX, 1.8, 2.4))])
    label(cams, "PS5 OFF", 28, 60)
    label(cams, "RESET", 79, 161)
    label(cams, "5 SECONDS", 162, 194)
    label(cams, "UPDATE", 204, N)


def shot_zone():
    tv_room(0)
    box((5.6, 0.3, 3.3), (0, 2.0, 2.6), PADB, bevel=0.06)
    box((5.3, 0.05, 3.0), (0, 1.83, 2.6), mat("tvs_e", "#1C2433", emit=0.8))
    box((0.5, 0.5, 0.9), (0, 2.2, 0.55), PADB)
    for k, z in enumerate((3.6, 2.85)):
        box((4.6, 0.03, 0.42), (0, 1.79, z), mat("menu_e", "#3A4660", emit=0.8))
    box((4.6, 0.03, 0.6), (0, 1.79, 1.95), mat("menuh_e", "#4E6FA8", emit=1.2))
    t = text3d("DEAD ZONE", (-1.0, 1.75, 1.92), size=0.26, m=UIW, rot=(math.radians(90), 0, 0), extrude=0.01)
    box((1.8, 0.02, 0.08), (1.2, 1.76, 1.95), BARBG)
    kn = ball(0.13, (0.4, 1.72, 1.95), LGOOD, seg=16)
    key(kn, "location", 34, (0.4, 1.72, 1.95))
    key(kn, "location", 70, (1.5, 1.72, 1.95))
    fillb = empty((0.3, 1.755, 1.95))
    box((1.8, 0.02, 0.08), (0.9, 0, 0), LGOOD).parent = fillb
    key(fillb, "scale", 34, (0.06, 1, 1))
    key(fillb, "scale", 70, (0.67, 1, 1))
    RX = 200.0
    table_set(RX)
    bx = box((2.2, 1.6, 0.9), (RX, 0.5, 1.45), CARDB, bevel=0.03)
    for dx in (-0.55, 0.55):
        fl = box((1.1, 1.6, 0.04), (RX + dx, 0.5, 1.92), CARDB)
    G, b = gamepad((RX, 0.5, 2.9), s=0.5)
    key(G, "location", 112, (RX, 0.5, 2.9))
    key(G, "location", 140, (RX, 0.5, 1.75))
    w = empty((RX + 1.6, -0.2, 1.05))
    box((1.4, 0.12, 0.05), (0, 0, 0), STEEL, bevel=0.02).parent = w
    torus(0.15, 0.05, (0.75, 0, 0), STEEL, rot=(math.radians(90), 0, 0)).parent = w
    w.rotation_euler = (0, 0, math.radians(30))
    cams = cuts([(1, (0.8, -5.0, 2.3), (0, 1.8, 2.2), 30, (0.6, -4.5, 2.2), (0.2, 1.8, 2.1)),
                 (101, (RX + 1.8, -3.6, 3.4), (RX, 0.5, 1.8), 30, (RX + 1.5, -3.2, 3.2), (RX, 0.5, 1.7))])
    label(cams, "STILL DRIFTING", 6, 49, bad=True, size=0.36)
    label(cams, "DEAD ZONE", 50, 100)
    label(cams, "REPAIR", 148, N)


def shot_end():
    sky_day(1.0, top="#5AA8F0", bottom="#CFEAFF")
    game_world(0)
    H = blob_hero((-4, 0, 0))
    run_hero(H, 0, 1, 34, True, N)
    cams = cuts([(1, (2, -14, 3.5), (3, 0, 1.5), 30, (6, -13, 3.5), (8, 0, 1.0))])
    label(cams, "HAPPY GAMING", 2, 27)
    label(cams, "FOLLOW", 28, N)


# ================================================================ netdl (why a GTA 6 download takes forever on Wi-Fi)
WAVEM = mat("wave_n2", "#5AC8FF", emit=3.0, alpha=0.55)
WAVEM.shadow_method = "NONE"
DATAB = mat("datab_n2", "#5AC8FF", emit=5.0)
DATAG = mat("datag_n2", "#FFD24A", emit=5.0)
LANM = mat("lan_n2", "#2F6FD8", rough=0.4)
WALLH = mat("wallh_n2", "#D9D2C4", rough=0.85)
FLOORH = mat("floorh_n2", "#8A6A4A", rough=0.7, noise=("#76583A", 20))
BARON = mat("baron_n2", "#3FD46A", emit=3.0)
BAROFF = mat("baroff_n2", "#3A3F46", emit=0.4)
LEDO = mat("ledo_n2", "#FF9A2A", emit=6.0)
MOONM = mat("moon_n2", "#F4F0DC", emit=3.0)


def tv2(X, bar0=0.06, bar1=0.08, f0=1, f1=None, txt=None, txt_m=None, cab=True):
    """Living-room TV with a download bar on screen. Returns the bar-fill empty."""
    tv_room(X)
    if cab:
        box((7.0, 1.6, 0.9), (X, 1.0, 0.45), CAB, bevel=0.04)
    box((5.2, 0.25, 3.0), (X, 1.6, 3.0), PADB, bevel=0.05)
    box((5.0, 0.05, 2.8), (X, 1.45, 3.0), mat("tvs_e", "#1C2433", emit=0.8))
    box((3.8, 0.03, 0.3), (X, 1.41, 2.7), BARBG, bevel=0.1)
    B = empty((X - 1.85, 1.39, 2.7))
    box((3.7, 0.03, 0.22), (1.85, 0, 0), BARM, bevel=0.08).parent = B
    key(B, "scale", f0, (bar0, 1, 1))
    key(B, "scale", f1 or N, (bar1, 1, 1))
    if txt:
        text3d(txt, (X, 1.40, 3.45), size=0.42, m=txt_m or UIW, rot=(math.radians(90), 0, 0), extrude=0.01)
    return B


def wifi_waves(c, f0, f1, every=10, R=6.0, life=40, m=WAVEM):
    x, y, z = c
    f = f0
    while f < f1:
        t = torus(1.0, 0.035, (x, y, z), m)
        vis(t, f, f + life)
        key(t, "scale", f, (0.2, 0.2, 0.2), ease=False)
        key(t, "scale", f + life, (R, R, R * 0.4), ease=False)
        f += every


def bars_icon(loc, lit, s=1.0):
    x, y, z = loc
    for k in range(4):
        h = 0.15 * (k + 1) * s
        box((0.12 * s, 0.05 * s, h), (x - 0.27 * s + k * 0.18 * s, y, z + h / 2), BARON if k < lit else BAROFF, bevel=0.02 * s)


def house_cut(X=0.0):
    sky_day(0.6, top="#2A3550", bottom="#5A6A8A")
    box((16, 8, 0.2), (X, 0, -0.1), FLOORH)
    box((16, 0.3, 2.6), (X, 4.0, 1.3), WALLH)
    for dx in (-2.2, 2.2):
        box((0.3, 8, 2.6), (X + dx, 0, 1.3), WALLH, bevel=0.03)
    box((0.3, 8, 2.6), (X - 8.0, 0, 1.3), WALLH)
    box((0.3, 8, 2.6), (X + 8.0, 0, 1.3), WALLH)
    point_light((X, -3, 6), 600, color=(1.0, 0.95, 0.85), radius=2.0, flicker=False)


def shot_hook():
    B = tv2(0, 0.06, 0.075, txt="10 HRS LEFT", txt_m=REDTX)
    box_console((1.6 + 2.4, 0.9, 1.3), s=0.8)
    RX = 200.0
    tv_room(RX)
    box((3, 2, 1.0), (RX, 1.0, 0.5), CAB, bevel=0.04)
    router((RX, 0.6, 1.0))
    wifi_waves((RX, 0.6, 1.9), 150, N, every=9, R=3.0, life=30)
    cams = cuts([(1, (3.2, -6.5, 2.4), (0.8, 1.2, 2.2), 28, (2.8, -6.0, 2.4), (0.8, 1.2, 2.2)),
                 (53, (0.6, -3.4, 3.0), (0, 1.4, 2.9), 30, (0.4, -2.9, 3.0), (0, 1.4, 2.9)),
                 (151, (RX + 1.6, -3.0, 2.6), (RX, 0.6, 1.5), 30, (RX + 1.3, -2.6, 2.5), (RX, 0.6, 1.5))])
    label(cams, "GTA 6", 11, 52)
    label(cams, "10 HOURS", 54, 106, bad=True)
    label(cams, "NOT THE PS5", 107, 150)
    label(cams, "WI-FI", 161, N, bad=True)


def shot_walls():
    house_cut(0)
    box((1.2, 1.0, 0.8), (-5.2, 1.0, 0.4), CAB, bevel=0.03)
    router((-5.2, 0.8, 0.8))
    wifi_waves((-5.2, 0.8, 1.6), 1, N, every=10, R=4.0, life=40)
    box((3.0, 1.2, 0.6), (5.2, 2.6, 0.3), CAB, bevel=0.03)
    box_console((5.2, 2.6, 0.95), s=0.5)
    bars_icon((5.2, 2.0, 1.9), 1, s=1.4)
    for k in range(12):
        dz = (k % 4) * 0.15 - 0.2
        end = -2.4 if k < 7 else (2.0 if k < 10 else 4.6)
        pipe_flow((-4.6, 0.6, 1.5 + dz), (end, 0.6 + (k % 3) * 0.3, 1.5 + dz), 0.07, 1, DATAB, 60 + k * 2, 28 if end < 0 else (46 if end < 3 else 64), 30)
    VX = 200.0
    box((12, 16, 0.2), (VX, 0, -0.1), FLOORH)
    box((12, 0.3, 1.2), (VX, 0.0, 0.6), WALLH, bevel=0.03)
    box((12, 0.3, 2.6), (VX, 7.0, 1.3), WALLH)
    point_light((VX, -5, 6), 600, color=(1.0, 0.95, 0.85), radius=2.0, flicker=False)
    A = man((VX - 0.6, -2.6, 0.0), shirt=mat("vsh_n2", "#2F8FE0", rough=0.6))
    A.rotation_euler = (0, 0, math.radians(90))
    Bm = man((VX + 0.6, 3.2, 0.0), shirt=mat("vsh2_n2", "#E0402F", rough=0.6))
    Bm.rotation_euler = (0, 0, math.radians(-90))
    h1 = text3d("HELLO!", (VX + 0.5, -2.9, 2.4), size=0.6, m=UIW, rot=(math.radians(90), 0, 0), extrude=0.04)
    h2 = text3d("hello...", (VX + 1.4, 2.9, 2.2), size=0.32, m=mat("dimt_n2", "#B8C0C8", emit=1.2), rot=(math.radians(90), 0, 0), extrude=0.02)
    pop_in(h1, 168, 6)
    pop_in(h2, 190, 8)
    cams = cuts([(1, (-3.6, -4.6, 2.2), (-5.2, 0.8, 1.3), 30, (-3.9, -4.2, 2.2), (-5.2, 0.8, 1.3)),
                 (60, (0.0, -8.5, 7.5), (0.0, 1.0, 0.3), 22, (0.4, -8.0, 7.2), (0.3, 1.0, 0.3)),
                 (155, (VX + 3.0, -8.0, 4.2), (VX, 0.8, 1.4), 26, (VX + 2.6, -7.4, 4.0), (VX, 0.8, 1.4))])
    label(cams, "RADIO WAVES", 29, 59)
    label(cams, "WALLS", 70, 107, bad=True)
    label(cams, "WEAKER", 108, 154, bad=True)
    label(cams, "QUIETER", 191, N, bad=True)


def shot_share():
    tv_room(0)
    box((1.6, 1.2, 1.0), (0, 1.0, 0.5), CAB, bevel=0.03)
    router((0, 0.8, 1.0))
    devs = [(-3.0, 0.0, 2.2), (-2.0, -1.5, 1.0), (2.4, -1.2, 1.2), (3.2, 0.2, 2.4)]
    phone(devs[0], s=0.6)
    phone(devs[1], s=0.6, rot=(math.radians(-30), 0, 0))
    box((1.8, 0.1, 1.1), (devs[3][0], devs[3][1] + 0.2, devs[3][2]), PADB, bevel=0.04)
    box((1.7, 0.02, 1.0), (devs[3][0], devs[3][1] + 0.14, devs[3][2]), mat("tvs_e", "#1C2433", emit=0.8))
    box_console(devs[2], s=0.5)
    for k, d in enumerate(devs):
        pipe_flow((0, 0.6, 1.6), d, 0.06, 4, DATAB, 8 + k * 2, 30, 9)
    TX = 200.0
    lab(TX)
    cyl(0.12, 2.0, (TX - 0.8, 0.0, 4.2), TINP, rot=(0, math.radians(90), 0), verts=16)
    cyl(0.12, 0.5, (TX + 0.2, 0.0, 4.0), TINP, verts=16)
    box((0.3, 0.1, 0.1), (TX - 1.2, 0, 4.4), REDP, bevel=0.03)
    for k in range(4):
        x = TX - 1.8 + k * 1.2
        Bk = bucket(r=0.4, h=0.6, full=False)
        Bk.location = (x, 0.0, 0.0)
        pipe_flow((TX + 0.2, 0, 3.7), (x, 0, 0.6), 0.04, 6, WDROP, 100 + k, 16, 3)
    cams = cuts([(1, (0.4, -8.6, 3.8), (0, 0, 1.5), 24, (0.2, -8.0, 3.6), (0, 0, 1.5)),
                 (98, (TX + 0.8, -6.5, 2.8), (TX - 0.1, 0, 2.0), 30, (TX + 0.6, -6.0, 2.7), (TX - 0.1, 0, 2.0))])
    label(cams, "SHARED", 74, 97, bad=True)
    label(cams, "ONE TAP", 106, 133)
    label(cams, "MANY BUCKETS", 134, N, bad=True)


def shot_cable():
    B = tv2(0, 0.08, 0.95, f0=104, f1=200, txt="DOWNLOADING")
    C = box_console((4.0, 0.9, 1.3), s=0.8)
    box((1.4, 1.0, 0.6), (-4.6, 0.6, 0.3), CAB, bevel=0.03)
    router((-4.6, 0.6, 0.6))
    pts = [(-4.6, 0.2, 0.75), (-3.6, -0.6, 0.06), (0.0, -0.8, 0.06), (3.0, -0.4, 0.06), (4.0, 0.2, 1.1)]
    cab = curve_tube(pts, 0.06, LANM)
    for k in range(16):
        b = ball(0.05, pts[0], DATAG, seg=8)
        f = 40 + k * 3
        key(b, "scale", 1, (0, 0, 0))
        while f < N:
            key(b, "scale", f - 1, (0, 0, 0))
            for j, p in enumerate(pts):
                key(b, "location", f + j * 4, (p[0], p[1] - 0.02, p[2] + 0.05), ease=False)
                key(b, "scale", f + j * 4, (1, 1, 1))
            key(b, "scale", f + 17, (0, 0, 0))
            f += 48
    cams = cuts([(1, (0.0, -8.6, 3.4), (0.0, 0.0, 0.9), 22, (0.3, -8.0, 3.2), (0.0, 0.0, 0.9)),
                 (104, (0.6, -3.4, 3.0), (0, 1.4, 2.8), 30, (0.4, -3.0, 3.0), (0, 1.4, 2.8))])
    label(cams, "LAN CABLE", 31, 103)
    label(cams, "FASTER", 125, 149)
    label(cams, "NO WALL LOSS", 150, N)


def shot_rest():
    tv_room(0)
    box((5.6, 0.3, 3.3), (0, 2.0, 2.6), PADB, bevel=0.06)
    box((5.3, 0.05, 3.0), (0, 1.83, 2.6), mat("tvs_e", "#1C2433", emit=0.8))
    box((0.5, 0.5, 0.9), (0, 2.2, 0.55), PADB)
    rows = [("System", 3.6, 21), ("Power Saving", 2.95, 51), ("Stay Connected to the Internet", 2.3, 101)]
    for txt, z, f in rows:
        box((4.8, 0.03, 0.5), (0, 1.79, z), mat("menu_e", "#3A4660", emit=0.8))
        hl = box((4.8, 0.03, 0.5), (0, 1.78, z), mat("menuh_e", "#4E6FA8", emit=1.2))
        vis(hl, f, 999999)
        t = text3d(txt, (-2.25, 1.75, z - 0.08), size=0.24, m=UIW, rot=(math.radians(90), 0, 0), extrude=0.01)
        t.data.align_x = "LEFT"
    pon = box((0.7, 0.03, 0.32), (1.95, 1.74, 1.6), mat("pill_off", "#5A5F68", emit=0.6), bevel=0.12)
    pg = box((0.7, 0.03, 0.32), (1.95, 1.735, 1.6), mat("pill_on", "#FFD24A", emit=2.5), bevel=0.12)
    vis(pg, 112, 999999)
    kn = ball(0.13, (1.75, 1.7, 1.6), EYEW, seg=16)
    key(kn, "location", 110, (1.75, 1.7, 1.6))
    key(kn, "location", 116, (2.15, 1.7, 1.6))
    t = text3d("Rest Mode", (-2.25, 1.75, 1.52), size=0.24, m=UIG, rot=(math.radians(90), 0, 0), extrude=0.01)
    t.data.align_x = "LEFT"
    NX = 200.0
    sky_day(0.2, top="#05081A", bottom="#101830")
    box((40, 30, 0.2), (NX, 0, -0.1), mat("rug_e", "#5A4A42", rough=0.95, noise=("#4A3C35", 20)))
    box((40, 0.3, 20), (NX, 9, 8), mat("wallnt_n2", "#2A3040", rough=0.8))
    box((2.4, 0.1, 1.8), (NX - 3.5, 8.8, 4.5), mat("winn_n2", "#0A1030", emit=0.4))
    ball(0.35, (NX - 3.2, 8.7, 4.8), MOONM, seg=20)
    box((4, 1.6, 0.9), (NX, 1.0, 0.45), CAB, bevel=0.04)
    C = box_console((NX, 0.9, 1.3), s=0.8)
    box((0.08, 0.02, 0.03), (NX + 0.9, 0.08, 1.25), LEDO)
    point_light((NX + 0.9, -0.5, 1.4), 15, color=(1.0, 0.6, 0.2), flicker=False)
    box((2.6, 0.04, 0.24), (NX, 0.5, 2.6), BARBG, bevel=0.08)
    Bf = empty((NX - 1.25, 0.47, 2.6))
    box((2.5, 0.04, 0.17), (1.25, 0, 0), BARM, bevel=0.06).parent = Bf
    key(Bf, "scale", 154, (0.1, 1, 1))
    key(Bf, "scale", N, (1.0, 1, 1))
    for k in range(3):
        z = text3d("z", (NX + 2.0 + k * 0.4, 0.5, 2.6 + k * 0.45), size=0.25 + k * 0.1, m=UIW, rot=(math.radians(90), 0, 0), extrude=0.02)
        pop_in(z, 200 + k * 12, 8)
    cams = cuts([(1, (0.6, -5.0, 2.6), (0, 1.8, 2.5), 30, (0.4, -4.5, 2.6), (0.2, 1.8, 2.5)),
                 (154, (NX + 1.4, -4.6, 2.2), (NX, 0.9, 1.7), 30, (NX + 1.1, -4.2, 2.2), (NX, 0.9, 1.7))])
    label(cams, "POWER SAVING", 51, 109)
    label(cams, "STAY CONNECTED", 110, 153, size=0.36)
    label(cams, "REST MODE", 160, 235)
    label(cams, "WHILE YOU SLEEP", 236, N, size=0.34)


def shot_end():
    sky_day(1.0, top="#5AA8F0", bottom="#CFEAFF")
    game_world(0)
    H = blob_hero((-4, 0, 0))
    run_hero(H, 0, 1, 34, True, N)
    cams = cuts([(1, (2, -14, 3.5), (3, 0, 1.5), 30, (6, -13, 3.5), (8, 0, 1.0))])
    label(cams, "HAPPY GAMING", 2, 27)
    label(cams, "FOLLOW", 28, N)


# ================================================================ fwphoto (why iPhone fireworks photos come out blurry)
def fw_pic(u, v):
    if v < 0.16:
        h = 0.06 + 0.08 * ((int(u * 9) * 37) % 5) / 4
        if v < h:
            if ((int(u * 40) + int(v * 60)) % 7 == 0):
                return 2
            return 6
    for (cx, cy, c, R) in ((0.3, 0.72, 2, 0.22), (0.72, 0.6, 3, 0.2), (0.5, 0.36, 4, 0.16)):
        r = math.hypot(u - cx, v - cy)
        if r < 0.03:
            return 7
        if r < R:
            a = (math.atan2(v - cy, u - cx) / math.tau * 16) % 1.0
            if a < 0.3 and r > 0.05:
                return c
    return 0 if v > 0.45 else 1


def fw_blur(u, v):
    hit = None
    for k in range(9):
        t = k * 0.018
        p = fw_pic(u - t, v - t * 0.6)
        if p in (2, 3, 4, 7):
            hit = p
            break
    if hit is None:
        return fw_pic(u, v) if v < 0.16 else 1
    return {2: 9, 3: 13, 4: 11, 7: 10}[hit]


def gridf(fn, *a, **k):
    g = globals()
    old = g["pic"]
    g["pic"] = fn
    try:
        return grid(*a, **k)
    finally:
        g["pic"] = old


SUNY = mat("suny_f", "#FFD24A", emit=4.0)
RECR = mat("recr_f", "#FF2A2A", emit=4.0)
WASH = mat("wash_f", "#FFFFFF", emit=1.5, alpha=0.45)
WASH.shadow_method = "NONE"
BLADE = mat("blade_f", "#2A2C30", rough=0.4, metal=0.7)
RAYM = mat("ray_f", "#FFF2C0", emit=4.0, alpha=0.6)
RAYM.shadow_method = "NONE"


def fw_phone(loc, s, fn, name, rot=(0, 0, 0)):
    P = wa_phone(loc, s=s, rot=rot)
    g = on(P, gridf(fn, (0, -0.066 * s, -0.02 * s), 32, 0.66 * s, name, H=1.3 * s, gap=0.02))
    return P, g


def iris(loc, f_open, f_close=None, R=1.2):
    x, y, z = loc
    torus(R, 0.12, loc, LRING, rot=(math.radians(90), 0, 0))
    cyl(R + 0.15, 0.3, (x, y + 0.2, z), PADB, rot=(math.radians(90), 0, 0), verts=48)
    blades = []
    for k in range(7):
        a = k * math.tau / 7
        E = empty(loc)
        E.rotation_euler = (0, a, 0)
        bl = box((R * 1.1, 0.03, R * 0.7), (R * 0.35, -0.02 - k * 0.004, 0), BLADE, bevel=0.02)
        bl.parent = E
        key(E, "rotation_euler", 1, (0, a, 0))
        key(E, "rotation_euler", f_open, (0, a, 0))
        key(E, "rotation_euler", f_open + 14, (0, a - 0.9, 0))
        key(E, "location", f_open, (x, y, z))
        key(E, "location", f_open + 14, (x + R * 0.55 * math.cos(-a), y, z + R * 0.55 * math.sin(-a)))
        if f_close:
            key(E, "rotation_euler", f_close, (0, a - 0.9, 0))
            key(E, "rotation_euler", f_close + 10, (0, a, 0))
        blades.append(E)
    return blades


def shot_hook():
    party(0)
    selfie_man((0, 2.0, 0.15), mat("nyshirt", "#2F8FE0", rough=0.6))
    P0, g0 = fw_phone((0, 2.78, 1.62), 0.32, fw_blur, "hk0", rot=(math.radians(-8), 0, 0))
    PX = 200.0
    lab(PX)
    P, g = fw_phone((PX, 0, 1.6), 1.6, fw_blur, "hk1")
    cams = cuts([(1, (0.55, 1.0, 1.95), (0, 10, 2.9), 28, (0.5, 1.2, 1.95), (0, 10, 3.0)),
                 (64, (PX + 0.5, -4.6, 1.75), (PX, 0, 1.4), 30, (PX + 0.3, -4.0, 1.7), (PX, 0, 1.4)),
                 (138, (PX - 0.9, -2.6, 2.4), (PX, 0, 1.6), 30, (PX - 0.7, -2.3, 2.3), (PX, 0, 1.6))])
    label(cams, "NEW YEAR", 8, 45)
    label(cams, "AMAZING", 46, 63)
    label(cams, "BLURRY", 108, 137, bad=True)
    label(cams, "WHY?", 149, N, bad=True)


def shot_light():
    sky_day(0.15, top="#02040C", bottom="#0A1020")
    box((40, 30, 0.2), (0, 0, -0.1), mat("roofd_f", "#151619", rough=0.8))
    P = wa_phone((0, 0, 1.6), s=2.0, rot=(0, 0, math.pi), back=True)
    point_light((1.5, -3.0, 3.0), 30, color=(0.6, 0.7, 1.0), flicker=False)
    IX = 200.0
    lab(IX)
    iris((IX, 0, 2.0), 104)
    for k in range(9):
        a = k * math.tau / 9
        r = cyl(0.025, 4.0, (IX + 0.4 * math.cos(a), -2.0, 2.0 + 0.4 * math.sin(a)), RAYM, rot=(math.radians(90), 0, 0), verts=8)
        vis(r, 118 + k * 3, 999999)
    TX = 400.0
    lab(TX)
    cyl(0.12, 2.0, (TX - 0.8, 0.0, 4.2), TINP, rot=(0, math.radians(90), 0), verts=16)
    cyl(0.12, 0.5, (TX + 0.2, 0.0, 4.0), TINP, verts=16)
    Bk = bucket(r=0.7, h=1.0, full=False)
    Bk.location = (TX + 0.2, 0.0, 0.0)
    W = empty((TX + 0.2, 0.0, 0.12))
    cyl(0.68, 1.0, (0, 0, 0.5), WATERP, verts=24).parent = W
    key(W, "scale", 165, (1, 1, 0.05))
    key(W, "scale", N, (1, 1, 0.5))
    pipe_flow((TX + 0.2, 0, 3.7), (TX + 0.2, 0, 0.7), 0.06, 2, WDROP, 165, 22, 12)
    cams = cuts([(1, (-0.9, -3.8, 2.9), (-0.25, 0, 2.5), 30, (-0.8, -3.4, 2.8), (-0.25, 0, 2.5)),
                 (65, (IX + 0.8, -5.5, 2.4), (IX, 0, 2.0), 30, (IX + 0.5, -4.8, 2.3), (IX, 0, 2.0)),
                 (165, (TX + 1.2, -6.4, 2.8), (TX + 0.1, 0, 2.2), 30, (TX + 1.0, -6.0, 2.7), (TX + 0.1, 0, 2.1))])
    label(cams, "LOW LIGHT", 46, 64, bad=True)
    label(cams, "SHUTTER OPEN", 104, 164, size=0.38)
    label(cams, "SLOW DRIP", 200, N)


def shot_shake():
    lab(0)
    s = 2.0
    P = wa_phone((0, 0, 1.6), s=s)
    on(P, gridf(fw_pic, (0, -0.066 * s, -0.02 * s), 32, 0.66 * s, "sk0", H=1.3 * s, gap=0.02))
    rnd = random.Random(3)
    for f in range(1, N + 1, 3):
        key(P, "rotation_euler", f, (rnd.uniform(-0.04, 0.04), 0, rnd.uniform(-0.05, 0.05)))
        key(P, "location", f, (rnd.uniform(-0.05, 0.05), 0, 1.6 + rnd.uniform(-0.05, 0.05)))
    pts = []
    x, z = -0.15, 0.25
    for k in range(40):
        x += rnd.uniform(-0.02, 0.035)
        z += rnd.uniform(-0.03, 0.015)
        pts.append((x, z))
    for k, (x, z) in enumerate(pts):
        b = on(P, ball(0.035 * s, (x * s, -0.075 * s, z * s), SUNY, seg=8))
        pop_in(b, 88 + k * 2, 3)
    cams = cuts([(1, (0.9, -5.6, 2.2), (0, 0, 1.6), 30, (0.7, -5.0, 2.1), (0, 0, 1.6)),
                 (79, (0.1, -2.6, 2.3), (-0.05, 0, 2.0), 30, (0.1, -2.3, 2.2), (0.0, 0, 1.95))])
    label(cams, "HAND MOVES", 22, 78, bad=True)
    label(cams, "SPARK", 99, 129)
    label(cams, "STREAK", 130, N, bad=True)


def shot_steady():
    party(0, n0=0)
    P, g = fw_phone((0, 7.55, 1.75), 0.4, fw_pic, "st0")
    box((0.5, 0.5, 0.12), (0, 7.6, 1.05), PADB)
    SX = 200.0
    lab(SX)
    s = 2.0
    P2, g2 = fw_phone((SX, 0, 1.6), s, fw_pic, "st1")
    wash = on(P2, box((0.66 * s, 0.01 * s, 1.3 * s), (0, -0.072 * s, -0.02 * s), WASH))
    vis(wash, 1, 190)
    fx, fz = 0.1, 0.25
    for (sx, sz, dx, dz) in ((0.3, 0.015, 0, 0.15), (0.3, 0.015, 0, -0.15), (0.015, 0.3, 0.15, 0), (0.015, 0.3, -0.15, 0)):
        fb = on(P2, box((sx * s, 0.01 * s, sz * s), ((fx + dx) * s, -0.078 * s, (fz + dz) * s), SUNY))
        pop_in(fb, 100, 5)
    line = on(P2, box((0.01 * s, 0.01 * s, 0.4 * s), ((fx + 0.22) * s, -0.078 * s, fz * s), SUNY))
    pop_in(line, 104, 5)
    sun = on(P2, ball(0.03 * s, ((fx + 0.22) * s, -0.08 * s, (fz + 0.1) * s), SUNY, seg=12))
    pop_in(sun, 104, 5)
    key(sun, "location", 151, ((fx + 0.22) * s, -0.08 * s, (fz + 0.1) * s))
    key(sun, "location", 190, ((fx + 0.22) * s, -0.08 * s, (fz - 0.15) * s))
    finger((SX + fx * s, -0.25, 1.6 + fz * s), 98)
    cams = cuts([(1, (0.7, 5.6, 1.95), (0, 9, 2.2), 30, (0.6, 5.9, 1.95), (0, 9, 2.3)),
                 (84, (SX + 0.5, -5.2, 2.0), (SX, 0, 1.75), 30, (SX + 0.3, -4.6, 2.0), (SX, 0, 1.75))])
    label(cams, "REST IT", 7, 83)
    label(cams, "TAP", 85, 167)
    label(cams, "SUN ICON", 168, 229)
    label(cams, "SHARPER", 230, N)


def shot_video():
    lab(0)
    s = 2.0
    P, g = fw_phone((0, 0, 1.6), s, fw_pic, "vd0")
    rec = on(P, cyl(0.07 * s, 0.01 * s, (0, -0.078 * s, -0.55 * s), RECR, rot=(math.radians(90), 0, 0), verts=24))
    on(P, torus(0.09 * s, 0.01 * s, (0, -0.078 * s, -0.55 * s), UIW, rot=(math.radians(90), 0, 0)))
    pop_in(rec, 13, 6)
    FX = 200.0
    lab(FX)
    box((1.6, 0.05, 4.8), (FX, 0.05, 2.2), mat("film_f", "#0C0C0E", rough=0.5))
    for k in range(4):
        z = 3.8 - k * 1.1
        gridf(fw_blur if k != 1 else fw_pic, (FX, -0.01, z), 16, 1.2, "fs%d" % k, H=0.9, gap=0.03)
        for dx in (-0.72, 0.72):
            for j in range(3):
                box((0.08, 0.02, 0.1), (FX + dx, -0.01, z - 0.3 + j * 0.3), UIG)
    for (sx, sz, dx, dz) in ((1.36, 0.05, 0, 0.5), (1.36, 0.05, 0, -0.5), (0.05, 1.05, 0.66, 0), (0.05, 1.05, -0.66, 0)):
        b = box((sx, 0.04, sz), (FX + dx, -0.05, 2.7 + dz), SUNY)
        pop_in(b, 59, 6)
    cams = cuts([(1, (0.6, -5.2, 2.0), (0, 0, 1.6), 30, (0.4, -4.7, 2.0), (0, 0, 1.6)),
                 (46, (FX + 1.0, -6.4, 2.6), (FX, 0, 2.3), 30, (FX + 0.8, -6.0, 2.6), (FX, 0, 2.4))])
    label(cams, "VIDEO", 27, 45)
    label(cams, "BEST FRAME", 59, N)


def shot_end():
    party(0, n0=0)
    man((-1.2, 2.0, 0.15), shirt=mat("nyshirt", "#2F8FE0", rough=0.6))
    man((1.2, 2.0, 0.15), shirt=mat("nyshirt2", "#E0402F", rough=0.6), mirror=True)
    cams = cuts([(1, (0, -4.2, 1.6), (0, 10, 5.5), 26, (0, -3.8, 1.7), (0, 10, 6))])
    label(cams, "HAPPY 2027", 2, 30)
    label(cams, "FOLLOW", 31, N)


# ================================================================ nyebatt (why an iPhone dies on New Year's Eve)
SIGR = mat("sigr_b2", "#FF4A3A", emit=3.0, alpha=0.5)
SIGR.shadow_method = "NONE"
BRIGHTM = mat("bright_b2", "#FFFFFF", emit=9.0)
GLOWW = mat("gloww_b2", "#FFFFFF", emit=2.0, alpha=0.25)
GLOWW.shadow_method = "NONE"
DIMM = mat("dim_b2", "#000000", alpha=0.55)
DIMM.shadow_method = "NONE"
WINY = mat("winy_b2", "#FFD27A", emit=5.0)
HOUSEW = mat("housew_b2", "#3A3440", rough=0.8)
SHIRTS_C = [mat("crs%d_b2" % i, c, rough=0.6) for i, c in enumerate(("#2F8FE0", "#E0402F", "#3FB06A", "#E0A030", "#8A5AE0", "#E8E8E8"))]


def crowd(X, n=22, seed=0, y0=0.0, depth=8.0, w=10.0):
    rnd = random.Random(seed)
    for k in range(n):
        x, y = X + rnd.uniform(-w / 2, w / 2), y0 + rnd.uniform(0, depth)
        M = man((x, y, 0.15), shirt=SHIRTS_C[k % 6], arms_fwd=(k % 3 == 0))
        M.rotation_euler = (0, 0, math.radians(90 + rnd.uniform(-30, 30)))


def shot_hook():
    party(0)
    crowd(0, n=18, seed=1, y0=2.5, depth=5)
    selfie_man((0.4, 1.2, 0.15), SHIRTS_C[0])
    P0, F0, f0 = iphone((0.4, 1.98, 1.62), s=0.32, rot=(math.radians(-8), 0, 0), frac=0.08, fill=BATR, f_off=72)
    PX = 200.0
    lab(PX)
    P, F, fb = iphone((PX, 0, 1.6), s=1.6, frac=0.06, fill=BATR, f_off=72)
    cams = cuts([(1, (2.8, -3.0, 2.6), (0.0, 5.0, 2.2), 26, (2.5, -2.6, 2.5), (0.0, 5.0, 2.2)),
                 (70, (PX + 0.5, -4.6, 1.75), (PX, 0, 1.4), 30, (PX + 0.3, -4.0, 1.7), (PX, 0, 1.4)),
                 (112, (1.6, 3.6, 2.0), (0.4, 1.8, 1.55), 30, (1.4, 3.3, 1.95), (0.4, 1.8, 1.55))])
    label(cams, "NEW YEAR'S EVE", 14, 69, size=0.36)
    label(cams, "DEAD", 74, 111, bad=True)
    label(cams, "NOT JUST PHOTOS", 120, N, size=0.34)


def shot_signal():
    party(0)
    crowd(0, n=40, seed=2, y0=-2.0, depth=9, w=12)
    cell_tower((14, 40, 0), h=18)
    TX = 200.0
    lab(TX)
    P, F, fb = iphone((TX, 0, 1.6), s=1.2, frac=0.4, fill=BATG)
    bars_icon((TX + 1.2, -0.2, 2.6), 1, s=1.2)
    f, R = 77, 1.0
    while f < 189:
        t = torus(1.0, 0.03, (TX, 0.2, 1.6), SIGR, rot=(math.radians(90), 0, 0))
        vis(t, f, f + 26)
        key(t, "scale", f, (0.3, 0.3, 0.3), ease=False)
        key(t, "scale", f + 26, (R, R, R), ease=False)
        f += 9
        R = min(R + 0.25, 4.0)
    BX = 400.0
    lab(BX)
    P2, F2, fb2 = iphone((BX, 0, 1.6), s=1.6, frac=0.4, fill=BATR)
    fill_to(F2, 189, 236, 0.45, 0.08)
    cams = cuts([(1, (0, -9.0, 5.5), (2, 10, 3.0), 26, (0.5, -8.4, 5.2), (2.5, 10, 3.2)),
                 (77, (TX + 1.2, -7.5, 2.4), (TX + 0.3, 0, 1.9), 28, (TX + 1.0, -7.0, 2.4), (TX + 0.3, 0, 1.9)),
                 (189, (BX + 0.5, -4.6, 1.75), (BX, 0, 1.4), 30, (BX + 0.3, -4.0, 1.7), (BX, 0, 1.4))])
    label(cams, "PACKED CROWD", 10, 59)
    label(cams, "WEAK SIGNAL", 60, 76, bad=True)
    label(cams, "SEARCHING", 103, 142, bad=True)
    label(cams, "PUSHING HARDER", 143, 188, bad=True, size=0.36)
    label(cams, "BURNS BATTERY", 203, N, bad=True)


def lit_house(X, f_more):
    sky_day(0.15, top="#02040C", bottom="#0A1020")
    box((40, 30, 0.2), (X, 0, -0.1), mat("grass_b2", "#1A2418", rough=0.9))
    box((6, 4, 6), (X, 3, 3), HOUSEW, bevel=0.05)
    box((6.6, 4.6, 0.3), (X, 3, 6.15), mat("roof_b2", "#5A2E2A", rough=0.8), bevel=0.05)
    for k, (dx, z) in enumerate(((-1.8, 1.4), (0, 1.4), (1.8, 1.4), (-1.8, 3.2), (0, 3.2), (1.8, 3.2), (-1.8, 5.0), (0, 5.0), (1.8, 5.0))):
        w = box((1.0, 0.05, 1.0), (X + dx, 0.97, z), WINY)
        if k % 3 != 1:
            vis(w, f_more + k * 3, 999999)
    point_light((X, -2, 3), 120, color=(1.0, 0.8, 0.5), flicker=False)


def shot_screen():
    lab(0)
    P, F, fb = iphone((0, 0, 1.6), s=1.6, frac=0.4, fill=BATG)
    br = on(P, box((0.68 * 1.6, 0.01 * 1.6, 1.47 * 1.6), (0, -0.08 * 1.6, 0), BRIGHTM, bevel=0.05 * 1.6))
    point_light((0, -1.5, 1.6), 80, color=(1, 1, 1), flicker=False)
    HX = 200.0
    lit_house(HX, 90)
    cams = cuts([(1, (0.6, -4.8, 1.8), (0, 0, 1.5), 30, (0.4, -4.3, 1.7), (0, 0, 1.45)),
                 (68, (HX + 2.5, -12, 4.0), (HX, 3, 4.2), 30, (HX + 2.0, -11, 4.0), (HX, 3, 4.2))])
    label(cams, "BRIGHT", 5, 67, bad=True)
    label(cams, "ALL LIGHTS ON", 96, N, bad=True)


def shot_tips():
    lab(0)
    s = 1.8
    P, F, fb = iphone((0, 0, 1.6), s=s, frac=0.45, fill=BATG)
    W, H = 0.46 * s, 0.22 * s
    fy = box((W - 0.06 * s, 0.01 * s, H - 0.06 * s), ((W - 0.06 * s) / 2, -0.003, 0), BATY)
    fy.parent = F
    vis(fy, 22, 999999)
    on(P, box((0.06 * s, 0.01 * s, 0.6 * s), (0.25 * s, -0.064 * s, -0.4 * s), BARBG))
    B = empty((0.25 * s, -0.066 * s, -0.7 * s))
    B.parent = P
    box((0.06 * s, 0.01 * s, 0.6 * s), (0, 0, 0.3 * s), UIW).parent = B
    key(B, "scale", 51, (1, 1, 1))
    key(B, "scale", 80, (1, 1, 0.3))
    sun = on(P, ball(0.04 * s, (0.25 * s, -0.068 * s, -0.02 * s), SUNY, seg=12))
    dim = on(P, box((0.69 * s, 0.01 * s, 1.48 * s), (0, -0.075 * s, 0), DIMM))
    vis(dim, 80, 999999)
    for k in range(3):
        t = on(P, torus((0.06 + k * 0.05) * s, 0.01 * s, (-0.15 * s, -0.08 * s, -0.5 * s), mat("wifi_n", "#5AC8FF", emit=3.0), rot=(math.radians(90), 0, 0)))
        pop_in(t, 106 + k * 4, 5)
    cams = cuts([(1, (0.5, -4.6, 1.7), (0, 0, 1.4), 30, (0.3, -4.1, 1.65), (0, 0, 1.4))])
    label(cams, "LOW POWER MODE", 20, 50, size=0.36)
    label(cams, "BRIGHTNESS DOWN", 51, 105, size=0.34)
    label(cams, "USE WI-FI", 106, N)


def plane_icon(P, s, loc, m):
    x, z = loc
    parts = [box((0.05 * s, 0.01 * s, 0.26 * s), (x * s, -0.08 * s, z * s), m, bevel=0.01 * s),
             box((0.24 * s, 0.01 * s, 0.05 * s), (x * s, -0.08 * s, (z + 0.02) * s), m, bevel=0.01 * s),
             box((0.12 * s, 0.01 * s, 0.035 * s), (x * s, -0.08 * s, (z - 0.11) * s), m, bevel=0.01 * s)]
    for p in parts:
        p.parent = P
    return parts


def shot_plane():
    lab(0)
    s = 1.8
    P, F, fb = iphone((0, 0, 1.6), s=s, frac=0.3, fill=BATG)
    ns = ui_text(P, s, "No Service", 0, 0.45, 0.08, m=REDTX)
    vis(ns, 1, 63)
    off = plane_icon(P, s, (0, -0.4), UIG)
    onp = plane_icon(P, s, (0, -0.4), LGOOD)
    for o in onp:
        o.location.y -= 0.005 * s
        vis(o, 63, 999999)
    f = 1
    while f < 63:
        t = torus(1.0, 0.03, (0, 0.2, 1.6), SIGR, rot=(math.radians(90), 0, 0))
        vis(t, f, min(f + 26, 63))
        key(t, "scale", f, (0.3, 0.3, 0.3), ease=False)
        key(t, "scale", f + 26, (2.5, 2.5, 2.5), ease=False)
        f += 9
    cams = cuts([(1, (0.6, -6.0, 2.0), (0, 0, 1.6), 28, (0.4, -5.4, 1.9), (0, 0, 1.6)),
                 (63, (0.4, -4.4, 1.3), (0, 0, 1.0), 30, (0.3, -4.0, 1.3), (0, 0, 1.0))])
    label(cams, "NO SIGNAL", 17, 62, bad=True)
    label(cams, "AIRPLANE MODE", 63, N)


# ================================================================ stuck80 (why an iPhone stops charging at 80%)
CABLEM = mat("cable_s8", "#EDEDED", rough=0.5)
BALR = mat("balr_s8", "#E0402F", rough=0.35, spec=0.6)
PUMPM = mat("pump_s8", "#3A7FD0", rough=0.5, metal=0.3)
HOTM = mat("hot_s8", "#FF3A1A", emit=0.01, alpha=0.35)
HOTM.shadow_method = "NONE"
COOLM = mat("cool_s8", "#5AC8FF", emit=2.5, alpha=0.4)
COOLM.shadow_method = "NONE"
CASEK = mat("case_s8", "#2A2A30", rough=0.7)
WOOD8 = mat("wood_s8", "#7A5234", rough=0.7, noise=("#6A4428", 40))
NIGHTW = mat("nightw_s8", "#2A3348", rough=0.85)
MOONM = mat("moon_s8", "#F2EFD8", emit=3.0)
ROWM = mat("row_s8", "#2E3A4C", emit=0.6)


def cable(P, s):
    c = on(P, cyl(0.04 * s, 1.6 * s, (0, 0, -1.55 * s), CABLEM))
    on(P, box((0.12 * s, 0.07 * s, 0.18 * s), (0, 0, -0.82 * s), CABLEM, bevel=0.02 * s))
    return c


def pct(P, s, txt, f0=1, f1=999999, m=UIW):
    t = ui_text(P, s, txt, 0, 0.33, 0.16, m=m)
    vis(t, f0, f1)
    return t


def shot_hook():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.8, fill=BATG)
    cable(P, s)
    pct(P, s, "80%")
    sh = on(P, torus(0.55 * s, 0.03 * s, (0, -0.1 * s, 0.05 * s), LGOOD, rot=(math.radians(90), 0, 0)))
    key(sh, "scale", 121, (0.01, 0.01, 0.01))
    key(sh, "scale", 140, (1, 1, 1))
    cams = cuts([(1, (0.6, -5.2, 1.9), (0, 0, 1.7), 30, (0.4, -4.6, 1.85), (0, 0, 1.7)),
                 (84, (1.6, -3.6, 2.4), (0, 0, 1.8), 30, (1.3, -3.3, 2.3), (0, 0, 1.8)),
                 (121, (-0.6, -4.8, 1.6), (0, 0, 1.75), 30, (-0.4, -4.4, 1.6), (0, 0, 1.75))])
    label(cams, "STUCK AT 80%", 26, 83, bad=True)
    label(cams, "NOT BROKEN", 93, 128)
    label(cams, "PROTECTING", 129, N)


def shot_full():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.8, fill=BATR)
    cable(P, s)
    fill_to(F, 50, 71, 0.8, 1.0)
    pct(P, s, "100%", 71)
    pct(P, s, "80%", 1, 71)
    hot = ball(1.3, (0, 1.2, 1.75), HOTM, seg=24)
    heat_key(HOTM, [(1, 0.01), (71, 0.01), (100, 3.0)])
    BX = 200.0
    lab(BX)
    B = empty((BX, 0, 1.6))
    bl = ball(1.0, (0, 0, 0), BALR, seg=32, squash=1.15)
    bl.parent = B
    cyl(0.12, 0.3, (BX, 0, 0.45), BALR)
    cyl(0.18, 1.6, (BX + 1.6, 0, 0.8), PUMPM)
    cyl(0.03, 1.2, (BX + 0.8, 0, 0.3), CABLEM, rot=(0, math.radians(90), 0))
    key(B, "scale", 116, (0.6, 0.6, 0.6))
    key(B, "scale", 170, (1.25, 1.25, 1.25))
    for k in range(6):
        cr = box((0.5, 0.02, 0.03), (BX + (k - 2.5) * 0.25, -1.3, 1.6 + (k % 3 - 1) * 0.5), REDTX, rot=(0, (k - 2) * 0.5, 0))
        vis(cr, 150 + k * 3, 999999)
    cams = cuts([(1, (0.6, -5.2, 1.9), (0, 0, 1.7), 30, (0.4, -4.6, 1.85), (0, 0, 1.7)),
                 (62, (1.2, -4.0, 2.2), (0, 0, 1.8), 30, (1.0, -3.6, 2.1), (0, 0, 1.8)),
                 (116, (BX + 0.4, -6.0, 1.9), (BX, 0, 1.6), 30, (BX + 0.3, -5.4, 1.85), (BX, 0, 1.6))])
    label(cams, "WEARS OUT", 18, 61, bad=True)
    label(cams, "FULL FOR HOURS", 71, 115, bad=True, size=0.36)
    label(cams, "OVER-STRETCHED", 142, N, bad=True, size=0.36)


def bedroom(X):
    box((14, 14, 0.9), (X, 1.0, -0.45), WOOD8, bevel=0.02)
    box((16, 0.1, 10), (X, 6.0, 4.0), NIGHTW)
    box((2.0, 0.05, 1.6), (X - 2.2, 5.9, 4.0), mat("win_s8", "#0A1428", emit=0.5))
    ball(0.25, (X - 2.6, 5.85, 4.3), MOONM, seg=16)
    box((3.6, 5.0, 0.8), (X + 2.6, 2.4, 0.5), BLANKET, bevel=0.15)
    box((2.4, 1.0, 0.4), (X + 2.6, 4.4, 1.1), PILLOW, bevel=0.15)
    box((1.4, 1.2, 1.4), (X, 2.0, 0.7), WOOD8, bevel=0.05)
    clockface((X + 0.6, 5.9, 5.2), 1, 193, 3.0, R=0.7)
    point_light((X, 0, 4), 80, color=(0.6, 0.7, 1.0), flicker=False)


def shot_learn():
    X = 0.0
    bedroom(X)
    s = 0.5
    P, F, fb = iphone((X, 1.9, 1.82), s=s, rot=(math.radians(-8), 0, 0), frac=0.8, fill=BATG)
    CX = 200.0
    lab(CX)
    s2 = 1.7
    P2, F2, fb2 = iphone((CX, 0, 1.75), s=s2, frac=0.8, fill=BATG)
    cable(P2, s2)
    fill_to(F2, 123, 160, 0.8, 1.0)
    pct(P2, s2, "80%", 1, 140)
    pct(P2, s2, "100%", 140)
    al = ui_text(P2, s2, "7:00 ALARM", 0, -0.4, 0.09, m=LGOOD)
    vis(al, 164, 999999)
    cams = cuts([(1, (X + 1.4, -4.4, 2.8), (X + 0.4, 3, 2.2), 30, (X + 1.2, -4.0, 2.7), (X + 0.4, 3, 2.2)),
                 (75, (CX + 0.6, -5.2, 1.9), (CX, 0, 1.7), 30, (CX + 0.4, -4.6, 1.85), (CX, 0, 1.7)),
                 (123, (CX - 1.0, -4.0, 2.2), (CX, 0, 1.75), 30, (CX - 0.8, -3.7, 2.1), (CX, 0, 1.75))])
    label(cams, "LEARNS ROUTINE", 25, 80, size=0.36)
    label(cams, "HOLDS AT 80%", 81, 122)
    label(cams, "FILLS TO 100%", 123, 163)
    label(cams, "BEFORE ALARM", 164, N)


def shot_heat():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.8, fill=BATY)
    cable(P, s)
    ps = ui_text(P, s, "PAUSED", 0, 0.33, 0.12, m=REDTX)
    vis(ps, 15, 999999)
    hot = ball(1.3, (0, 1.2, 1.75), HOTM, seg=24)
    heat_key(HOTM, [(1, 0.01), (30, 0.01), (66, 3.5)])
    BX = 200.0
    bedroom(BX)
    P2, F2, fb2 = iphone((BX + 2.6, 4.0, 1.0), s=0.5, rot=(math.radians(-80), 0, 0), frac=0.8, fill=BATY)
    pl = box((1.6, 0.9, 0.35), (BX + 2.6, 3.95, 1.25), PILLOW, bevel=0.12)
    point_light((BX + 2.6, 3.9, 1.05), 40, color=(1, 0.2, 0.1), flicker=False)
    CX = 400.0
    lab(CX)
    P3, F3, fb3 = iphone((CX, 0, 1.75), s=1.4, frac=0.8, fill=BATY)
    case = box((0.75 * 1.4 + 0.3, 0.3, 1.55 * 1.4 + 0.3), (CX, 0.2, 1.75), CASEK, bevel=0.15)
    hot3 = ball(1.4, (CX, 1.3, 1.75), HOTM, seg=24)
    cams = cuts([(1, (0.6, -5.2, 1.9), (0, 0, 1.7), 30, (0.4, -4.6, 1.85), (0, 0, 1.7)),
                 (80, (BX + 4.2, -1.0, 3.2), (BX + 2.6, 3.9, 1.1), 30, (BX + 3.9, -0.6, 3.0), (BX + 2.6, 3.9, 1.1)),
                 (125, (CX + 0.8, -5.4, 2.1), (CX, 0, 1.7), 30, (CX + 0.5, -4.9, 2.0), (CX, 0, 1.7))])
    label(cams, "PAUSED", 15, 65, bad=True)
    label(cams, "TOO WARM", 66, 79, bad=True)
    label(cams, "UNDER PILLOW", 89, 124, bad=True)
    label(cams, "THICK CASE", 129, N, bad=True)


def shot_tips():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.8, fill=BATG)
    cable(P, s)
    cool = ball(1.3, (0, 1.2, 1.75), COOLM, seg=24)
    vis(cool, 22, 999999)
    SX = 200.0
    lab(SX)
    s2 = 1.8
    P2, F2, fb2 = iphone((SX, 0, 1.75), s=s2, frac=0.8, fill=BATG)
    ui_text(P2, s2, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    rows = []
    for k, (txt, f) in enumerate((("Battery", 114), ("Charging", 132))):
        z = 0.47 - k * 0.2
        r = on(P2, box((0.6 * s2, 0.01 * s2, 0.16 * s2), (0, -0.058 * s2, z * s2), ROWM, bevel=0.03 * s2))
        t = ui_text(P2, s2, txt, -0.25, z - 0.03, 0.07, align="LEFT")
        hl = on(P2, box((0.62 * s2, 0.01 * s2, 0.17 * s2), (0, -0.061 * s2, z * s2), LGOOD, bevel=0.03 * s2))
        vis(hl, f, f + 14)
        for o in (r, t):
            vis(o, f - 10, 999999)
    lim = ui_text(P2, s2, "Limit 80%", 0, -0.55, 0.08)
    vis(lim, 150, 165)
    l2 = ui_text(P2, s2, "Limit 100%", 0, -0.55, 0.08, m=LGOOD)
    vis(l2, 165, 999999)
    for (zz, ft) in ((0.47, 114), (0.27, 132), (-0.52, 165)):
        fg = finger((SX + 0.2, -0.2, 1.75 + zz * s2), ft)
        key(fg, "scale", ft - 9, (0.001, 0.001, 0.001), ease=False)
        key(fg, "scale", ft - 8, (1, 1, 1), ease=False)
        key(fg, "scale", ft + 10, (1, 1, 1), ease=False)
        key(fg, "scale", ft + 11, (0.001, 0.001, 0.001), ease=False)
        key(fg, "scale", 1, (0.001, 0.001, 0.001), ease=False)
    cams = cuts([(1, (0.6, -5.2, 1.9), (0, 0, 1.7), 30, (0.4, -4.6, 1.85), (0, 0, 1.7)),
                 (55, (SX + 0.4, -5.4, 1.9), (SX, 0, 1.75), 30, (SX + 0.3, -4.9, 1.85), (SX, 0, 1.75))])
    label(cams, "CHARGE COOL", 22, 54)
    label(cams, "NEED 100%?", 55, 94)
    label(cams, "SETTINGS", 95, 113)
    label(cams, "BATTERY", 114, 131)
    label(cams, "CHARGING", 132, 157)
    label(cams, "CHANGE LIMIT", 158, N)


def shot_end():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=1.0, fill=BATG)
    cable(P, s)
    pct(P, s, "100%")
    cams = cuts([(1, (0.5, -5.0, 1.9), (0, 0, 1.7), 30, (0.3, -4.5, 1.85), (0, 0, 1.7))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ bgmiheat (why BGMI lags when the phone gets hot)
GSKY = mat("gsky_b3", "#6FB6E8", emit=1.2)
GGRN = mat("ggrn_b3", "#4E9A3A", emit=1.0)
GTREE = mat("gtree_b3", "#2E6A2A", emit=0.8)
GRED = mat("gred_b3", "#E0402F", emit=1.5)
GWHT = mat("gwht_b3", "#FFFFFF", emit=3.0)
GGUN = mat("ggun_b3", "#2A2A30", emit=0.4)
HOTCH = mat("hotch_b3", "#FF5A1A", emit=0.01)
HOTG = mat("hotg_b3", "#FF3A1A", emit=0.01, alpha=0.35)
HOTG.shadow_method = "NONE"
HOTG2 = mat("hotg2_b3", "#FF3A1A", emit=0.01, alpha=0.35)
HOTG2.shadow_method = "NONE"
CARDM = mat("card_b3", "#3A4658", emit=0.8)
ROADM = mat("road_b3", "#5A5A60", rough=0.8)
SUNM = mat("sun_b3", "#FFD24A", emit=6.0)


def game_phone(loc, s=1.0, fps=((1, "60 FPS", True),), stutter=None, cable_from=None):
    """Landscape phone running an original low-poly shooter scene (no real game art)."""
    P = empty(loc)
    parts = [box((1.55 * s, 0.08 * s, 0.75 * s), (0, 0, 0), PHB, bevel=0.09 * s),
             box((1.47 * s, 0.02 * s, 0.68 * s), (0, -0.045 * s, 0), GSKY, bevel=0.05 * s),
             box((1.47 * s, 0.01 * s, 0.26 * s), (0, -0.058 * s, -0.2 * s), GGRN, bevel=0.02 * s)]
    for k, x in enumerate((-0.55, -0.35, 0.05, 0.45, 0.6)):
        parts.append(cyl(0.05 * s, 0.2 * s, (x * s, -0.066 * s, (-0.02 + (k % 2) * 0.03) * s), GTREE, r2=0.0, verts=8))
    parts.append(box((0.08 * s, 0.01 * s, 0.006 * s), (0, -0.07 * s, 0), GWHT))
    parts.append(box((0.006 * s, 0.01 * s, 0.08 * s), (0, -0.07 * s, 0), GWHT))
    parts.append(box((0.3 * s, 0.01 * s, 0.12 * s), (0.45 * s, -0.068 * s, -0.27 * s), GGUN, bevel=0.02 * s, rot=(0, math.radians(-20), 0)))
    for p in parts:
        p.parent = P
    T = empty((-0.3 * s, -0.07 * s, -0.08 * s))
    T.parent = P
    ball(0.045 * s, (0, 0, 0.06 * s), GRED, seg=12).parent = T
    box((0.06 * s, 0.01 * s, 0.09 * s), (0, 0, 0), GRED, bevel=0.01 * s).parent = T
    st = stutter or 999999
    f, x = 1, -0.3
    while f < 400:
        key(T, "location", f, (x * s, -0.07 * s, -0.08 * s))
        if f >= st:
            key(T, "location", f + 9, (x * s, -0.07 * s, -0.08 * s))
            f, x = f + 10, x + 0.05
        else:
            f, x = f + 10, x + 0.025
        if x > 0.4:
            x = -0.3
    fl = list(fps) + [(999999, "", True)]
    for (f0, txt, good), (f1, _, _) in zip(fl, fl[1:]):
        t = ui_text(P, s, txt, 0.64, 0.22, 0.1, m=LGOOD if good else REDTX, align="RIGHT")
        vis(t, f0, f1)
    C = None
    if cable_from is not None:
        C = empty((0.95 * s, 0, 0))
        C.parent = P
        cyl(0.035 * s, 1.4 * s, (0.75 * s, 0, 0), CABLEM, rot=(0, math.radians(90), 0)).parent = C
        box((0.18 * s, 0.07 * s, 0.11 * s), (0, 0, 0), CABLEM, bevel=0.02 * s).parent = C
    return P, C


def glow(loc, R, m, pairs):
    g = ball(R, (loc[0], R + 0.4, loc[2]), m, seg=24)
    heat_key(m, pairs)
    return g


def shot_hook():
    lab(0)
    P, C = game_phone((0, 0, 1.75), s=1.5, fps=((1, "60 FPS", True), (9, "19 FPS", False)), stutter=9)
    glow((0, 1.2, 1.75), 1.4, HOTG, [(1, 0.01), (127, 0.01), (155, 3.5)])
    cams = cuts([(1, (0.4, -3.9, 1.85), (0, 0, 1.72), 30, (0.25, -3.5, 1.8), (0, 0, 1.72)),
                 (78, (1.4, -3.4, 2.3), (0.2, 0, 1.75), 30, (1.2, -3.1, 2.2), (0.2, 0, 1.75)),
                 (127, (-0.5, -4.6, 1.6), (0, 0, 1.75), 30, (-0.3, -4.2, 1.6), (0, 0, 1.75))])
    label(cams, "LAGGING", 9, 77, bad=True)
    label(cams, "NOT INTERNET", 86, 126)
    label(cams, "OVERHEATING", 151, N, bad=True)


def thermo_bar(x, z0, h, m):
    box((0.5, 0.3, h + 0.2), (x, 0, z0 + h / 2), HOUS, bevel=0.04)
    F = empty((x, -0.12, z0))
    box((0.36, 0.1, h), (0, 0, h / 2), m).parent = F
    return F


def shot_chip():
    P, C = game_phone((0, 0, 1.75), s=1.5, fps=((1, "60 FPS", True),))
    lab(0)
    BX = 200.0
    lab(BX)
    box((3.0, 0.08, 1.6), (BX, 0.1, 1.75), PCBM, bevel=0.03)
    box((0.8, 0.12, 0.8), (BX - 0.5, 0, 1.75), CHIPH, bevel=0.03)
    box((0.6, 0.02, 0.6), (BX - 0.5, -0.065, 1.75), HOTCH)
    heat_key(HOTCH, [(37, 0.01), (86, 1.5), (119, 4.0), (161, 5.0), (220, 2.0)])
    for k in range(8):
        box((0.12, 0.05, 0.05), (BX - 0.95 + k * 0.13, -0.02, 1.3), COPPER)
        box((0.12, 0.05, 0.05), (BX - 0.95 + k * 0.13, -0.02, 2.2), COPPER)
    box((0.9, 0.1, 1.2), (BX + 0.9, 0.0, 1.75), mat("batb_b3", "#2A3A5A", rough=0.5), bevel=0.05)
    for k in range(7):
        w = box((0.05, 0.02, 0.35), (BX - 0.8 + k * 0.1, -0.3, 2.3), HOTG2)
        key(w, "location", 86 + k * 4, (BX - 0.8 + k * 0.1, -0.3, 2.2))
        key(w, "location", 116 + k * 4, (BX - 0.8 + k * 0.1, -0.3, 3.0))
        vis(w, 86 + k * 4, 118)
    heat_key(HOTG2, [(80, 3.0)])
    point_light((BX - 0.5, -0.8, 1.75), 0, color=(1, 0.35, 0.1), flicker=False)
    TX = 400.0
    lab(TX)
    T = thermo_bar(TX - 0.6, 0.4, 2.4, mat("tbar_b3", "#FF3A1A", emit=3.0))
    S = thermo_bar(TX + 0.6, 0.4, 2.4, mat("sbar_b3", "#FFD24A", emit=3.0))
    key(T, "scale", 119, (1, 1, 0.5))
    key(T, "scale", 155, (1, 1, 1.0))
    key(S, "scale", 119, (1, 1, 1.0))
    key(S, "scale", 161, (1, 1, 1.0))
    key(S, "scale", 195, (1, 1, 0.35))
    text3d("HEAT", (TX - 0.6, -0.3, 0.1), size=0.22, m=UIW)
    text3d("SPEED", (TX + 0.6, -0.3, 0.1), size=0.22, m=UIW)
    GX = 600.0
    lab(GX)
    P2, C2 = game_phone((GX, 0, 1.75), s=1.5, fps=((1, "60 FPS", True), (242, "21 FPS", False)), stutter=242)
    cams = cuts([(1, (0.4, -3.9, 1.85), (0, 0, 1.72), 30, (0.25, -3.5, 1.8), (0, 0, 1.72)),
                 (37, (BX - 0.2, -4.2, 2.0), (BX - 0.2, 0, 1.8), 30, (BX - 0.3, -3.7, 2.0), (BX - 0.3, 0, 1.8)),
                 (86, (BX - 1.4, -3.4, 2.4), (BX - 0.5, 0, 2.0), 30, (BX - 1.2, -3.1, 2.4), (BX - 0.5, 0, 2.0)),
                 (119, (TX + 0.3, -5.8, 2.0), (TX, 0, 1.7), 30, (TX + 0.2, -5.3, 1.95), (TX, 0, 1.7)),
                 (228, (GX + 0.4, -3.9, 1.85), (GX, 0, 1.72), 30, (GX + 0.25, -3.5, 1.8), (GX, 0, 1.72))])
    label(cams, "FLAT OUT", 37, 85, bad=True)
    label(cams, "HEATS UP", 86, 118, bad=True)
    label(cams, "TOO HOT", 125, 160, bad=True)
    label(cams, "SLOWS DOWN", 161, 227, bad=True)
    label(cams, "FRAMES DROP", 242, N, bad=True)


def shot_runner():
    sky_day(0.5, top="#3A78B8", bottom="#C8A870")
    box((200, 40, 0.2), (0, 10, -0.1), mat("sand_b3", "#A88850", rough=0.9))
    box((200, 3, 0.05), (0, 0, 0.02), ROADM)
    ball(3.0, (8, 60, 22), SUNM, seg=24)
    M = man((-8, 0, 0.05), lean=-10, shirt=SHIRTS_C[0], arms_fwd=True)
    xs = [(1, -8), (66, 2), (108, 4), (148, 5)]
    for f, x in xs:
        key(M, "location", f, (x, 0, 0.05), ease=False)
    for f in range(1, 148, 6):
        b = 0.12 if f < 66 else 0.03
        key(M, "location", f + 3, ((-8 + 10 * (f + 3 - 1) / 65) if f + 3 < 66 else (2 + 2 * (f + 3 - 66) / 42 if f + 3 < 108 else 4 + (f + 3 - 108) / 40), 0, 0.05 + b), ease=False)
    g = ball(0.9, (0, 1.2, 1.1), HOTG, seg=24)
    g.parent = M
    key(g, "scale", 65, (0.001, 0.001, 0.001), ease=False)
    key(g, "scale", 66, (1, 1, 1), ease=False)
    heat_key(HOTG, [(1, 0.01), (66, 0.01), (95, 3.0)])
    cams = cuts([(1, (-7.5, -7.5, 2.0), (-7.5, 0, 1.2), 64, (2.3, -7.5, 2.0), (2.3, 0, 1.2)),
                 (66, (3.6, -5.0, 1.7), (2.6, 0, 1.2), 30, (4.4, -4.6, 1.7), (3.6, 0, 1.2)),
                 (108, (6.5, -4.2, 1.5), (4.4, 0, 1.1), 40, (6.8, -4.0, 1.5), (4.9, 0, 1.1))])
    label(cams, "SPRINTING", 28, 65)
    label(cams, "OVERHEAT", 66, 107, bad=True)
    label(cams, "SLOWS TO WALK", 108, N, bad=True, size=0.36)


def shot_charge():
    lab(0)
    P, C = game_phone((0, 0, 1.75), s=1.5, fps=((1, "35 FPS", False),), stutter=1, cable_from=True)
    glow((0, 1.2, 1.75), 1.6, HOTG, [(1, 1.0), (21, 1.0), (62, 4.5)])
    CX = 200.0
    lab(CX)
    cell((CX, 0, 1.9))
    gl2 = glow((CX, 1.6, 1.9), 3.0, HOTG2, [(70, 2.0), (110, 4.0)])
    point_light((CX, -2.5, 1.9), 150, color=(1, 0.3, 0.1), flicker=False)
    cams = cuts([(1, (1.2, -4.4, 2.0), (0.3, 0, 1.75), 30, (1.0, -4.0, 1.95), (0.3, 0, 1.75)),
                 (75, (CX + 0.5, -10.0, 2.4), (CX, 0, 1.9), 30, (CX + 0.4, -9.2, 2.3), (CX, 0, 1.9))])
    label(cams, "FAST CHARGING", 21, 61, bad=True, size=0.36)
    label(cams, "MORE HEAT", 62, N, bad=True)


def shot_tips():
    lab(0)
    s = 1.5
    P, C = game_phone((0, 0, 1.75), s=s, fps=((1, "35 FPS", False),), stutter=1, cable_from=True)
    key(C, "location", 6, (0.95 * s, 0, 0))
    key(C, "location", 30, (2.6 * s, 0, 0))
    AX = 200.0
    lab(AX)
    P2, C2 = game_phone((AX, 0, 1.75), s=s, fps=((1, "45 FPS", True),))
    for k in range(3):
        cd = box((0.4 * s, 0.03 * s, 0.5 * s), (AX - 0.5 * s + k * 0.5 * s, -0.25, 1.75 + 0.05), CARDM, bevel=0.03 * s)
        key(cd, "location", 50 + k * 6, (AX - 0.5 * s + k * 0.5 * s, -0.25, 1.8))
        key(cd, "location", 62 + k * 6, (AX - 0.5 * s + k * 0.5 * s, -0.25, 4.5))
    SX = 400.0
    lab(SX)
    P3 = empty((SX, 0, 1.75))
    for o in (box((1.55 * s, 0.08 * s, 0.75 * s), (0, 0, 0), PHB, bevel=0.09 * s),
              box((1.47 * s, 0.02 * s, 0.68 * s), (0, -0.045 * s, 0), mat("setbg_b3", "#1E2836", emit=0.6), bevel=0.05 * s)):
        o.parent = P3
    ui_text(P3, s, "Graphics", -0.6, 0.18, 0.07, align="LEFT")
    hi = ui_text(P3, s, "Ultra HD", 0.6, 0.18, 0.07, m=REDTX, align="RIGHT")
    vis(hi, 1, 101)
    lo = ui_text(P3, s, "Smooth", 0.6, 0.18, 0.07, m=LGOOD, align="RIGHT")
    vis(lo, 101, 999999)
    ui_text(P3, s, "Frame rate", -0.6, -0.08, 0.07, align="LEFT")
    on(P3, box((1.2 * s, 0.01 * s, 0.04 * s), (0, -0.066 * s, -0.22 * s), BARBG))
    kn = on(P3, ball(0.05 * s, (0.45 * s, -0.07 * s, -0.22 * s), LGOOD, seg=12))
    key(kn, "location", 95, (0.45 * s, -0.07 * s, -0.22 * s))
    key(kn, "location", 115, (-0.1 * s, -0.07 * s, -0.22 * s))
    GX = 600.0
    lab(GX)
    P4, C4 = game_phone((GX, 0, 1.75), s=s, fps=((1, "60 FPS", True),))
    glow((GX, 1.2, 1.75), 1.4, COOLM, [(1, 2.5)])
    cams = cuts([(1, (1.2, -4.6, 2.0), (0.4, 0, 1.75), 30, (1.0, -4.2, 1.95), (0.4, 0, 1.75)),
                 (41, (AX + 0.4, -5.2, 2.4), (AX, 0, 2.2), 30, (AX + 0.3, -4.8, 2.4), (AX, 0, 2.2)),
                 (86, (SX + 0.4, -4.4, 1.9), (SX, 0, 1.75), 30, (SX + 0.3, -3.9, 1.85), (SX, 0, 1.75)),
                 (157, (GX + 0.4, -3.9, 1.85), (GX, 0, 1.72), 30, (GX + 0.25, -3.5, 1.8), (GX, 0, 1.72))])
    label(cams, "UNPLUG", 6, 40)
    label(cams, "CLOSE APPS", 41, 85)
    label(cams, "LOWER GRAPHICS", 86, 156, size=0.36)
    label(cams, "STAYS SMOOTH", 161, N)


def shot_end():
    lab(0)
    P, C = game_phone((0, 0, 1.75), s=1.5, fps=((1, "60 FPS", True),))
    cams = cuts([(1, (0.4, -3.9, 1.85), (0, 0, 1.72), 30, (0.25, -3.5, 1.8), (0, 0, 1.72))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ wastorage (WhatsApp fills your phone after New Year)
TOGG = mat("togg_w4", "#2FC060", emit=1.5)
TOGO = mat("togo_w4", "#5A646E", emit=0.8)
STRED = mat("stred_w4", "#FF3A2A", emit=2.5)
STGRN = mat("stgrn_w4", "#3FD46A", emit=2.5)
MBOX = mat("mbox_w4", "#2E5A9A", rough=0.4, metal=0.3)
FLYM = [mat("fly%d_w4" % i, c, rough=0.7) for i, c in enumerate(("#F2E6C8", "#F4B8B0", "#B8D8F4", "#D8F0B8", "#F4E08A"))]
CARDC = [mat("crd%d_w4" % i, c, emit=1.2) for i, c in enumerate(("#FFD24A", "#FF6A8A", "#5AC8FF", "#8AE06A", "#C08AFF"))]


def storage_bar(P, s, z, frac_pairs, f_green=None):
    on(P, box((0.56 * s, 0.01 * s, 0.05 * s), (0, -0.064 * s, z * s), BARBG))
    F = empty((-0.28 * s, -0.068 * s, z * s))
    F.parent = P
    r = box((0.56 * s, 0.01 * s, 0.05 * s), (0.28 * s, 0, 0), STRED)
    r.parent = F
    if f_green:
        g = box((0.561 * s, 0.011 * s, 0.051 * s), (0.28 * s, -0.001 * s, 0), STGRN)
        g.parent = F
        vis(g, f_green, 999999)
        vis(r, 1, f_green)
    for f, v in frac_pairs:
        key(F, "scale", f, (max(v, 0.001), 1, 1))
    return F


def toggle(P, s, x, z, f_off, f_on=1):
    on_ = on(P, box((0.14 * s, 0.01 * s, 0.07 * s), (x * s, -0.066 * s, z * s), TOGG, bevel=0.03 * s))
    of_ = on(P, box((0.14 * s, 0.01 * s, 0.07 * s), (x * s, -0.066 * s, z * s), TOGO, bevel=0.03 * s))
    vis(on_, f_on, f_off)
    vis(of_, f_off, 999999)
    kn = on(P, ball(0.03 * s, ((x + 0.035) * s, -0.072 * s, z * s), UIW, seg=12))
    vis(kn, f_on, 999999)
    key(kn, "location", f_off - 4, ((x + 0.035) * s, -0.072 * s, z * s))
    key(kn, "location", f_off + 2, ((x - 0.035) * s, -0.072 * s, z * s))


def row(P, s, txt, z, f_on=1, size=0.06):
    r = on(P, box((0.62 * s, 0.01 * s, 0.13 * s), (0, -0.06 * s, z * s), UIROW, bevel=0.03 * s))
    t = ui_text(P, s, txt, -0.28, z - 0.02, size, align="LEFT")
    vis(r, f_on, 999999)
    vis(t, f_on, 999999)
    return r


def shot_hook():
    lab(0)
    s = 1.7
    P = wa_phone((0, 0, 1.75), s=s)
    ui_text(P, s, "Storage", 0, 0.45, 0.1)
    storage_bar(P, s, 0.25, [(1, 0.7), (21, 1.0)])
    full = ui_text(P, s, "Storage full", 0, 0.05, 0.08, m=REDTX)
    vis(full, 21, 999999)
    ui_text(P, s, "WhatsApp  31 GB", 0, -0.2, 0.065, m=LGOOD)
    cams = cuts([(1, (0.5, -5.0, 1.9), (0, 0, 1.75), 30, (0.3, -4.5, 1.85), (0, 0, 1.75)),
                 (67, (1.2, -3.6, 2.4), (0, 0, 1.9), 30, (1.0, -3.3, 2.3), (0, 0, 1.9))])
    label(cams, "STORAGE FULL", 21, 66, bad=True)
    label(cams, "BLAME WHATSAPP", 67, N, size=0.36)


def falling_cards(X, f0, f1, every, z_top, z_bot, seed=0, w=1.4):
    rnd = random.Random(seed)
    f, k = f0, 0
    while f < f1:
        x = X + rnd.uniform(-w, w)
        c = photo_card((x, -0.6, z_top), s=0.5) if k % 2 == 0 else box((0.5, 0.03, 0.32), (x, -0.6, z_top), CARDC[k % 5], bevel=0.03)
        key(c, "location", f, (x, -0.6, z_top))
        key(c, "location", f + 30, (X + rnd.uniform(-0.2, 0.2), -0.6, z_bot))
        vis(c, f, f + 30)
        f += every
        k += 1


def shot_flood():
    lab(0)
    s = 1.7
    P = wa_phone((0, 0, 1.6), s=s)
    chat_screen(P, s, photo_n=(32,), name="fl")
    falling_cards(0, 11, 90, 5, 4.2, 1.8, seed=1)
    GX = 200.0
    lab(GX)
    P2 = wa_phone((GX, 0, 1.75), s=s)
    ui_text(P2, s, "Gallery", -0.28, 0.6, 0.08, align="LEFT")
    tiles = []
    for k in range(24):
        r, c = divmod(k, 4)
        m = CARDC[k % 5] if k % 3 else CARDC[0]
        t = on(P2, box((0.14 * s, 0.01 * s, 0.14 * s), ((-0.24 + c * 0.16) * s, -0.065 * s, (0.45 - r * 0.17) * s), m, bevel=0.01 * s))
        vis(t, 144 + k * 2, 999999)
        tiles.append(t)
    for k in range(0, 24, 3):
        r, c = divmod(k, 4)
        o = on(P2, box((0.16 * s, 0.008 * s, 0.16 * s), ((-0.24 + c * 0.16) * s, -0.06 * s, (0.45 - r * 0.17) * s), STRED, bevel=0.01 * s))
        vis(o, 214, 999999)
    DX = 400.0
    lab(DX)
    P3 = wa_phone((DX, 0, 1.75), s=s)
    storage_bar(P3, s, 0.45, [(1, 0.6), (330, 1.0)])
    for k in range(5):
        v = on(P3, box((0.5 * s, 0.01 * s, 0.12 * s), (0, -0.064 * s, (0.2 - k * 0.16) * s), CARDC[0], bevel=0.02 * s))
        ui_text(P3, s, "Happy New Year.mp4", 0, 0.18 - k * 0.16, 0.045, m=SCRB) if False else None
        vis(v, 255 + k * 12, 999999)
    cams = cuts([(1, (0.4, -6.2, 2.4), (0, 0, 2.4), 30, (0.3, -5.6, 2.3), (0, 0, 2.3)),
                 (91, (0.8, -4.6, 1.9), (0, 0, 1.6), 30, (0.6, -4.2, 1.85), (0, 0, 1.6)),
                 (144, (GX + 0.5, -5.0, 1.9), (GX, 0, 1.75), 30, (GX + 0.3, -4.5, 1.85), (GX, 0, 1.75)),
                 (201, (GX - 0.8, -4.0, 2.2), (GX, 0, 1.8), 30, (GX - 0.6, -3.7, 2.1), (GX, 0, 1.8)),
                 (250, (DX + 0.5, -5.0, 1.9), (DX, 0, 1.75), 30, (DX + 0.3, -4.5, 1.85), (DX, 0, 1.75))])
    label(cams, "EVERY GROUP", 11, 90)
    label(cams, "AUTO-DOWNLOAD", 105, 143, bad=True, size=0.36)
    label(cams, "SAVED TO GALLERY", 144, 213, bad=True, size=0.34)
    label(cams, "SAME VIDEO", 214, 287, bad=True)
    label(cams, "AGAIN AND AGAIN", 288, N, bad=True, size=0.36)


def shot_mailbox():
    sky_day(0.6, top="#3A6FA8", bottom="#B8C8D8")
    box((60, 40, 0.2), (0, 10, -0.1), mat("grass_w4", "#3E6A34", rough=0.9))
    cyl(0.08, 1.6, (0, 0.2, 0.8), mat("post_w4", "#6A4A2A", rough=0.8))
    box((0.9, 1.3, 0.7), (0, 0.2, 1.9), MBOX, bevel=0.08)
    cyl(0.45, 1.3, (0, 0.2, 2.25), MBOX, rot=(math.radians(90), 0, 0))
    box((0.8, 0.02, 0.6), (0, -0.46, 1.9), mat("mbin_w4", "#0E1A2A", rough=0.9))
    rnd = random.Random(4)
    for k in range(40):
        f = 22 + k * 2
        x = rnd.uniform(-0.3, 0.3)
        z = 1.75 + (k // 8) * 0.12
        fl = box((0.4, 0.02, 0.28), (x, -0.45 - (k % 8) * 0.02, z), FLYM[k % 5])
        fl.rotation_euler = (rnd.uniform(-0.3, 0.3), 0, rnd.uniform(-0.3, 0.3))
        key(fl, "location", f, (x, -1.4, 3.4))
        key(fl, "location", f + 10, (x * 1.5, -0.6 - (k % 8) * 0.05, 1.7 + (k // 8) * 0.18 if k < 24 else 0.1 + (k % 6) * 0.02))
        vis(fl, f, 999999)
    cams = cuts([(1, (1.8, -5.0, 2.4), (0, 0, 1.8), 30, (1.5, -4.5, 2.3), (0, 0, 1.8)),
                 (54, (-1.0, -3.4, 1.4), (0, 0, 1.4), 30, (-0.8, -3.1, 1.4), (0, 0, 1.4))])
    label(cams, "MAILBOX", 22, 53)
    label(cams, "KEEPS EVERYTHING", 54, N, bad=True, size=0.36)


def shot_tips():
    s = 1.8
    lab(0)
    P = wa_phone((0, 0, 1.75), s=s)
    ui_text(P, s, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    row(P, s, "Storage and data", 0.38, 47)
    hl = on(P, box((0.64 * s, 0.01 * s, 0.14 * s), (0, -0.058 * s, 0.38 * s), LGOOD, bevel=0.03 * s))
    vis(hl, 57, 70)
    row(P, s, "Auto-download", 0.15, 93)
    toggle(P, s, 0.22, 0.15, 103, f_on=93)
    row(P, s, "Chats", -0.1, 153)
    row(P, s, "Media visibility", -0.33, 180)
    toggle(P, s, 0.22, -0.33, 190, f_on=180)
    MX = 200.0
    lab(MX)
    P2 = wa_phone((MX, 0, 1.75), s=s)
    ui_text(P2, s, "Manage storage", -0.28, 0.6, 0.08, align="LEFT")
    storage_bar(P2, s, 0.42, [(1, 1.0), (300, 1.0), (345, 0.45)], f_green=300)
    row(P2, s, "Forwarded many times", 0.15, 1, size=0.055)
    sz = ui_text(P2, s, "6.4 GB", -0.28, 0.01, 0.06, m=REDTX, align="LEFT")
    vis(sz, 1, 300)
    for k in range(6):
        t = on(P2, box((0.14 * s, 0.01 * s, 0.14 * s), ((-0.24 + (k % 4) * 0.16) * s, -0.065 * s, (-0.16 - (k // 4) * 0.17) * s), CARDC[k % 5], bevel=0.01 * s))
        key(t, "scale", 296, (1, 1, 1))
        key(t, "scale", 306, (0.001, 0.001, 0.001))
    fg = finger((MX + 0.2, -0.2, 1.75 + 0.15 * s), 286)
    key(fg, "scale", 312, (1, 1, 1), ease=False)
    key(fg, "scale", 313, (0.001, 0.001, 0.001), ease=False)
    cams = cuts([(1, (0.4, -5.0, 2.6), (0, 0, 2.4), 30, (0.3, -4.6, 2.55), (0, 0, 2.4)),
                 (93, (0.6, -4.4, 2.1), (0, 0, 2.0), 30, (0.4, -4.0, 2.05), (0, 0, 2.0)),
                 (153, (-0.5, -4.8, 1.75), (0, 0, 1.95), 30, (-0.3, -4.4, 1.75), (0, 0, 1.95)),
                 (236, (MX + 0.5, -5.0, 1.9), (MX, 0, 1.75), 30, (MX + 0.3, -4.5, 1.85), (MX, 0, 1.75))])
    label(cams, "SETTINGS", 20, 56)
    label(cams, "STORAGE AND DATA", 57, 92, size=0.34)
    label(cams, "AUTO-DOWNLOAD OFF", 102, 152, size=0.32)
    label(cams, "CHATS", 163, 188)
    label(cams, "MEDIA VISIBILITY", 189, 235, size=0.34)
    label(cams, "MANAGE STORAGE", 254, 300, size=0.36)
    label(cams, "SPACE BACK", 301, N)


def shot_end():
    party(0, n0=0)
    man((-1.2, 2.0, 0.15), shirt=mat("nyshirt_w4", "#2F8FE0", rough=0.6))
    man((1.2, 2.0, 0.15), shirt=mat("nyshirt2_w4", "#E0402F", rough=0.6), mirror=True)
    cams = cuts([(1, (0, -4.2, 1.6), (0, 10, 5.5), 26, (0, -3.8, 1.7), (0, 10, 6))])
    label(cams, "HAPPY 2027", 2, 30)
    label(cams, "FOLLOW", 31, N)


# ================================================================ igblur (why Instagram makes your Reels blurry)
IGA = mat("iga_i5", "#E1306C", emit=1.6)
POSTM = mat("poster_i5", "#F2E6C8", rough=0.7)
ENVM = mat("env_i5", "#D8C8A0", rough=0.8)
CREASE = mat("crease_i5", "#8A7A5A", rough=0.8)


def reel_phone(loc, s, n, name, f_on=1, f_off=999999):
    P = wa_phone(loc, s=s)
    g = on(P, grid((0, -0.068 * s, -0.02 * s), n, 0.64 * s, name, H=1.36 * s))
    key(g, "scale", 1, (0.001, 0.001, 0.001), ease=False)
    key(g, "scale", f_on, (1, 1, 1), ease=False)
    key(g, "scale", f_off, (0.001, 0.001, 0.001), ease=False)
    return P, g


def shot_hook():
    lab(0)
    s = 1.7
    P, g = reel_phone((0, 0, 1.75), s, 40, "h40")
    BX = 200.0
    lab(BX)
    P2, g2 = reel_phone((BX, 0, 1.75), s, 8, "h8")
    on(P2, box((0.66 * s, 0.01 * s, 0.1 * s), (0, -0.075 * s, 0.6 * s), IGA, bevel=0.02 * s))
    ui_text(P2, s, "Reels", -0.28, 0.585, 0.07, align="LEFT")
    cams = cuts([(1, (0.4, -4.8, 1.85), (0, 0, 1.75), 30, (0.25, -4.3, 1.8), (0, 0, 1.75)),
                 (62, (BX + 0.4, -4.8, 1.85), (BX, 0, 1.75), 30, (BX + 0.25, -4.3, 1.8), (BX, 0, 1.75))])
    label(cams, "SHARP", 26, 61)
    label(cams, "BLURRY", 69, N, bad=True)


def shot_why():
    lab(0)
    s = 1.7
    P, g = reel_phone((0, 0, 1.75), s, 40, "w40")
    bars_icon((1.2, -0.2, 2.6), 4, s=1.0)
    WX = 200.0
    lab(WX)
    P2, g2 = reel_phone((WX, 0, 1.75), s, 40, "w40b")
    bars_icon((WX + 1.2, -0.2, 2.6), 1, s=1.0)
    SX = 400.0
    lab(SX)
    gA = grid((SX, -0.2, 1.9), 40, 2.0, "wA", H=2.8)
    gB = grid((SX, -0.2, 1.9), 8, 2.0, "wB", H=2.8)
    for o, a, b in ((gA, 1, 200), (gB, 200, 999999)):
        key(o, "scale", 1, (0.001, 0.001, 0.001), ease=False)
        key(o, "scale", a, (1, 1, 1), ease=False)
        key(o, "scale", b, (0.001, 0.001, 0.001), ease=False)
    for k in range(2):
        w = box((0.2, 0.3, 3.2), (SX + (-1.4 if k == 0 else 1.4), -0.3, 1.9), HOUS, bevel=0.05)
        key(w, "location", 170, (SX + (-1.4 if k == 0 else 1.4), -0.3, 1.9))
        key(w, "location", 200, (SX + (-1.05 if k == 0 else 1.05), -0.3, 1.9))
    cams = cuts([(1, (0.5, -5.6, 2.1), (0.3, 0, 1.9), 30, (0.35, -5.0, 2.05), (0.3, 0, 1.9)),
                 (121, (WX + 0.5, -5.6, 2.1), (WX + 0.3, 0, 1.9), 30, (WX + 0.35, -5.0, 2.05), (WX + 0.3, 0, 1.9)),
                 (165, (SX + 0.4, -6.0, 2.0), (SX, 0, 1.9), 30, (SX + 0.3, -5.4, 2.0), (SX, 0, 1.9)),
                 (256, (SX - 0.3, -3.2, 2.2), (SX, 0, 2.0), 30, (SX - 0.2, -2.9, 2.2), (SX, 0, 2.0))])
    label(cams, "AUTO QUALITY", 27, 120, size=0.38)
    label(cams, "WEAK NETWORK", 131, 164, bad=True, size=0.38)
    label(cams, "SQUEEZED", 170, 255, bad=True)
    label(cams, "DETAIL LOST", 280, N, bad=True)


def shot_poster():
    lab(0)
    Pp = empty((0, 0, 1.8))
    box((2.0, 0.03, 2.8), (0, 0, 0), POSTM, bevel=0.01).parent = Pp
    gp = grid((0, -0.03, 1.8), 24, 1.8, "pp", H=2.6)
    gp.parent = Pp
    gp.location = (0, -0.03, 0)
    key(Pp, "scale", 16, (1, 1, 1))
    key(Pp, "scale", 60, (0.35, 1, 0.3))
    key(Pp, "location", 60, (0, 0, 1.8))
    key(Pp, "location", 90, (0, 0.2, 1.2))
    env = box((1.1, 0.1, 0.8), (0, 0.3, 1.2), ENVM, bevel=0.02)
    vis(env, 60, 97)
    EX = 200.0
    lab(EX)
    box((2.0, 0.03, 2.8), (EX, 0, 1.8), POSTM, bevel=0.01)
    grid((EX, -0.03, 1.8), 24, 1.8, "pp2", H=2.6)
    for k, (z, r) in enumerate(((1.2, 0.0), (2.4, 0.0), (1.8, 90.0))):
        c = box((2.0 if r == 0 else 2.8, 0.02, 0.04), (EX, -0.05, z), CREASE, rot=(0, math.radians(r), 0))
        pop_in(c, 119 + k * 4, 5)
    cams = cuts([(1, (0.6, -6.0, 2.2), (0, 0, 1.8), 30, (0.4, -5.4, 2.1), (0, 0, 1.7)),
                 (97, (EX + 0.5, -6.0, 2.1), (EX, 0, 1.8), 30, (EX + 0.3, -5.5, 2.05), (EX, 0, 1.8))])
    label(cams, "POSTER", 31, 74)
    label(cams, "ENVELOPE", 75, 118)
    label(cams, "CREASED", 125, N, bad=True)


def toggle_on(P, s, x, z, f_on_sw, f_show=1):
    of_ = on(P, box((0.14 * s, 0.01 * s, 0.07 * s), (x * s, -0.066 * s, z * s), TOGO, bevel=0.03 * s))
    on_ = on(P, box((0.14 * s, 0.01 * s, 0.07 * s), (x * s, -0.066 * s, z * s), TOGG, bevel=0.03 * s))
    vis(of_, f_show, f_on_sw)
    vis(on_, f_on_sw, 999999)
    kn = on(P, ball(0.03 * s, ((x - 0.035) * s, -0.072 * s, z * s), UIW, seg=12))
    vis(kn, f_show, 999999)
    key(kn, "location", f_on_sw - 4, ((x - 0.035) * s, -0.072 * s, z * s))
    key(kn, "location", f_on_sw + 2, ((x + 0.035) * s, -0.072 * s, z * s))


def shot_tips():
    s = 1.8
    lab(0)
    P = wa_phone((0, 0, 1.75), s=s)
    ui_text(P, s, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    row(P, s, "Settings and privacy", 0.38, 24, size=0.055)
    row(P, s, "Data usage and", 0.15, 77, size=0.055)
    vis(ui_text(P, s, "media quality", -0.28, 0.08, 0.055, align="LEFT"), 77, 999999)
    row(P, s, "Upload at highest", -0.14, 158, size=0.055)
    vis(ui_text(P, s, "quality", -0.28, -0.21, 0.055, align="LEFT"), 158, 999999)
    toggle_on(P, s, 0.22, -0.14, 190, f_show=158)
    WX = 200.0
    lab(WX)
    router((WX - 0.9, 0, 0.4))
    wifi_waves((WX - 0.9, 0, 1.0), 216, 280, every=8, R=4.0, life=30)
    P2, g2 = reel_phone((WX + 0.6, 0, 1.75), 1.4, 40, "t40")
    cams = cuts([(1, (0.4, -5.0, 2.4), (0, 0, 2.25), 30, (0.3, -4.6, 2.35), (0, 0, 2.25)),
                 (67, (0.5, -4.6, 2.0), (0, 0, 1.95), 30, (0.35, -4.2, 1.95), (0, 0, 1.95)),
                 (143, (-0.4, -4.8, 1.75), (0, 0, 1.95), 30, (-0.3, -4.4, 1.75), (0, 0, 1.95)),
                 (216, (WX + 0.3, -6.2, 2.0), (WX, 0, 1.7), 30, (WX + 0.2, -5.6, 1.95), (WX, 0, 1.7))])
    label(cams, "SETTINGS", 24, 66)
    label(cams, "DATA USAGE", 77, 142)
    label(cams, "HIGHEST QUALITY", 177, 215, size=0.36)
    label(cams, "GOOD WI-FI", 239, N)


def shot_end():
    lab(0)
    s = 1.7
    P, g = reel_phone((0, 0, 1.75), s, 40, "e40")
    cams = cuts([(1, (0.4, -4.8, 1.85), (0, 0, 1.75), 30, (0.25, -4.3, 1.8), (0, 0, 1.75))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ padbatt (why the PS5 controller battery dies fast)
LBAR = mat("lbar_p6", "#3A8CFF", emit=4.0)
LBAROFF = mat("lbaroff_p6", "#101418", rough=0.4)
MOTM = mat("mot_p6", "#8A9098", rough=0.3, metal=0.9)
WTM = mat("wt_p6", "#D8A040", rough=0.3, metal=0.8)
PANM = mat("pan_p6", "#0E1A34", emit=0.5)
PROWM = mat("prow_p6", "#1C2C4E", emit=0.6)
PSEL = mat("psel_p6", "#2E5FBF", emit=1.2)
DIALM = mat("dial_p6", "#1A1C22", rough=0.4)
CARB = mat("carb_p6", "#C8302A", rough=0.35, metal=0.4)


def batt3d(loc, s, pairs, m=BATG):
    x, y, z = loc
    W, H, t = 1.2 * s, 0.55 * s, 0.06 * s
    for (sx, sz, dx, dz) in ((W, t, 0, H / 2), (W, t, 0, -H / 2), (t, H, -W / 2, 0), (t, H, W / 2, 0)):
        box((sx, 0.12 * s, sz), (x + dx, y, z + dz), UIW, bevel=0.01 * s)
    box((0.08 * s, 0.12 * s, 0.22 * s), (x + W / 2 + 0.07 * s, y, z), UIW, bevel=0.01 * s)
    F = empty((x - W / 2 + 0.08 * s, y, z))
    box((W - 0.16 * s, 0.1 * s, H - 0.16 * s), ((W - 0.16 * s) / 2, 0, 0), m).parent = F
    for f, v in pairs:
        key(F, "scale", f, (max(v, 0.001), 1, 1))
    return F


def pad_light(G, s, f_off=None):
    on_ = box((1.2 * s, 0.05 * s, 0.05 * s), (0, -0.78 * s, 0.2 * s), LBAR)
    on_.parent = G
    if f_off:
        vis(on_, 1, f_off)
    return on_


def shake(o, base, f0, f1, amp=0.03, every=2):
    f, k = f0, 0
    while f < f1:
        d = amp if k % 2 == 0 else -amp
        key(o, "location", f, (base[0] + d, base[1], base[2] + d * 0.5), ease=False)
        f += every
        k += 1
    key(o, "location", f1, base, ease=False)


def shot_hook():
    lab(0)
    G, b = gamepad((0, 0, 1.3), s=0.75)
    pad_light(G, 0.75, f_off=32)
    batt3d((0, 0.6, 2.35), 0.9, [(1, 0.12), (32, 0.001)], m=BATR)
    cams = cuts([(1, (0.9, -4.6, 3.0), (0, 0.2, 1.75), 30, (0.7, -4.2, 2.9), (0, 0.2, 1.75)),
                 (63, (-1.0, -3.6, 2.4), (0, 0.2, 1.7), 30, (-0.8, -3.3, 2.4), (0, 0.2, 1.7))])
    label(cams, "DIED", 32, 62, bad=True)
    label(cams, "AGAIN", 63, N, bad=True)


def rumble_motor(X, f0, f1):
    cyl(0.5, 1.4, (X, 0, 1.8), MOTM, rot=(0, math.radians(90), 0), verts=32, bevel=0.03)
    cyl(0.08, 0.6, (X + 0.95, 0, 1.8), MOTM, rot=(0, math.radians(90), 0), verts=16)
    W = empty((X + 1.15, 0, 1.8))
    wt = cyl(0.45, 0.3, (0, 0, 0.22), WTM, rot=(0, math.radians(90), 0), verts=3)
    wt.parent = W
    spin(W, 0, 30, f0, f1)
    box((1.0, 0.6, 0.15), (X, 0, 1.15), PCBM, bevel=0.02)
    return W


def shot_motor():
    lab(0)
    rumble_motor(-0.4, 1, 208)
    for k in range(6):
        w = torus(0.9 + k * 0.15, 0.015, (0.75, 0, 1.8), WAVEM, rot=(0, math.radians(90), 0))
        vis(w, 10 + k * 3, 125)
    TX = 200.0
    lab(TX)
    box((0.35, 0.9, 1.4), (TX - 0.3, 0.1, 1.9), PADB, bevel=0.1)
    L = empty((TX + 0.1, 0, 2.3))
    box((0.3, 0.7, 1.3), (0, 0, -0.6), PADG, bevel=0.08).parent = L
    for f in range(126, 208, 20):
        key(L, "rotation_euler", f, (0, math.radians(-25), 0))
        key(L, "rotation_euler", f + 10, (0, math.radians(0), 0))
    Gr = empty((TX + 0.5, 0, 2.5))
    for k in range(8):
        a = k * math.tau / 8
        box((0.08, 0.2, 0.18), (0.32 * math.cos(a), 0, 0.32 * math.sin(a)), MOTM, rot=(0, -a, 0)).parent = Gr
    cyl(0.3, 0.2, (0, 0, 0), MOTM, rot=(math.radians(90), 0, 0), verts=24).parent = Gr
    spin(Gr, 1, 6, 126, 208)
    GX = 400.0
    lab(GX)
    G, b = gamepad((GX, 0, 1.3), s=0.75)
    pad_light(G, 0.75)
    shake(G, (GX, 0, 1.3), 208, 340, amp=0.025)
    batt3d((GX, 0.6, 2.35), 0.9, [(1, 0.85), (233, 0.85), (320, 0.1)], m=BATY)
    cams = cuts([(1, (1.6, -4.2, 2.4), (0.2, 0, 1.8), 30, (1.3, -3.8, 2.3), (0.2, 0, 1.8)),
                 (79, (1.9, -2.2, 2.0), (1.0, 0, 1.8), 30, (1.7, -2.0, 2.0), (1.0, 0, 1.8)),
                 (113, (TX + 1.2, -4.0, 2.4), (TX, 0, 2.0), 30, (TX + 1.0, -3.6, 2.3), (TX, 0, 2.0)),
                 (208, (GX + 0.9, -4.6, 3.0), (GX, 0.2, 1.75), 30, (GX + 0.7, -4.2, 2.9), (GX, 0.2, 1.75))])
    label(cams, "RUMBLE", 10, 49)
    label(cams, "MOTORS", 50, 78)
    label(cams, "SPINNING WEIGHT", 79, 125, size=0.36)
    label(cams, "TRIGGER MOTORS", 126, 207, size=0.36)
    label(cams, "NONSTOP", 259, 291, bad=True)
    label(cams, "EATS BATTERY", 292, N, bad=True)


def shot_ac():
    sky_day(0.7, top="#3A78B8", bottom="#D8C8A8")
    box((400, 60, 0.2), (0, 10, -0.1), mat("grass_p6", "#5A7A3A", rough=0.9))
    box((400, 4, 0.05), (0, 0, 0.02), ROADM)
    C = car((-6, 0, 0.05), CARB, s=1.3)
    key(C, "location", 1, (-6, 0, 0.05), ease=False)
    key(C, "location", 68, (6, 0, 0.05), ease=False)
    for k in range(5):
        p = ball(0.12, (-6.3, 0.2, 1.0), COOLM, seg=10)
        p.parent = C
        p.location = (-1.2 - k * 0.3, 0, 0.9 + (k % 2) * 0.1)
        vis(p, 41 + k * 3, 68)
    DX = 200.0
    lab(DX)
    cyl(1.2, 0.2, (DX, 0, 1.8), DIALM, rot=(math.radians(90), 0, 0), verts=48)
    torus(1.2, 0.05, (DX, -0.1, 1.8), MIXG, rot=(math.radians(90), 0, 0))
    text3d("F", (DX + 0.75, -0.15, 2.3), size=0.3, m=UIW)
    text3d("E", (DX - 0.75, -0.15, 2.3), size=0.3, m=REDTX)
    Nd = empty((DX, -0.16, 1.8))
    box((0.06, 0.03, 1.0), (0, 0, 0.45), REDTX).parent = Nd
    key(Nd, "rotation_euler", 68, (0, math.radians(50), 0))
    key(Nd, "rotation_euler", 140, (0, math.radians(-55), 0))
    cams = cuts([(1, (-6, -12.0, 3.0), (-6, 0, 1.0), 66, (5, -12.0, 3.0), (5, 0, 1.0)),
                 (68, (DX + 0.3, -4.6, 2.0), (DX, 0, 1.9), 30, (DX + 0.2, -4.2, 2.0), (DX, 0, 1.9))])
    label(cams, "AC ON FULL", 41, 94, bad=True)
    label(cams, "TANK EMPTIES", 115, N, bad=True)


def panel(X, s=1.0):
    box((3.4, 0.12, 2.0), (X, 0.1, 2.0), PHB, bevel=0.05)
    box((3.2, 0.05, 1.8), (X, 0.02, 2.0), PANM)


def prow(X, txt, z, f_on, sel_f=None, size=0.13):
    r = box((2.9, 0.03, 0.26), (X, -0.02, z), PROWM, bevel=0.03)
    t = text3d(txt, (X - 1.35, -0.06, z - 0.05), size=size, m=UIW)
    t.data.align_x = "LEFT"
    vis(r, f_on, 999999)
    vis(t, f_on, 999999)
    if sel_f:
        h = box((2.92, 0.02, 0.28), (X, -0.01, z), PSEL, bevel=0.03)
        vis(h, sel_f, sel_f + 20)
    return r


def slider(X, z, f_on, f0, f1, a=0.9, b=-0.2):
    bar = box((1.2, 0.02, 0.05), (X + 0.6, -0.06, z), BARBG)
    kn = ball(0.08, (X + 0.6 + a, -0.09, z), UIW, seg=12)
    key(kn, "location", f0, (X + a, -0.09, z))
    key(kn, "location", f1, (X + b, -0.09, z))
    vis(bar, f_on, 999999)
    vis(kn, f_on, 999999)


def shot_tips():
    lab(0)
    panel(0)
    t = text3d("Settings", (-1.45, -0.06, 2.65), size=0.16, m=UIW)
    t.data.align_x = "LEFT"
    prow(0, "Accessories", 2.3, 9, sel_f=31)
    prow(0, "Controller (General)", 2.0, 56, sel_f=56)
    prow(0, "Vibration Intensity", 1.7, 98, size=0.11)
    slider(0.2, 1.62, 98, 115, 135)
    prow(0, "Trigger Effect Intensity", 1.4, 131, size=0.11)
    slider(0.2, 1.32, 131, 150, 170)
    prow(0, "Brightness of Indicators", 1.1, 185, size=0.11)
    slider(0.2, 1.02, 185, 192, 212)
    PX = 200.0
    lab(PX)
    panel(PX)
    t2 = text3d("Power Saving", (PX - 1.45, -0.06, 2.65), size=0.16, m=UIW)
    t2.data.align_x = "LEFT"
    prow(PX, "Controllers turn off", 2.2, 244, sel_f=272, size=0.12)
    v1 = text3d("Don't turn off", (PX + 1.3, -0.08, 2.15), size=0.11, m=REDTX)
    v1.data.align_x = "RIGHT"
    vis(v1, 244, 309)
    v2 = text3d("After 10 minutes", (PX + 1.3, -0.08, 2.15), size=0.11, m=LGOOD)
    v2.data.align_x = "RIGHT"
    vis(v2, 309, 999999)
    G, b = gamepad((PX, -0.6, 0.9), s=0.5)
    pad_light(G, 0.5, f_off=333)
    cams = cuts([(1, (0.3, -5.4, 2.3), (0, 0, 2.1), 30, (0.2, -5.0, 2.25), (0, 0, 2.1)),
                 (98, (0.4, -5.6, 1.8), (0.1, 0, 1.6), 30, (0.3, -5.2, 1.75), (0.1, 0, 1.6)),
                 (230, (PX + 0.3, -5.6, 2.0), (PX, 0, 1.75), 30, (PX + 0.2, -5.2, 1.95), (PX, 0, 1.75))])
    label(cams, "ACCESSORIES", 31, 55)
    label(cams, "CONTROLLER", 56, 97)
    label(cams, "VIBRATION LOW", 115, 137)
    label(cams, "TRIGGERS LOW", 138, 191)
    label(cams, "DIM LIGHTS", 192, 229)
    label(cams, "POWER SAVING", 244, 308)
    label(cams, "AUTO TURN OFF", 309, N)


def shot_end():
    lab(0)
    G, b = gamepad((0, 0, 1.3), s=0.75)
    pad_light(G, 0.75)
    batt3d((0, 0.6, 2.35), 0.9, [(1, 1.0)], m=BATG)
    cams = cuts([(1, (0.9, -4.6, 3.0), (0, 0.2, 1.75), 30, (0.7, -4.2, 2.9), (0, 0.2, 1.75))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ fastchg (why Samsung fast charging goes slow)
CHGW = mat("chgw_f7", "#EDEDED", rough=0.4)
PULSEG = mat("pulseg_f7", "#FFD24A", emit=5.0)
PULSER = mat("pulser_f7", "#FF3A2A", emit=4.0)
LINTM = mat("lint_f7", "#9A9488", rough=1.0)
PORTK = mat("portk_f7", "#0A0A0C", rough=0.5)


def charger(loc, txt, m_txt=UIW):
    x, y, z = loc
    box((0.8, 0.6, 0.9), (x, y, z), CHGW, bevel=0.08)
    for dx in (-0.15, 0.15):
        box((0.05, 0.2, 0.25), (x + dx, y, z - 0.55), MOTM)
    t = text3d(txt, (x, y - 0.31, z - 0.08), size=0.22, m=m_txt)
    return t


def wire(p, q, r, m):
    (x0, y0, z0), (x1, y1, z1) = p, q
    L = math.hypot(x1 - x0, z1 - z0)
    a = math.atan2(z1 - z0, x1 - x0)
    return cyl(r, L, ((x0 + x1) / 2, y0, (z0 + z1) / 2), m, rot=(0, math.radians(90) - a, 0), verts=16)


def pulses(p, q, f0, f1, every, travel, m, r=0.07):
    (x0, y0, z0), (x1, y1, z1) = p, q
    f = f0
    while f < f1:
        b = ball(r, p, m, seg=10)
        key(b, "location", f, (x0, y0 - 0.1, z0), ease=False)
        key(b, "location", f + travel, (x1, y1 - 0.1, z1), ease=False)
        vis(b, f, f + travel)
        f += every


def shot_hook():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.2, fill=BATY)
    cable(P, s)
    fill_to(F, 1, 91, 0.2, 0.22)
    ui_text(P, s, "Fast charging", 0, 0.42, 0.08, m=LGOOD)
    sl = ui_text(P, s, "3 hours left", 0, -0.25, 0.08, m=REDTX)
    vis(sl, 48, 999999)
    cams = cuts([(1, (0.4, -5.0, 1.9), (0, 0, 1.75), 30, (0.25, -4.5, 1.85), (0, 0, 1.75)),
                 (48, (1.2, -3.8, 2.3), (0, 0, 1.8), 30, (1.0, -3.5, 2.2), (0, 0, 1.8))])
    label(cams, "FAST CHARGING?", 18, 47, size=0.36)
    label(cams, "CRAWLING", 60, N, bad=True)


def chain(X, cable_m, cable_r, f_on, m_p, every, travel, f1, txt="25W"):
    charger((X - 1.6, 0, 1.6), txt)
    wire((X - 1.2, 0, 1.6), (X + 0.9, 0, 1.6), cable_r, cable_m)
    P, F, fb = iphone((X + 1.5, 0, 1.75), s=0.9, frac=0.4, fill=BATY)
    pulses((X - 1.2, 0, 1.6), (X + 1.0, 0, 1.6), f_on, f1, every, travel, m_p)
    return P, F


def shot_why():
    lab(0)
    chain(0, CHGW, 0.06, 59, PULSEG, 6, 14, 176)
    ok = text3d("OK", (0, -0.3, 2.4), size=0.35, m=LGOOD)
    pop_in(ok, 127, 6)
    WX = 200.0
    lab(WX)
    chain(WX, mat("oldc_f7", "#9A8A70", rough=0.9), 0.025, 187, PULSER, 22, 40, 342, txt="5W")
    PX = 400.0
    lab(PX)
    box((2.4, 0.5, 1.2), (PX, 0.3, 1.8), PHB, bevel=0.2)
    box((1.2, 0.6, 0.35), (PX, 0.2, 1.8), PORTK, bevel=0.15)
    box((0.7, 0.62, 0.08), (PX, 0.19, 1.8), mat("pins_f7", "#C8A040", metal=0.8, rough=0.3))
    rnd = random.Random(5)
    for k in range(9):
        l = ball(rnd.uniform(0.08, 0.14), (PX + rnd.uniform(-0.45, 0.45), -0.05, 1.8 + rnd.uniform(-0.1, 0.1)), LINTM, seg=8, squash=0.7)
        pop_in(l, 350 + k * 3, 5)
    cams = cuts([(1, (0.0, -8.0, 2.3), (0, 0, 1.7), 30, (0.0, -7.4, 2.2), (0, 0, 1.7)),
                 (110, (0.9, -4.2, 2.3), (0.5, 0, 1.8), 30, (0.7, -3.9, 2.2), (0.5, 0, 1.8)),
                 (176, (WX, -8.0, 2.3), (WX, 0, 1.7), 30, (WX, -7.4, 2.2), (WX, 0, 1.7)),
                 (244, (WX + 1.3, -3.6, 2.3), (WX + 1.2, 0, 1.8), 30, (WX + 1.1, -3.3, 2.2), (WX + 1.2, 0, 1.8)),
                 (342, (PX + 0.3, -3.4, 2.1), (PX, 0, 1.8), 30, (PX + 0.2, -3.0, 2.05), (PX, 0, 1.8))])
    label(cams, "CHARGER", 59, 84)
    label(cams, "CABLE", 85, 109)
    label(cams, "MUST AGREE", 127, 175)
    label(cams, "WEAK CABLE", 187, 243, bad=True)
    label(cams, "SLOW MODE", 293, 341, bad=True)
    label(cams, "LINT IN PORT", 354, N, bad=True)


def shot_road():
    sky_day(0.7, top="#3A78B8", bottom="#D8C8A8")
    box((400, 80, 0.2), (0, 10, -0.1), mat("grass_f7", "#5A7A3A", rough=0.9))
    box((30, 10, 0.05), (-15, 0, 0.02), ROADM)
    box((30, 2.4, 0.05), (15, 0, 0.02), ROADM)
    for k in range(9):
        y = -3.5 + (k % 4) * 2.3 if True else 0
        c = car((-28 + k * 3, y, 0.05), [CARB, SHIRTS_C[0], SHIRTS_C[2], SHIRTS_C[3]][k % 4], s=1.0)
        key(c, "location", 1, (-28 + k * 3, y, 0.05), ease=False)
        key(c, "location", 60, (-10 + k * 1.8, y, 0.05), ease=False)
        key(c, "location", 199, (-4 + k * 0.6, y * 0.3, 0.05), ease=False)
    lone = car((2, 0, 0.05), CARB, s=1.0)
    key(lone, "location", 1, (2, 0, 0.05), ease=False)
    key(lone, "location", 199, (14, 0, 0.05), ease=False)
    cams = cuts([(1, (-14, -22, 8), (-12, 0, 0.5), 30, (-10, -22, 8), (-8, 0, 0.5)),
                 (65, (6, -16, 6), (0, 0, 0.5), 30, (6.5, -15, 5.5), (0.5, 0, 0.5)),
                 (140, (-3, -9, 3), (0, 0, 0.6), 30, (-2.5, -8.5, 3), (0, 0, 0.6))])
    label(cams, "WIDE HIGHWAY", 22, 64, size=0.38)
    label(cams, "ONE LANE", 70, 139, bad=True)
    label(cams, "NARROWEST WINS", 155, N, size=0.36)


def shot_tips():
    lab(0)
    chain(0, mat("goodc_f7", "#F4F4F4", rough=0.3), 0.09, 20, PULSEG, 5, 12, 94)
    a5 = text3d("5A", (0, -0.3, 1.95), size=0.3, m=LGOOD)
    pop_in(a5, 65, 6)
    PX = 200.0
    lab(PX)
    box((2.4, 0.5, 1.2), (PX, 0.3, 1.8), PHB, bevel=0.2)
    box((1.2, 0.6, 0.35), (PX, 0.2, 1.8), PORTK, bevel=0.15)
    box((0.7, 0.62, 0.08), (PX, 0.19, 1.8), mat("pins2_f7", "#C8A040", metal=0.8, rough=0.3))
    rnd = random.Random(5)
    for k in range(9):
        l = ball(rnd.uniform(0.08, 0.14), (PX + rnd.uniform(-0.45, 0.45), -0.05, 1.8 + rnd.uniform(-0.1, 0.1)), LINTM, seg=8, squash=0.7)
        x0 = l.location.x
        key(l, "location", 104 + k * 3, (x0, -0.05, 1.8))
        key(l, "location", 118 + k * 3, (x0 + rnd.uniform(-1, 1), -1.2, 2.8))
        key(l, "scale", 118 + k * 3, (1, 1, 1))
        key(l, "scale", 122 + k * 3, (0.001, 0.001, 0.001))
    nm = text3d("NO METAL", (PX, -0.4, 2.7), size=0.22, m=REDTX)
    pop_in(nm, 132, 6)
    SX = 400.0
    lab(SX)
    s = 1.8
    P = wa_phone((SX, 0, 1.75), s=s)
    ui_text(P, s, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    row(P, s, "Battery", 0.38, 162)
    row(P, s, "Charging settings", 0.15, 180)
    row(P, s, "Fast charging", -0.1, 189)
    toggle_on(P, s, 0.22, -0.1, 222, f_show=189)
    cams = cuts([(1, (0.0, -8.0, 2.3), (0, 0, 1.7), 30, (0.0, -7.4, 2.2), (0, 0, 1.7)),
                 (94, (PX + 0.3, -3.4, 2.1), (PX, 0, 1.8), 30, (PX + 0.2, -3.0, 2.05), (PX, 0, 1.8)),
                 (162, (SX + 0.4, -5.0, 1.9), (SX, 0, 1.75), 30, (SX + 0.3, -4.6, 1.85), (SX, 0, 1.75))])
    label(cams, "FAST CHARGER", 19, 64, size=0.38)
    label(cams, "3A OR 5A CABLE", 65, 93, size=0.36)
    label(cams, "CLEAN PORT", 104, 161)
    label(cams, "FAST CHARGING ON", 189, N, size=0.34)


def shot_end():
    lab(0)
    s = 1.7
    P, F, fb = iphone((0, 0, 1.75), s=s, frac=0.3, fill=BATG)
    cable(P, s)
    fill_to(F, 1, 41, 0.3, 0.7)
    cams = cuts([(1, (0.4, -5.0, 1.9), (0, 0, 1.75), 30, (0.25, -4.5, 1.85), (0, 0, 1.75))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ gbless (why a 128 GB phone shows less space)
BOXW = mat("boxw_g8", "#F2F2F0", rough=0.5)
SYSG = mat("sysg_g8", "#8A949E", emit=1.5)
APPB = mat("appb_g8", "#3A8CFF", emit=2.0)
VIDR = mat("vidr_g8", "#FF6A3A", emit=2.0)
WALLF = mat("wallf_g8", "#C8C0B0", rough=0.8)
CARPET = mat("carpet_g8", "#A0443A", rough=1.0, noise=("#8A3A32", 60))
FLOORF = mat("floorf_g8", "#5A5048", rough=0.9)


def retail_box(loc, txt, m=BOXW, tm=None):
    x, y, z = loc
    box((1.3, 0.4, 2.2), (x, y, z), m, bevel=0.05)
    t = text3d(txt, (x, y - 0.21, z - 0.1), size=0.36, m=tm or mat("boxt_g8", "#1A1C22", rough=0.5))
    return t


def big_bar(loc, W, segs):
    """Horizontal storage bar; segs = [(mat, frac_start, frac_end, f_on, f_grow)]."""
    x, y, z = loc
    box((W + 0.1, 0.2, 0.5), (x, y + 0.05, z), PHB, bevel=0.05)
    out = []
    for m, a, b, f_on, f_grow in segs:
        E = empty((x - W / 2 + a * W, y - 0.06, z))
        box(((b - a) * W, 0.1, 0.38), ((b - a) * W / 2, 0, 0), m).parent = E
        key(E, "scale", 1, (0.001, 1, 1), ease=False)
        key(E, "scale", f_on, (0.001, 1, 1))
        key(E, "scale", f_grow, (1, 1, 1))
        out.append(E)
    return out


def shot_hook():
    lab(0)
    retail_box((0, 0.3, 1.6), "128 GB")
    PX = 200.0
    lab(PX)
    s = 1.7
    P = wa_phone((PX, 0, 1.75), s=s)
    ui_text(P, s, "Storage", 0, 0.45, 0.1)
    storage_bar(P, s, 0.25, [(1, 0.2), (62, 0.2)])
    ui_text(P, s, "Total  110 GB", 0, 0.0, 0.09, m=REDTX)
    cams = cuts([(1, (0.6, -4.6, 2.0), (0, 0, 1.6), 30, (0.4, -4.1, 1.95), (0, 0, 1.6)),
                 (55, (PX + 0.4, -5.0, 1.9), (PX, 0, 1.75), 30, (PX + 0.25, -4.5, 1.85), (PX, 0, 1.75)),
                 (99, (PX - 1.2, -4.8, 2.2), (PX, 0, 1.7), 30, (PX - 1.0, -4.5, 2.15), (PX, 0, 1.7))])
    label(cams, "128 GB", 18, 54)
    label(cams, "WAY LESS", 80, 98, bad=True)
    label(cams, "NOT CHEATED", 121, N)


def shot_why():
    lab(0)
    t = text3d("1 GB =", (0, -0.2, 2.5), size=0.45, m=UIW)
    b = text3d("1,000,000,000", (0, -0.2, 1.8), size=0.42, m=LGOOD)
    pop_in(b, 78, 6)
    t2 = text3d("bytes", (0, -0.2, 1.2), size=0.35, m=UIW)
    pop_in(t2, 120, 6)
    SX = 200.0
    lab(SX)
    big_bar((SX, 0, 1.9), 3.0, [(SYSG, 0.0, 0.06, 151, 185), (SYSG, 0.06, 0.14, 186, 230)])
    text3d("128 GB", (SX, -0.2, 2.5), size=0.3, m=UIW)
    s1 = text3d("FORMAT", (SX - 0.9, -0.2, 1.4), size=0.16, m=SYSG)
    pop_in(s1, 160, 6)
    s2 = text3d("SYSTEM", (SX - 0.9, -0.2, 1.1), size=0.16, m=SYSG)
    pop_in(s2, 195, 6)
    KX = 400.0
    lab(KX)
    a = text3d("1000", (KX - 0.8, -0.2, 2.3), size=0.45, m=LGOOD)
    c = text3d("1024", (KX + 0.8, -0.2, 2.3), size=0.45, m=REDTX)
    pop_in(c, 330, 6)
    for k in range(10):
        box((0.12, 0.12, 0.12), (KX - 1.35 + (k % 5) * 0.27, 0, 1.4 + (k // 5) * 0.27), LGOOD, bevel=0.02)
    for k in range(10):
        cb = box((0.12, 0.12, 0.12), (KX + 0.25 + (k % 5) * 0.27, 0, 1.4 + (k // 5) * 0.27), REDTX, bevel=0.02)
        pop_in(cb, 330 + k, 4)
    for k in range(2):
        cb = box((0.12, 0.12, 0.12), (KX + 0.52 + k * 0.27, 0, 1.94), REDTX, bevel=0.02)
        pop_in(cb, 342 + k * 2, 4)
    NX = 600.0
    lab(NX)
    bars = big_bar((NX, 0, 1.9), 3.0, [(APPB, 0.0, 1.0, 1, 2)])
    key(bars[0], "scale", 362, (1, 1, 1))
    key(bars[0], "scale", 395, (0.86, 1, 1))
    n1 = text3d("128", (NX, -0.2, 2.5), size=0.35, m=UIW)
    vis(n1, 1, 380)
    n2 = text3d("119", (NX, -0.2, 2.5), size=0.35, m=REDTX)
    vis(n2, 380, 999999)
    cams = cuts([(1, (0.3, -5.6, 2.1), (0, 0, 1.9), 30, (0.2, -5.1, 2.05), (0, 0, 1.9)),
                 (143, (SX + 0.3, -5.6, 2.1), (SX, 0, 1.9), 30, (SX + 0.2, -5.1, 2.05), (SX, 0, 1.9)),
                 (265, (KX + 0.3, -5.6, 2.1), (KX, 0, 1.9), 30, (KX + 0.2, -5.1, 2.05), (KX, 0, 1.9)),
                 (347, (NX + 0.3, -5.6, 2.1), (NX, 0, 1.9), 30, (NX + 0.2, -5.1, 2.05), (NX, 0, 1.9))])
    label(cams, "ROUND NUMBERS", 38, 142, size=0.38)
    label(cams, "FORMATTING", 151, 185, bad=True)
    label(cams, "SYSTEM SOFTWARE", 186, 264, bad=True, size=0.36)
    label(cams, "COUNTS IN 1024", 313, 346, size=0.36)
    label(cams, "NUMBER SHRINKS", 362, N, bad=True, size=0.36)


def shot_flat():
    lab(0)
    box((5.0, 4.0, 0.1), (0, 1.5, 0.05), FLOORF)
    for (sx, sy, x, y) in ((5.0, 0.35, 0, -0.33), (5.0, 0.35, 0, 3.33), (0.35, 4.0, -2.33, 1.5), (0.35, 4.0, 2.33, 1.5), (0.3, 1.6, 0.4, 2.5)):
        box((sx, sy, 1.0), (x, y, 0.5), WALLF, bevel=0.03)
    C = empty((0, 1.5, 0.11))
    box((4.1, 3.1, 0.03), (0, 0, 0), CARPET).parent = C
    key(C, "scale", 1, (0.001, 0.001, 1), ease=False)
    key(C, "scale", 60, (0.001, 0.001, 1))
    key(C, "scale", 78, (1, 1, 1))
    outline = []
    for (sx, sy, x, y) in ((5.2, 0.05, 0, -0.55), (5.2, 0.05, 0, 3.55), (0.05, 4.1, -2.6, 1.5), (0.05, 4.1, 2.6, 1.5)):
        o = box((sx, sy, 0.05), (x, y, 1.1), LGOOD)
        vis(o, 118, 999999)
    cams = cuts([(1, (0, -6.5, 7.5), (0, 1.5, 0.3), 30, (0.3, -6.0, 7.0), (0, 1.5, 0.3)),
                 (54, (-2.5, -4.5, 5.0), (0, 1.5, 0.3), 30, (-2.2, -4.2, 4.8), (0, 1.5, 0.3)),
                 (104, (0, -6.5, 7.5), (0, 1.5, 0.3), 30, (0.3, -6.0, 7.0), (0, 1.5, 0.3))])
    label(cams, "NEW FLAT", 36, 53)
    label(cams, "CARPET AREA", 60, 92)
    label(cams, "ALWAYS SMALLER", 93, N, bad=True, size=0.36)


def shot_tips():
    lab(0)
    big_bar((0, 0, 1.6), 3.0, [(SYSG, 0.0, 0.14, 1, 2), (VIDR, 0.14, 0.9, 19, 60)])
    cam = box((0.8, 0.5, 0.55), (0, 0.2, 2.6), PHB, bevel=0.08)
    cyl(0.18, 0.1, (0, -0.08, 2.6), LRING, rot=(math.radians(90), 0, 0), verts=24)
    rec = ball(0.06, (0.3, -0.1, 2.8), REDTX, seg=10)
    SX = 200.0
    lab(SX)
    for k, (txt, x) in enumerate((("128 GB", -1.45), ("256 GB", 0.0), ("512 GB", 1.45))):
        B = empty((SX + x, 0.3, 0.0))
        box((1.2, 0.4, 2.0), (0, 0, 1.2), BOXW, bevel=0.05).parent = B
        t = text3d(txt, (0, -0.21, 1.15), size=0.24, m=mat("boxt2_g8%d" % k, "#1A1C22", rough=0.5))
        t.parent = B
        if k == 1:
            key(B, "location", 70, (SX + x, 0.3, 0.0))
            key(B, "location", 84, (SX + x, -0.3, 0.35))
            hl = box((1.3, 0.05, 2.1), (SX + x, 0.52, 1.2), LGOOD)
            vis(hl, 76, 999999)
    PX = 400.0
    lab(PX)
    s = 1.8
    P = wa_phone((PX, 0, 1.75), s=s)
    ui_text(P, s, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    row(P, s, "General", 0.38, 155)
    row(P, s, "iPhone Storage", 0.15, 176)
    on(P, box((0.56 * s, 0.01 * s, 0.05 * s), (0, -0.064 * s, -0.08 * s), BARBG))
    for m, a, b, f in ((APPB, 0.0, 0.3, 200), (VIDR, 0.3, 0.75, 206), (SYSG, 0.75, 0.88, 212)):
        sg = on(P, box(((b - a) * 0.56 * s, 0.01 * s, 0.05 * s), ((-0.28 + (a + b) / 2 * 0.56) * s, -0.068 * s, -0.08 * s), m))
        vis(sg, f, 999999)
    for k, (txt, m) in enumerate((("Videos  48 GB", VIDR), ("Apps  31 GB", APPB), ("System  14 GB", SYSG))):
        t = ui_text(P, s, txt, -0.28, -0.25 - k * 0.12, 0.055, m=m, align="LEFT")
        vis(t, 215 + k * 6, 999999)
    cams = cuts([(1, (0.3, -5.6, 2.2), (0, 0, 2.0), 30, (0.2, -5.1, 2.15), (0, 0, 2.0)),
                 (62, (SX + 0.3, -6.4, 1.9), (SX, 0, 1.4), 30, (SX + 0.2, -5.8, 1.85), (SX, 0, 1.4)),
                 (140, (PX + 0.4, -5.0, 1.9), (PX, 0, 1.75), 30, (PX + 0.3, -4.6, 1.85), (PX, 0, 1.75))])
    label(cams, "LOTS OF VIDEO", 19, 61, size=0.38)
    label(cams, "ONE SIZE UP", 76, 139)
    label(cams, "CHECK STORAGE", 155, N, size=0.38)


def shot_end():
    lab(0)
    s = 1.7
    P = wa_phone((0, 0, 1.75), s=s)
    ui_text(P, s, "Storage", 0, 0.45, 0.1)
    storage_bar(P, s, 0.25, [(1, 0.4)], f_green=1)
    cams = cuts([(1, (0.4, -5.0, 1.9), (0, 0, 1.75), 30, (0.25, -4.5, 1.85), (0, 0, 1.75))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ podquiet (why one AirPod gets quieter)
BUDW = mat("budw_pq", "#F4F4F2", rough=0.25, spec=0.6)
MESHM = mat("meshm_pq", "#3A3E44", rough=0.6, metal=0.4, noise=("#22262A", 120))
HOLEM = mat("holem_pq", "#0E1012", rough=0.9)
WAXM = mat("waxm_pq", "#C8862A", rough=0.45, noise=("#9A6018", 30))
SOUNDM = mat("soundm_pq", "#6FD3FF", emit=1.2, alpha=0.45)
STEEL = mat("steel_pq", "#B8BEC6", rough=0.3, metal=0.9)
LEAFM = mat("leafm_pq", "#3A4A1E", rough=0.9, noise=("#2A3414", 40))
TEAM = mat("team_pq", "#9A4E1A", rough=0.15)
CUPM = mat("cupm_pq", "#E8E2D6", rough=0.4)
BRUSHM = mat("brushm_pq", "#4AA8FF", rough=0.4)
BRISM = mat("brism_pq", "#F2F2F2", rough=0.8)
WATM = mat("watm_pq", "#8AD0FF", alpha=0.55, rough=0.05, emit=0.3)


def bud(loc, s=1.0, mirror=1):
    x, y, z = loc
    G = empty((x, y, z))
    b = ball(0.42 * s, (0, 0.05 * s, 0), BUDW, seg=28, squash=0.9)
    b.parent = G
    st = cyl(0.11 * s, 1.1 * s, (mirror * 0.12 * s, 0.08 * s, -0.62 * s), BUDW, rot=(0, mirror * math.radians(-10), 0))
    st.parent = G
    tip = cyl(0.115 * s, 0.05 * s, (mirror * 0.22 * s, 0.08 * s, -1.17 * s), STEEL, rot=(0, mirror * math.radians(-10), 0))
    tip.parent = G
    mesh = cyl(0.2 * s, 0.04 * s, (0, -0.33 * s, 0.05 * s), MESHM, rot=(math.radians(90), 0, 0))
    mesh.parent = G
    return G


def rings(c, f0, f1, every, R, life=36, m=SOUNDM):
    x, y, z = c
    f = f0
    while f < f1:
        t = torus(0.3, 0.012, (x, y, z), m, rot=(math.radians(90), 0, 0))
        vis(t, f, f + life)
        key(t, "scale", f, (0.5, 0.5, 0.5), ease=False)
        key(t, "scale", f + life, (R, R, R), ease=False)
        f += every


def shot_hook():
    lab(0)
    bud((-0.85, 0, 1.8), 1.0, mirror=1)
    bud((0.85, 0, 1.8), 1.0, mirror=-1)
    rings((-0.85, -0.4, 1.85), 1, N, 10, 2.4)
    rings((0.85, -0.4, 1.85), 1, N, 22, 1.2)
    cams = cuts([(1, (0.0, -5.2, 1.7), (0, 0, 1.6), 30, (0.1, -4.6, 1.7), (0, 0, 1.6)),
                 (77, (1.6, -3.6, 2.2), (0.85, 0, 1.7), 30, (1.4, -3.3, 2.1), (0.85, 0, 1.7))])
    label(cams, "QUIETER", 31, 76, bad=True)
    label(cams, "NOT BROKEN", 97, N)


def shot_why():
    lab(0)
    cyl(1.15, 0.12, (0, 0.1, 2.0), STEEL, rot=(math.radians(90), 0, 0))
    cyl(1.05, 0.1, (0, 0.05, 2.0), MESHM, rot=(math.radians(90), 0, 0))
    holes = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            hx, hz = i * 0.22, j * 0.22
            if hx * hx + hz * hz < 0.9:
                cyl(0.06, 0.02, (hx, -0.005, 2.0 + hz), HOLEM, rot=(math.radians(90), 0, 0))
                holes.append((hx, hz))
    random.seed(7)
    random.shuffle(holes)
    for k, (hx, hz) in enumerate(holes):
        f = 58 + int(k * 140 / len(holes))
        w = ball(0.1 + random.random() * 0.05, (hx, -0.02, 2.0 + hz), WAXM, seg=10, squash=0.5)
        pop_in(w, f, 8)
    # sound coming through: rings shrink as wax builds
    for f in range(1, N, 12):
        R = 2.6 if f < 125 else (1.8 if f < 180 else 1.0)
        t = torus(0.5, 0.015, (0, -0.3, 2.0), SOUNDM, rot=(math.radians(90), 0, 0))
        vis(t, f, f + 30)
        key(t, "scale", f, (1, 1, 1), ease=False)
        key(t, "scale", f + 30, (R, R, R), ease=False)
    cams = cuts([(1, (0.2, -5.0, 2.1), (0, 0, 2.0), 30, (0.1, -4.2, 2.05), (0, 0, 2.0)),
                 (125, (-2.4, -3.2, 2.9), (0, 0, 2.0), 30, (-2.1, -2.9, 2.8), (0, 0, 2.0))])
    label(cams, "EARWAX", 58, 124, bad=True)
    label(cams, "SOUND BLOCKED", 188, N, bad=True, size=0.38)


def shot_tea():
    lab(0)
    Z = 2.5
    torus(0.9, 0.05, (0, 0, Z), STEEL)
    cyl(0.88, 0.02, (0, 0, Z - 0.02), MESHM)
    box((1.4, 0.12, 0.05), (1.6, 0, Z), STEEL, bevel=0.02)
    random.seed(3)
    for k in range(70):
        a = random.random() * 6.283
        r = math.sqrt(random.random()) * 0.8
        lf = ball(0.08, (r * math.cos(a), r * math.sin(a), Z + 0.03), LEAFM, seg=8, squash=0.4)
        pop_in(lf, 36 + k // 4, 6)
    # cup
    cyl(0.75, 1.2, (0, 0, 0.6), CUPM)
    cyl(0.68, 0.02, (0, 0, 1.21), TEAM)
    torus(0.3, 0.06, (0.85, 0, 0.6), CUPM, rot=(math.radians(90), 0, 0))
    for f in range(1, N - 20, 3 if False else 1):
        busy = f < 45
        if not busy and f % 14:
            continue
        if busy and f % 3:
            continue
        random.seed(f)
        d = ball(0.045, (random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5), Z - 0.1), TEAM, seg=8)
        vis(d, f, f + 14)
        key(d, "location", f, (d.location.x, d.location.y, Z - 0.1), ease=False)
        key(d, "location", f + 14, (d.location.x, d.location.y, 1.22), ease=False)
    cams = cuts([(1, (0.4, -4.6, 4.3), (0, 0, 1.8), 30, (0.3, -4.1, 4.1), (0, 0, 1.8)),
                 (73, (-1.4, -3.0, 3.8), (0, 0, 2.3), 30, (-1.2, -2.7, 3.7), (0, 0, 2.3))])
    label(cams, "STRAINER", 25, 72)
    label(cams, "BARELY THROUGH", 85, N, bad=True, size=0.38)


def toothbrush(G, s=1.0):
    box((0.18 * s, 0.12 * s, 2.2 * s), (0, 0, 1.1 * s), BRUSHM, bevel=0.05 * s).parent = G
    box((0.24 * s, 0.1 * s, 0.4 * s), (0, -0.1 * s, 0.05 * s), BRISM, bevel=0.02 * s).parent = G


def shot_tips():
    lab(0)
    B = bud((0, 0, 1.8), 1.6)
    random.seed(11)
    wax = []
    for k in range(14):
        a = random.random() * 6.283
        r = math.sqrt(random.random()) * 0.25
        w = ball(0.05, (r * math.cos(a), -0.56, 1.88 + r * math.sin(a)), WAXM, seg=8, squash=0.5)
        key(w, "scale", 1, (1, 1, 1))
        key(w, "scale", 40 + k * 6, (1, 1, 1))
        key(w, "scale", 46 + k * 6, (0.001, 0.001, 0.001))
        wax.append(w)
    T = empty((0.0, -0.75, 1.55))
    toothbrush(T, 0.6)
    for f in range(20, 141, 4):
        a = (f - 20) / 20.0 * 6.283
        key(T, "location", f, (0.18 * math.cos(a), -0.75, 1.75 + 0.15 * math.sin(a)), ease=False)
    # tap + pin set
    SX = 200.0
    lab(SX)
    cyl(0.12, 1.4, (SX - 0.9, 0.3, 3.2), STEEL, rot=(0, math.radians(90), 0))
    cyl(0.12, 0.6, (SX - 0.2, 0.3, 2.9), STEEL)
    w = cyl(0.07, 1.3, (SX - 0.2, 0.3, 2.0), WATM)
    bud((SX - 0.2, 0.3, 1.3), 0.8)
    x1 = text3d("X", (SX - 0.2, -0.4, 1.0), size=0.9, m=REDTX)
    vis(x1, 150, 199)
    pin = empty((SX + 1.0, 0, 1.6))
    cyl(0.02, 1.2, (0, 0, 0), STEEL, rot=(0, math.radians(50), 0)).parent = pin
    ball(0.08, (0.46, 0, 0.39), REDTX, seg=10).parent = pin
    vis(pin, 199, 999999)
    x2 = text3d("X", (SX + 1.0, -0.4, 1.1), size=0.9, m=REDTX)
    vis(x2, 216, 999999)
    # settings
    PX = 400.0
    lab(PX)
    panel(PX)
    text3d("Settings", (PX - 1.45, -0.06, 2.65), size=0.16, m=UIW).data.align_x = "LEFT"
    prow(PX, "Accessibility", 2.3, 274, sel_f=290)
    prow(PX, "Audio & Visual", 2.0, 302, sel_f=320)
    prow(PX, "Balance", 1.7, 352)
    slider(PX + 0.1, 1.4, 352, 360, 385, a=1.05, b=0.6)
    tl = text3d("L", (PX + 0.0, -0.06, 1.25), size=0.1, m=UIW)
    tr = text3d("R", (PX + 1.3, -0.06, 1.25), size=0.1, m=UIW)
    vis(tl, 352, 999999)
    vis(tr, 352, 999999)
    cams = cuts([(1, (0.5, -4.6, 2.1), (0, 0, 1.8), 30, (0.35, -4.0, 2.0), (0, 0, 1.8)),
                 (141, (SX + 0.2, -5.2, 2.4), (SX + 0.1, 0, 2.1), 30, (SX + 0.15, -4.8, 2.35), (SX + 0.1, 0, 2.1)),
                 (236, (PX + 0.1, -7.0, 2.2), (PX, 0, 2.0), 30, (PX + 0.05, -6.6, 2.15), (PX, 0, 2.0))])
    label(cams, "SOFT BRUSH", 32, 80)
    label(cams, "IN CIRCLES", 81, 140)
    label(cams, "NO TAP", 150, 198, bad=True)
    label(cams, "NO PINS", 216, 235, bad=True)
    label(cams, "BALANCE CENTRE", 352, N, size=0.38)


def shot_end():
    lab(0)
    bud((-0.85, 0, 1.8), 1.0, mirror=1)
    bud((0.85, 0, 1.8), 1.0, mirror=-1)
    rings((-0.85, -0.4, 1.85), 1, N, 10, 2.4)
    rings((0.85, -0.4, 1.85), 1, N, 10, 2.4)
    cams = cuts([(1, (0.0, -5.2, 1.7), (0, 0, 1.6), 30, (0.1, -4.6, 1.7), (0, 0, 1.6))])
    label(cams, "FOLLOW", 1, N)


# ================================================================ ytblur (why YouTube looks blurry on mobile data)
TRUCKM = mat("truckm_yb", "#D8A020", rough=0.5, metal=0.2)
VANM = mat("vanm_yb", "#3A9AFF", rough=0.4, metal=0.2)
LANEW = mat("lanew_yb", "#EDEDED", rough=0.6)
BRICKW = mat("brickw_yb", "#8A5A44", rough=0.9, noise=("#6A4030", 40))
SELM = mat("selm_yb", "#2A6AD0", emit=0.6)


def switch_phone(loc, s, f_sw, sharp_first=True):
    P = wa_phone(loc, s=s)
    a = on(P, grid((0, -0.068 * s, -0.02 * s), 40, 0.64 * s, "s40", H=1.36 * s))
    b = on(P, grid((0, -0.069 * s, -0.02 * s), 8, 0.64 * s, "s8", H=1.36 * s))
    first, second = (a, b) if sharp_first else (b, a)
    if f_sw <= 1:
        key(second, "scale", 1, (0.001, 0.001, 0.001), ease=False)
        return P
    for o, v0, v1 in ((first, 1, 0.001), (second, 0.001, 1)):
        key(o, "scale", 1, (v0, v0, v0), ease=False)
        key(o, "scale", f_sw - 1, (v0, v0, v0), ease=False)
        key(o, "scale", f_sw, (v1, v1, v1), ease=False)
    return P


def bars_anim(loc, s, pairs):
    """pairs = [(frame, lit)] ; builds 4 bars, lit ones green."""
    x, y, z = loc
    for k in range(4):
        h = 0.15 * (k + 1) * s
        bx = x - 0.27 * s + k * 0.18 * s
        g = box((0.12 * s, 0.05 * s, h), (bx, y, z + h / 2), BARON, bevel=0.02 * s)
        o = box((0.12 * s, 0.05 * s, h), (bx, y + 0.01, z + h / 2), BAROFF, bevel=0.02 * s)
        on_ranges = []
        for i, (f, lit) in enumerate(pairs):
            f_end = pairs[i + 1][0] if i + 1 < len(pairs) else 999999
            if k < lit:
                on_ranges.append((f, f_end))
        key(g, "scale", 1, (0.001, 0.001, 0.001), ease=False)
        for f0, f1 in on_ranges:
            key(g, "scale", f0, (1, 1, 1), ease=False)
            key(g, "scale", f1, (0.001, 0.001, 0.001), ease=False)


def shot_hook():
    lab(0)
    s = 1.7
    switch_phone((0, 0, 1.75), s, 1, sharp_first=False)
    bars_anim((0.95, -0.1, 2.6), 0.9, [(1, 1)])
    cams = cuts([(1, (0.4, -5.0, 1.9), (0, 0, 1.75), 30, (0.25, -4.4, 1.85), (0, 0, 1.75)),
                 (72, (-1.0, -3.9, 2.3), (0.1, 0, 1.9), 30, (-0.8, -3.6, 2.2), (0.1, 0, 1.9))])
    label(cams, "BLURRY", 25, 71, bad=True)
    label(cams, "NOT YOUR PHONE", 80, N, size=0.38)


def shot_why():
    lab(0)
    s = 1.7
    switch_phone((0, 0, 1.75), s, 152)
    bars_anim((0.95, -0.1, 2.6), 0.9, [(1, 4), (101, 2), (114, 1)])
    # playing progress bar keeps moving
    P2 = empty((0, -0.2, 0.35))
    box((1.2, 0.03, 0.05), (0, 0, 0), BARBG).parent = P2
    pb = empty((-0.6, -0.22, 0.35))
    box((1.2, 0.03, 0.06), (0.6, 0, 0), REDTX).parent = pb
    key(pb, "scale", 1, (0.05, 1, 1), ease=False)
    key(pb, "scale", N, (0.9, 1, 1), ease=False)
    cams = cuts([(1, (0.4, -5.6, 1.7), (0.2, 0, 1.7), 30, (0.3, -5.0, 1.7), (0.2, 0, 1.7)),
                 (87, (1.6, -3.6, 2.6), (0.6, 0, 2.2), 30, (1.4, -3.3, 2.5), (0.6, 0, 2.2)),
                 (143, (0.4, -5.2, 1.7), (0, 0, 1.6), 30, (0.3, -4.7, 1.7), (0, 0, 1.6)),
                 (219, (-0.6, -5.4, 1.3), (0, 0, 1.2), 30, (-0.5, -5.0, 1.3), (0, 0, 1.2))])
    label(cams, "AUTO", 6, 86)
    label(cams, "SIGNAL DIPS", 101, 142, bad=True)
    label(cams, "LOWER QUALITY", 152, 218, bad=True, size=0.38)
    label(cams, "NO BUFFERING", 230, N, size=0.38)


def shot_road():
    lab(0)
    box((40, 1.6, 0.05), (0, 0, 0.03), ROADM)
    for k in range(-10, 11):
        box((0.8, 0.06, 0.01), (k * 2.0, 0, 0.06), LANEW)
    for yy in (1.0,):
        for k in range(-6, 7):
            box((1.9, 0.4, 1.2), (k * 2.0, yy, 0.6), BRICKW, bevel=0.04)
    # big truck: gets stuck between walls
    T = empty((-6, 0, 0))
    box((3.2, 1.9, 1.6), (0, 0, 1.2), TRUCKM, bevel=0.08).parent = T
    box((1.0, 1.7, 1.0), (2.2, 0, 0.9), TRUCKM, bevel=0.08).parent = T
    box((0.1, 1.5, 0.5), (2.72, 0, 1.15), WIN).parent = T
    for dx in (-1.0, 0.6, 2.2):
        for dy in (-0.9, 0.9):
            cyl(0.32, 0.2, (dx, dy, 0.32), TYRE, rot=(math.radians(90), 0, 0), verts=20).parent = T
    key(T, "location", 60, (-8, 0, 0))
    key(T, "location", 95, (-6.6, 0, 0))
    shake(T, (-6.6, 0, 0), 95, 109)
    vis(T, 1, 110)
    V = car((-8, 0, 0), VANM, s=0.6)
    key(V, "location", 110, (-8, 0, 0), ease=False)
    key(V, "location", N, (8, 0, 0), ease=False)
    vis(V, 110, 999999)
    for k in range(-6, 7):
        box((1.9, 0.4, 0.25), (k * 2.0, -1.0, 0.13), BRICKW, bevel=0.04)
    cams = cuts([(1, (-1.5, -8.0, 4.2), (-4.5, 0, 0.9), 30, (-1.8, -7.5, 4.0), (-4.8, 0, 0.9)),
                 (110, (-5.0, -6.0, 3.0), (-3, 0, 0.6), 30, (1.5, -6.0, 3.0), (4, 0, 0.6))])
    label(cams, "NARROW ROAD", 20, 67)
    label(cams, "STUCK", 84, 109, bad=True)
    label(cams, "SMALL VAN", 129, N)


def shot_tips():
    lab(0)
    s = 1.9
    P = wa_phone((0, 0, 1.75), s=s)
    ui_text(P, s, "Settings", -0.28, 0.6, 0.08, align="LEFT")
    row(P, s, "General", 0.4, 68)
    row(P, s, "Video quality preferences", 0.22, 88, size=0.045)
    t0 = ui_text(P, s, "On mobile networks", -0.28, 0.02, 0.045, align="LEFT")
    vis(t0, 133, 999999)
    opts = ["Auto", "Higher picture quality", "Data saver", "Advanced"]
    for k, o in enumerate(opts):
        z = -0.14 - k * 0.15
        row(P, s, o, z, 133, size=0.045)
        dot = on(P, ball(0.025 * s, (0.24 * s, -0.07 * s, z * s), UIW, seg=10))
        vis(dot, 133, 999999)
        if k == 1:
            sel = on(P, box((0.63 * s, 0.01 * s, 0.135 * s), (0, -0.057 * s, z * s), SELM, bevel=0.03 * s))
            vis(sel, 148, 999999)
            d2 = on(P, ball(0.03 * s, (0.24 * s, -0.08 * s, z * s), LGOOD, seg=10))
            vis(d2, 148, 999999)
    SX = 200.0
    lab(SX)
    router((SX + 0.9, 0.3, 0.9))
    P2 = switch_phone((SX - 0.6, 0, 1.75), 1.4, 1, sharp_first=True)
    cams = cuts([(1, (0.4, -5.6, 1.9), (0, 0, 1.75), 30, (0.3, -5.1, 1.85), (0, 0, 1.75)),
                 (140, (0.8, -4.6, 1.3), (0, 0, 1.2), 30, (0.6, -4.3, 1.3), (0, 0, 1.2)),
                 (225, (SX + 0.2, -5.6, 1.9), (SX, 0, 1.6), 30, (SX + 0.15, -5.1, 1.85), (SX, 0, 1.6))])
    label(cams, "VIDEO QUALITY", 88, 139, size=0.38)
    label(cams, "HIGHER QUALITY", 148, 224, size=0.38)
    label(cams, "MORE DATA", 239, 299, bad=True)
    label(cams, "USE WI-FI", 314, N)


def shot_end():
    lab(0)
    s = 1.7
    switch_phone((0, 0, 1.75), s, 1, sharp_first=True)
    cams = cuts([(1, (0.4, -5.0, 1.9), (0, 0, 1.75), 30, (0.25, -4.5, 1.85), (0, 0, 1.75))])
    label(cams, "FOLLOW", 1, N)
