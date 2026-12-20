# ---------------------------------------------------------------- Channel Tunnel shots (detailed style)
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


# ---------------------------------------------------------------- Channel Tunnel
from mathutils import noise as mnoise

CHALK = mat("chalk_c", "#E6E1D2", rough=0.9, noise=("#D2CCBA", 8))
MARL = mat("marl_c", "#9AA3A8", rough=0.9, noise=("#868F94", 10))
GAULT = mat("gault_c", "#5A5650", rough=0.9, noise=("#4A4640", 10))
SEABEDC = mat("seabed_c", "#B9A27A", rough=0.95, noise=("#9C8662", 6))
SEAW = mat("seaw_c", "#2E6E8E", rough=0.2, alpha=0.6)
SEAT = flowing("seat_c", "#2E6E8E", "#4F94BA", scale=2.0, speed=(0.6, 0.2, 0))
GRASSC = mat("grass_c", "#7FA556", rough=0.95, noise=("#6A9046", 4))
SEG = mat("seg_c", "#B9B4AA", rough=0.8, noise=("#A5A096", 25))
TBMY = mat("tbmy_c", "#F2B632", rough=0.4, metal=0.3)
TBMG = mat("tbmg_c", "#5E6A70", rough=0.4, metal=0.6)
CUTTER = mat("cutter_c", "#C9CED4", rough=0.25, metal=0.9)
LASER = mat("laser_c", "#FF3B30", emit=8.0)
LASER.shadow_method = "NONE"
GLOWT = mat("glowt_c", "#4FD8FF", emit=3.0)
GLOWT.shadow_method = "NONE"
DRIP = mat("drip_c", "#4FA8FF", emit=1.5)
DRIP.shadow_method = "NONE"
MUCK = mat("muck_c", "#8F969A", rough=0.9)
TRAINW = mat("trainw_c", "#F2F2EE", rough=0.3)
TRAINB = mat("trainb_c", "#1F4E8C", rough=0.3)


def strata(front=-1.0, half_w=12, depth=10, top=0.0, layers=None):
    objs = []
    for t, b, m in layers:
        objs.append(box((2 * half_w, depth, t - b), (0, front + depth / 2, (t + b) / 2), m))
    return objs


def rock_tube(x0, x1, z, R, layers, front=0.0, depth=6.0, half_h=3.0):
    """Rock block split at y = front, with a tunnel bore along x: camera at -y looks into the half-tube."""
    objs = []
    cutter = cyl(R, (x1 - x0) + 2, ((x0 + x1) / 2, front, z), None, verts=48, rot=(0, math.radians(90), 0))
    for t, b, m in layers:
        o = box((x1 - x0, depth, t - b), ((x0 + x1) / 2, front + depth / 2, (t + b) / 2), m)
        cut(o, cutter)
        objs.append(o)
    return objs


def train(x0, x1, f0, f1, z, n=6, y=0.0, s=1.0):
    T = empty((x0, y, z))
    for i in range(n):
        x = -i * 0.62 * s
        c = box((0.58 * s, 0.2 * s, 0.22 * s), (x, 0, 0.11 * s), TRAINW, bevel=0.03 * s)
        c.parent = T
        st = box((0.585 * s, 0.205 * s, 0.04 * s), (x, 0, 0.06 * s), TRAINB)
        st.parent = T
    key(T, "location", f0, (x0, y, z))
    key(T, "location", f1, (x1, y, z))
    return T


