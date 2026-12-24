# ---------------------------------------------------------------- lock shots
BRASS = mat("brass", "#D4A845", rough=0.3, metal=0.9)
BRASS_DK = mat("brass_dk", "#A47E2C", rough=0.4, metal=0.8)
STEEL = mat("steel", "#C9CED3", rough=0.25, metal=1.0)
IRON = mat("iron", "#4A4A4E", rough=0.5, metal=0.7)
COPPER = mat("copper", "#C8743A", rough=0.3, metal=0.9)
GOLD = mat("gold", "#F2C14E", rough=0.2, metal=1.0)
DARK_WOOD = mat("dark_wood", "#6B4426", noise=("#563519", 6))
SANDSTONE = mat("sandstone", "#D9C08F", noise=("#C7AB78", 4))
VELVET = mat("velvet", "#7A1E2E", rough=0.9)
SPRING = mat("spring", "#9EA4AA", rough=0.3, metal=1.0)
GLOW_GREEN = mat("glow_green", "#3BE37A", emit=4.0)
GLOW_RED = mat("glow_red", "#FF4D4D", emit=3.0)
SCREEN = mat("screen", "#5CC8FF", emit=2.5)
BLACK = mat("black", "#1C1D21", rough=0.3)
SHEAR = mat("shear", "#FFD23F", emit=3.0)


def text3d(s, loc, size=0.6, m=None, rot=(math.radians(90), 0, 0), extrude=0.04):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.data.body = s
    o.data.size = size
    o.data.extrude = extrude
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    o.data.materials.append(m or GOLD)
    return o


def hinge_door(x_hinge, y, w, h, m, open_frame=None, close_frame=None, angle=-100):
    """Door panel rotating about a vertical hinge at x_hinge (opens toward the camera)."""
    bpy.ops.object.empty_add(location=(x_hinge, y, 0))
    piv = bpy.context.object
    d = box((w, 0.12, h), (x_hinge + w / 2, y, h / 2), m, bevel=0.02)
    knob = ball(0.07, (x_hinge + w - 0.15, y - 0.1, h * 0.48), BRASS)
    for o in (d, knob):
        o.parent = piv
        o.location.x -= x_hinge
    if open_frame is not None:
        key(piv, "rotation_euler", 1, (0, 0, 0))
        key(piv, "rotation_euler", open_frame, (0, 0, 0))
        key(piv, "rotation_euler", open_frame + 18, (0, 0, math.radians(angle)))
    return piv




def point_light(loc, energy, color=(1.0, 0.65, 0.3), radius=0.1, flicker=True, seed=0):
    bpy.ops.object.light_add(type="POINT", location=loc)
    L = bpy.context.object
    L.data.energy = energy
    L.data.color = color
    L.data.shadow_soft_size = radius
    if flicker:
        rnd = random.Random(seed)
        for fr in range(1, N + 1, 4):
            L.data.energy = energy * rnd.uniform(0.8, 1.15)
            L.data.keyframe_insert("energy", frame=fr)
    return L


def spin(o, axis, turns, f0=1, f1=None, base=(0, 0, 0)):
    f1 = f1 or N
    r0 = list(base)
    r1 = list(base)
    r1[axis] += turns * math.tau
    key(o, "rotation_euler", f0, tuple(r0))
    key(o, "rotation_euler", f1, tuple(r1))
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler":
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"


def _path_at(path, u):
    import math as _m
    segs = [(_m.dist(a, b)) for a, b in zip(path, path[1:])]
    tot = sum(segs) or 1.0
    d = u * tot
    for (a, b), L in zip(zip(path, path[1:]), segs):
        if d <= L or L == segs[-1]:
            t = 0 if L == 0 else min(1.0, d / L)
            return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
        d -= L
    return tuple(path[-1])


def stream(path, n, m, t0=1, every=6, travel=30, r=0.08, t1=None):
    """n balls flowing along a polyline; ball i starts at t0 + i*every and repeats every n*every frames until t1."""
    t1 = t1 or N
    for i in range(n):
        b = ball(r, tuple(path[0]), m, seg=8)
        key(b, "scale", 1, (0, 0, 0))
        f = t0 + i * every
        while f < t1:
            key(b, "scale", max(1, f - 1), (0, 0, 0))
            key(b, "scale", f, (1, 1, 1))
            for k in range(5):
                key(b, "location", f + int(travel * k / 4), _path_at(path, k / 4))
            key(b, "scale", f + travel, (1, 1, 1))
            key(b, "scale", f + travel + 1, (0, 0, 0))
            f += max(n * every, travel + 2)


def person(x, y, z, s=1.0, shirt=None):
    body = cyl(0.16 * s, 0.6 * s, (x, y, z + 0.3 * s), shirt or mat("shirt", "#3A6EA5"), verts=12)
    head = ball(0.13 * s, (0, 0, 0), mat("skin", "#E0A982"), seg=12)
    head.parent = body
    head.location = (0, 0, 0.45 * s)
    return body


def sun_obj():
    return next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN")
