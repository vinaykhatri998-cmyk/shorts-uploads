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


# ---------------------------------------------------------------- Parachutes
SILKA = mat("silka_p", "#F4EBD8", rough=0.6, noise=("#E6DAC2", 20))
SILKB = mat("silkb_p", "#C8463A", rough=0.6, noise=("#B23A30", 20))
NYLA = mat("nyla_p", "#F2B632", rough=0.45)
NYLB = mat("nylb_p", "#E8EEF2", rough=0.45)
RAMA = mat("rama_p", "#E8452C", rough=0.4)
RAMB = mat("ramb_p", "#2E5EAA", rough=0.4)
RIB = mat("rib_p", "#1E2A3A", rough=0.6)
CORD = mat("cord_p", "#E9E4D8", rough=0.7)
SKIN = mat("skin_p", "#D9A07A", rough=0.6)
SUIT = mat("suit_p", "#3A4A5A", rough=0.7)
SUIT2 = mat("suit2_p", "#6A5236", rough=0.8)
HELM = mat("helm_p", "#2A2E34", rough=0.3, metal=0.2)
PACK = mat("pack_p", "#5E6A3A", rough=0.8, noise=("#4E5A30", 10))
HANDLE = mat("handle_p", "#E8452C", rough=0.3, metal=0.4)
SPRING = mat("spring_p", "#C9CED4", rough=0.25, metal=0.9)
BASKET = mat("basket_p", "#A97C48", rough=0.9, noise=("#8A6236", 14))
CLOUD = mat("cloud_p", "#FFFFFF", rough=1.0, emit=0.15)
AIRP = mat("air_p", "#9FE8FF", emit=2.5, alpha=0.85)
AIRP.shadow_method = "NONE"
FIELDS = [mat("fld%d_p" % i, c, rough=0.95, noise=(c2, 8)) for i, (c, c2) in enumerate(
    [("#8FB05A", "#7E9E4E"), ("#C9B26A", "#B8A05A"), ("#6E9A4A", "#5E8A3E"), ("#A7C06E", "#96AE5E"), ("#B58E5A", "#A47E4E")])]
TREE = mat("tree_p", "#3E6E3A", rough=0.9)
TREE2 = mat("tree2_p", "#56843E", rough=0.9)
PLANEB = mat("planeb_p", "#8A9A6A", rough=0.6)
PLANEW = mat("planew_p", "#C9B98A", rough=0.7)
SMOKEP = mat("smokep_p", "#3A3A3A", rough=1.0, alpha=0.7)
SMOKEP.shadow_method = "NONE"
FIREP = mat("firep_p", "#FF7A1A", emit=5.0)


def sky_day(strength=1.0):
    w = bpy.context.scene.world.node_tree
    ramp = [n for n in w.nodes if n.type == "VALTORGB"][0]
    ramp.color_ramp.elements[0].color = lin("#DCEAF4")
    ramp.color_ramp.elements[1].color = lin("#4F8CC9")
    ramp.color_ramp.elements[1].position = 0.6
    w.nodes["Background"].inputs["Strength"].default_value = strength
    s = sun_obj()
    s.rotation_euler = (math.radians(40), 0, math.radians(-35))
    s.data.energy = 3.6


def cloud(loc, s=1.0, seed=0):
    rnd = random.Random(seed)
    out = []
    for i in range(7):
        r = s * rnd.uniform(0.6, 1.1)
        out.append(ball(r, (loc[0] + rnd.uniform(-1.4, 1.4) * s, loc[1] + rnd.uniform(-0.6, 0.6) * s, loc[2] + rnd.uniform(-0.1, 0.4) * s), CLOUD, seg=14, squash=0.7))
    return out