def shot_overview():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-30))
    front = -1.0
    L = [(-0.6, -1.4, CHALK), (-1.4, -2.6, MARL), (-2.6, -5.0, GAULT), (-5.0, -14.0, mat("deep_c", "#4A4640", rough=0.9))]
    strata(front, 14, 12, layers=L)
    box((28, 12, 0.3), (0, front + 6, -0.45), SEABEDC)
    box((22, 12, 0.6), (0, front + 6, -0.0), SEAW)
    box((22, 12, 0.02), (0, front + 6, 0.3), SEAT)
    # chalk cliffs and green tops on both coasts
    for sx in (-1, 1):
        box((6, 12, 2.2), (sx * 14, front + 6, 0.5), CHALK, bevel=0.1)
        box((6, 12, 0.15), (sx * 14, front + 6, 1.65), GRASSC)
    # tunnel line under the sea following the marl, dipping in the middle
    pts = [(-13, front + 0.01, 0.2), (-9, front + 0.01, -1.6), (0, front + 0.01, -2.0), (9, front + 0.01, -1.6), (13, front + 0.01, 0.2)]
    tb = curve_tube(pts, 0.09, GLOWT)
    tb.data.bevel_factor_mapping_end = "SPLINE"
    tb.data.bevel_factor_end = 0.0
    tb.data.keyframe_insert("bevel_factor_end", frame=10)
    tb.data.bevel_factor_end = 1.0
    tb.data.keyframe_insert("bevel_factor_end", frame=110)
    for k in range(2):
        sh = box((1.4, 0.4, 0.3), (-4 + k * 7, 3 + k * 2, 0.4), mat("ship_c%d" % k, "#B8322C" if k else "#1F2E44", rough=0.5), bevel=0.05)
    for o in list(bpy.data.objects):
        if o.type in ("MESH", "CURVE"):
            o.location.x *= 0.45
            o.scale.x *= 0.45
    t = text3d("38 km", (0, front - 0.05, -3.3), size=0.7, m=YEARB)
    pop_in(t, 130, 8)
    camera((3.0, -11.0, 2.4), (0.0, 2.0, -1.0), lens=20, moves=[(1.0, (2.2, -10.0, 2.0), (0.0, 2.0, -1.2))])


def shot_layers():
    sunset(strength=1.0, sun_e=3.4)
    s = sun_obj()
    s.rotation_euler = (math.radians(50), 0, math.radians(-25))
    front = -0.5
    L = [(0.4, -0.2, SEABEDC), (-0.2, -2.0, CHALK), (-2.0, -3.6, MARL), (-3.6, -6.0, GAULT), (-6.0, -14.0, mat("deep_c", "#4A4640", rough=0.9))]
    strata(front, 6, 8, layers=L)
    box((12, 8, 1.4), (0, front + 4, 1.1), SEAW)
    box((12, 8, 0.02), (0, front + 4, 1.8), SEAT)
    # cracks in the upper chalk let seawater drip down
    rnd = random.Random(3)
    for i in range(10):
        x = rnd.uniform(-4, 4)
        cr = box((0.03, 0.02, 1.6), (x, front - 0.01, -1.0), mat("crk_c", "#5E5A50"), rot=(0, rnd.uniform(-0.3, 0.3), 0))
        for k in range(4):
            d = ball(0.06, (x, front - 0.03, -0.2), DRIP, seg=8)
            f = 10 + i * 4 + k * 30
            while f < N:
                key(d, "location", f, (x, front - 0.03, -0.2), ease=False)
                key(d, "location", f + 26, (x, front - 0.03, -1.9), ease=False)
                f += 120
    # the marl layer lights up, and the bore follows it
    hl = box((12, 0.02, 1.6), (0, front - 0.02, -2.8), mat("marlhl_c", "#4FD8FF", emit=0.6, alpha=0.3))
    pop_in(hl, int(N * 0.45), 12)
    bore = cyl(0.45, 0.04, (0, front - 0.03, -2.8), mat("bore_c", "#2A2F36"), verts=40, rot=(math.radians(90), 0, 0))
    rim = torus(0.48, 0.04, (0, front - 0.04, -2.8), GLOWT, rot=(math.radians(90), 0, 0))
    for o in (bore, rim):
        key(o, "location", 1, (-6.5, front - 0.03, -2.8))
        key(o, "location", int(N * 0.55), (-6.5, front - 0.03, -2.8))
        key(o, "location", N, (1.5, front - 0.03, -2.8))
    trail = box((8.0, 0.02, 0.9), (-2.5, front - 0.025, -2.8), mat("trail_c", "#2A2F36"))
    key(trail, "scale", 1, (0.0, 1, 1))
    key(trail, "location", int(N * 0.55), (-6.5, front - 0.025, -2.8))
    key(trail, "scale", int(N * 0.55), (0.0, 1, 1))
    key(trail, "location", N, (-2.5, front - 0.025, -2.8))
    key(trail, "scale", N, (8.0, 1, 1))
    camera((2.4, -6.4, -0.4), (0.0, 0.0, -1.2), lens=22, moves=[(1.0, (1.6, -5.8, -0.9), (-0.5, 0.0, -1.8))])


