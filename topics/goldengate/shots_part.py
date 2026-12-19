# ---------------------------------------------------------------- Golden Gate shots (detailed style)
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


# ---------------------------------------------------------------- Golden Gate (1 unit = 50 m)
from mathutils import noise as mnoise

ORANGE = mat("orange_g", "#C0362C", rough=0.5)
ORANGED = mat("oranged_g", "#9E2B22", rough=0.55)
SEAG = flowing("sea_g", "#2E5E7E", "#4F86A6", scale=2.2, speed=(0.8, 0.3, 0))
HILLG = mat("hill_g", "#8C9A5E", rough=0.95, noise=("#76854C", 4))
HILLG2 = mat("hill2_g", "#A89A6A", rough=0.95)
CLIFFG = mat("cliff_g", "#7A6E5E", rough=0.9, noise=("#625848", 6))
FOGG = mat("fog_g", "#F2F4F6", alpha=0.45, rough=1.0)
FOGG.shadow_method = "NONE"
FOAM = mat("foam_g", "#FFFFFF", rough=0.6)
SEABED = mat("seabed_g", "#8A7A5E", rough=0.95, noise=("#6E604A", 10))
CONCG = mat("conc_g", "#BDB8AC", rough=0.8, noise=("#A9A498", 25))
WIRE = mat("wire_g", "#B9BEC4", rough=0.3, metal=0.9)
NETM = mat("net_g", "#D9CBA8", rough=0.9)
TIMBER = mat("timber_g", "#7A5232", rough=0.85)
HARD = mat("hard_g", "#F2C14E", rough=0.5)
PERSON = mat("person_g", "#3A6EA5")

SPAN = 12.8
TOW_H = 4.5
DECK = 1.35


def cable_z(x, top=TOW_H - 0.1):
    """Main cable: parabola between towers at x = -SPAN/2, SPAN/2, sag to just above the deck."""
    low = DECK + 0.2
    u = x / (SPAN / 2)
    if abs(u) <= 1:
        return low + (top - low) * u * u
    # side spans go down to anchorages at +/- (SPAN/2 + 6)
    d = (abs(x) - SPAN / 2) / 6.0
    return top - (top - DECK - 0.1) * d ** 0.9


def tower(x, y0=0.0):
    T = empty((x, y0, 0))
    parts = []
    for y in (-0.55, 0.55):
        z = 0.0
        for k, (w, h) in enumerate(((0.32, 1.6), (0.27, 1.3), (0.23, 1.0), (0.2, 0.6))):
            parts.append(box((w, w * 1.1, h), (0, y, z + h / 2), ORANGE, bevel=0.015))
            z += h
    for z in (1.6, 2.9, 3.9, 4.45):
        parts.append(box((0.18, 1.1, 0.22), (0, 0, z), ORANGE, bevel=0.01))
    parts.append(box((0.9, 1.9, 0.5), (0, 0, -0.1), CONCG, bevel=0.03))
    for p in parts:
        p.parent = T
    return T


def bridge(build_deck=True, cables=True, suspenders=True, x_tow=SPAN / 2):
    objs = {"towers": [tower(-x_tow), tower(x_tow)], "cables": [], "susp": [], "deck": []}
    for y in (-0.55, 0.55):
        if cables:
            pts = [(x, y, cable_z(x)) for x in [-SPAN / 2 - 6 + i * 0.5 for i in range(int((SPAN + 12) / 0.5) + 1)]]
            c = curve_tube(pts, 0.035, ORANGED)
            for bp in c.data.splines[0].bezier_points:
                bp.handle_left_type = bp.handle_right_type = "AUTO"
            objs["cables"].append(c)
        if suspenders:
            x = -SPAN / 2 - 5.6
            while x < SPAN / 2 + 5.6:
                if abs(abs(x) - SPAN / 2) > 0.15:
                    zt = cable_z(x)
                    h = zt - DECK
                    if h > 0.05:
                        objs["susp"].append(box((0.012, 0.012, h), (x, y, DECK + h / 2), ORANGED))
                x += 0.3
    if build_deck:
        L = SPAN + 12
        objs["deck"].append(box((L, 1.0, 0.18), (0, 0, DECK - 0.09), ORANGE, bevel=0.01))
        objs["deck"].append(box((L, 0.9, 0.02), (0, 0, DECK + 0.01), mat("road_g", "#3A3D42", rough=0.7)))
        x = -L / 2
        while x < L / 2:
            for y in (-0.5, 0.5):
                objs["deck"].append(beam((x, y, DECK - 0.18), (x + 0.3, y, DECK), 0.015, ORANGED))
            x += 0.3
    for s in (-1, 1):
        box((1.2, 1.8, 1.2), (s * (SPAN / 2 + 6.2), 0, DECK - 0.4), CONCG, bevel=0.04)
    return objs


