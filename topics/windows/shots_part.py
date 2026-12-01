# ---------------------------------------------------------------- window shots
WALLSTONE = mat("wallstone", "#B9AE9C", noise=("#A2977F", 4))
PLASTER = mat("plaster", "#E8DCC8")
SHUTTER = mat("shutter", "#7A5232", noise=("#664226", 6))
PAPER = mat("paper", "#F3E9CF", rough=0.9, alpha=0.85, emit=0.6)
LATTICE = mat("lattice", "#5A3A22")
RAIN = mat("rain", "#9FD2F2", emit=0.6)
WIND = mat("windm", "#DDEBF5", emit=0.8, alpha=0.6)
HOTGLASS = mat("hotglass", "#FFA43B", emit=6.0)
TIN = mat("tin", "#C9CED3", rough=0.15, metal=1.0)
PANE = mat("pane", "#CFE8F5", rough=0.05, alpha=0.3)
WAVY = mat("wavy", "#B9D9C9", rough=0.2, alpha=0.45)
FRAME_W = mat("frame_w", "#F1EEE6", rough=0.4)
HEAT = mat("heat", "#FF7A3A", emit=3.0)
COLD = mat("cold", "#7FC4FF", emit=3.0)
YEAR = mat("yr_win", "#F2C14E", emit=1.2)


def wall_with_hole(w=8, h=6, hole=(1.6, 1.6), hz=2.6, m=WALLSTONE, y=1.0):
    """Wall in the x-z plane at y with a square opening centred at x=0, z=hz."""
    hw, hh = hole
    box((w / 2 - hw / 2, 0.4, h), (-(w / 4 + hw / 4), y, h / 2), m)
    box((w / 2 - hw / 2, 0.4, h), ((w / 4 + hw / 4), y, h / 2), m)
    box((hw, 0.4, hz - hh / 2), (0, y, (hz - hh / 2) / 2), m)
    top = h - (hz + hh / 2)
    box((hw, 0.4, top), (0, y, hz + hh / 2 + top / 2), m)


def world_strength(f0, f1, v0, v1):
    bg = bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"]
    bg.default_value = v0
    bg.keyframe_insert("default_value", frame=f0)
    bg.default_value = v1
    bg.keyframe_insert("default_value", frame=f1)


def shot_hole():
    m2 = MARKS[2]
    # inside a room, looking out through the hole
    box((400, 400, 0.02), (0, 0, -0.01), mat("floor_w", "#8E7558", noise=("#7A6449", 5)))
    wall_with_hole()
    box((0.4, 8, 6), (-4, -3, 3), WALLSTONE)
    box((0.4, 8, 6), (4, -3, 3), WALLSTONE)
    box((8.4, 8, 0.3), (0, -3, 6.1), WALLSTONE)
    # outside: grass and a tree
    box((400, 200, 0.02), (0, 102, 0.0), GRASS)
    cyl(0.15, 2.0, (2.5, 8, 1.0), mat("trunk_w", "#6B4A2B"), verts=8)
    ball(1.1, (2.5, 8, 2.4), GRASS, seg=8)
    # rain and wind coming in through the hole until the shutters close
    for i in range(6):
        x = -0.6 + i * 0.24
        stream([(x, 4.0, 3.4), (x, 1.0, 2.8), (x * 1.6, -2.5, 0.05)], 30, RAIN, t0=2 + i * 3, every=14, travel=20, r=0.04, t1=m2 + 20)
    for i, z in enumerate((2.2, 2.6, 3.0)):
        stream([(-0.3, 5.0, z), (0, 1.0, z), (0.6, -3.5, z - 0.4)], 20, WIND, t0=6 + i * 5, every=18, travel=24, r=0.06, t1=m2 + 20)
    # wooden shutters swing shut at the 'shutters' beat
    for side in (-1, 1):
        bpy.ops.object.empty_add(location=(side * 0.8, 0.75, 0))
        piv = bpy.context.object
        sh = box((0.8, 0.08, 1.6), (-side * 0.4, 0, 2.6), SHUTTER, bevel=0.02)
        sh.parent = piv
        for k in range(3):
            pl = box((0.82, 0.1, 0.06), (-side * 0.4, -0.02, 2.0 + k * 0.6), mat("plank", "#5A3A22"))
            pl.parent = piv
        key(piv, "rotation_euler", 1, (0, 0, math.radians(side * 100)))
        key(piv, "rotation_euler", m2 + 4, (0, 0, math.radians(side * 100)))
        key(piv, "rotation_euler", m2 + 22, (0, 0, 0))
    # the room goes dark
    sun = sun_obj()
    key(sun.data, "energy", m2 + 10, 3.2)
    key(sun.data, "energy", m2 + 30, 0.5)
    world_strength(m2 + 10, m2 + 30, 0.9, 0.22)
    camera((0.6, -4.2, 2.3), (0, 1.0, 2.6), lens=30,
           moves=[(m2 / N, (0.3, -3.4, 2.5), (0, 1.0, 2.6)), (1.0, (0.2, -3.0, 2.5), (0, 1.0, 2.6))])