def tbm(loc, dirx=1, R=1.0, spin_head=True):
    T = empty(loc)
    sh = cyl(R, 3.0, (-dirx * 1.6, 0, 0), TBMY, verts=48, rot=(0, math.radians(90), 0))
    sh.parent = T
    H = empty((0, 0, 0))
    H.parent = T
    H.rotation_euler = (0, 0, 0)
    disc = cyl(R * 1.02, 0.2, (0, 0, 0), TBMG, verts=48, rot=(0, math.radians(90), 0))
    disc.parent = H
    for k in range(6):
        a = k * math.pi / 6
        sp = box((0.12, 0.12, 2 * R), (dirx * 0.12, 0, 0), CUTTER)
        sp.rotation_euler = (a, 0, 0)
        sp.parent = H
    rnd = random.Random(1)
    for i in range(26):
        rr = rnd.uniform(0.2, R * 0.95)
        a = rnd.uniform(0, math.tau)
        c = cyl(0.07, 0.08, (dirx * 0.16, rr * math.cos(a), rr * math.sin(a)), CUTTER, verts=12, rot=(0, math.radians(90), 0))
        c.parent = H
    if spin_head:
        spin(H, 0, N / 20 * dirx)
    return T, H


def shot_tbm():
    sunset(strength=0.6, sun_e=2.0)
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#2A2F36")
    ramp.color_ramp.elements[1].color = lin("#3A4048")
    R = 1.1
    L = [(3.0, 1.2, CHALK), (1.2, -1.3, MARL), (-1.3, -3.0, GAULT)]
    rock_tube(-10, 6, 0.0, R + 0.05, L, front=0.0, depth=5.0)
    T, H = tbm((2.5, 0, 0), dirx=1, R=R)
    key(T, "location", 1, (1.5, 0, 0))
    key(T, "location", N, (3.5, 0, 0))
    # muck conveyor out the back
    conv = box((6, 0.3, 0.06), (-2.0, 0, -0.55), TBMG)
    rnd = random.Random(2)
    for i in range(30):
        m_ = ball(rnd.uniform(0.06, 0.12), (1.0, 0, -0.48), MUCK, seg=6)
        f = rnd.randint(1, 40)
        while f < N:
            key(m_, "location", f, (1.0, rnd.uniform(-0.1, 0.1), -0.48), ease=False)
            key(m_, "location", f + 50, (-5.0, rnd.uniform(-0.1, 0.1), -0.48), ease=False)
            f += 51
    # segment rings bolted in place behind the machine
    fr = int(N * 0.5)
    for j in range(9):
        x = -0.4 - j * 0.45
        for k in range(6):
            a0 = k * math.tau / 6
            if math.sin(a0 + math.pi / 6) < -0.6:
                pass
            sgm = torus(R - 0.02, 0.09, (x, 0, 0), SEG, rot=(0, math.radians(90), 0))
            sgm.scale = (1.0, 1.0, 1.0)
            pop_in(sgm, fr + 120 - j * 12 if j < 6 else 1, 6) if j < 6 else None
            break
    arm = beam((0.0, 0, 0.0), (-0.6, 0, R - 0.2), 0.08, TBMY)
    key(arm, "rotation_euler", 1, (0, 0, 0))
    f = fr
    while f < N:
        key(arm, "rotation_euler", f, (math.radians(-60), 0, 0))
        key(arm, "rotation_euler", f + 12, (math.radians(60), 0, 0))
        f += 24
    point_light((-1.0, -0.4, 0.6), 60, color=(1.0, 0.85, 0.6), radius=0.3, flicker=False)
    point_light((3.0, -1.4, 0.8), 80, color=(1.0, 0.9, 0.7), radius=0.4, flicker=False)
    camera((4.6, -4.2, 1.2), (1.6, 0.0, 0.0), lens=20, moves=[(fr / N, (4.2, -3.8, 1.0), (1.8, 0.0, 0.0)), ((fr + 20) / N, (0.6, -3.4, 0.8), (-1.6, 0.0, 0.0)), (1.0, (0.2, -3.2, 0.7), (-2.2, 0.0, 0.0))])


