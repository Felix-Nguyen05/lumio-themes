"""Bang xem bo bieu tuong: anh_hinh.py <icons.json> <ra.png> [cot] ; va thumb, preview-1 cua goi (--goi <thu muc goi>)."""
import io, json, sys
from pathlib import Path
import resvg_py
from PIL import Image
def hinh(v, mau, x, y, c):
    s = "".join(f'<path d="{p["d"]}" ' + (f'fill="none" stroke="{mau}" stroke-width="{p["w"]}" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="{p.get("a", 1)}"' if p["w"] else f'fill="{mau}" fill-opacity="{p.get("a", 1)}"') + "/>" for p in v)
    return f'<g transform="translate({x - c / 2} {y - c / 2}) scale({c / 24})">{s}</g>'
def tron(v, x, y, r, bat):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#FFB547" if bat else "#2B2F38"}"/>' + hinh(v, "#1A1206" if bat else "#F2F4F7", x, y, r * 1.1)
def ve(than, w, h, z=1):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * z}" height="{h * z}"><defs><linearGradient id="n" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#232832"/><stop offset="1" stop-color="#15181E"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#n)"/>{than}</svg>'
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s)))).convert("RGB")
def goi(d):
    """thumb.jpg 320x180 va preview-1.jpg 960x540, dung vi tri bang so cua Kho (D-029 TOA-DO.md)."""
    d = Path(d); ic = json.loads((d / "icons.json").read_text("utf-8"))
    co = ("bulb_on 1,bulb_off,light_ceiling_on 1,fan 1,ac_on,switch_off,curtain_open 1,plug_on,tv_on,humidifier" if (d / "icons.json").stat().st_size > 0 else "").split(",")
    t = ""
    for i, n in enumerate(co):
        n, *bat = n.split(); n = "ic_dev_" + n if "ic_dev_" + n in ic else dict(plug_on="ic_sys_plug", humidifier="ic_room_living").get(n, "ic_dev_bulb_off")
        x, y = 8.6 + 62 * (i % 5), 32 + 62 * (i // 5)
        t += f'<rect x="{x}" y="{y}" width="54.4" height="54.4" rx="15.2" fill="{"#FFB547" if bat else "#FFFFFF"}" fill-opacity="{1 if bat else .07}"/>' + hinh(ic[n], "#1A1206" if bat else "#F2F4F7", x + 27.2, y + 27.2, 35)
    ve(t, 320, 180).save(d / "thumb.jpg", quality=90, optimize=True)
    t = ""
    for y, bat, ten in ((198.3, 1, ("ic_dev_bulb_on", "ic_dev_fan", "ic_dev_ac_on", "ic_dev_tv_on")), (459.8, 0, ("ic_dev_bulb_off", "ic_dev_curtain_open", "ic_room_living", "ic_room_bedroom"))):
        for i, n in enumerate(ten):
            x = 308.2 + 178.1 * i
            t += f'<circle cx="{x}" cy="{y}" r="51.8" fill="{"#FFB547" if bat else "#FFFFFF"}" fill-opacity="{1 if bat else .08}"/>' + hinh(ic[n], "#1A1206" if bat else "#F2F4F7", x, y, 63.2)
    ve(t, 960, 540).save(d / "preview-1.jpg", quality=90, optimize=True)
if __name__ == "__main__":
    if sys.argv[1] == "--goi":
        for d in sys.argv[2:]: goi(d)
        sys.exit()
    ic = json.load(open(sys.argv[1])); c = int(sys.argv[3]) if len(sys.argv) > 3 else 16; o = 74
    ten = [n for n in ic if len(sys.argv) < 5 or any(n.startswith(k) for k in sys.argv[4].split(","))]
    t = "".join(hinh(ic[n], "#F2F4F7", i % c * o + o / 2, i // c * o + o / 2, 50) for i, n in enumerate(ten))
    ve(t, c * o, -(-len(ten) // c) * o, 1.5).save(sys.argv[2])
