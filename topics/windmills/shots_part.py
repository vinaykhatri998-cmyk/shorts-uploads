# ---------------------------------------------------------------- Windmills shots (detailed style)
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


# ---------------------------------------------------------------- Windmills
from mathutils import noise as mnoise


def tex(name, c1, c2, mortar, scale=(6, 6, 12), offset=0.5, bw=0.5, rh=0.25):
    m = facade(name, glass=c1, frame=mortar, scale=scale)
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Metallic"].default_value = 0.0
    p.inputs["Roughness"].default_value = 0.85
    br = [n for n in m.node_tree.nodes if n.type == "TEX_BRICK"][0]
    br.inputs["Color2"].default_value = lin(c2)
    br.inputs["Brick Width"].default_value = bw
    br.inputs["Row Height"].default_value = rh
    br.offset = offset
    return m


PLANK = tex("plank_w", "#8A5A34", "#7A4E2C", "#4A2E18", scale=(2, 2, 20), offset=0.0, bw=2.0, rh=0.25)
PLANK2 = tex("plank2_w", "#6E4628", "#5E3A20", "#3A2412", scale=(2, 2, 14), offset=0.0, bw=2.0, rh=0.25)
BRICKW = tex("brick_w", "#B9A58A", "#A8937A", "#7E6E5C", scale=(10, 10, 24))
WOODW = mat("wood_w", "#7A5232", rough=0.8, noise=("#5E3E24", 10))
CLOTH = mat("cloth_w", "#E8DCC2", rough=0.95)
STONEM = mat("stone_w", "#9C968C", rough=0.9, noise=("#7E786E", 8))
GRASSW = mat("grass_w", "#7FA556", rough=0.95, noise=("#6A9046", 4))
WHEAT = mat("wheat_w", "#D9B45A", rough=0.95, noise=("#C49E46", 30))
FIELD2 = mat("field2_w", "#9DB85E", rough=0.95, noise=("#88A24C", 30))
TURB = mat("turb_w", "#F2F3F4", rough=0.35)
TURBG = mat("turbg_w", "#C9CDD2", rough=0.4, metal=0.3)
CAPM = mat("cap_w", "#4E3A2A", rough=0.7)
AIR = mat("air_w", "#4FD8FF", emit=2.5)
AIR.shadow_method = "NONE"
CLOUDW = mat("cloud_w", "#7E8794", rough=1.0)


def hills(seed=1.0, step=0.3, extent=40):
    def hz(x, y):
        return mnoise.noise(Vector((x * 0.08, y * 0.08, seed))) * 2.2 + mnoise.noise(Vector((x * 0.25, y * 0.25, seed + 5))) * 0.4 + 0.05 * y
    nx = int(2 * extent / step) + 1
    verts, faces, mi = [], [], []
    for j in range(nx):
        for i in range(nx):
            x, y = -extent + i * step, -extent * 0.5 + j * step
            verts.append((x, y, hz(x, y) - hz(0, 0)))
    for j in range(nx - 1):
        for i in range(nx - 1):
            a = j * nx + i
            faces.append((a, a + 1, a + nx + 1, a + nx))
            cx, cy = -extent + i * step, -extent * 0.5 + j * step
            k = int(math.floor((cx + 0.6 * cy) / 4.0 + 100)) % 4
            mi.append(0 if (abs(cx) < 3.5 and abs(cy) < 3.5) else (0, 1, 2, 0)[k])
    me = bpy.data.meshes.new("hills")
    me.from_pydata(verts, [], faces)
    for m in (GRASSW, WHEAT, FIELD2):
        me.materials.append(m)
    for p, k in zip(me.polygons, mi):
        p.material_index = k
        p.use_smooth = True
    o = bpy.data.objects.new("hills", me)
    bpy.context.collection.objects.link(o)
    return lambda x, y: hz(x, y) - hz(0, 0)