def shot_meet():
    m1 = MARKS[1]
    sunset(strength=0.6, sun_e=2.0)
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#2A2F36")
    ramp.color_ramp.elements[1].color = lin("#3A4048")
    R = 0.8
    L = [(2.5, 1.0, CHALK), (1.0, -1.0, MARL), (-1.0, -2.5, GAULT)]
    rock_tube(-12, 12, 0.0, R + 0.05, L, front=0.0, depth=5.0)
    # rock plug between the two machines, removed at breakthrough
    fb = int(m1 * 0.55)
    plug = box((1.2, 2.0, 2.0), (0, 1.0, 0), MARL)
    plugf = box((1.2, 0.02, 1.7), (0, 0.0, 0), MARL)
    hide_at(plug, fb)
    hide_at(plugf, fb)
    A, _ = tbm((-6, 0, 0), dirx=1, R=R)
    B, _ = tbm((6, 0, 0), dirx=-1, R=R)
    key(A, "location", 1, (-5.0, 0, 0))
    key(A, "location", fb, (-0.62, 0, 0.0))
    key(B, "location", 1, (5.0, 0, 0))
    key(B, "location", fb, (0.62, 0, 0.0))
    key(A, "location", fb + 30, (-0.62, 0, 0.0))
    key(A, "location", fb + 60, (-12, 0, 0))
    key(B, "location", fb + 30, (0.62, 0, 0.0))
    key(B, "location", fb + 60, (12, 0, 0))
    # laser guidance beams down each tunnel
    for sx in (-1, 1):
        lz = beam((sx * 11, -0.4, 0.55), (sx * 0.8, -0.4, 0.55), 0.015, LASER)
        hide_at(lz, fb)
        tgt = cyl(0.08, 0.02, (sx * 0.9, -0.42, 0.55), LASER, verts=16, rot=(0, math.radians(90), 0))
        tgt.parent = A if sx < 0 else B
        tgt.location = (0.0, -0.42, 0.55)
    fl = ball(0.6, (0, 0, 0), mat("flash_c", "#FFE29A", emit=10.0, alpha=0.7), seg=16)
    pop_in(fl, fb, 4)
    pop_out(fl, fb + 10, 10)
    t = text3d("36 cm", (0, -0.9, 1.15), size=0.4, m=YEARB)
    pop_in(t, fb + 14, 8)
    hide_at(t, m1)
    # finished tunnel: lining and a train racing through
    for j in range(40):
        x = -10 + j * 0.5
        sg = torus(R - 0.02, 0.06, (x, 0, 0), SEG, rot=(0, math.radians(90), 0))
        show_at(sg, fb + 60)
    train(-14, 14, m1 - 40, N, z=-0.55, n=8, s=1.2)
    point_light((0, -0.4, 0.5), 50, color=(1.0, 0.85, 0.6), radius=0.3, flicker=False)
    point_light((-3, -0.6, 0.6), 40, color=(1.0, 0.85, 0.6), radius=0.3, flicker=False)
    point_light((3, -0.6, 0.6), 40, color=(1.0, 0.85, 0.6), radius=0.3, flicker=False)
    camera((0.0, -5.2, 0.8), (0.0, 0.0, 0.0), lens=20, moves=[(fb / N, (0.4, -4.4, 0.6), (0.0, 0.0, 0.0)), ((m1 - 10) / N, (0.6, -3.6, 0.4), (0.0, 0.0, 0.0)), (1.0, (2.5, -3.0, 0.3), (-1.0, 0.0, -0.2))])
