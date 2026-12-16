# ---------------------------------------------------------------- shower shots
SNOW = mat("snow_s", "#F2F5F8", rough=0.6)
GRASSW = mat("grassw_s", "#9DB38A", noise=("#8AA078", 5))
MUDS = mat("mud_s", "#7A5A36", rough=0.4)
BREATH = mat("breath_s", "#FFFFFF", alpha=0.6, emit=0.4)
WATER = mat("water_s", "#7FC4F0", rough=0.1, emit=0.5)
WATER.shadow_method = "NONE"
DIRTY = mat("dirty_s", "#9C8458", rough=0.2, emit=0.3)
DIRTY.shadow_method = "NONE"
HOT = mat("hot_s", "#FF5A3C", rough=0.1, emit=1.5)
HOT.shadow_method = "NONE"
COLD = mat("cold_s", "#3C9BFF", rough=0.1, emit=1.5)
COLD.shadow_method = "NONE"
WARM = mat("warm_s", "#9FE0FF", rough=0.1, emit=1.0)
WARM.shadow_method = "NONE"
STEAM = mat("steam_s", "#FFFFFF", alpha=0.35, emit=0.3)
STEAM.shadow_method = "NONE"
ICE = mat("ice_s", "#CFEFFF", rough=0.1, alpha=0.8, emit=0.3)
WOODS = mat("wood_s", "#8A5E35", noise=("#73492A", 6))
TANK = mat("tank_s", "#4F6A7A", rough=0.4, metal=0.5)
COPPER = mat("copper_s", "#B8733A", rough=0.3, metal=0.9)
TILE = mat("tile_s", "#DDE8E6", noise=("#C8D6D4", 12))
TILE2 = mat("tile2_s", "#F2F4F5")
FLOORS = mat("floor_s", "#7F8C8D", noise=("#6E7A7B", 10))
CHROME = mat("chrome_s", "#D8DCE0", rough=0.15, metal=1.0)
GLASS = mat("glass_s", "#BFE6FF", alpha=0.18, rough=0.05)
REDP = mat("redp_s", "#D9412B", emit=0.4)
BLUEP = mat("bluep_s", "#2F7BD9", emit=0.4)
YEAR = mat("yr_s", "#F2C14E", emit=1.2)
YEAR.shadow_method = "NONE"
SHIRTS = mat("towel_s", "#E3B341")


def empty(loc):
    bpy.ops.object.empty_add(location=loc)
    return bpy.context.object


def year(s, loc, size=0.5):
    t = text3d(s, loc, size=size, m=YEAR)
    pop_in(t, 8, 8)


def shiver(o, f0, f1, amp=0.03, every=3):
    l = tuple(o.location)
    f = f0
    k = 0
    while f < f1:
        key(o, "location", f, (l[0] + (amp if k % 2 else -amp), l[1], l[2]), ease=False)
        f += every
        k += 1
    key(o, "location", f1, l)


def spray(head, z_floor, m, t0, t1, n_streams=5, spread=0.22, every=5, r=0.06, seed=0):
    rnd = random.Random(seed)
    for i in range(n_streams):
        dx, dy = rnd.uniform(-spread, spread), rnd.uniform(-spread, spread)
        p0 = head
        p1 = (head[0] + dx, head[1] + dy, z_floor)
        stream([p0, p1], 400, m, t0=t0 + i, every=every, travel=14, r=r, t1=t1)


def puffs(loc, m, t0, t1, every=18, seed=0, rise=0.8):
    rnd = random.Random(seed)
    f = t0
    while f < t1 - 10:
        b = ball(0.1, (loc[0] + rnd.uniform(-0.1, 0.1), loc[1], loc[2]), m, seg=8)
        pop_in(b, f, 6)
        key(b, "location", f, tuple(b.location))
        key(b, "location", f + 30, (b.location.x + rnd.uniform(-0.2, 0.2), b.location.y, b.location.z + rise))
        key(b, "scale", f + 30, (2.2, 2.2, 2.2))
        pop_out(b, f + 30, 5)
        f += every