def lattice_sails(R=2.6, w=0.55, cloth=True, n=4):
    """Hub empty with n lattice sails in its local XZ plane (spin about local Y)."""
    H = empty((0, 0, 0))
    for k in range(n):
        a = k * math.tau / n
        A = empty((0, 0, 0))
        A.parent = H
        A.rotation_euler = (0, a, 0)
        st = box((0.08, 0.08, R), (0, 0, R / 2), WOODW)
        st.parent = A
        for j in range(7):
            z = 0.6 + j * (R - 0.7) / 6
            bar = box((w, 0.04, 0.03), (w / 2, 0, z), WOODW)
            bar.parent = A
        sd = box((0.03, 0.04, R - 0.6), (w, 0, 0.6 + (R - 0.6) / 2), WOODW)
        sd.parent = A
        if cloth:
            c = box((w - 0.04, 0.015, R - 0.7), (w / 2, 0.02, 0.6 + (R - 0.6) / 2), CLOTH)
            c.parent = A
    return H


def post_mill(loc):
    M = empty(loc)
    # trestle and post (fixed)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        beam((sx * 0.9, sy * 0.9, 0.15), (0, 0, 1.2), 0.1, WOODW)
        box((0.35, 0.35, 0.3), (sx * 0.9 + loc[0], sy * 0.9 + loc[1], 0.15), STONEM)
    cyl(0.14, 1.8, (loc[0], loc[1], 1.0), WOODW, verts=12)
    # the body turns on the post
    B = empty((loc[0], loc[1], 1.9))
    body = box((1.5, 1.9, 2.0), (0, 0, 1.0), PLANK, bevel=0.03)
    roof = cyl(1.1, 1.9, (0, 0, 2.2), PLANK2, verts=3, rot=(math.radians(90), 0, 0))
    roof.scale = (0.75, 1.0, 1.0)
    for o in (body, roof):
        o.parent = B
    # side opening shows the millstone
    win = box((0.02, 0.7, 0.6), (0.76, 0.2, 0.6), mat("dark_w", "#2A1C12"))
    win.parent = B
    ms = cyl(0.3, 0.1, (0.7, 0.2, 0.45), STONEM, verts=24)
    ms.parent = B
    tail = beam((0, 1.0, 0.1), (0, 3.4, -1.8), 0.09, WOODW)
    tail.parent = B
    S = lattice_sails()
    S.parent = B
    S.location = (0, -1.1, 1.5)
    return B, S, ms, tail


def spin_y(o, f0, f1, turns, base=(0, 0, 0)):
    key(o, "rotation_euler", f0, base)
    key(o, "rotation_euler", f1, (base[0], base[1] + turns * math.tau, base[2]))
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def wind_streaks(n=30, ang=0.0, f0=1, f1=None, seed=3, area=6, z=(1, 5), speed=26, center=(0, 0)):
    f1 = f1 or N
    rnd = random.Random(seed)
    d = Vector((math.sin(ang), math.cos(ang), 0))
    for i in range(n):
        off = rnd.uniform(-area, area)
        zz = rnd.uniform(*z)
        side = Vector((d.y, -d.x, 0)) * off
        p0 = Vector((center[0], center[1], zz)) + side - d * 8
        p1 = p0 + d * 16
        st = box((0.04, 1.4, 0.04), tuple(p0), WINDM, rot=(0, 0, -ang))
        hide_at(st, 1) if f0 > 1 else None
        if f0 > 1:
            show_at(st, f0)
        t = f0 + rnd.randint(0, speed)
        key(st, "location", f0, tuple(p0), ease=False)
        while t < f1:
            key(st, "location", t, tuple(p0), ease=False)
            key(st, "location", t + speed, tuple(p1), ease=False)
            t += speed + 1
        if f1 < N:
            hide_at(st, f1)