def shot_paper():
    box((400, 400, 0.02), (0, 0, -0.01), mat("floor_p", "#8E7558", noise=("#7A6449", 5)))
    wall_with_hole(hole=(2.4, 2.0), hz=2.6, m=PLASTER)
    # paper panel in a wooden lattice
    box((2.4, 0.05, 2.0), (0, 1.0, 2.6), PAPER)
    for k in range(5):
        x = -1.2 + k * 0.6
        box((0.06, 0.12, 2.0), (x, 0.95, 2.6), LATTICE)
    for k in range(5):
        z = 1.6 + k * 0.5
        box((2.4, 0.12, 0.06), (0, 0.95, z), LATTICE)
    # warm light comes through the paper
    bpy.ops.object.light_add(type="AREA", location=(0, 3.0, 2.6), rotation=(math.radians(90), 0, 0))
    L = bpy.context.object
    L.data.energy = 300
    L.data.size = 2.5
    L.data.color = (1.0, 0.9, 0.75)
    # wind pushes against it and stops at the paper
    for i, z in enumerate((2.0, 2.6, 3.2)):
        stream([(-0.4, 6.0, z), (0, 1.2, z)], 20, WIND, t0=4 + i * 6, every=16, travel=18, r=0.06)
    # a tear opens near the end
    tear = box((0.35, 0.07, 0.25), (0.3, 1.0, 2.35), mat("tear", "#2A2A2A"))
    pop_in(tear, int(N * 0.62), 6)
    # a person trying to look through: a silhouette head that stays blurry
    ball(0.25, (-0.6, 2.2, 2.9), mat("shadowhead", "#6B5A45", alpha=0.5), seg=12)
    camera((0.9, -4.4, 2.4), (0, 1.0, 2.6), lens=32, moves=[(1.0, (0.3, -3.4, 2.5), (0, 1.0, 2.6))])


def shot_crown():
    m_dark = mat("workshop", "#5A4A3A")
    box((400, 400, 0.02), (0, 0, -0.01), m_dark)
    box((40, 0.3, 14), (0, 4.0, 7), mat("shopwall", "#7A6A58"))
    # furnace glow on the left
    box((1.6, 1.4, 1.6), (-3.2, 2.5, 0.8), mat("furnace", "#6E4A2A", noise=("#5A3A22", 5)))
    cyl(0.4, 0.2, (-3.2, 1.75, 0.9), mat("furnace_mouth", "#FF8A2A", emit=8.0), rot=(math.radians(90), 0, 0), verts=16)
    # spinning hot disc on a rod: grows flat and wide
    bpy.ops.object.empty_add(location=(-0.4, 1.0, 2.4))
    piv = bpy.context.object
    disc = cyl(1.0, 0.04, (0, 0, 0), HOTGLASS, rot=(math.radians(90), 0, 0), verts=32)
    disc.parent = piv
    disc.location = (0, 0, 0)
    beam((-0.4, 1.0, 2.4), (-0.4, -1.8, 1.4), 0.04, IRON if "IRON" in globals() else mat("rod", "#4A4E55", metal=0.7))
    key(piv, "scale", 1, (0.25, 0.25, 0.25))
    key(piv, "scale", int(N * 0.35), (1.0, 1.0, 1.0))
    spin(piv, 1, 10)
    glow_ramp(HOTGLASS, int(N * 0.35), int(N * 0.5), 0.6)
    # a window made of small wavy panes appears on the right
    bpy.ops.object.empty_add(location=(2.0, 1.2, 2.4))
    win = bpy.context.object
    parts = [box((2.0, 0.12, 2.4), (0, 0.05, 0), FRAME_W)]
    for i in range(4):
        for j in range(5):
            p = box((0.42, 0.06, 0.4), (-0.72 + i * 0.48, -0.05, -0.95 + j * 0.47), WAVY, bevel=0.03)
            parts.append(p)
    for p in parts:
        p.parent = win
    # parts were built at local coords around the empty, keep them there
    key(win, "scale", 1, (0, 0, 0))
    key(win, "scale", int(N * 0.55), (0, 0, 0))
    key(win, "scale", int(N * 0.55) + 10, (1, 1, 1))
    camera((-0.6, -6.0, 2.4), (-0.6, 1.0, 2.0), lens=30, moves=[(0.5, (0.2, -5.4, 2.4), (0.4, 1.0, 2.2)), (1.0, (1.2, -4.8, 2.5), (1.0, 1.0, 2.2))])