def shot_river():
    m1, m2 = MARKS[1], MARKS[2]
    water = river(w=5.0, bank_h=0.5, color="#5A8FB0", color2="#8DB8D2", m_bank=GRASSW)
    rnd = random.Random(1)
    for i in range(30):
        sx = rnd.choice((-1, 1))
        ball(rnd.uniform(0.4, 0.9), (sx * rnd.uniform(3, 10), rnd.uniform(-3, 30), 0.5), SNOW, seg=10, squash=0.3)
    for i in range(10):
        sx = rnd.choice((-1, 1))
        x, y = sx * rnd.uniform(4, 12), rnd.uniform(6, 30)
        cyl(0.15, 1.6, (x, y, 1.3), mat("trunk_s", "#5A3E26"), verts=8)
        cyl(0.9, 2.2, (x, y, 3.0), SNOW, r2=0.0, verts=10)
    hut((9, 32), s=1.0)
    p = person(0, 1.0, -0.15, s=1.5, shirt=SHIRTS)
    shiver(p, 40, N - 5)
    puffs((0, 0.8, 1.05), BREATH, 30, N, every=22, seed=1, rise=0.5)
    # muddy water floats down the river onto them
    for k in range(12):
        f0 = m2 - 30 + k * 10
        if f0 > N - 20:
            break
        b = ball(rnd.uniform(0.25, 0.45), (rnd.uniform(-1.2, 1.2), 14, 0.16), MUDS, seg=10, squash=0.1)
        pop_in(b, f0, 5)
        key(b, "location", f0, tuple(b.location))
        key(b, "location", f0 + 60, (b.location.x * 0.5, -1.0, 0.16))
    camera((1.6, -2.9, 2.0), (0.0, 2.5, -0.1), lens=30, moves=[(m1 / N, (1.4, -2.6, 1.95), (0.0, 2.5, -0.05)), (1.0, (1.0, -2.3, 1.9), (0.0, 2.5, 0.0))])


def shot_pump():
    ground(m=FLOORS)
    box((30, 0.3, 20), (0, 3.0, 10), mat("wallp_s", "#D9CBB0"))
    # wooden frame, tank overhead, basin below
    for x in (-0.7, 0.7):
        for y in (0.4, 1.6):
            box((0.1, 0.1, 2.8), (x, y, 1.4), WOODS)
    tank = box((1.6, 1.4, 0.45), (0, 1.0, 3.0), TANK, bevel=0.03)
    box((1.6, 1.4, 0.2), (0, 1.0, 0.1), WOODS, bevel=0.03)
    box((1.4, 1.2, 0.02), (0, 1.0, 0.205), DIRTY)
    cyl(0.12, 0.08, (0, 1.0, 2.74), COPPER, verts=16)
    # side pipe and pump handle: water goes back up to the tank
    cyl(0.05, 2.9, (0.95, 1.0, 1.55), COPPER, verts=10)
    hp = empty((1.05, 1.0, 1.6))
    h = box((0.7, 0.06, 0.06), (0.35, 0, 0), WOODS)
    h.parent = hp
    f = 10
    while f < N:
        key(hp, "rotation_euler", f, (0, math.radians(20), 0))
        key(hp, "rotation_euler", f + 10, (0, math.radians(-20), 0))
        f += 20
    p = person(0, 1.0, 0.2, s=1.5, shirt=SHIRTS)
    fw = int(N * 0.45)
    spray((0, 1.0, 2.7), 0.25, WATER, 10, fw, n_streams=5, spread=0.25)
    spray((0, 1.0, 2.7), 0.25, DIRTY, fw, N, n_streams=5, spread=0.25, seed=2)
    stream([(0.95, 1.0, 0.2), (0.95, 1.0, 2.95)], 400, DIRTY, t0=fw, every=5, travel=24, r=0.07)
    # ice cold
    for k in range(8):
        ic = cyl(0.05, 0.28, (-0.7 + k * 0.2, 0.3, 2.62), ICE, r2=0.0, rot=(math.radians(180), 0, 0), verts=8)
        pop_in(ic, fw + 30 + k * 4, 8)
    shiver(p, fw + 20, N - 4)
    year("1767", (0, 2.8, 3.9), size=0.5)
    camera((2.3, -3.8, 2.4), (0.0, 1.0, 1.0), lens=30, moves=[(1.0, (1.8, -3.4, 2.4), (0.0, 1.0, 1.1))])


