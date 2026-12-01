# ---------------------------------------------------------------- pipe shots
TERRA = mat("terra", "#B5643A", noise=("#9A5230", 5))
LEADM = mat("leadm", "#7D8088", rough=0.45, metal=0.5)
CASTI = mat("casti", "#3E4147", rough=0.6, metal=0.6)
RUST = mat("rust", "#A4532A", noise=("#8A4220", 8), rough=0.9)
COPPER_M = mat("copper_m", "#C87533", rough=0.25, metal=0.9)
PEX = mat("pex", "#3A7BD5", rough=0.35)
PEX_R = mat("pex_r", "#D5453A", rough=0.35)
WATERB = mat("waterb", "#5CB8F0", emit=1.2)
TOXIC = mat("toxic", "#8A7FA8", emit=0.8)
CRACK = mat("crackm", "#2A1A10")
YEAR = mat("yr_p", "#F2C14E", emit=1.2)


def flow_x(x0, x1, y, z, n=60, every=5, travel=40, r=0.07, m=WATERB, t0=1, t1=None, jitter=0.0, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        dz = rnd.uniform(-jitter, jitter)
        stream([(x0, y, z + dz), (x1, y, z + dz)], 1, m, t0=t0 + i * every, every=every, travel=travel, r=r, t1=t1)


def shot_clay():
    m2 = MARKS[2]
    section(front=-1.0, half_w=12)
    # a row of clay pipe segments under the ground, cut open toward the camera
    for k in range(7):
        x = -6 + k * 2.0
        cyl(0.42, 1.9, (x, -1.0, -1.4), TERRA, rot=(0, math.radians(90), 0), verts=16)
        torus(0.44, 0.06, (x + 0.95, -1.0, -1.4), TERRA, rot=(0, math.radians(90), 0))
    # water shown flowing in front of the pipes (x-ray style)
    flow_x(-7, 7, -1.48, -1.4, n=80, every=4, travel=60, jitter=0.15)
    # a crack opens and water leaks into the soil
    cr = beam((0.6, -1.44, -1.05), (1.3, -1.44, -1.75), 0.06, CRACK)
    pop_in(cr, m2 + 60, 6)
    for i in range(4):
        stream([(1.0, -1.5, -1.6), (1.1 + 0.2 * i, -1.55, -2.2), (1.2 + 0.3 * i, -1.6, -2.7)], 20, WATERB, t0=m2 + 70 + i * 5, every=16, travel=20, r=0.06)
    # a town on top
    for x in (-5, -2, 2.5, 5.5):
        house((x, 3.5), s=0.8)
    camera((1.0, -9.0, 1.2), (0, 1.0, -0.6), lens=30,
           moves=[(m2 / N, (0.8, -7.0, 0.2), (0.6, 0.5, -1.2)), (1.0, (1.2, -5.0, -0.6), (1.0, 0.3, -1.5))])


def shot_lead():
    section(front=-1.0, half_w=12, layers=[(0.0, -0.35, SAND_TOP), (-0.35, -4, mat("soil2", "#8A6040", noise=("#74502F", 3)))])
    path = [(-6, -1.0, -1.3), (-2, -1.0, -1.3), (-0.5, -1.0, -1.6), (1.0, -1.0, -1.3), (6, -1.0, -1.3)]
    curve_tube(path, 0.3, LEADM)
    flow_x(-7, 7, -1.36, -1.3, n=60, every=4, travel=60, jitter=0.12)
    # toxic particles start mixing into the water partway through
    flow_x(-7, 7, -1.38, -1.3, n=30, every=7, travel=60, m=TOXIC, t0=int(N * 0.55), jitter=0.12, r=0.05, seed=4)
    # roman arches in the background
    for k in range(4):
        x = -4.5 + k * 3
        box((0.6, 0.6, 3.0), (x, 6, 1.5), STONE)
        box((3.0, 0.6, 0.6), (x + 1.5, 6, 3.2), STONE)
    camera((0.0, -6.5, 0.4), (0, 0.6, -1.0), lens=30, moves=[(1.0, (0.6, -4.6, -0.4), (0.4, 0.4, -1.3))])


def shot_iron():
    box((400, 400, 0.02), (0, 0, -0.01), mat("trench", "#7A5A3C", noise=("#664A30", 5)))
    # big pipe seen end-on, cut open: iron wall, rust growing inward, water shrinking
    cyl(1.4, 4.0, (0, 2.0, 1.6), CASTI, rot=(math.radians(90), 0, 0), verts=32)
    water = cyl(1.2, 0.05, (0, -0.02, 1.6), mat("pipewater", "#5CB8F0", emit=0.6), rot=(math.radians(90), 0, 0), verts=32)
    rust = cyl(1.22, 0.04, (0, -0.01, 1.6), RUST, rot=(math.radians(90), 0, 0), verts=32)
    key(water, "scale", 1, (1, 1, 1))
    key(water, "scale", int(N * 0.45), (1, 1, 1))
    key(water, "scale", N - 10, (0.4, 0.4, 1))
    # rough rust lumps on the inner wall
    rnd = random.Random(3)
    for k in range(18):
        a = math.tau * k / 18
        lump = ball(rnd.uniform(0.12, 0.22), (1.05 * math.cos(a), -0.06, 1.6 + 1.05 * math.sin(a)), RUST, seg=6)
        pop_in(lump, int(N * 0.45) + k * 4, 8)
    flange = torus(1.42, 0.1, (0, -0.05, 1.6), CASTI, rot=(math.radians(90), 0, 0))
    yr = text3d("1800s", (0, 0.5, 3.6), size=0.6, m=YEAR)
    pop_in(yr, 8, 8)
    camera((1.2, -6.0, 2.2), (0, 0.5, 1.8), lens=30, moves=[(1.0, (0.4, -4.6, 2.0), (0, 0.5, 1.7))])


def shot_copper():
    box((400, 400, 0.02), (0, 0, -0.01), mat("bench", "#9B7A55", noise=("#86663F", 6)))
    box((40, 0.3, 14), (0, 3.0, 7), mat("cwall", "#DCE6EA"))
    # copper pipe with an elbow joint
    curve_tube([(-3, 0.5, 1.2), (-0.2, 0.5, 1.2), (0.3, 0.5, 1.5), (0.3, 0.5, 4.0)], 0.16, COPPER_M)
    fit = torus(0.2, 0.06, (-0.15, 0.5, 1.2), COPPER_M, rot=(0, math.radians(90), 0))
    # blowtorch flame at the joint
    torch = cyl(0.12, 0.8, (1.4, -0.2, 1.0), mat("torchbody", "#C8302C"), rot=(0, math.radians(-60), 0), verts=12)
    fl = flame((0.55, -0.05, 1.05), s=1.1, seed=5)
    for o in fl:
        o.rotation_euler = (0, math.radians(-70), 0)
    point_light((0.5, -0.4, 1.3), 80, seed=4)
    glow_ramp(COPPER_M, int(N * 0.5), N, 0.4)
    # price tag hint: coins stacking up
    for k in range(6):
        c = cyl(0.18, 0.05, (-2.2, -0.4, 0.05 + k * 0.06), mat("coin", "#E8C547", metal=0.9, rough=0.3), verts=20)
        pop_in(c, 10 + k * 8, 5)
    camera((1.6, -4.2, 2.2), (0, 0.5, 1.5), lens=32, moves=[(1.0, (0.8, -3.4, 1.9), (0, 0.5, 1.4))])


def shot_plastic():
    m1 = MARKS[1]
    box((400, 400, 0.02), (0, 0, -0.01), mat("hfloor", "#B08A63", noise=("#9A7652", 5)))
    box((40, 0.3, 14), (0, 3.0, 7), mat("hwall", "#E7D9C2"))
    box((0.3, 8, 14), (-4.0, -1.0, 7), mat("hwall2", "#E1D2B8"))
    # flexible blue and red pipes bending around corners in one piece
    curve_tube([(-3.8, 0.0, 0.3), (-2.0, 0.2, 0.3), (-1.2, 0.4, 0.8), (-1.0, 0.5, 2.5), (0.2, 0.5, 3.0), (2.5, 0.5, 3.0)], 0.12, PEX)
    curve_tube([(-3.8, 0.6, 0.3), (-2.0, 0.8, 0.3), (-0.6, 1.0, 0.8), (-0.4, 1.0, 2.2), (0.8, 1.0, 2.6), (2.5, 1.0, 2.6)], 0.12, PEX_R)
    stream([(-3.8, -0.1, 0.3), (-2.0, 0.1, 0.3), (-1.2, 0.3, 0.8), (-1.0, 0.4, 2.5), (0.2, 0.4, 3.0), (2.5, 0.4, 3.0)], 40, WATERB, t0=4, every=8, travel=40, r=0.06)
    # a tap
    cyl(0.08, 0.5, (2.7, 0.5, 2.7), CHROME, verts=12)
    box((0.6, 0.12, 0.12), (2.9, 0.5, 3.0), CHROME)
    camera((1.0, -5.0, 2.4), (-0.2, 0.6, 1.7), lens=30, moves=[(m1 / N, (0.4, -4.2, 2.2), (-0.2, 0.6, 1.7)), (1.0, (0.2, -3.8, 2.2), (0, 0.6, 1.8))])
