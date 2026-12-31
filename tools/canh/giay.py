"""Hộp sáng giấy: tranh giấy cắt nhiều lớp, dựng bằng Blender Cycles.
Toạ độ viết theo điểm ảnh của màn 1280x720 (x sang phải, y xuống dưới); z là chiều cao về phía người xem, 1 = 100 điểm ảnh."""
import math, os, random, sys, time
import bpy, numpy as np
import shapely, shapely.geometry
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
W, H = 1280, 720
RA = os.environ.get("RA_") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "ra")


def rgb(m):
    """#RRGGBB sang tuyến tính."""
    m = m.lstrip("#")
    c = [int(m[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


NGAY = os.environ.get("NGAY")     # "độ đậm,độ sáng": dựng bản ban ngày, mọi tờ giấy thành màu nhạt cùng tông


def nhat(m):
    if not NGAY or not m:
        return m
    import colorsys
    dam, day_ = map(float, NGAY.split(","))
    h, l, s = colorsys.rgb_to_hls(*(int(m[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    return "#" + "".join(f"{round(255 * v):02X}" for v in colorsys.hls_to_rgb(h, day_ + (1 - day_) * l * .9, s * dam))


def X(x):
    return (x - W / 2) / 100


def Y(y):
    return (H / 2 - y) / 100


def moi(mau=96, trong=False, the_gioi="#101014", manh=.35, nhin="Standard", phoi=0.0):
    """Cảnh trống."""
    if NGAY:
        the_gioi, manh = "#FFFFFF", .78
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = mau
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = .02
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.cycles.diffuse_bounces = 4
    s.cycles.transparent_max_bounces = 12
    s.render.film_transparent = trong
    s.render.threads_mode = "FIXED"
    s.render.threads = int(os.environ.get("NHAN", "4"))
    s.view_settings.view_transform = nhin
    s.view_settings.look = "None"
    s.view_settings.exposure = phoi
    w = bpy.data.worlds.new("w")
    s.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*rgb(the_gioi), 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = manh
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.data.type = "ORTHO"
    cam.data.clip_end = 100
    cam.location = (0, 0, 30)
    khung(0, 0, W, H)
    return s


def khung(x, y, w, h, k=1.0):
    """Vùng dựng, theo điểm ảnh; k: số lần phóng."""
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = round(w * k), round(h * k), 100
    c = s.camera
    c.data.ortho_scale = max(w, h) / 100
    c.location.x, c.location.y = X(x + w / 2), Y(y + h / 2)


_dem = [0]


def ten(t):
    _dem[0] += 1
    return f"{t}{_dem[0]}"


def giay(mau, mau2=None, xuyen=.15, nham=.85, van=.25, sang=0.0, mau_sang=None, tu=None, den=None, tam_=None):
    """Giấy: sợi mịn, hơi xuyên sáng. mau2: chuyển màu theo chiều dọc từ y=tu tới y=den (điểm ảnh), hoặc quanh tam_=(x, y)
    từ bán kính tu tới den."""
    mau, mau2, mau_sang, sang = nhat(mau), nhat(mau2), nhat(mau_sang), sang * (.35 if NGAY else 1)
    m = bpy.data.materials.new(ten("giay"))
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear()
    ra = n.new("ShaderNodeOutputMaterial")
    bs = n.new("ShaderNodeBsdfPrincipled")
    bs.inputs["Roughness"].default_value = nham
    bs.inputs["Specular IOR Level"].default_value = .25
    toa = n.new("ShaderNodeNewGeometry")
    hat = n.new("ShaderNodeTexNoise")
    hat.inputs["Scale"].default_value = 26
    hat.inputs["Detail"].default_value = 6
    l.new(toa.outputs["Position"], hat.inputs["Vector"])
    soi = n.new("ShaderNodeTexNoise")
    soi.inputs["Scale"].default_value = 3.2
    soi.inputs["Detail"].default_value = 3
    l.new(toa.outputs["Position"], soi.inputs["Vector"])
    if mau2:
        mr = n.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        if tam_:
            bo = n.new("ShaderNodeVectorMath")
            bo.operation = "MULTIPLY"
            bo.inputs[1].default_value = (1, 1, 0)
            l.new(toa.outputs["Position"], bo.inputs[0])
            xa = n.new("ShaderNodeVectorMath")
            xa.operation = "DISTANCE"
            xa.inputs[1].default_value = (X(tam_[0]), Y(tam_[1]), 0)
            l.new(bo.outputs[0], xa.inputs[0])
            mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = tu / 100, den / 100
            l.new(xa.outputs["Value"], mr.inputs["Value"])
        else:
            tach = n.new("ShaderNodeSeparateXYZ")
            l.new(toa.outputs["Position"], tach.inputs[0])
            mr.inputs["From Min"].default_value = Y(tu)
            mr.inputs["From Max"].default_value = Y(den)
            l.new(tach.outputs["Y"], mr.inputs["Value"])
        tr = n.new("ShaderNodeMix")
        tr.data_type = "RGBA"
        tr.inputs[6].default_value = (*rgb(mau), 1)
        tr.inputs[7].default_value = (*rgb(mau2), 1)
        l.new(mr.outputs[0], tr.inputs[0])
        goc = tr.outputs[2]
    else:
        c = n.new("ShaderNodeRGB")
        c.outputs[0].default_value = (*rgb(mau), 1)
        goc = c.outputs[0]
    # loang nhẹ như giấy nhuộm tay
    hs = n.new("ShaderNodeHueSaturation")
    mr2 = n.new("ShaderNodeMapRange")
    mr2.inputs["From Min"].default_value, mr2.inputs["From Max"].default_value = .3, .7
    mr2.inputs["To Min"].default_value, mr2.inputs["To Max"].default_value = 1 - .28 * van, 1 + .28 * van
    l.new(soi.outputs["Fac"], mr2.inputs["Value"])
    l.new(mr2.outputs[0], hs.inputs["Value"])
    l.new(goc, hs.inputs["Color"])
    l.new(hs.outputs[0], bs.inputs["Base Color"])
    bp = n.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = van
    bp.inputs["Distance"].default_value = .012
    l.new(hat.outputs["Fac"], bp.inputs["Height"])
    l.new(bp.outputs[0], bs.inputs["Normal"])
    cuoi = bs.outputs[0]
    if xuyen:
        tl = n.new("ShaderNodeBsdfTranslucent")
        l.new(hs.outputs[0], tl.inputs["Color"])
        mx = n.new("ShaderNodeMixShader")
        mx.inputs[0].default_value = xuyen
        l.new(cuoi, mx.inputs[1])
        l.new(tl.outputs[0], mx.inputs[2])
        cuoi = mx.outputs[0]
    if sang:
        em = n.new("ShaderNodeEmission")
        em.inputs["Strength"].default_value = sang
        if mau_sang:
            em.inputs["Color"].default_value = (*rgb(mau_sang), 1)
        else:
            l.new(hs.outputs[0], em.inputs["Color"])
        ad = n.new("ShaderNodeAddShader")
        l.new(cuoi, ad.inputs[0])
        l.new(em.outputs[0], ad.inputs[1])
        cuoi = ad.outputs[0]
    l.new(cuoi, ra.inputs[0])
    return m


def vang(mau="#E9B45A", nham=.34, van=.55):
    """Vàng lá: kim loại, mặt gợn nhẹ để bắt sáng không đều."""
    m = bpy.data.materials.new(ten("vang"))
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    bs = n["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*rgb(mau), 1)
    bs.inputs["Metallic"].default_value = 1
    bs.inputs["Roughness"].default_value = nham
    toa = n.new("ShaderNodeNewGeometry")
    a = n.new("ShaderNodeTexNoise")
    a.inputs["Scale"].default_value = 5
    a.inputs["Detail"].default_value = 8
    l.new(toa.outputs["Position"], a.inputs["Vector"])
    bp = n.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = van
    bp.inputs["Distance"].default_value = .06
    l.new(a.outputs["Fac"], bp.inputs["Height"])
    l.new(bp.outputs[0], bs.inputs["Normal"])
    return m


def den_giay(than, loi, manh=1.0, nham=.6):
    """Giấy bọc đèn: lõi sáng ở chỗ nhìn thẳng, mép giữ màu giấy."""
    m = giay(than, xuyen=.35, van=.25, nham=nham)
    n, l = m.node_tree.nodes, m.node_tree.links
    ra = next(x for x in n if x.type == "OUTPUT_MATERIAL")
    cu = ra.inputs[0].links[0].from_socket
    lw = n.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = .5
    mr = n.new("ShaderNodeMapRange")
    mr.interpolation_type = "SMOOTHSTEP"
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0, .75
    l.new(lw.outputs["Facing"], mr.inputs["Value"])
    tr = n.new("ShaderNodeMix")
    tr.data_type = "RGBA"
    tr.inputs[6].default_value, tr.inputs[7].default_value = (*rgb(loi), 1), (*rgb(than), 1)
    l.new(mr.outputs[0], tr.inputs[0])
    mr2 = n.new("ShaderNodeMapRange")
    mr2.inputs["From Min"].default_value, mr2.inputs["From Max"].default_value = 0, .9
    mr2.inputs["To Min"].default_value, mr2.inputs["To Max"].default_value = manh, manh * .22
    l.new(lw.outputs["Facing"], mr2.inputs["Value"])
    em, ad = n.new("ShaderNodeEmission"), n.new("ShaderNodeAddShader")
    l.new(tr.outputs[2], em.inputs["Color"])
    l.new(mr2.outputs[0], em.inputs["Strength"])
    l.new(cu, ad.inputs[0])
    l.new(em.outputs[0], ad.inputs[1])
    l.new(ad.outputs[0], ra.inputs[0])
    return m


def phat(mau, manh):
    m = bpy.data.materials.new(ten("phat"))
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear()
    ra, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission")
    em.inputs[0].default_value, em.inputs[1].default_value = (*rgb(mau), 1), manh
    l.new(em.outputs[0], ra.inputs[0])
    return m


def _manh(g):
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    return [p for p in getattr(g, "geoms", []) if isinstance(p, Polygon)]


def tam(g, z, vl, day=.03, vat=.008, ten_="tam"):
    """Tấm giấy từ hình phẳng shapely; day: nửa bề dày; vat: vát mép để bắt sáng."""
    cu = bpy.data.curves.new(ten(ten_), "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = day
    cu.bevel_depth = vat
    cu.bevel_resolution = 1
    cu.offset = -vat
    for p in _manh(g.buffer(0).simplify(.18)):
        for v in [p.exterior, *p.interiors]:
            d = np.asarray(v.coords)[:-1]
            if len(d) < 3:
                continue
            sp = cu.splines.new("POLY")
            sp.points.add(len(d) - 1)
            a = np.ones((len(d), 4))
            a[:, 0], a[:, 1], a[:, 2] = (d[:, 0] - W / 2) / 100, (H / 2 - d[:, 1]) / 100, 0
            sp.points.foreach_set("co", a.ravel())
            sp.use_cyclic_u = True
    o = bpy.data.objects.new(cu.name, cu)
    o.location.z = z
    cu.materials.append(vl)
    bpy.context.scene.collection.objects.link(o)
    # Blender đôi khi không lấp được hình lõm nhiều răng: so diện tích mặt trước, thiếu thì tự chia tam giác.
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    n, dt = len(me.polygons), np.zeros(len(me.polygons))
    nz = np.zeros(n * 3)
    me.polygons.foreach_get("area", dt)
    me.polygons.foreach_get("normal", nz)
    co = dt[nz[2::3] > .99].sum() * 1e4
    if co < .93 * g.area - 40:
        bpy.data.objects.remove(o)
        return _tam_luoi(g, z, vl, day)
    return o


def _tam_luoi(g, z, vl, day):
    """Tấm giấy tự chia tam giác, không vát mép."""
    dinh, mat, so = [], [], {}
    def i(x, y, s):
        k = (round(x, 3), round(y, 3), s)
        if k not in so:
            so[k] = len(dinh)
            dinh.append((X(x), Y(y), s * day))
        return so[k]
    for p in _manh(g.buffer(0).simplify(.18)):
        for t in shapely.constrained_delaunay_triangles(p).geoms:
            a = shapely.geometry.polygon.orient(t, -1).exterior.coords[:3]
            mat.append([i(*q, 1) for q in a])
            mat.append([i(*q, -1) for q in a[::-1]])
        for v in [p.exterior, *p.interiors]:
            d = v.coords
            for a, b in zip(d[:-1], d[1:]):
                mat.append([i(*a, 1), i(*b, 1), i(*b, -1), i(*a, -1)])
    me = bpy.data.meshes.new(ten("tam"))
    me.from_pydata(dinh, [], mat)
    me.materials.append(vl)
    o = bpy.data.objects.new(me.name, me)
    o.location.z = z
    bpy.context.scene.collection.objects.link(o)
    return o


def luoi(P, vl, day=.012, min_=True, ten_="luoi"):
    """Mặt cong từ mảng điểm (n, m, 3) đơn vị Blender."""
    n, m, _ = P.shape
    me = bpy.data.meshes.new(ten(ten_))
    i = np.arange(n * m).reshape(n, m)
    f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    me.from_pydata(P.reshape(-1, 3).tolist(), [], f.tolist())
    if min_:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.materials.append(vl)
    o = bpy.data.objects.new(me.name, me)
    bpy.context.scene.collection.objects.link(o)
    if day:
        md = o.modifiers.new("day", "SOLIDIFY")
        md.thickness = day
        md.offset = 0
    return o


def day_to(diem, r, vl, ten_="day"):
    """Ống tròn dọc theo các điểm (x, y điểm ảnh, z), r: bán kính điểm ảnh, số hoặc danh sách."""
    cu = bpy.data.curves.new(ten(ten_), "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 1
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new("POLY")
    sp.points.add(len(diem) - 1)
    for k, (x, y, z) in enumerate(diem):
        sp.points[k].co = (X(x), Y(y), z, 1)
        sp.points[k].radius = (r[k] if hasattr(r, "__len__") else r) / 100
    o = bpy.data.objects.new(cu.name, cu)
    cu.materials.append(vl)
    bpy.context.scene.collection.objects.link(o)
    return o


def cau(x, y, z, r, vl, seg=24):
    u = np.linspace(0, math.pi, seg)[:, None]
    v = np.linspace(0, 2 * math.pi, seg * 2)[None, :]
    P = np.stack([X(x) + r / 100 * np.sin(u) * np.cos(v), Y(y) + r / 100 * np.sin(u) * np.sin(v), z + r / 100 * np.cos(u) * np.ones_like(v)], -1)
    return luoi(P, vl, 0)


def den_dien(x, y, z, w, h, mau, cong, huong=(0, 0, -1)):
    """Đèn mảng."""
    from mathutils import Vector
    d = bpy.data.lights.new(ten("den"), "AREA")
    d.shape, d.size, d.size_y = "RECTANGLE", w / 100, h / 100
    d.color, d.energy = rgb(mau), cong
    o = bpy.data.objects.new(d.name, d)
    o.location = (X(x), Y(y), z)
    o.rotation_euler = Vector(huong).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False
    bpy.context.scene.collection.objects.link(o)
    return o


def den_diem(x, y, z, mau, cong, r=20):
    d = bpy.data.lights.new(ten("den"), "POINT")
    d.color, d.energy, d.shadow_soft_size = rgb(mau), cong, r / 100
    o = bpy.data.objects.new(d.name, d)
    o.location = (X(x), Y(y), z)
    o.visible_camera = False
    bpy.context.scene.collection.objects.link(o)
    return o


def dung(ten_, in_=True):
    s = bpy.context.scene
    s.render.filepath = os.path.join(RA, ten_ + ".png")
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA" if s.render.film_transparent else "RGB"
    s.render.image_settings.color_depth = "16"
    t = time.time()
    fd = os.dup(1)
    nul = os.open(os.devnull, os.O_WRONLY)
    os.dup2(nul, 1)
    bpy.ops.render.render(write_still=True)
    os.dup2(fd, 1)
    if in_:
        print(ten_, s.render.resolution_x, s.render.resolution_y, f"{time.time() - t:.1f}s", flush=True)
    return s.render.filepath


# ---- hình phẳng

def song(hat, n=7, mem=1.0):
    """Hàm nhiễu trơn một chiều, chu kỳ 2 pi."""
    r = np.random.default_rng(hat)
    a = r.normal(size=n) / (np.arange(1, n + 1) ** mem)
    p = r.uniform(0, 2 * math.pi, n)
    return lambda t: sum(a[k] * np.sin((k + 1) * t + p[k]) for k in range(n))


def lo_huu_co(cx, cy, rx, ry, hat, do=.08, n=6, mem=.9, k=400):
    """Lỗ tròn méo như cắt tay."""
    t = np.linspace(0, 2 * math.pi, k, endpoint=False)
    f = 1 + do * song(hat, n, mem)(t)
    return Polygon(np.c_[cx + rx * f * np.cos(t), cy + ry * f * np.sin(t)]).buffer(0)


def may(cx, cy, w, hat, tang=3):
    """Cụm mây tròn kiểu tranh sơn mài: đáy phẳng, lưng nhiều cung."""
    r = random.Random(hat)
    g = []
    for t in range(tang):
        y = cy - t * w * .075
        nua = w / 2 * (1 - .28 * t)
        n = max(2, 5 - t)
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * 2 * nua / n + r.uniform(-1, 1) * w * .02
            g.append(Point(x, y).buffer(w * r.uniform(.075, .115), 32))
        g.append(box(cx - nua, y - w * .012, cx + nua, y + w * .05).buffer(w * .03, 16))
    return unary_union(g).buffer(-w * .018, 32).buffer(w * .018, 32)


def nui(y, bien, hat, n=9, mem=1.05, day=760, nhon=0.0, x0=-40, x1=1320):
    """Lưng núi."""
    t = np.linspace(0, 2 * math.pi, 700)
    f = song(hat, n, mem)(t)
    if nhon:
        f = f * (1 - nhon) + nhon * (1 - 2 * np.abs(np.sin(2.1 * t + hat)))
    x = np.linspace(x0, x1, 700)
    return Polygon([(x0, day), *zip(x, y - bien * f), (x1, day)]).buffer(0)


# ---- hoa

def canh_hoa(goc, dai, rong, cong=.35, khum=.5, xe=.06, cuong=.10, n=14, m=11, hat=0):
    """Một cánh: điểm (n, m, 3) quanh gốc, đơn vị điểm ảnh; goc: hướng, cong: mép ngoài ngửa lên."""
    r = np.random.default_rng(hat)
    u = np.linspace(0, 1, n)[:, None]
    v = np.linspace(-1, 1, m)[None, :]
    q = .60
    u = 1 - (1 - u) ** 1.5                                       # dày điểm về phía đầu cánh cho mép tròn
    be = np.where(u < q, cuong + (1 - cuong) * np.sin(np.clip(u / q, 0, 1) * math.pi / 2) ** 1.15, np.sqrt(np.clip(1 - ((u - q) / (1 - q)) ** 2.3, 0.0004, 1)))
    x = u * dai * (1 - xe * np.exp(-(v / .22) ** 2) * u ** 6 * 2.2 - .09 * v ** 2 * u ** 3)
    y = v * be * rong / 2
    gon = .05 * np.sin(3.2 * v * math.pi + r.uniform(0, 6)) * u ** 2 + .03 * np.sin(7 * u + r.uniform(0, 6))
    z = dai * (cong * u ** 1.8 + khum * .5 * (v ** 2) * be * rong / dai * .5 + gon)
    c, s = math.cos(goc), math.sin(goc)
    return np.stack(np.broadcast_arrays(x * c - y * s, x * s + y * c, z), -1)


def dat(P, x, y, z, xoay=(0, 0, 0), k=1.0):
    """Đặt mảng điểm (điểm ảnh, y lên) vào cảnh; xoay: Euler độ."""
    from mathutils import Euler
    R = np.array(Euler([math.radians(a) for a in xoay]).to_matrix())
    Q = (P.reshape(-1, 3) * k / 100) @ R.T
    return (Q + np.array([X(x), Y(y), z])).reshape(P.shape)