def shot_post():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-40))
    s.data.color = (1.0, 0.95, 0.85)
    hills()
    B, S, ms, tail = post_mill((0, 0, 0))
    # sails turn in the first wind, stop when it shifts, the miller pushes the mill round
    turn = math.radians(70)
    spin_y(S, 1, m1 + 10, -(m1 + 10) / 70)
    key(ms, "rotation_euler", 1, (0, 0, 0))
    key(ms, "rotation_euler", m1 + 10, (0, 0, -(m1 + 10) / 70 * math.tau))
    wind_streaks(26, ang=0.0, f0=1, f1=m1 + 10, seed=3, center=(0, -2))
    wind_streaks(26, ang=turn, f0=m1 + 20, seed=4, center=(0, -2))
    p = person(0, 3.6, -0.05, s=1.4)
    p.parent = B
    p.location = (0.25, 3.3, -2.0)
    key(B, "rotation_euler", 1, (0, 0, 0))
    key(B, "rotation_euler", m1 + 60, (0, 0, 0))
    key(B, "rotation_euler", N - 70, (0, 0, turn))
    hide_at(p, N - 60)
    camera((4.4, -5.8, 2.4), (0.0, 0.0, 2.8), lens=22, moves=[(m1 / N, (4.0, -5.4, 2.6), (0.0, 0.0, 2.8)), (1.0, (5.4, -4.4, 3.2), (0.0, 0.6, 2.4))])


def shot_tower():
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-40))
    s.data.color = (1.0, 0.95, 0.85)
    hills(seed=3.0)
    cyl(1.5, 5.0, (0, 0, 2.5), BRICKW, verts=8, r2=1.0, smooth=False)
    cyl(1.7, 0.12, (0, 0, 2.0), WOODW, verts=8)
    box((0.5, 0.05, 0.9), (0, -1.35, 0.45), mat("door_w", "#3A2616"))
    C = empty((0, 0, 5.0))
    cap = ball(1.15, (0, 0, 0), CAPM, seg=24, squash=0.75)
    cap.parent = C
    cap.location = (0, 0, 0.05)
    S = lattice_sails(R=3.2, w=0.6)
    S.parent = C
    S.location = (0, -1.25, 0.2)
    # fantail: small rotor on a frame at the back of the cap
    for sx in (-1, 1):
        fr = beam((sx * 0.4, 0.6, 0.0), (0, 1.9, 0.9), 0.05, WOODW)
        fr.parent = C
    F = empty((0, 0, 0))
    F.parent = C
    F.location = (0, 1.95, 0.9)
    F.rotation_euler = (0, 0, math.radians(90))
    for k in range(6):
        a = k * math.tau / 6
        A = empty((0, 0, 0))
        A.parent = F
        A.rotation_euler = (0, a, 0)
        bl = box((0.18, 0.03, 0.6), (0, 0, 0.35), CLOTH)
        bl.rotation_euler = (0, 0, math.radians(25))
        bl.parent = A
    turn = math.radians(-65)
    f_shift = 70
    f_done = int(N * 0.8)
    spin_y(S, 1, N, -N / 55)
    wind_streaks(26, ang=0.0, f0=1, f1=f_shift, seed=3, center=(0, 1), z=(3, 8), area=4)
    wind_streaks(26, ang=-turn, f0=f_shift + 5, seed=4, center=(0, 1), z=(3, 8), area=4)
    key(C, "rotation_euler", 1, (0, 0, 0))
    key(C, "rotation_euler", f_shift + 15, (0, 0, 0))
    key(C, "rotation_euler", f_done, (0, 0, -turn))
    key(F, "rotation_euler", 1, (0, 0, math.radians(90)))
    key(F, "rotation_euler", f_shift + 10, (0, 0, math.radians(90)))
    key(F, "rotation_euler", f_done, (0, 14 * math.tau, math.radians(90)))
    gl = torus(0.75, 0.04, (0, 0, 0), AIR, rot=(0, math.radians(90), 0))
    gl.parent = F
    show_at(gl, f_shift + 10)
    hide_at(gl, f_done)
    camera((5.2, -7.5, 5.6), (0.0, 0.0, 4.6), lens=22, moves=[(0.3, (4.6, -6.0, 6.4), (0.0, 0.5, 5.2)), (1.0, (6.2, -4.4, 7.2), (0.0, 0.6, 5.0))])