def coast():
    def hz(x, y):
        a = abs(x)
        land = min(1.0, max(0.0, (a - SPAN / 2 - 1.0) / 2.5))
        n = mnoise.noise(Vector((x * 0.12, y * 0.12, 2.0))) * 1.5 + mnoise.noise(Vector((x * 0.4, y * 0.4, 6.0))) * 0.3
        hh = (3.0 if x > 0 else 1.6) + n
        return land * hh - (1 - land) * 0.8
    step = 0.3
    x0, x1, y0, y1 = -30, 30, -20, 25
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    verts, faces, mi = [], [], []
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
            mi.append(1 if max(zs) - min(zs) > 0.25 else (0 if (i + j // 3) % 7 else 2))
    me = bpy.data.meshes.new("coast")
    me.from_pydata(verts, [], faces)
    for m in (HILLG, CLIFFG, HILLG2):
        me.materials.append(m)
    for p, k in zip(me.polygons, mi):
        p.material_index = k
        p.use_smooth = True
    o = bpy.data.objects.new("coast", me)
    bpy.context.collection.objects.link(o)
    box((120, 120, 0.02), (0, 20, 0.0), SEAG)
    return hz


def fog(n=16, seed=2, y=(2, 10), z=(0.3, 1.0), drift=4.0):
    rnd = random.Random(seed)
    for i in range(n):
        f = ball(rnd.uniform(2, 4), (rnd.uniform(-14, 10), rnd.uniform(*y), rnd.uniform(*z)), FOGG, seg=14, squash=0.3)
        key(f, "location", 1, tuple(f.location))
        key(f, "location", N, (f.location.x + drift, f.location.y - 1.0, f.location.z))


def shot_bridge():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(60), 0, math.radians(-30))
    coast()
    bridge()
    fog()
    rnd = random.Random(5)
    for i in range(10):
        c = box((0.22, 0.1, 0.08), (-SPAN / 2 - 6 + rnd.uniform(0, 1), rnd.choice((-0.2, 0.2)), DECK + 0.06), rnd.choice((mat("car1", "#2F7FB8"), mat("car2", "#EDEDE8"), YELLOW)), bevel=0.02)
        f0 = rnd.randint(1, 60)
        key(c, "location", 1, (c.location.x - 2, c.location.y, c.location.z))
        key(c, "location", N, (c.location.x + 14 + rnd.uniform(0, 4), c.location.y, c.location.z))
    t = text3d("1,280 m", (0, -0.9, DECK + 0.5), size=0.6, m=YEARB)
    pop_in(t, 120, 8)
    ln = box((SPAN, 0.03, 0.03), (0, -0.7, DECK + 0.3), YEARB)
    pop_in(ln, 110, 12)
    camera((6.2, -7.2, 1.7), (0.5, 0.0, 2.4), lens=18, moves=[(1.0, (5.2, -6.4, 2.0), (0.0, 0.0, 2.6))])


def shot_fender():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.4)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    # cut-away sea: water block open toward the camera, seabed below
    front = -1.2
    box((30, 30, 2.2), (0, front + 15, -2.2 - 1.1), SEABED)
    wb = box((30, 30, 2.2), (0, front + 15, -1.1), mat("seab_g", "#2E6E8E", rough=0.2, alpha=0.55))
    sea_top = box((30, 30, 0.02), (0, front + 15, 0.0), SEAG)
    # waves smash a wooden trestle before the fix
    rnd = random.Random(3)
    for i in range(10):
        x = -4 + i * 0.6
        pl = cyl(0.06, 3.0, (x, 2.0, -0.7), TIMBER, verts=8)
        f = 90 + i * 8
        key(pl, "rotation_euler", f, (0, 0, 0))
        key(pl, "rotation_euler", f + 15, (math.radians(70), 0, 0))
        key(pl, "location", f + 15, (x, 2.8, -1.4))
        hide_at(pl, m1)
    for i in range(40):
        fo = ball(rnd.uniform(0.15, 0.35), (rnd.uniform(-5, 5), rnd.uniform(-1, 6), 0.05), FOAM, seg=8, squash=0.5)
        f = rnd.randint(1, 60)
        while f < N:
            key(fo, "scale", f, (0.01, 0.01, 0.01))
            key(fo, "scale", f + 10, (1.0, 1.0, 0.5))
            key(fo, "scale", f + 24, (0.01, 0.01, 0.01))
            f += rnd.randint(40, 70)
    # the concrete fence: a ring of wall segments, then pumped dry, then the pier rises
    cx, cy = 0.0, 3.0
    Rr = 2.4
    seg_n = 18
    for k in range(seg_n):
        a = k * math.tau / seg_n
        w = box((0.45, 0.85, 3.0), (cx + Rr * math.cos(a), cy + Rr * math.sin(a), -0.9), CONCG, bevel=0.02, rot=(0, 0, a))
        pop_in(w, m1 + k * 3, 6)
    # once pumped, the sea surface and water block get a hole inside the fence
    wb2 = box((30, 30, 2.2), (0, front + 15, -1.1), mat("seab2_g", "#2E6E8E", rough=0.2, alpha=0.55))
    st2 = box((30, 30, 0.02), (0, front + 15, 0.0), SEAG)
    for o in (wb2, st2):
        hc = cyl(Rr - 0.22, 6.0, (cx, cy, -1.0), None, verts=48)
        cut(o, hc)
        show_at(o, m1 + 90)
    for o in (wb, sea_top):
        hide_at(o, m1 + 90)
    inside = cyl(Rr - 0.22, 2.2, (cx, cy, -1.1), mat("in_g", "#2E6E8E", rough=0.2, alpha=0.7), verts=48)
    show_at(inside, m1 + 60)
    key(inside, "scale", 1, (1, 1, 1))
    key(inside, "scale", m1 + 90, (1, 1, 1))
    key(inside, "scale", m1 + 170, (1, 1, 0.02))
    key(inside, "location", m1 + 90, (cx, cy, -1.1))
    key(inside, "location", m1 + 170, (cx, cy, -2.18))
    pier = box((1.2, 1.9, 2.4), (cx, cy, -1.0), CONCG, bevel=0.03)
    key(pier, "scale", 1, (1.2, 1.9, 0.0))
    key(pier, "location", 1, (cx, cy, -2.2))
    key(pier, "scale", m1 + 180, (1.2, 1.9, 0.0))
    key(pier, "location", m1 + 180, (cx, cy, -2.2))
    key(pier, "scale", m1 + 250, (1.2, 1.9, 2.6))
    key(pier, "location", m1 + 250, (cx, cy, -0.9))
    pumps = []
    for k in range(3):
        p = stream([(cx - 0.8 + k * 0.6, cy - 1.0, -1.6), (cx - 0.8 + k * 0.6, cy - 1.6, 0.6), (cx - 0.8 + k * 0.6, cy - 3.0, 0.2)], 14, FRICT, t0=m1 + 90, every=6, travel=20, r=0.08, t1=m1 + 175)
    camera((2.6, -3.4, 1.2), (0.0, 2.2, -0.7), lens=20, moves=[(m1 / N, (2.4, -3.2, 1.3), (0.0, 2.4, -0.7)), ((m1 + 80) / N, (2.2, -1.6, 3.0), (0.0, 3.0, -1.2)), (1.0, (2.0, -1.2, 3.4), (0.0, 3.0, -1.2))])


def shot_cable():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(60), 0, math.radians(-30))
    coast()
    tower(-SPAN / 2)
    tower(SPAN / 2)
    for s_ in (-1, 1):
        box((1.2, 1.8, 1.2), (s_ * (SPAN / 2 + 6.2), 0, DECK - 0.4), CONCG, bevel=0.04)
    fc = int(N * 0.55)
    cabs = []
    for y in (-0.55, 0.55):
        pts = [(x, y, cable_z(x)) for x in [-SPAN / 2 - 6 + i * 0.5 for i in range(int((SPAN + 12) / 0.5) + 1)]]
        c = curve_tube(pts, 0.006, WIRE)
        c.data.keyframe_insert("bevel_depth", frame=1)
        c.data.bevel_depth = 0.04
        c.data.keyframe_insert("bevel_depth", frame=fc)
        cabs.append(c)
        # footbridge (catwalk) under each cable
        cw = curve_tube([(x, y, cable_z(x) - 0.12) for x in [-SPAN / 2 + i * 0.5 for i in range(int(SPAN / 0.5) + 1)]], 0.015, TIMBER)
    # spinning wheels shuttle back and forth carrying wire
    for k, y in enumerate((-0.55, 0.55)):
        W = empty((0, y, 0))
        wh = torus(0.18, 0.025, (0, 0, 0), HARD, rot=(math.radians(90), 0, 0))
        wh.parent = W
        for j in range(4):
            sp = box((0.34, 0.015, 0.015), (0, 0, 0), HARD, rot=(0, j * math.pi / 4, 0))
            sp.parent = W
        f = 1 + k * 20
        go = True
        while f < fc:
            xa, xb = (-SPAN / 2 - 6, SPAN / 2 + 6) if go else (SPAN / 2 + 6, -SPAN / 2 - 6)
            for t in range(0, 61, 6):
                x = xa + (xb - xa) * t / 60
                key(W, "location", f + t, (x, y, cable_z(x) + 0.22), ease=False)
                key(W, "rotation_euler", f + t, (0, (f + t) * 0.4, 0), ease=False)
            f += 62
            go = not go
        hide_at(W, fc + 10)
        for o in W.children:
            hide_at(o, fc + 10)
    # cross-section close-up: thousands of wires, then squeezed into one round cable
    X = empty((SPAN / 2 - 2.0, -0.55, cable_z(SPAN / 2 - 2.0)))
    rnd = random.Random(3)
    wires = []
    for i in range(-7, 8):
        for j in range(-7, 8):
            px, pz = i * 0.034 + (j % 2) * 0.017, j * 0.03
            if px * px + pz * pz > 0.24 ** 2:
                continue
            w = cyl(0.015, 0.6, (px, 0, pz), WIRE, verts=8, rot=(math.radians(90), 0, 0))
            w.parent = X
            wires.append(w)
            pop_in(w, fc + 10 + rnd.randint(0, 50), 6)
    band = torus(0.26, 0.03, (0, 0.0, 0), HARD, rot=(math.radians(90), 0, 0))
    band.parent = X
    pop_in(band, fc + 90, 8)
    key(X, "scale", fc + 95, (1, 1, 1))
    key(X, "scale", fc + 125, (0.82, 1, 0.82))
    for c in cabs:
        hide_at(c, fc + 5) if False else None
    camera((5.4, -7.0, 2.6), (0.0, 0.0, 3.0), lens=18, moves=[((fc - 20) / N, (4.6, -5.6, 3.6), (2.0, 0.0, 3.2)), ((fc + 15) / N, (SPAN / 2 - 2.0, -1.55, cable_z(SPAN / 2 - 2.0) + 0.1), (SPAN / 2 - 2.0, -0.55, cable_z(SPAN / 2 - 2.0))), (1.0, (SPAN / 2 - 2.2, -1.45, cable_z(SPAN / 2 - 2.0) + 0.15), (SPAN / 2 - 2.0, -0.55, cable_z(SPAN / 2 - 2.0)))])


