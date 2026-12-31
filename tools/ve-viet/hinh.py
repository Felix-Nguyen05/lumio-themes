"""Ba bo bieu tuong suy tu net goc cua app: Net manh, Net dam (doi do day), Thanh dam (ngoi but bet).
hinh.py <thu muc drawable cua app> <thu muc icons cua kho>"""
import os, json, math, re, sys
from pathlib import Path
import numpy as np
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
sys.path.insert(0, os.environ.get("LUMIO_PANEL", "../lumio-panel") + "/tools/release")      # kho lumio-panel
import look_pack as L

SO = re.compile(r"-?\d+(?:\.\d+)?")
def duong(d, n=14):
    """Cac net gay khuc cua mot path M L C Z; True neu khep."""
    ra, p = [], None
    for c, v in re.findall(r"([MLCZ])([^MLCZ]*)", d):
        v = list(map(float, SO.findall(v)))
        if c == "M": p = [(v[0], v[1])]; ra.append([p, False]); v = v[2:]; c = "L"
        if c == "L": p += list(zip(v[::2], v[1::2]))
        elif c == "C":
            for i in range(0, len(v), 6):
                a, b, e, f = np.array(p[-1]), np.array(v[i:i + 2]), np.array(v[i + 2:i + 4]), np.array(v[i + 4:i + 6])
                p += [tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * e + t ** 3 * f) for t in (k / n for k in range(1, n + 1))]
        else: ra[-1][1] = True
    return ra
def chu(g, sai):
    s = ""
    for q in sorted(getattr(g, "geoms", [g]), key=lambda q: -q.area):
        q = orient(q)
        for v in (q.exterior, *q.interiors):
            v = Polygon(v).simplify(sai).exterior.coords[:-1]
            if len(v) >= 3 and Polygon(v).area > .02: s += "M" + "L".join(f"{L.number(x)} {L.number(y)}" for x, y in ((round(x, 2), round(y, 2)) for x, y in v)) + "Z"
    return s
def ngoi(net, a, b, goc):
    """Quet ngoi but bet hinh bau duc a x b nghieng goc do doc theo net."""
    def T(g): return affinity.scale(affinity.rotate(g, -goc, origin=(0, 0)), 1, a / b, origin=(0, 0))
    def N(g): return affinity.rotate(affinity.scale(g, 1, b / a, origin=(0, 0)), goc, origin=(0, 0))
    v = []
    for p, k in net:
        p = [q for i, q in enumerate(p) if not i or q != p[i - 1]]
        g = Point(p[0]) if len(p) < 2 else LineString([*p, p[0]] if k and p[0] != p[-1] else p)
        v.append(N(T(g).buffer(a, quad_segs=6)))
    return unary_union(v)
def manh(ic): return {n: [dict(p, w=round(p["w"] * .7, 2)) if p["w"] else p for p in v] for n, v in ic.items()}
def khoi(v, z=1.):
    """Vung muc cua mot hinh khi net day z lan."""
    g = [unary_union([(LineString(p) if len(p) > 1 else Point(p[0])).buffer(q["w"] * z / 2, quad_segs=5) for p, _ in duong(q["d"], 8)]) if q["w"] else unary_union([Polygon(p).buffer(0) for p, _ in duong(q["d"], 8) if len(p) > 2]) for q in v]
    return unary_union(g)
def dang(g):
    """So manh roi va so lo trong: hai so nay doi la net da dinh vao nhau."""
    ds = [q for q in getattr(g, "geoms", [g]) if q.area > .05]
    return len(ds), sum(Polygon(r).area > .12 for q in ds for r in q.interiors)
def hep(g, gc, muc=.34):
    """Khe con lai so voi hinh goc: dien tich khe hep hon 0,5 don vi tang them bao nhieu."""
    def k(x): return x.buffer(.25).buffer(-.25).area - x.area
    return k(g) - k(gc)
def dam(ic):
    """Day hon 1,32 lan; hinh nao net sap dinh thi 1,2 lan. Cap bat tat, mo dong luon cung do day."""
    day = {}
    for n, v in ic.items():
        g0, g = khoi(v), khoi(v, 1.32)
        k = re.sub("_(on|off|open|closed|clear|detected)$", "", n)
        day[k] = min(day.get(k, 1.32), 1.32 if dang(g) == dang(g0) and hep(g, g0) < .9 else 1.2)
    return {n: [dict(p, w=round(p["w"] * day[re.sub("_(on|off|open|closed|clear|detected)$", "", n)], 2)) if p["w"] else p for p in v] for n, v in ic.items()}
def thanh_dam(ic):
    ra = {}
    for n, v in ic.items():
        nhom, m = {}, []
        for p in v:
            if p["w"]: nhom.setdefault(p.get("a", 1), []).append(p)
            else: m.append(p)
        m += [dict(d=chu(unary_union([ngoi(duong(p["d"]), 1.16 * p["w"] / 1.75, .46 * p["w"] / 1.75, -42) for p in ps]), .055), w=0) | ({} if a == 1 else dict(a=a)) for a, ps in nhom.items()]
        ra[n] = m
    return ra
BO = {"icons-net-manh": (manh, "Nét mảnh", "Fine line", "Nét thanh nhẹ, hợp với đồng hồ chữ mảnh. Đổi 154 biểu tượng trong app.", "Light, fine lines that match the thin clock. Changes 154 icons in the app."),
      "icons-net-dam": (dam, "Nét đậm", "Bold line", "Nét to, rõ từ xa, hợp với theme Rõ từ xa. Đổi 154 biểu tượng trong app.", "Thick lines, clear from afar, made for the Clear from afar theme. Changes 154 icons in the app."),
      "icons-thanh-dam": (thanh_dam, "Thanh đậm", "Pen stroke", "Nét thanh nét đậm như chữ viết ngòi bút lá tre. Đổi 154 biểu tượng trong app.", "Thin and thick strokes, as written with a broad nib pen. Changes 154 icons in the app.")}
if __name__ == "__main__":
    goc = L.icons_of(sys.argv[1])
    for i, (f, vi, en, mvi, men) in BO.items():
        d = Path(sys.argv[2]) / i; d.mkdir(parents=True, exist_ok=True)
        ic = f(goc); raw = L.compact(ic); L.check_icons(ic)
        (d / "icons.json").write_text("{\n" + ",\n".join(f" {json.dumps(k)}: {json.dumps(v, separators=(',', ':'))}" for k, v in ic.items()) + "\n}\n", "utf-8", newline="\n")
        (d / "pack.json").write_text(json.dumps(dict(schema=1, id=i, type="icons", format=1, versionCode=1, min_panel=26123113, name=dict(vi=vi, en=en), desc=dict(vi=mvi, en=men), author="Lumio", license="Lumio", files={}), ensure_ascii=False, indent=1) + "\n", "utf-8", newline="\n")
        (d / "NGUON.md").write_text(f"# {vi}\n\n| Tệp | Nguồn |\n|---|---|\n| `icons.json` | Tính bằng mã từ biểu tượng gốc của Lumio Panel, hàm `{f.__name__}` trong `tools/ve-viet/hinh.py`. Không lấy hình của bộ khác |\n| `thumb.jpg`, `preview-1.jpg` | Vẽ bằng `tools/ve-viet/anh_hinh.py` từ chính `icons.json` |\n", "utf-8", newline="\n")
        print(i, len(ic), "hinh", len(raw) // 1024, "KB, nhieu lenh nhat", max((sum(len(re.findall("[MLCZ]", p["d"])) for p in v), n) for n, v in ic.items()))