def farmland(z=-80.0, seed=3, size=1000, cell=12.0, trees=900):
    """Patchwork fields as one mesh (fast), plus round trees."""
    rnd = random.Random(seed)
    k = int(size / cell)
    g = cell * 0.03
    verts, faces, fm = [], [], []
    for i in range(k):
        for j in range(k):
            x0, y0 = -size / 2 + i * cell + g, -size / 2 + 30 + j * cell + g
            x1, y1 = x0 + cell - 2 * g, y0 + cell - 2 * g
            n0 = len(verts)
            verts += [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
            faces.append((n0, n0 + 1, n0 + 2, n0 + 3))
            fm.append(rnd.randrange(len(FIELDS)))
    me = bpy.data.meshes.new("farm")
    me.from_pydata(verts, [], faces)
    for m in FIELDS:
        me.materials.append(m)
    for p, i in zip(me.polygons, fm):
        p.material_index = i
    o = bpy.data.objects.new("farm", me)
    bpy.context.collection.objects.link(o)
    box((20000, 20000, 0.1), (0, 30, z - 0.08), mat("hedge_p", "#4E6E3A", rough=0.95))
    objs = [o]
    tv, tf, tm = [], [], []
    for i in range(trees):
        x, y = rnd.uniform(-size / 2, size / 2), rnd.uniform(-size / 2 + 30, size / 2 + 30)
        h = rnd.uniform(1.0, 2.2)
        n0 = len(tv)
        tv += [(x - h * 0.5, y, z), (x + h * 0.5, y - h * 0.4, z), (x + h * 0.2, y + h * 0.5, z), (x, y, z + h * 1.4)]
        tf += [(n0, n0 + 1, n0 + 3), (n0 + 1, n0 + 2, n0 + 3), (n0 + 2, n0, n0 + 3)]
        tm += [i % 2] * 3
    tme = bpy.data.meshes.new("trees")
    tme.from_pydata(tv, [], tf)
    tme.materials.append(TREE)
    tme.materials.append(TREE2)
    for p, i in zip(tme.polygons, tm):
        p.material_index = i
    t = bpy.data.objects.new("trees", tme)
    bpy.context.collection.objects.link(t)
    return [o, t]


def dome(R=2.0, H=1.1, n=16, sub=3, rings=8, vent=0.0, mats=(SILKA, SILKB), billow=0.05, a1deg=80):
    """Round canopy, rim at z=0, apex at z=H. vent = hole radius as a fraction of R."""
    a1 = math.radians(a1deg)
    t0 = vent * 0.9
    m = n * sub
    verts, faces, fm = [], [], []
    ring_ts = [t0 + (1 - t0) * k / rings for k in range(rings + 1)]
    if t0 == 0:
        ring_ts = ring_ts[1:]
        verts.append((0, 0, H))
    base = len(verts)
    for t in ring_ts:
        rr = R * math.sin(t * a1) / math.sin(a1)
        zz = H * (math.cos(t * a1) - math.cos(a1)) / (1 - math.cos(a1))
        for q in range(m):
            ph = q / m * math.tau
            frac = (q % sub) / sub
            b = 1 + billow * math.sin(math.pi * frac) * t
            verts.append((rr * b * math.cos(ph), rr * b * math.sin(ph), zz + 0.04 * math.sin(math.pi * frac) * t))
    if t0 == 0:
        for q in range(m):
            faces.append((0, base + q, base + (q + 1) % m))
            fm.append((q // sub) % 2)
    for r in range(len(ring_ts) - 1):
        for q in range(m):
            a = base + r * m + q
            b2 = base + r * m + (q + 1) % m
            faces.append((a, b2, b2 + m, a + m))
            fm.append((q // sub) % 2)
    me = bpy.data.meshes.new("dome")
    me.from_pydata(verts, [], faces)
    for mt in mats:
        me.materials.append(mt)
    for p, i in zip(me.polygons, fm):
        p.material_index = i
        p.use_smooth = True
    o = bpy.data.objects.new("dome", me)
    bpy.context.collection.objects.link(o)
    return o


def jumper(suit=SUIT, arms_up=True, s=1.0):
    """Empty at the harness point (shoulders); body hangs below."""
    J = empty((0, 0, 0))
    def part(o):
        o.parent = J
        return o
    part(cyl(0.17 * s, 0.62 * s, (0, 0, -0.33 * s), suit, verts=14))
    part(ball(0.17 * s, (0, 0, -0.64 * s), suit, seg=12))
    part(ball(0.13 * s, (0, 0, 0.12 * s), SKIN, seg=14))
    hm = part(ball(0.145 * s, (0, 0.0, 0.16 * s), HELM, seg=14))
    hm.scale = (1, 1, 0.85)
    for sx in (-1, 1):
        part(beam((sx * 0.12 * s, 0, -0.62 * s), (sx * 0.14 * s, -0.1 * s, -1.25 * s), 0.11 * s, suit))
        part(box((0.12 * s, 0.24 * s, 0.08 * s), (sx * 0.14 * s, -0.16 * s, -1.28 * s), HELM))
        if arms_up:
            part(beam((sx * 0.17 * s, 0, -0.08 * s), (sx * 0.26 * s, 0.02 * s, 0.42 * s), 0.08 * s, suit))
        else:
            part(beam((sx * 0.17 * s, 0, -0.08 * s), (sx * 0.24 * s, 0.0, -0.55 * s), 0.08 * s, suit))
        part(beam((sx * 0.1 * s, -0.17 * s, -0.05 * s), (sx * 0.1 * s, -0.17 * s, -0.6 * s), 0.03 * s, PACK))
    return J


def canopy_group(R=2.0, H=1.2, L=3.2, vent=0.0, mats=(SILKA, SILKB), n=16):
    """Empty at the harness point; canopy rim at z = L, lines converge at the origin."""
    C = empty((0, 0, 0))
    d = dome(R, H, n=n, vent=vent, mats=mats)
    d.parent = C
    d.location = (0, 0, L)
    for q in range(n):
        ph = q / n * math.tau
        ln = beam((R * math.cos(ph), R * math.sin(ph), L), (0.1 * math.cos(ph), 0.1 * math.sin(ph), 0.05), 0.012, CORD)
        ln.parent = C
    return C, d


def round_chute(R=2.0, H=1.2, L=3.2, vent=0.0, mats=(SILKA, SILKB), n=16, suit=SUIT):
    """Empty G at the canopy rim centre; jumper hangs at z = -L."""
    G = empty((0, 0, 0))
    C, d = canopy_group(R, H, L, vent, mats, n)
    C.parent = G
    C.location = (0, 0, -L)
    J = jumper(suit=suit)
    J.parent = G
    J.location = (0, 0, -L)
    return G, C, d, J


def tree_of(o):
    return [o] + list(o.children_recursive)


def hide_all(o, f):
    for x in tree_of(o):
        if x.type != "EMPTY":
            hide_at(x, f)


def show_all(o, f):
    for x in tree_of(o):
        if x.type != "EMPTY":
            show_at(x, f)


def puff(loc0, loc1, f, m=AIRP, r=0.12, life=24):
    b = ball(r, loc0, m, seg=10)
    key(b, "scale", 1, (0, 0, 0))
    key(b, "scale", max(1, f), (0, 0, 0))
    key(b, "scale", f + 4, (1, 1, 1))
    key(b, "location", f, loc0)
    key(b, "location", f + life, loc1)
    key(b, "scale", f + life - 4, (1.4, 1.4, 1.4))
    key(b, "scale", f + life, (0, 0, 0))
    return b


def balloon(Req=2.4):
    B = empty((0, 0, 0))
    a1 = 150
    env = dome(Req * math.sin(math.radians(a1)), Req * (1 - math.cos(math.radians(a1))), n=12, sub=3, rings=14, a1deg=a1,
               mats=(mat("bal1_p", "#E8B23A", rough=0.5), mat("bal2_p", "#2E5EAA", rough=0.5)), billow=0.03)
    env.parent = B
    env.location = (0, 0, Req - Req * (1 - math.cos(math.radians(a1))))
    t = torus(Req * 0.5, 0.05, (0, 0, -Req * 0.87), mat("ring_p", "#6A4A2A"))
    t.parent = B
    return B


def sky_props(seed=1, ground_z=-80.0):
    rnd = random.Random(seed)
    for i in range(10):
        cloud((rnd.uniform(-16, 16), rnd.uniform(8, 30), rnd.uniform(-8, 14)), s=rnd.uniform(1.2, 2.4), seed=i + seed)
    farmland(z=ground_z, seed=seed)


def shot_balloon():
    sky_day()
    sky_props(seed=1)
    fc = 75
    B = balloon(2.4)
    B.location = (0, 0, 9.0)
    rope = cyl(0.03, 1.5, (0, 0, 6.2), CORD, verts=6)
    hide_at(rope, fc)
    key(B, "location", 1, (0, 0, 9.0))
    key(B, "location", fc, (0, 0, 9.15))
    key(B, "location", N, (0, 0, 16.0))
    P = empty((0, 0, 0))
    C, d = canopy_group(R=2.0, H=1.1, L=2.4, mats=(SILKA, SILKB))
    C.parent = P
    J = jumper(suit=SUIT2, arms_up=True, s=0.9)
    J.parent = P
    bk = cyl(0.36, 0.5, (0, 0, -0.6), BASKET, verts=16)
    bk.parent = P
    for q in range(4):
        ph = q / 4 * math.tau + 0.4
        bl = beam((0.33 * math.cos(ph), 0.33 * math.sin(ph), -0.38), (0.05 * math.cos(ph), 0.05 * math.sin(ph), 0.05), 0.012, CORD)
        bl.parent = P
    fo, fo2 = fc + 20, fc + 70
    key(C, "scale", 1, (0.14, 0.14, 1.0))
    key(C, "scale", fo, (0.14, 0.14, 1.0))
    key(C, "scale", fo + 25, (0.6, 0.6, 1.0))
    key(C, "scale", fo2, (1.0, 1.0, 1.0))
    key(d, "scale", 1, (1, 1, 2.2))
    key(d, "scale", fo, (1, 1, 2.2))
    key(d, "scale", fo2, (1, 1, 1))
    key(P, "location", 1, (0, 0, 2.95))
    key(P, "location", fc, (0, 0, 2.95))
    key(P, "location", fo + 10, (0, 0, 0.4))
    key(P, "location", N, (0, 0, -2.6))
    f = fo2
    k = 0
    while f < N:
        key(P, "rotation_euler", f, (0, math.radians(6 if k % 2 else -6), 0))
        f += 45
        k += 1
    t = text3d("1797", (-1.0, -2.0, 4.3), size=1.1, m=YEARB, rot=(math.radians(90), 0, math.radians(30)), extrude=0.12)
    pop_in(t, 10, 8)
    camera((5.6, -9.4, 5.6), (0.0, 0.0, 5.2), lens=26,
           moves=[(fc / N, (5.6, -9.4, 5.4), (0.0, 0.0, 4.6)), ((fo2 + 10) / N, (6.0, -9.5, 3.4), (0.0, 0.0, 1.8)), (1.0, (5.0, -8.0, 1.6), (0.0, 0.0, -0.4))])


def shot_vent():
    sky_day()
    sky_props(seed=2)
    fs = 202
    G1, C1, d1, J1 = round_chute(R=2.0, H=1.2, L=3.2, mats=(SILKA, SILKB))
    G2, C2, d2, J2 = round_chute(R=2.0, H=1.2, L=3.2, vent=0.16, mats=(SILKA, SILKB))
    for G in (G1, G2):
        G.location = (0, 0, 3.0)
    hide_all(G1, fs)
    show_all(G2, fs)
    amp = 22
    key(G1, "rotation_euler", 1, (0, 0, 0))
    ext = []
    f, sgn = 22, 1
    while f < fs - 10:
        key(G1, "rotation_euler", f, (0, math.radians(sgn * amp), 0))
        ext.append((f, sgn))
        f += 30
        sgn = -sgn
    key(G1, "rotation_euler", fs, (0, 0, 0))
    # air spills out from the high side of the rim at each swing
    for f, sgn in ext:
        for i in range(6):
            a = random.Random(f + i).uniform(-0.5, 0.5)
            b = puff((-sgn * 1.9, a, 0.1), (-sgn * 3.6, a * 1.8, 1.2), f - 16 + i * 3, r=0.2)
            b.parent = G1
    key(G2, "rotation_euler", fs, (0, 0, 0))
    for f, a in ((232, 12), (262, -6), (292, 2.5), (322, 0)):
        key(G2, "rotation_euler", f, (0, math.radians(a), 0))
    rnd = random.Random(7)
    for i in range(40):
        f = 232 + i * 3
        if f > N - 10:
            break
        x, y = rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12)
        b = puff((x * 4, y * 4, 0.3), (x, y, 3.2), f, r=0.1, life=26)
        b.parent = G2
    camera((5.0, -8.6, 2.2), (0.0, 0.0, 1.4), lens=28,
           moves=[((fs - 20) / N, (5.0, -8.6, 2.4), (0.0, 0.0, 1.4)), ((fs + 30) / N, (3.6, -6.4, 7.6), (0.0, 0.0, 3.4)),
                  (0.8, (3.6, -6.4, 7.4), (0.0, 0.0, 3.0)), (1.0, (4.6, -8.2, 3.2), (0.0, 0.0, 1.6))])


def biplane():
    A = empty((0, 0, 0))
    def p(o):
        o.parent = A
        return o
    p(cyl(0.35, 3.2, (0, 0, 0), PLANEB, verts=16, rot=(math.radians(90), 0, 0), r2=0.15))
    for z in (-0.35, 0.55):
        p(box((5.0, 0.8, 0.08), (0, 0.6, z), PLANEW, bevel=0.03))
    for x in (-1.8, 1.8):
        for y in (0.35, 0.85):
            p(cyl(0.03, 0.9, (x, y, 0.1), PLANEB, verts=6))
    p(box((1.6, 0.5, 0.06), (0, -1.45, 0.05), PLANEW))
    p(box((0.06, 0.5, 0.6), (0, -1.45, 0.35), PLANEB))
    pr = empty((0, 1.65, 0))
    pr.parent = A
    bl = box((0.12, 0.04, 1.3), (0, 0, 0), mat("prop_p", "#5A3A22"))
    bl.parent = pr
    spin(pr, 1, N / 4)
    return A


def shot_pack():
    sky_day()
    fp, fs, fd, fo = 196, 229, 300, 361
    # everything except the pilot rises, so he appears to fall
    W = empty((0, 0, 0))
    rnd = random.Random(5)
    for i in range(26):
        for o in cloud((rnd.uniform(-14, 14), rnd.uniform(-2, 26), rnd.uniform(-60, 4)), s=rnd.uniform(1.0, 2.2), seed=30 + i):
            o.parent = W
    for o in farmland(z=-140.0, seed=6):
        o.parent = W
    key(W, "location", 1, (0, 0, 0))
    key(W, "location", fd + 30, (0, 0, 52))
    key(W, "location", N, (0, 0, 54))
    for fc in W.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    # burning biplane falling away in the distance
    A = biplane()
    key(A, "location", 1, (-4.5, 9.0, 2.0))
    key(A, "rotation_euler", 1, (math.radians(-35), math.radians(20), 0))
    key(A, "location", 150, (-7.0, 15.0, -9.0))
    key(A, "rotation_euler", 150, (math.radians(-60), math.radians(140), 0))
    hide_all(A, 151)
    for i in range(30):
        f = 2 + i * 5
        t = f / 150
        x, y, z = -4.5 - 2.5 * t, 9.0 + 6 * t, 2.0 - 11 * t
        puff((x, y + 0.6, z), (x - 0.5, y, z + 3.0), f, m=SMOKEP, r=0.35, life=30)
        puff((x, y + 0.8, z), (x, y + 0.6, z + 0.6), f, m=FIREP, r=0.18, life=8)
    # the pilot, belly to earth, back (and pack) facing up
    P = empty((0, 0, 0))
    J = jumper(suit=mat("suitp_p", "#8A6A44", rough=0.8), arms_up=True)
    J.parent = P
    for o in J.children:
        if o.data and o.data.materials and o.data.materials[0] == HELM and o.scale[2] < 0.9:
            o.data.materials[0] = mat("leath_p", "#5A3A22", rough=0.5)
    gg = box((0.2, 0.06, 0.05), (0, -0.12, 0.14), mat("gog_p", "#9FD3E6", rough=0.1, metal=0.6), bevel=0.02)
    gg.parent = J
    pk = box((0.34, 0.15, 0.44), (0, 0.18, -0.3), PACK, bevel=0.04)
    pk.parent = J
    flap = box((0.36, 0.04, 0.24), (0, 0.27, -0.2), PACK, bevel=0.02)
    flap.parent = J
    key(flap, "location", fs - 2, (0, 0.27, -0.2))
    key(flap, "location", fs + 8, (0, 0.55, 0.25))
    key(flap, "rotation_euler", fs - 2, (0, 0, 0))
    key(flap, "rotation_euler", fs + 8, (math.radians(-70), 0, 0))
    hd = torus(0.06, 0.018, (0.12, -0.2, -0.3), HANDLE, rot=(math.radians(90), 0, 0))
    hd.parent = J
    key(hd, "location", fp, (0.12, -0.2, -0.3))
    key(hd, "location", fp + 10, (0.42, -0.35, -0.55))
    pop_out(hd, fp + 24, 6)
    key(P, "rotation_euler", 1, (math.radians(88), 0, 0))
    key(P, "rotation_euler", fo - 20, (math.radians(80), 0, 0))
    key(P, "rotation_euler", fo + 5, (math.radians(-8), 0, 0))
    key(P, "rotation_euler", N, (0, 0, 0))
    # spring-loaded pilot chute
    pts = [(0.14 * math.cos(k * 0.9), 0.14 * math.sin(k * 0.9), k * 0.025) for k in range(40)]
    sp = curve_tube(pts, 0.012, SPRING)
    sp.location = (0, 0.31, 0.22)
    key(sp, "scale", 1, (1, 1, 0.1))
    key(sp, "scale", fs, (1, 1, 0.1))
    key(sp, "scale", fs + 6, (1, 1, 1.0))
    hide_at(sp, fs + 40)
    show_at(sp, fs)
    PC = empty((0, 0.31, 0.3))
    pcd = dome(0.5, 0.35, n=8, sub=3, rings=5, mats=(NYLA, NYLB))
    pcd.parent = PC
    pcd.location = (0, 0, 0.25)
    for q in range(8):
        ph = q / 8 * math.tau
        ln = beam((0.5 * math.cos(ph), 0.5 * math.sin(ph), 0.25), (0, 0, -0.1), 0.01, CORD)
        ln.parent = PC
    bridle = cyl(0.015, 1.0, (0, 0, -0.5), CORD, verts=6)
    bridle.parent = PC
    key(PC, "scale", 1, (0.3, 0.3, 0.3))
    key(PC, "scale", fs, (0.3, 0.3, 0.3))
    key(PC, "scale", fs + 12, (1, 1, 1))
    key(PC, "location", fs, (0, 0.31, 0.3))
    key(PC, "location", fs + 12, (0, 0.31, 2.4))
    key(PC, "location", fd, (0, 0.31, 3.6))
    key(PC, "location", fo, (0, 0.31, 6.8))
    key(PC, "location", N, (0, 0.31, 7.0))
    show_all(PC, fs)
    key(bridle, "scale", fs, (1, 1, 0.01))
    key(bridle, "location", fs, (0, 0, 0))
    key(bridle, "scale", fs + 12, (1, 1, 2.0))
    key(bridle, "location", fs + 12, (0, 0, -1.0))
    key(bridle, "scale", fd, (1, 1, 3.2))
    key(bridle, "location", fd, (0, 0, -1.6))
    key(bridle, "scale", fo, (1, 1, 2.6))
    key(bridle, "location", fo, (0, 0, -1.3))
    # main canopy dragged out of the pack, then opening
    C, d = canopy_group(R=2.4, H=1.3, L=4.2, mats=(SILKA, mat("olive_p", "#7E8A5A", rough=0.6)))
    C.location = (0, 0.31, 0.2)
    key(C, "scale", fd, (0.05, 0.05, 0.08))
    key(C, "scale", fd + 25, (0.1, 0.1, 0.8))
    key(C, "scale", fo - 6, (0.35, 0.35, 0.95))
    key(C, "scale", fo + 6, (1.0, 1.0, 1.0))
    key(d, "scale", fd, (1, 1, 3.0))
    key(d, "scale", fo - 6, (1, 1, 2.2))
    key(d, "scale", fo + 6, (1, 1, 1))
    show_all(C, fd)
    camera((2.2, -3.6, 1.4), (-1.6, 4.0, 0.2), lens=32,
           moves=[(110 / N, (2.0, -3.2, 1.3), (-2.4, 6.0, -1.2)), ((fp - 40) / N, (2.4, 0.6, 1.3), (0.0, 0.3, 0.0)), ((fp + 10) / N, (2.2, 0.5, 1.2), (0.0, 0.3, 0.1)),
                  ((fs + 20) / N, (2.6, -3.4, 2.4), (0.0, 0.0, 1.2)), ((fd + 20) / N, (5.5, -7.5, 3.4), (0.0, 0.0, 2.6)),
                  (1.0, (6.5, -9.0, 2.8), (0.0, 0.0, 2.6))])


def ram_wing(cells=9, cw=0.56, chord=2.1, thick=0.46):
    """Ram-air canopy: span along x, leading edge toward +y. Returns (W, [cell objects])."""
    W = empty((0, 0, 0))
    span = cells * cw
    out = []
    for i in range(cells):
        x = -span / 2 + (i + 0.5) * cw
        z = -0.09 * x * x
        tilt = math.atan(-0.18 * x)
        A = empty((x, 0, z))
        A.parent = W
        A.rotation_euler = (0, -tilt, 0)
        c = cyl(1.0, cw * 0.96, (0, 0, 0), RAMA if i % 2 == 0 else RAMB, verts=28, rot=(0, math.radians(90), 0))
        c.scale = (thick / 2, chord / 2, 1)
        c.parent = A
        mouth = ball(1.0, (0, chord / 2 - 0.06, -0.03), mat("mouth_p", "#140C08", rough=0.9), seg=14)
        mouth.scale = (cw * 0.38, 0.08, thick * 0.3)
        mouth.parent = A
        rib = cyl(1.0, 0.02, (cw / 2, 0, 0), RIB, verts=28, rot=(0, math.radians(90), 0))
        rib.scale = (thick / 2 * 1.02, chord / 2 * 1.01, 1)
        rib.parent = A
        out.append(A)
    return W, out, span


def shot_ramair():
    sky_day()
    fw, fa, fl = 88, 205, 277
    for o in farmland(z=0.0, seed=8, size=500, cell=8.0, trees=2500):
        pass
    rnd = random.Random(9)
    for i in range(8):
        cloud((rnd.uniform(-20, 20), rnd.uniform(25, 45), rnd.uniform(10, 22)), s=rnd.uniform(1.6, 2.6), seed=60 + i)
    # a round chute: straight down only
    G, C, d, J = round_chute(R=2.0, H=1.2, L=3.2, mats=(SILKA, SILKB))
    key(G, "location", 1, (-5.0, 2.0, 15.0))
    key(G, "location", 130, (-5.0, 2.0, 9.5))
    for fc in G.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    hide_all(G, 131)
    # the ram-air wing
    W, cells, span = ram_wing()
    for A in cells:
        c = A.children[0]
        key(c, "scale", 1, (0.04, 1.05, 1))
        key(c, "scale", fa, (0.04, 1.05, 1))
        key(c, "scale", fa + 55, (0.23, 1.05, 1))
        m = [k for k in A.children if k.data and k.data.materials and k.data.materials[0].name.startswith("mouth")][0]
        key(m, "scale", fa, (0.21, 0.08, 0.02))
        key(m, "scale", fa + 55, (0.21, 0.08, 0.14))
    for i in range(10):
        x = -span / 2 + i * span / 9
        for sy in (-0.55, 0.45):
            ln = beam((x, sy, -0.09 * x * x - 0.2), (0.12 if x > 0 else -0.12, 0.0, -3.3), 0.01, CORD)
            ln.parent = W
    Jw = jumper(suit=mat("suitw_p", "#E8452C", rough=0.6))
    Jw.parent = W
    Jw.location = (0, 0, -3.35)
    key(W, "scale", 1, (0, 0, 0))
    key(W, "scale", fw, (0, 0, 0))
    key(W, "scale", fw + 10, (1, 1, 1))
    path = [(fw, (3.0, 0.0, 9.0)), (fl, (3.0, 0.0, 9.0)), (313, (3.0, 5.5, 7.6)), (335, (4.8, 9.5, 6.2)), (362, (6.4, 13.0, 4.75)), (N, (6.6, 13.6, 4.65))]
    for f, l in path:
        key(W, "location", f, l)
    key(W, "location", 1, path[0][1])
    key(W, "rotation_euler", 1, (math.radians(-6), 0, 0))
    key(W, "rotation_euler", fl, (math.radians(-6), 0, 0))
    key(W, "rotation_euler", 313, (math.radians(-8), 0, 0))
    key(W, "rotation_euler", 325, (math.radians(-8), math.radians(18), math.radians(-14)))
    key(W, "rotation_euler", 342, (math.radians(-6), 0, math.radians(-22)))
    key(W, "rotation_euler", 362, (math.radians(10), 0, math.radians(-22)))
    key(W, "rotation_euler", N, (math.radians(4), 0, math.radians(-22)))
    # air rams into the open front of every cell
    for k, A in enumerate(cells):
        x = A.location.x + 3.0
        z = A.location.z + 9.0
        stream([(x, 4.0, z - 0.05), (x, 2.0, z - 0.05), (x, 1.0, z - 0.03), (x, 0.2, z)], 9, AIRP, t0=fa - 6 + k % 3, every=7, travel=22, r=0.07, t1=fl)
    camera((1.0, -9.0, 13.0), (-5.0, 2.0, 12.4), lens=28,
           moves=[(60 / N, (0.5, -9.0, 11.4), (-5.0, 2.0, 10.6)), ((fw + 12) / N, (8.6, -6.4, 9.6), (3.0, 0.0, 8.0)),
                  (150 / N, (8.8, 6.8, 10.4), (3.0, 0.0, 8.6)), ((fa - 5) / N, (7.6, 7.0, 9.8), (3.0, 0.5, 8.8)),
                  ((fl - 5) / N, (7.0, 6.0, 9.6), (3.0, 0.0, 8.4)), (313 / N, (11.0, 0.5, 8.0), (3.0, 5.5, 6.4)),
                  (362 / N, (12.5, 6.5, 4.2), (6.4, 13.0, 3.2)), (1.0, (12.0, 7.5, 3.6), (6.6, 13.6, 2.8))])