def shot_heater():
    box((20, 20, 1), (0, 0, -0.5), FLOORS)
    box((20, 0.3, 20), (0, 2.0, 10), TILE)
    box((0.3, 20, 20), (-1.4, 0, 10), TILE)
    # gas heater on the wall with a flame
    box((0.6, 0.35, 0.9), (0.9, 1.65, 2.0), COPPER, bevel=0.05)
    box((0.3, 0.02, 0.2), (0.9, 1.47, 1.75), mat("win_s", "#2A1A10"))
    flame((0.9, 1.45, 1.66), s=0.5)
    cyl(0.04, 0.9, (0.9, 1.75, 1.1), COPPER, verts=8)
    box((1.0, 0.06, 0.06), (0.4, 1.75, 2.6), COPPER)
    cyl(0.03, 0.5, (-0.1, 1.75, 2.6), COPPER, rot=(math.radians(90), 0, 0), verts=8)
    head = cyl(0.12, 0.06, (-0.1, 1.2, 2.55), CHROME, verts=16)
    box((1.4, 1.2, 0.08), (-0.2, 1.1, 0.04), TILE2)
    p = person(-0.1, 1.1, 0.1, s=1.5, shirt=SHIRTS)
    # hot, then cold, then hot again: the person jumps each time
    phases = [(10, int(N * 0.42), WATER), (int(N * 0.42), int(N * 0.6), HOT), (int(N * 0.6), int(N * 0.78), COLD), (int(N * 0.78), N, HOT)]
    for i, (a, b, m) in enumerate(phases):
        spray((-0.1, 1.2, 2.5), 0.1, m, a, b, n_streams=8, spread=0.3, seed=i)
        if m is HOT:
            puffs((-0.1, 1.1, 1.6), STEAM, a, b, every=8, seed=i, rise=1.0)
        if i > 0:
            key(p, "location", a, (-0.1, 1.1, 0.1))
            key(p, "location", a + 5, (-0.1, 0.8, 0.4))
            key(p, "location", a + 12, (-0.1, 0.9, 0.1))
    year("1800s", (0.3, 1.8, 3.4), size=0.45)
    camera((2.0, -3.4, 2.2), (-0.1, 1.0, 1.0), lens=30, moves=[(1.0, (1.6, -3.0, 2.2), (-0.1, 1.0, 1.1))])


def shot_modern():
    box((20, 20, 1), (0, 0, -0.5), FLOORS)
    box((20, 0.3, 20), (0, 2.0, 10), TILE2)
    box((0.3, 20, 20), (-1.4, 0, 10), TILE2)
    box((0.03, 1.6, 2.4), (0.75, 1.1, 1.2), GLASS)
    box((1.5, 1.6, 0.06), (0, 1.1, 0.03), mat("tray_s", "#E9ECEF"))
    # hot and cold pipes meet in the mixing valve, one steady stream comes out
    cyl(0.04, 0.8, (0.5, 1.82, 0.9), REDP, rot=(0, math.radians(90), 0), verts=10)
    cyl(0.04, 0.8, (-0.5, 1.82, 0.9), BLUEP, rot=(0, math.radians(90), 0), verts=10)
    stream([(0.9, 1.8, 0.9), (0.08, 1.8, 0.9)], 400, HOT, t0=5, every=8, travel=20, r=0.04)
    stream([(-0.9, 1.8, 0.9), (-0.08, 1.8, 0.9)], 400, COLD, t0=5, every=8, travel=20, r=0.04)
    valve = cyl(0.16, 0.08, (0, 1.82, 1.0), CHROME, rot=(math.radians(90), 0, 0), verts=24)
    dial = box((0.05, 0.04, 0.2), (0, 1.76, 1.0), CHROME)
    key(dial, "rotation_euler", 20, (0, math.radians(-40), 0))
    key(dial, "rotation_euler", 50, (0, 0, 0))
    cyl(0.03, 1.5, (0, 1.85, 1.8), CHROME, verts=10)
    cyl(0.03, 0.4, (0, 1.65, 2.55), CHROME, rot=(math.radians(90), 0, 0), verts=10)
    cyl(0.2, 0.04, (0, 1.4, 2.53), CHROME, verts=24)
    stream([(0, 1.82, 1.0), (0, 1.85, 2.55), (0, 1.4, 2.53)], 400, WARM, t0=10, every=8, travel=20, r=0.05)
    spray((0, 1.4, 2.5), 0.1, WARM, 25, N, n_streams=9, spread=0.28, every=4)
    p = person(0, 1.1, 0.06, s=1.5, shirt=SHIRTS)
    puffs((0, 1.1, 1.8), STEAM, 30, N, every=14, seed=3, rise=0.7)
    camera((1.9, -3.2, 2.1), (0.0, 1.0, 1.0), lens=30, moves=[(1.0, (1.5, -2.9, 2.1), (0.0, 1.0, 1.1))])