def shot_float():
    box((400, 400, 0.02), (0, 0, -0.01), mat("factory", "#9AA0A6", noise=("#8A9096", 4)))
    box((40, 0.3, 14), (0, 12.0, 7), mat("fwall", "#C9CED3"))
    # long tin bath running away from the camera
    box((3.4, 16, 0.5), (0, 4, 0.25), mat("bath", "#4A4E55", metal=0.6, rough=0.4))
    box((3.0, 16, 0.05), (0, 4, 0.52), TIN)
    # glowing ribbon of glass flowing along the tin and cooling
    rib = box((2.6, 16, 0.06), (0, 4, 0.57), mat("ribbon", "#FFB35A", alpha=0.75, emit=3.0))
    key(rib, "location", 1, (0, -12, 0.57))
    key(rib, "location", N, (0, 4, 0.57))
    for fc in rib.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    # flat finished sheets stacked at the end
    for k in range(5):
        s = box((2.6, 3.0, 0.04), (5.0, 2 + 0.0, 0.1 + k * 0.08), PANE)
        pop_in(s, 40 + k * 30, 6)
    yr = text3d("1959", (0, 9, 3.2), size=0.8, m=YEAR)
    pop_in(yr, 10, 8)
    camera((5.5, -6.0, 4.0), (0.6, 4.0, 0.6), lens=30, moves=[(1.0, (4.0, -3.5, 3.0), (0.6, 3.5, 0.6))])


def shot_double():
    m1 = MARKS[1]
    box((400, 400, 0.02), (0, 0, -0.01), mat("floor_d", "#B08A63", noise=("#9A7652", 5)))
    # cutaway window: frame seen from the side so both panes show
    bpy.ops.object.empty_add(location=(0, 1.0, 0))
    root = bpy.context.object
    PANE2 = mat("pane2", "#BFE3F7", rough=0.05, alpha=0.55)
    parts = [box((0.8, 2.6, 0.25), (0, 0, 1.1), FRAME_W), box((0.8, 2.6, 0.25), (0, 0, 4.1), FRAME_W),
             box((0.08, 2.4, 2.8), (-0.26, 0, 2.6), PANE2), box((0.08, 2.4, 2.8), (0.26, 0, 2.6), PANE2),
             box((0.44, 2.4, 2.8), (0, 0, 2.6), mat("gap", "#E6F4FC", alpha=0.08, rough=0.1))]
    for p in parts:
        p.parent = root
    # warm room on the left, cold outside on the right
    box((6.0, 0.3, 8), (-3.0, 4.5, 4), mat("roomwall", "#E7D9C2"))
    box((5.0, 0.3, 0.2), (-2.6, 4.3, 0.1), mat("skirting", "#9B6B3D"))
    box((0.6, 0.6, 0.5), (-2.2, 1.0, 0.25), mat("stove", "#3A3D42", metal=0.5))
    flame((-2.2, 1.0, 0.5), s=1.8, seed=3)
    point_light((-2.2, 0.6, 1.4), 120, seed=2)
    box((6, 8, 0.02), (4, 1, 0.0), mat("snow", "#F3F6FA"))
    for k in range(10):
        ball(0.05, (2.0 + (k % 5) * 0.8, 0.4 + (k // 5) * 1.0, 4.5), mat("snowflake", "#FFFFFF", emit=0.8), seg=6)
    # heat balls flying at the window: bounce back off the double pane
    for i, z in enumerate((1.8, 2.6, 3.4)):
        stream([(-2.2, 1.0, z), (-0.35, 1.0, z), (-1.6, 0.8, z + 0.3)], 40, HEAT, t0=4 + i * 4, every=14, travel=24, r=0.13)
    # cold on the outside stays outside
    for i, z in enumerate((2.0, 3.0)):
        stream([(2.4, 1.0, z), (0.35, 1.0, z), (1.8, 1.3, z - 0.3)], 30, COLD, t0=10 + i * 6, every=20, travel=24, r=0.12)
    camera((0.0, -5.2, 2.6), (0, 1.0, 2.4), lens=28, moves=[(m1 / N, (0.0, -4.6, 2.6), (0, 1.0, 2.4)), (1.0, (0.0, -4.3, 2.6), (0, 1.0, 2.4))])
