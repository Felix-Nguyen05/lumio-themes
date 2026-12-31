"""Màn chờ vật liệu thật: đĩa, vòng, bi bằng kim loại, kính, đá, gốm men rạn, gỗ trên nền đen. Dựng bằng Blender Cycles.
vat_lieu.py <bộ> <sáng: a|b|bi> [k] [mẫu]     a, b: hai thế sáng của cùng cảnh, app cho sáng trượt chậm từ a sang b; bi: viên bi rời."""
import math, os, sys, time
import numpy as np
import bpy
from giay import moi, rgb, X, Y, ten, RA, W, H
D = math.radians

def vl(**k):
    m = bpy.data.materials.new(ten("vl")); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    for a, v in k.items(): b.inputs[a.replace("_", " ")].default_value = v
    return m, n, l, b

def toa(n, l, sc=(1, 1, 1)):
    t = n.new("ShaderNodeTexCoord"); m = n.new("ShaderNodeMapping"); m.inputs["Scale"].default_value = sc
    l.new(t.outputs["Object"], m.inputs[0]); return m.outputs[0]

def nut(n, kieu, **k):
    x = n.new("ShaderNode" + kieu)
    for a, v in k.items():
        if a.startswith("_"): setattr(x, a[1:], v)
        else: x.inputs[a.replace("_", " ")].default_value = v
    return x

def dai(n, l, vao, moc):
    r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) < len(moc): e.new(.5)
    for i, (p, c) in enumerate(moc): e[i].position = p; e[i].color = (*rgb(c), 1)
    l.new(vao, r.inputs[0]); return r.outputs[0]