def shot_net():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(60), 0, math.radians(-30))
    coast()
    bridge()
    # the net: a grid hung just below the deck, sticking out on both sides
    x0, x1 = -3.0, 3.0
    zn = DECK - 0.5
    for i in range(int((x1 - x0) / 0.12) + 1):
        x = x0 + i * 0.12
        box((0.006, 2.4, 0.006), (x, 0, zn), NETM)
    for j in range(21):
        y = -1.2 + j * 0.12
        box((x1 - x0, 0.006, 0.006), (0, y, zn), NETM)
    # workers on the deck; one slips and the net catches him
    for k, x in enumerate((-1.6, -0.4, 1.3, 2.2)):
        p = person(x, 0.3 * (1 if k % 2 else -1), DECK + 0.02, s=0.28, shirt=PERSON)
        hh = ball(0.045, (x, 0.3 * (1 if k % 2 else -1), DECK + 0.24), HARD, seg=10, squash=0.6)
    fp = person(0.6, -0.48, DECK + 0.02, s=0.28, shirt=mat("sh2", "#B8322C"))
    ff = 80
    key(fp, "location", 1, (0.6, -0.48, DECK + 0.02))
    key(fp, "location", ff, (0.6, -0.48, DECK + 0.02))
    key(fp, "location", ff + 10, (0.6, -0.9, DECK - 0.2))
    key(fp, "location", ff + 22, (0.6, -1.0, zn + 0.02))
    key(fp, "location", ff + 30, (0.6, -1.0, zn + 0.12))
    key(fp, "location", ff + 38, (0.6, -1.0, zn + 0.02))
    key(fp, "rotation_euler", ff, (0, 0, 0))
    key(fp, "rotation_euler", ff + 22, (math.radians(-90), 0, 0))
    ring = torus(0.25, 0.015, (0.6, -1.0, zn + 0.01), FRICT)
    pop_in(ring, ff + 22, 6)
    t = text3d("19", (-0.8, -1.4, zn + 0.6), size=0.4, m=YEARB)
    pop_in(t, int(m1 * 0.72), 8)
    camera((2.6, -4.0, 1.2), (0.3, -0.6, 1.0), lens=22, moves=[(m1 / N, (2.2, -3.6, 1.3), (0.4, -0.7, 0.95)), (1.0, (6.0, -9.0, 2.4), (0.0, 0.0, 1.8))])