def airfoil(chord=3.0, t=0.14, span=1.2, m=TURB, camber=0.06):
    pts = []
    n = 30
    for i in range(n + 1):
        x = (1 - math.cos(math.pi * i / n)) / 2
        yt = 5 * t * (0.2969 * math.sqrt(x) - 0.126 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
        yc = camber * 4 * x * (1 - x)
        pts.append((x, yc + yt))
    low = []
    for i in range(n - 1, 0, -1):
        x = (1 - math.cos(math.pi * i / n)) / 2
        yt = 5 * t * (0.2969 * math.sqrt(x) - 0.126 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
        yc = camber * 4 * x * (1 - x)
        low.append((x, yc - yt))
    prof = pts + low
    verts = [((x - 0.35) * chord, -span / 2, z * chord) for x, z in prof] + [((x - 0.35) * chord, span / 2, z * chord) for x, z in prof]
    k = len(prof)
    faces = [tuple(range(k))[::-1], tuple(range(k, 2 * k))]
    for i in range(k):
        j = (i + 1) % k
        faces.append((i, j, j + k, i + k))
    me = bpy.data.meshes.new("foil")
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("foil", me)
    bpy.context.collection.objects.link(o)
    return o


def shot_blade():
    sunset(strength=0.9, sun_e=3.0)
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#BFD3E6")
    ramp.color_ramp.elements[1].color = lin("#5F86B5")
    fl = int(N * 0.38)
    hills(seed=9.0)
    # flat sail: air just slams into it
    plate = box((0.06, 1.2, 1.6), (-3.0, 0, 3.0), CLOTH, bevel=0.01)
    for i in range(10):
        z = 2.3 + i * 0.15
        stream([(-6.5, 0, z), (-3.2, 0, z), (-3.15, 0, z + (0.3 if i > 4 else -0.3))], 6, AIR, t0=1 + i * 2, every=10, travel=24, r=0.05, t1=fl)
    pa = beam((-2.9, 0, 3.0), (-2.3, 0, 3.0), 0.08, YEARB)
    pop_in(pa, 20, 8)
    hide_at(plate, fl)
    hide_at(pa, fl)
    # wing-shaped blade: air speeds over the curved top, pressure drops, the blade is pulled
    foil = airfoil(chord=3.2, t=0.13, span=1.2, camber=0.07)
    foil.location = (0, 0, 3.0)
    foil.rotation_euler = (0, math.radians(-8), 0)
    show_at(foil, fl)
    for i in range(12):
        dz = -0.9 + i * 0.16
        top = dz > 0.0
        path = [(-4.5, 0, 3.0 + dz), (-1.2, 0, 3.0 + dz + (0.18 if top else -0.05)), (0.3, 0, 3.0 + dz + (0.28 if top else -0.02)), (2.2, 0, 3.0 + dz + (0.05 if top else -0.1)), (4.5, 0, 3.0 + dz - 0.25)]
        stream(path, 12, AIR, t0=fl + 4 + i, every=12 if top else 18, travel=28 if top else 42, r=0.06)
    lift = beam((0.2, -0.65, 3.4), (0.2, -0.65, 4.8), 0.1, YEARB)
    show_at(lift, fl + 70)
    tip = cyl(0.2, 0.3, (0.2, -0.65, 4.95), YEARB, verts=16, r2=0.0)
    show_at(tip, fl + 70)
    camera((-2.4, -3.0, 3.3), (-3.2, 0.0, 3.0), lens=22, moves=[(fl / N, (-2.2, -2.8, 3.3), (-3.2, 0.0, 3.0)), ((fl + 20) / N, (0.5, -4.4, 3.6), (0.0, 0.0, 3.4)), (1.0, (0.7, -4.1, 3.7), (0.0, 0.0, 3.5))])


def turbine(loc, s=1.0, pitch_at=None, yaw=None):
    x, y, z = loc
    cyl(0.32 * s, 10 * s, (x, y, z + 5 * s), TURB, verts=32, r2=0.18 * s)
    Y = empty((x, y, z + 10.1 * s))
    nac = box((0.5 * s, 1.5 * s, 0.5 * s), (0, 0.3 * s, 0), TURB, bevel=0.12 * s)
    nac.parent = Y
    hub = ball(0.3 * s, (0, -0.55 * s, 0), TURB, seg=20)
    hub.scale = (1, 1.4, 1)
    hub.parent = Y
    R = empty((0, 0, 0))
    R.parent = Y
    R.location = (0, -0.75 * s, 0)
    blades = []
    for k in range(3):
        A = empty((0, 0, 0))
        A.parent = R
        A.rotation_euler = (0, k * math.tau / 3, 0)
        P = empty((0, 0, 0))
        P.parent = A
        b = cyl(0.22 * s, 5.2 * s, (0, 0, 2.8 * s), TURB, verts=12, r2=0.05 * s)
        b.scale = (1.0, 0.28, 1.0)
        b.parent = P
        blades.append(P)
    return Y, R, blades


def shot_turbine():
    m1 = MARKS[1]
    sunset(strength=1.0, sun_e=3.6)
    s = sun_obj()
    s.rotation_euler = (math.radians(55), 0, math.radians(-40))
    s.data.color = (1.0, 0.95, 0.85)
    hills(seed=7.0)
    Y, R, blades = turbine((0, 0, 0))
    rnd = random.Random(3)
    for i in range(10):
        x, y = rnd.uniform(-30, 30), rnd.uniform(15, 40)
        if abs(x) < 4:
            continue
        yy, rr, _ = turbine((x, y, -0.5), s=rnd.uniform(0.8, 1.0))
        spin_y(rr, 1, N, -N / rnd.uniform(70, 90), base=(0, rnd.uniform(0, 3), 0))
    # glowing cable down the tower to the grid
    cb = beam((0, 0, 10.0), (0, 0, 0.1), 0.06, AIR)
    pop_in(cb, 30, 20)
    stream([(0, -0.35, 10), (0, -0.35, 0.3), (6, -0.35, 0.3)], 18, YEARB, t0=40, every=8, travel=40, r=0.09)
    # sensors steer the head into the wind, then the blades twist as a storm comes
    fy = int(N * 0.35)
    key(Y, "rotation_euler", 1, (0, 0, math.radians(25)))
    key(Y, "rotation_euler", fy, (0, 0, math.radians(25)))
    key(Y, "rotation_euler", fy + 50, (0, 0, 0))
    vane = cyl(0.03, 0.4, (0.1, 0.9, 0.45), TURBG, verts=6)
    vane.parent = Y
    fp = int(N * 0.6)
    for b in blades:
        key(b, "rotation_euler", 1, (0, 0, 0))
        key(b, "rotation_euler", fp, (0, 0, 0))
        key(b, "rotation_euler", fp + 30, (0, 0, math.radians(70)))
    key(R, "rotation_euler", 1, (0, 0, 0))
    key(R, "rotation_euler", fp, (0, -fp / 45 * math.tau, 0))
    key(R, "rotation_euler", N, (0, -fp / 45 * math.tau - (N - fp) / 120 * math.tau, 0))
    for fc in R.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    for i in range(8):
        c = ball(rnd.uniform(3, 5), (rnd.uniform(-15, 15), rnd.uniform(10, 25), rnd.uniform(14, 18)), CLOUDW, seg=10, squash=0.35)
        pop_in(c, fp - 40 + i * 4, 30)
    wind_streaks(30, ang=0.0, f0=1, seed=5, center=(0, 3), z=(6, 14), area=5)
    camera((7.0, -12.0, 6.0), (0.0, 0.0, 8.0), lens=22, moves=[(fy / N, (6.4, -11.0, 7.0), (0.0, 0.0, 9.0)), ((fp - 10) / N, (3.0, -6.5, 11.0), (0.0, -0.5, 10.0)), (1.0, (3.6, -7.5, 11.4), (0.0, -0.5, 10.0))])