def kim(mau, nham=.24, tien=True):
    """Kim loại tiện tròn: vân đồng tâm, vệt sáng hình quạt."""
    m, n, l, b = vl(Metallic=1, Roughness=nham, Base_Color=(*rgb(mau), 1), Anisotropic=.82 if tien else 0)
    if tien:
        t = n.new("ShaderNodeTangent"); t.direction_type = "RADIAL"; t.axis = "Z"; l.new(t.outputs[0], b.inputs["Tangent"])
        v = nut(n, "VectorMath", _operation="MULTIPLY"); v.inputs[1].default_value = (1, 1, 0); l.new(toa(n, l), v.inputs[0])
        d = nut(n, "VectorMath", _operation="LENGTH"); l.new(v.outputs[0], d.inputs[0])
        s = nut(n, "TexNoise", _noise_dimensions="1D", Scale=70, Detail=5, Roughness=.7); l.new(d.outputs["Value"], s.inputs["W"])
        r = nut(n, "MapRange", From_Min=.3, From_Max=.7, To_Min=nham - .08, To_Max=nham + .13); l.new(s.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Roughness"])
        p = nut(n, "Bump", Strength=.10, Distance=.006); l.new(s.outputs[0], p.inputs["Height"]); l.new(p.outputs[0], b.inputs["Normal"])
    return m

def kinh(mau="#FFFFFF", nham=0.0, ior=1.45):
    return vl(Base_Color=(*rgb(mau), 1), Roughness=nham, IOR=ior, Transmission_Weight=1)[0]

def bong(mau="#0B0C10", nham=.34):
    """Tấm nền sẫm, bóng như kính khói."""
    return vl(Base_Color=(*rgb(mau), 1), Roughness=nham, IOR=1.5, Coat_Weight=.35, Coat_Roughness=.22)[0]

def da(nen="#F1EFEA", van="#9A958C", to=.8, hat=0):
    m, n, l, b = vl(Roughness=.22, Coat_Weight=.5, Coat_Roughness=.05, Subsurface_Weight=.12, Subsurface_Scale=.08)
    v = toa(n, l); mp = v.node; mp.inputs["Location"].default_value = (hat, hat * .7, hat * .3)
    s = nut(n, "TexNoise", Scale=to, Detail=5, Roughness=.5, Distortion=.55); l.new(v, s.inputs[0])
    a = nut(n, "Math", _operation="SUBTRACT"); a.inputs[1].default_value = .5; l.new(s.outputs[0], a.inputs[0])
    c = nut(n, "Math", _operation="ABSOLUTE"); l.new(a.outputs[0], c.inputs[0])
    l.new(dai(n, l, c.outputs[0], [(0, van), (.012, nen), (.09, nen)]), b.inputs["Base Color"]); return m

def men_ran(nen="#E9E2D0", net="#6E5A3C", to=2.6):
    """Gốm men rạn: lưới rạn mảnh dưới lớp men trong."""
    m, n, l, b = vl(Roughness=.18, Coat_Weight=1, Coat_Roughness=.03, Subsurface_Weight=.15, Subsurface_Scale=.05)
    v = toa(n, l)
    s = nut(n, "TexNoise", Scale=3, Detail=3); l.new(v, s.inputs[0])
    x = nut(n, "Mix", _data_type="VECTOR"); x.inputs[0].default_value = .10; l.new(v, x.inputs[4]); l.new(s.outputs[1], x.inputs[5])
    out = None
    for sc, day in ((to, .016), (to * 2.3, .010)):
        o = nut(n, "TexVoronoi", _feature="DISTANCE_TO_EDGE", Scale=sc); l.new(x.outputs[1], o.inputs["Vector"])
        r = nut(n, "MapRange", From_Min=0, From_Max=day * (1 if sc == to else 1.4), To_Min=0 if sc == to else .55, To_Max=1); l.new(o.outputs[0], r.inputs[0])
        if out is None: out = r.outputs[0]
        else:
            u = nut(n, "Math", _operation="MULTIPLY"); l.new(out, u.inputs[0]); l.new(r.outputs[0], u.inputs[1]); out = u.outputs[0]
    l.new(dai(n, l, out, [(0, net), (1, nen)]), b.inputs["Base Color"]); return m

def ngoc(a="#1B4A3C", c="#A9CDB4", to=1.3):
    m, n, l, b = vl(Roughness=.12, Coat_Weight=.8, Coat_Roughness=.02, Subsurface_Weight=.55, Subsurface_Scale=.35, Subsurface_Radius=(.3, 1, .6))
    s = nut(n, "TexNoise", Scale=to, Detail=8, Roughness=.6, Distortion=1.6); l.new(toa(n, l), s.inputs[0])
    l.new(dai(n, l, s.outputs[0], [(.28, a), (.5, "#4F8A70"), (.72, c)]), b.inputs["Base Color"]); return m

def go(a="#2E1A0F", c="#8A5A34"):
    m, n, l, b = vl(Roughness=.42, Coat_Weight=.25, Coat_Roughness=.18)
    v = toa(n, l, (1, .10, 1))
    s = nut(n, "TexNoise", Scale=3.6, Detail=7, Roughness=.55, Distortion=.9); l.new(v, s.inputs[0])
    f = nut(n, "TexNoise", Scale=34, Detail=4, Roughness=.7); l.new(toa(n, l, (1, .05, 1)), f.inputs[0])
    x = nut(n, "Math", _operation="MULTIPLY_ADD"); x.inputs[1].default_value = .35; l.new(f.outputs[0], x.inputs[0]); l.new(s.outputs[0], x.inputs[2])
    l.new(dai(n, l, x.outputs[0], [(.48, a), (.66, "#5B3820"), (.86, c)]), b.inputs["Base Color"])
    p = nut(n, "Bump", Strength=.12, Distance=.01); l.new(f.outputs[0], p.inputs["Height"]); l.new(p.outputs[0], b.inputs["Normal"]); return m

def tien(ho, vat, x, y, z=0, xoay=(0, 0, 0), kin=True, mui=220):
    """Xoay tròn mặt cắt ho [(bán kính, cao)] (điểm ảnh); kin: khép vòng như chiếc nhẫn."""
    P, F, k = [], [], len(ho)
    for i in range(mui):
        a = 2 * math.pi * i / mui
        P += [(r / 100 * math.cos(a), r / 100 * math.sin(a), h / 100) for r, h in ho]
    for i in range(mui):
        j = (i + 1) % mui
        for q in range(k if kin else k - 1):
            u = (q + 1) % k; F.append((i * k + q, j * k + q, j * k + u, i * k + u))
    if not kin: F += [tuple(i * k for i in range(mui))[::-1], tuple(i * k + k - 1 for i in range(mui))]
    g = bpy.data.meshes.new(ten("tien")); g.from_pydata(P, [], F); g.update()
    g.polygons.foreach_set("use_smooth", [True] * len(g.polygons)); g.set_sharp_from_angle(angle=D(38)); g.materials.append(vat)
    o = bpy.data.objects.new(g.name, g); bpy.context.collection.objects.link(o)
    o.location = (X(x), Y(y), z / 100); o.rotation_euler = [D(v) for v in xoay]; return o

def vat_canh(r0, r1, d, v=4, n=5):
    """Mặt cắt có mép bo. r0 = 0: đĩa đặc."""
    c = lambda cx, cy, a0, a1: [(cx + v * math.cos(D(a0 + (a1 - a0) * i / n)), cy + v * math.sin(D(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    ngoai = c(r1 - v, -d / 2 + v, -90, 0) + c(r1 - v, d / 2 - v, 0, 90)
    return ngoai if not r0 else ngoai + c(r0 + v, d / 2 - v, 90, 180) + c(r0 + v, -d / 2 + v, 180, 270)

def dia(vat, x, y, z, r, d, xoay, v=4): return tien([(.01, -d / 2)] + vat_canh(0, r, d, v) + [(.01, d / 2)], vat, x, y, z, xoay, kin=False)
def vong(vat, x, y, z, r0, r1, d, xoay, v=4): return tien(vat_canh(r0, r1, d, v), vat, x, y, z, xoay)
def bi(vat, x, y, z, r): return tien([(max(.01, r * math.cos(D(a))), r * math.sin(D(a))) for a in range(-90, 91, 3)], vat, x, y, z, kin=False)

def tam_sang(x, y, z, w, h, toi, cong, mau="#FFFFFF"):
    """Hộp đèn mềm hướng về điểm toi."""
    from mathutils import Vector
    d = bpy.data.lights.new(ten("den"), "AREA"); d.shape = "RECTANGLE"; d.size, d.size_y, d.energy, d.color = w / 100, h / 100, cong, rgb(mau)
    o = bpy.data.objects.new(d.name, d); bpy.context.collection.objects.link(o); o.location = (X(x), Y(y), z / 100)
    o.rotation_euler = (Vector((X(toi[0]), Y(toi[1]), toi[2] / 100)) - o.location).to_track_quat("-Z", "Y").to_euler(); return o

def may_anh():
    s = bpy.context.scene; c = s.camera; c.data.type = "PERSP"; c.data.sensor_width = 36; c.location = (0, 0, 22); c.data.lens = 36 * 22 / 12.8
    s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"
    s.cycles.max_bounces = 14; s.cycles.transmission_bounces = 12; s.cycles.glossy_bounces = 6; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.cycles.sample_clamp_indirect = 6

def quanh(huong, am, lanh, k=1.0):
    """Trời giả cho kim loại và kính soi vào: sáng dần về phía huong; máy ảnh chỉ thấy nền đen."""
    w = bpy.context.scene.world; n, l = w.node_tree.nodes, w.node_tree.links; n.clear()
    ra = n.new("ShaderNodeOutputWorld"); t = n.new("ShaderNodeTexCoord"); m = n.new("ShaderNodeMix"); m.data_type = "RGBA"
    d = nut(n, "VectorMath", _operation="DOT_PRODUCT"); h = math.sqrt(sum(v * v for v in huong)); d.inputs[1].default_value = [v / h for v in huong]
    l.new(t.outputs["Generated"], d.inputs[0])
    q = nut(n, "MapRange", From_Min=-1, From_Max=1); l.new(d.outputs["Value"], q.inputs[0])
    c = dai(n, l, q.outputs[0], [(0, "#000000"), (.42, "#07090D"), (.60, lanh), (.82, am), (1, "#FFFFFF")])
    soi = n.new("ShaderNodeBackground"); l.new(c, soi.inputs[0]); soi.inputs[1].default_value = k
    den = n.new("ShaderNodeBackground"); den.inputs[0].default_value = (*rgb("#030407"), 1)
    p = n.new("ShaderNodeLightPath"); x = n.new("ShaderNodeMixShader"); n.remove(m)
    l.new(p.outputs["Is Camera Ray"], x.inputs[0]); l.new(soi.outputs[0], x.inputs[1]); l.new(den.outputs[0], x.inputs[2]); l.new(x.outputs[0], ra.inputs[0])

BO = {}
def bo(f): BO[f.__name__] = f; return f

def sang(the, am, lanh, k=1.0):
    """the 0: sáng chính bên trái, cao; 1: sáng chính trượt sang phải, thấp dần."""
    if the == 0: quanh((-.75, .85, .55), "#8A7C6C", "#1C222C", .75 * k)
    else: quanh((.80, .75, .60), "#8A7C6C", "#1C222C", .75 * k)
    if the == 0:
        tam_sang(390, -160, 700, 420, 760, (890, 380, 0), 1050 * k, am); tam_sang(1410, 60, 520, 260, 900, (890, 380, 0), 260 * k, lanh)
    else:
        tam_sang(1330, -260, 620, 520, 420, (890, 380, 0), 950 * k, am); tam_sang(350, 620, 520, 280, 900, (890, 380, 0), 300 * k, lanh)
    tam_sang(870, 940, -300, 900, 200, (890, 380, 0), 240 * k, lanh)

def cau_kinh(x, y, z, r): return bi(kinh("#F6FAFF", 0, 1.5), x, y, z, r)

def da_ong(mau="#B5613A", mau2="#7A3B22"):
    """Đá ong: nhám, rỗ lỗ nhỏ."""
    m, n, l, b = vl(Roughness=.82)
    v = toa(n, l); s = nut(n, "TexNoise", Scale=2.2, Detail=8, Roughness=.68); l.new(v, s.inputs[0])
    l.new(dai(n, l, s.outputs[0], [(.34, mau2), (.62, mau)]), b.inputs["Base Color"])
    o = nut(n, "TexVoronoi", _feature="SMOOTH_F1", Scale=17); l.new(v, o.inputs["Vector"])
    r = nut(n, "MapRange", From_Min=.10, From_Max=.34); l.new(o.outputs[0], r.inputs[0])
    p = nut(n, "Bump", Strength=.55, Distance=.03); l.new(r.outputs[0], p.inputs["Height"]); l.new(p.outputs[0], b.inputs["Normal"]); return m

def hop(vat, x, y, z, w, h, d, xoay=(0, 0, 0), v=3):
    g = bpy.data.meshes.new(ten("hop")); a, b_, c = w / 200, h / 200, d / 200
    g.from_pydata([(i * a, j * b_, k * c) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    g.materials.append(vat); o = bpy.data.objects.new(g.name, g); bpy.context.collection.objects.link(o)
    o.location = (X(x), Y(y), z / 100); o.rotation_euler = [D(q) for q in xoay]
    e = o.modifiers.new("v", "BEVEL"); e.width = v / 100; e.segments = 3; return o

def vom(vat, x, day_, z, w, h, d, lo=0):
    """Vòm cửa dày d, chân ở y = day_; lo: bề rộng cửa, 0 là tấm đặc."""
    from shapely.geometry import box, Point
    if not lo:
        from giay import _tam_luoi
        return _tam_luoi(box(x - w / 2, day_ - h + w / 2, x + w / 2, day_).union(Point(x, day_ - h + w / 2).buffer(w / 2, 64)), z / 100, vat, d / 100)
    tim, r, day, v, nen = day_ - h + w / 2, (w + lo) / 4, (w - lo) / 4, 4, 1.2                # quét một tiết diện bo góc dọc theo hai chân và nửa vòng tròn
    td = []
    for i, j in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        g = math.atan2(j, i); cx, cz = i * (day - v), j * (d / 2 - v); goc = [g - math.pi / 4 + k * math.pi / 8 for k in range(5)]
        q = [(cx + v * math.cos(t), cz + v * math.sin(t)) for t in goc]
        td += [(q[0][0] + nen * math.sin(goc[0]), q[0][1] - nen * math.cos(goc[0]))] + q + [(q[4][0] - nen * math.sin(goc[4]), q[4][1] + nen * math.cos(goc[4]))]
    duong = [(x - r, y, -1, 0) for y in np.linspace(day_, tim, 24)[:-1]] + [(x - r * math.cos(t), tim - r * math.sin(t), -math.cos(t), -math.sin(t)) for t in np.linspace(0, math.pi, 120)] + [(x + r, y, 1, 0) for y in np.linspace(tim, day_, 24)[1:]]
    m, k = len(td), len(duong); g = bpy.data.meshes.new(ten("vom"))
    g.from_pydata([(X(px + nx * o), Y(py + ny * o), (z + c) / 100) for px, py, nx, ny in duong for o, c in td], [], [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(k - 1) for j in range(m)] + [tuple(range(m)), tuple(range((k - 1) * m, k * m))])
    g.materials.append(vat); g.shade_smooth(); g.validate(); o = bpy.data.objects.new(g.name, g); bpy.context.collection.objects.link(o)
    import bmesh; q = bmesh.new(); q.from_mesh(g); bmesh.ops.recalc_face_normals(q, faces=q.faces); q.to_mesh(g); q.free(); return o

def nghieng(do):
    """Máy ảnh nhìn chếch từ trên xuống do độ, vẫn ngắm giữa cảnh."""
    c = bpy.context.scene.camera; c.location = (0, 22 * math.sin(D(do)), 22 * math.cos(D(do))); c.rotation_euler = (-D(do), 0, 0)

@bo
def gom_ran(the):
    """Bát men rạn xanh bịt miệng đồng, trước một vành đồng mảnh như vầng trăng."""
    vong(kim("#D0A05C", .2), 905, 318, -190, 262, 274, 16, (-10, 24, 0), 3)
    men = men_ran("#A9C4B4", "#3F5247", 1.5)
    ngoai = [(62, -112), (62, -98), (70, -92), (112, -74), (152, -36), (178, 14), (190, 70)]; trong = [(184, 74), (171, 18), (146, -28), (106, -62), (60, -78), (.01, -84)]
    tien([(.01, -104), (50, -104), (54, -112)] + ngoai + trong, men, 880, 420, 40, (-58, 0, -9), kin=False)
    o = tien(vat_canh(182, 192, 10, 4), kim("#D6A662", .18, False), 880, 420, 40, (-58, 0, -9)); o.location = o.matrix_basis @ __import__("mathutils").Vector((0, 0, .72))
    sang(the, "#FFE8CC", "#CFE4F2")

@bo
def vom_dat(the):
    """Ba lớp vòm đá ong lùi dần, một viên bi đồng nằm ở ngưỡng cửa."""
    nghieng(9)
    hop(da_ong("#7B4B36", "#4E2E22"), 900, 640, -40, 760, 60, 560, v=5)
    for i, (w, h, lo, z, m, m2) in enumerate(((520, 560, 390, -150, "#84543C", "#5C3626"), (400, 440, 286, -40, "#B07C58", "#83553B"), (292, 322, 0, -230, "#E2BE96", "#C2946A"))):
        vom(da_ong(m, m2), 900, 612, z, w, h, 90, lo)
    bi(kim("#D9A75C", .12, False), 800, 560, 130, 52)
    sang(the, "#FFDDB8", "#C8D6F5", 1.15)

@bo
def lam_go(the):
    """Lam gỗ lượn sóng, quả cầu kính phía trước uốn cong những thanh lam."""
    vat = go()
    for i in range(15):
        x = 598 + i * 46; hop(vat, x, 360, -120 + 70 * math.sin(i * .62), 24, 640, 90, (0, 12 * math.cos(i * .62), 0), 4)
    cau_kinh(905, 372, 210, 138)
    sang(the, "#FFDDB4", "#BFD2F5", 1.1)
    for o in bpy.context.collection.objects:
        if o.type == "LIGHT": o.visible_glossy = o.visible_transmission = False

@bo
def ngoc_dong(the):
    """Vòng ngọc treo trên thanh đồng đỏ."""
    dia(kim("#CE7A50", .22, False), 890, 352, -20, 24, 700, (0, 78, 12), 5)
    vong(ngoc(), 900, 340, 0, 84, 222, 58, (-16, 34, 0), 14)
    dia(kim("#CE7A50", .2), 690, 396, 70, 46, 20, (0, 78, 12), 5); dia(kim("#CE7A50", .2), 1090, 309, -72, 46, 20, (0, 78, 12), 5)
    sang(the, "#FFF0DC", "#C8F0E4")

@bo
def quy_dao(the):
    """Quả cầu đá đen vân sáng giữa ba vành thép nghiêng khác nhau."""
    bi(da("#17181D", "#B9BCC4", .62, 4), 890, 360, 0, 132)
    for r, x in ((206, (-66, 18, 0)), (252, (-74, -26, 0)), (296, (-58, 40, 0))): vong(kim("#D2D6DE", .16), 890, 360, 0, r, r + 9, 12, x, 3)
    sang(the, "#FFF4E6", "#BFD0FF", 1.35)

VIEN = dict(gom_ran=lambda: kim("#E3B266", .30, False), ngoc_dong=lambda: kim("#D98A62", .30, False), quy_dao=lambda: kim("#D5D8DE", .26, False))

if __name__ == "__main__":
    t, the, k, mau = sys.argv[1], sys.argv[2], float((sys.argv + ["1"])[3] if len(sys.argv) > 3 else 1), int(sys.argv[4]) if len(sys.argv) > 4 else 220
    s = moi(mau, the == "bi", "#05060A", .12); may_anh(); luc = time.time()
    if the == "bi":
        quanh((-.55, .8, .75), "#A89A88", "#2A303A", 1.1); bi(VIEN[t](), 640, 360, 0, 40); tam_sang(300, -40, 700, 700, 760, (640, 360, 0), 900, "#FFEBD0"); tam_sang(1040, 700, -900, 500, 700, (640, 360, 0), 700, "#CFE0FF")
        s.render.use_border = s.render.use_crop_to_border = True
        s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = 590 / 1280, 690 / 1280, 310 / 720, 410 / 720
    else: BO[t]({"a": 0, "b": 1}[the])
    s.render.resolution_x, s.render.resolution_y = round(1280 * k), round(720 * k)
    s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA" if the == "bi" else "RGB"
    s.render.filepath = f"{RA}/vl-{t.replace('_', '-')}-{the}.png"; bpy.ops.render.render(write_still=True); print(t, the, f"{time.time() - luc:.0f}s")
