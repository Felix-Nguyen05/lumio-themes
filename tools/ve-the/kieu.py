"""Mỗi kiểu là một bảng: vai trò của do_vat.py -> các lớp của tiles.json (C-036)."""
TONE, INK, DIM, LINE, CARD = "tone", "ink", "dim", "line", "card"


def to(c, sang=None, a=None, **k):
    """Tô kín. c: "#1" hoặc "#1/#2" là màu đi dần từ trên xuống; sang: màu trên nền sáng."""
    hai = c.split("/")
    out = dict(w=0, c=hai[0], **k)
    if len(hai) > 1:
        out["to"] = hai[1]
    if sang:
        out["day"] = sang
    if a is not None:
        out["a"] = a
    return out


def net(c, w=None, sang=None, a=None, **k):
    """Nét; w None: bề dày của chính nét đó."""
    out = to(c, sang, a, **k)
    out["w"] = w
    return out


def ve(vat, bang):
    """Các lớp của một món đồ theo một kiểu. bang[vai] là danh sách to() và net(); vai thiếu thì theo vai gần nhất."""
    thay = dict(ngoai="net", vong="net", troi="toi", xe="phu", nui="toi", day="sang", tam="net")
    lop = []
    for mon in vat:
        vai = mon["vai"]
        if vai == "quang":
            if bang.get("quang"):
                lop.append(dict(g=mon["g"], c=bang["quang"][0], a=round(bang["quang"][1] * mon.get("a", 1), 3), show="on"))
            continue
        for mau in bang[vai if vai in bang else thay[vai]]:
            mot = dict(d=mon["d"], **mau)
            if mot["w"] is None:
                mot["w"] = mon.get("w", bang.get("w", 2.4))
            if mon.get("mong") and mot["w"] == 0:
                mot["a"] = round(mot.get("a", 1) * .35, 3)
            if mon.get("long") and mot["w"] == 0:
                mot["a"] = round(mot.get("a", 1) * .6, 3)
            if vai == "song" or mon.get("khi"):
                if mot.get("show") == "off":
                    continue
                mot["show"] = mon.get("khi", "on")
            for key in ("m", "spin"):
                if key in mon:
                    mot[key] = mon[key]
            lop.append(mot)
    return lop


NET_VE = dict(
    w=2.2, quang=(TONE, .34), than=[to(CARD), net(INK, 2.8)], phu=[to(CARD), net(INK, 2.8)], toi=[net(DIM, 2)], sang=[to(CARD), to(TONE, show="on"), net(INK, 2.8)],
    day=[to(TONE)], net=[net(DIM)], tru=[net(INK, 2.8)], song=[net(TONE, 2.8)], canh=[to(CARD), net(INK, 2.4)], tam=[to(INK)], vong=[net(INK, 2.8)],
    troi=[to(TONE, a=.28), net(DIM, 2)], xe=[net(DIM, 2.4)], nui=[to(INK, a=.32)])
KHOI_MAU = dict(
    w=2.6, quang=(TONE, .4), than=[to("#6E8BFF")], phu=[to("#3F58C9")], toi=[to("#1E2A63")], sang=[to(TONE)], day=[to("#FFC857")], ngoai=[net("#6E8BFF")], net=[net("#FFFFFF", a=.55)],
    tru=[net("#3F58C9")], song=[net(TONE, 3.6)], canh=[to("#FF8A73")], tam=[to("#FFFFFF")], vong=[net("#6E8BFF", 4)], troi=[to("#9ADCF7/#D9F3FF")], xe=[to("#FF8A73")], nui=[to("#1E2A63", a=.55)])
KINH = dict(
    w=1.8, quang=(TONE, .5), than=[to(INK, a=.16), net(INK, 1.4, a=.55)], phu=[to(INK, a=.24), net(INK, 1.2, a=.4)], toi=[to(INK, a=.2)], sang=[to(INK, a=.2), to(TONE, a=.85, show="on")],
    day=[to(TONE, a=.85)], net=[net(INK, a=.42)], tru=[net(INK, a=.5)], song=[net(TONE, 2.2)], canh=[to(INK, a=.42)], tam=[to(INK, a=.85)], vong=[net(INK, 1.6, a=.6)], troi=[to(TONE, a=.22)],
    xe=[to(INK, a=.3)], nui=[to(INK, a=.28)])
GACH = dict(
    w=2.2, quang=(TONE, .32), than=[to("#2F7F7D"), net("#F1E3C4", 1.8, sang="#1D5553")], phu=[to("#D49A3A"), net("#F1E3C4", 1.6, sang="#8A5E17")], toi=[to("#143F42")],
    sang=[to(TONE), net("#F1E3C4", 1.6, sang="#1D5553")], day=[to("#E9B04B")], ngoai=[net("#D49A3A")], net=[net("#F1E3C4", a=.85)], tru=[net("#D49A3A")], song=[net(TONE, 3)], canh=[to("#C4553B"), net("#F1E3C4", 1.2)],
    tam=[to("#F1E3C4")], vong=[net("#D49A3A", 3)], troi=[to("#F1E3C4", a=.9)], xe=[to("#C4553B")], nui=[to("#143F42", a=.6)])
BAN_VE = dict(
    w=1.2, quang=(TONE, .16), than=[to(CARD), to(TONE, a=.1), net(INK, 1.5)], phu=[to(CARD), net(INK, 1.4)], toi=[net(DIM, 1.1)], sang=[to(TONE, a=.55, show="on"), net(INK, 1.4)], day=[to(TONE, a=.8)],
    net=[net(DIM, 1.1)], tru=[net(INK, 1.5)], song=[net(TONE, 1.8)], canh=[to(CARD), net(INK, 1.3)], tam=[net(INK, 1.4)], vong=[net(INK, 1.5)], troi=[net(DIM, 1.1)], xe=[net(DIM, 1.2)], nui=[net(INK, 1.2)])
TRANH = dict(
    w=2.4, quang=(TONE, .8), than=[to("#E4EDF5/#8BA3B8", "#7F96AA")], phu=[to("#A9BECF/#647D93", "#5F788E")], toi=[to("#2C3E50", "#42586C")], sang=[to(TONE)], day=[to(TONE)],
    ngoai=[net("#A9BECF", sang="#7F96AA")], net=[net("#4C647A", sang="#E6EDF3")], tru=[net("#8BA3B8", sang="#7F96AA")], song=[net(TONE, 3.4)], canh=[to("#C7D6E3", "#7F96AA")], tam=[to("#F4F8FB")], vong=[net("#C7D6E3", 4, sang="#7F96AA")],
    troi=[to("#BFE3F7/#EAF7FE")], xe=[to("#8BA3B8")], nui=[to("#2C3E50", a=.6)])
TET = dict(
    w=2.2, quang=(TONE, .4), than=[to("#F8E2AE/#DDA64B", "#D79A38"), net("#A8641E", 1.2)], phu=[to("#D93440/#A01C2C"), net("#E9B95B", 1.4)], toi=[to("#5A0F1C")],
    sang=[to("#7A5A3A", show="off"), to(TONE, show="on"), net("#E9B95B", 1.4, sang="#A8641E")], day=[to("#D93440")], net=[net("#A8641E")], tru=[net("#E9B95B", sang="#B9782A")], song=[net(TONE, 3)],
    canh=[to("#D93440"), net("#E9B95B", 1.2)], tam=[to("#F8E2AE", "#A8641E")], vong=[net("#E9B95B", 3, sang="#B9782A")], troi=[to("#FFF1CF/#FBD7A0")], xe=[to("#D93440")], nui=[to("#5A0F1C", a=.55)])
TRUNG_THU = dict(
    w=2.2, quang=(TONE, .45), than=[to("#FFEBBE/#F3B65B", "#E3A03F"), net("#B9722B", 1.2)], phu=[to("#7D6BE0/#4A3CA6"), net("#C9BEFF", 1.2, sang="#3A2F86")], toi=[to("#1A1E57")],
    sang=[to("#6B6590", show="off"), to(TONE, show="on"), net("#FFD27A", 1.4, sang="#B9722B")], day=[to("#7D6BE0")], net=[net("#B9722B")], tru=[net("#FFD27A", sang="#C98A34")], song=[net(TONE, 3)],
    canh=[to("#7D6BE0"), net("#FFD27A", 1.2)], tam=[to("#FFEBBE", "#B9722B")], vong=[net("#FFD27A", 3, sang="#C98A34")], troi=[to("#2B3A86/#5C6FD0")], xe=[to("#7D6BE0")], nui=[to("#1A1E57", a=.55)])
GIANG_SINH = dict(
    w=2.2, quang=(TONE, .4), than=[to("#FBFAF5/#CFDDD5", "#B4C8BD"), net("#6E9484", 1.2)], phu=[to("#E5534B/#B02E33"), net("#FBFAF5", 1.2, sang="#8E2226")], toi=[to("#12362C")],
    sang=[to("#5C7268", show="off"), to(TONE, show="on"), net("#FBFAF5", 1.4, sang="#6E9484")], day=[to("#E5534B")], net=[net("#3B8C69")], tru=[net("#3B8C69")], song=[net(TONE, 3)],
    canh=[to("#3B8C69"), net("#FBFAF5", 1.2)], tam=[to("#E5534B")], vong=[net("#E5534B", 3)], troi=[to("#1E4F74/#79A9C9")], xe=[to("#E5534B")], nui=[to("#12362C", a=.55)])
VANG, VANG_TOI = "#F2D59A", "#94702C"
NAM_MOI = dict(
    w=1.8, quang=(TONE, .36), than=[to("#3A342A/#1F1D1C", "#FFF8E8"), net(VANG, 2, sang=VANG_TOI)], phu=[to("#F2D59A/#B98F48")], toi=[to("#0E0F13", "#EADBB8")],
    sang=[to("#4A4438", "#E6D8B5", show="off"), to(TONE, show="on"), net(VANG, 1.8, sang=VANG_TOI)], day=[to("#F2D59A/#B98F48")], net=[net(VANG, a=.75, sang=VANG_TOI)], tru=[net(VANG, sang=VANG_TOI)],
    song=[net(TONE, 2.6)], canh=[to("#F2D59A", "#C39A4E")], tam=[to("#0E0F13"), net(VANG, 1.6, sang=VANG_TOI)], vong=[net(VANG, 2.2, sang=VANG_TOI)], troi=[to("#22304A/#5D6F93")], xe=[to("#B98F48")], nui=[to("#0E0F13", a=.5)])
GIO_TO = dict(
    w=2.2, quang=(TONE, .38), than=[to("#E8BC7C/#A3692C", "#B97E3A"), net("#5A3413", 1.3)], phu=[to("#7C4A20/#4A290F"), net("#F0B85C", 1.3, sang="#5A3413")], toi=[to("#2A180A")],
    sang=[to("#6B5238", show="off"), to(TONE, show="on"), net("#F0B85C", 1.4, sang="#7C4A20")], day=[to("#F0B85C")], ngoai=[net("#D9A04E", sang="#8A5A24")], net=[net("#6B3F1B")], tru=[net("#F0B85C", sang="#8A5A24")], song=[net(TONE, 3)],
    canh=[to("#8C5526"), net("#F0B85C", 1.3)], tam=[to("#F7DFAE", "#5A3413")], vong=[net("#F0B85C", 3, sang="#8A5A24")], troi=[to("#F6DDA6/#D99A48")], xe=[to("#8C5526")], nui=[to("#4A290F", a=.6)])
QUOC_KHANH = dict(
    w=2.2, quang=(TONE, .42), than=[to("#E8503A/#A9261C"), net("#FFD166", 1.5, sang="#7E1A13")], phu=[to("#FFE09A/#E9A63C"), net("#A8481E", 1.1)], toi=[to("#4E0F0B")],
    sang=[to("#7C4038", show="off"), to(TONE, show="on"), net("#FFD166", 1.4, sang="#7E1A13")], day=[to("#FFD166")], ngoai=[net("#FFD166", sang="#C07E22")], net=[net("#FFD166", a=.85, sang="#FFE09A")], tru=[net("#FFD166", sang="#C07E22")],
    song=[net(TONE, 3)], canh=[to("#F9C2B4/#EE8F86"), net("#A9261C", 1.1)], tam=[to("#FFE09A", "#FFE09A")], vong=[net("#FFD166", 3, sang="#C07E22")], troi=[to("#FFE7AE/#FFB770")], xe=[to("#FFD166")],
    nui=[to("#8E1F17", a=.6)])
HOA = dict(
    w=2.2, quang=(TONE, .42), than=[to("#FDE6E8/#EDA3B4", "#E58FA4"), net("#9C4A66", 1.2)], phu=[to("#B24F76/#7A2C50"), net("#F9CBD4", 1.2, sang="#7A2C50")], toi=[to("#3D1430")],
    sang=[to("#745064", show="off"), to(TONE, show="on"), net("#F9CBD4", 1.4, sang="#9C4A66")], day=[to("#F6C76B")], ngoai=[net("#F2A5B5", sang="#B24F76")], net=[net("#9C4A66")], tru=[net("#F2A5B5", sang="#B24F76")], song=[net(TONE, 3)],
    canh=[to("#6FA98A/#467C62"), net("#D7EBDD", 1.1, sang="#2F5C47")], tam=[to("#F6C76B")], vong=[net("#F2A5B5", 3, sang="#B24F76")], troi=[to("#FFE3D3/#F7B4BE")], xe=[to("#B24F76")], nui=[to("#7A2C50", a=.5)])
SINH_NHAT = dict(
    w=2.4, quang=(TONE, .45), than=[to("#FFF3E2/#F3CFA6", "#EDB987"), net("#8A5BB8", 1.3)], phu=[to("#9B78EA/#6546BE"), net("#E3D6FF", 1.1, sang="#4C3399")], toi=[to("#24143F")],
    sang=[to("#6A5A86", show="off"), to(TONE, show="on"), net("#FFC98A", 1.5, sang="#8A5BB8")], day=[to("#5CC2B5")], ngoai=[net("#C9A8F0", sang="#8A5BB8")], net=[net("#8A5BB8")], tru=[net("#FFC98A", sang="#D98A4C")], song=[net(TONE, 3.2)],
    canh=[to("#FF9A8B/#EE6F7C"), net("#FFF3E2", 1.2)], tam=[to("#5CC2B5")], vong=[net("#FFC98A", 3.2, sang="#D98A4C")], troi=[to("#BFE9E3/#8FD0DC")], xe=[to("#FF9A8B")], nui=[to("#6546BE", a=.55)])
TINH_NHAN = dict(
    w=2.2, quang=(TONE, .42), than=[to("#FFEDE6/#F4B9B0", "#EC9C9E"), net("#9A2F4C", 1.2)], phu=[to("#D84A66/#93243F"), net("#FFCFC4", 1.2, sang="#7A1C34")], toi=[to("#470F22")],
    sang=[to("#744854", show="off"), to(TONE, show="on"), net("#FFCFC4", 1.4, sang="#9A2F4C")], day=[to("#F4C88A")], ngoai=[net("#F0919C", sang="#B43A56")], net=[net("#9A2F4C")], tru=[net("#F4C88A", sang="#B98442")], song=[net(TONE, 3)],
    canh=[to("#F58C9E/#D64A6C"), net("#FFE4DC", 1.1, sang="#93243F")], tam=[to("#F4C88A")], vong=[net("#F0919C", 3, sang="#B43A56")], troi=[to("#FFE0CF/#F5A99F")], xe=[to("#D84A66")], nui=[to("#7A1C34", a=.5)])
THIEU_NHI = dict(
    w=2.6, quang=(TONE, .45), than=[to("#FFF6DC/#FFD98A", "#F6BE5C"), net("#1F7A86", 1.3)], phu=[to("#FF8A6B/#E2553A"), net("#FFE7B8", 1.1, sang="#A83A24")], toi=[to("#0F3F4E")],
    sang=[to("#4E7480", show="off"), to(TONE, show="on"), net("#FFE08A", 1.5, sang="#1F7A86")], day=[to("#5CC4B4")], ngoai=[net("#7FD6C8", sang="#1F7A86")], net=[net("#1F7A86")], tru=[net("#FFC45E", sang="#D98A2C")], song=[net(TONE, 3.2)],
    canh=[to("#8CC86E/#4FA06A"), net("#F2FBDD", 1.2, sang="#2F6B44")], tam=[to("#FF8A6B")], vong=[net("#FFC45E", 3.2, sang="#D98A2C")], troi=[to("#D6F3EC/#84CDC6")], xe=[to("#FF8A6B")], nui=[to("#4FA06A", a=.6)])
VU_LAN = dict(
    w=2, quang=(TONE, .42), than=[to("#FFE3D2/#F0A592", "#E59A8A"), net("#6A4C80", 1.2)], phu=[to("#7C6AB0/#46397A"), net("#DCD2F6", 1.1, sang="#3A2F66")], toi=[to("#1C1A3C")],
    sang=[to("#625C86", show="off"), to(TONE, show="on"), net("#FFD0B0", 1.4, sang="#6A4C80")], day=[to("#FFCF8C")], ngoai=[net("#B4A6E2", sang="#6A5AA0")], net=[net("#6A4C80")], tru=[net("#FFD0B0", sang="#B5765E")], song=[net(TONE, 2.8)],
    canh=[to("#5E9A86/#35685E"), net("#CFE9DC", 1.1, sang="#28524A")], tam=[to("#FFCF8C")], vong=[net("#F0A592", 2.8, sang="#A85E5E")], troi=[to("#3E3A78/#A9758E")], xe=[to("#F0A592")], nui=[to("#1C1A3C", a=.5)])
HALLOWEEN = dict(
    w=2.4, quang=(TONE, .5), than=[to("#FFB05A/#DE6A22", "#E67A2C"), net("#5A2A10", 1.3)], phu=[to("#7A4A9C/#472661"), net("#D9B8F2", 1.1, sang="#37194F")], toi=[to("#1E0E2C")],
    sang=[to("#64506F", show="off"), to(TONE, show="on"), net("#FFC46A", 1.5, sang="#8A4A18")], day=[to("#9CC25A")], ngoai=[net("#B98ADA", sang="#6A3E8C")], net=[net("#5A2A10")], tru=[net("#FFB05A", sang="#C2641E")], song=[net(TONE, 3)],
    canh=[to("#8A5AAE/#54306F"), net("#E6CDF6", 1.1, sang="#37194F")], tam=[to("#9CC25A")], vong=[net("#FFB05A", 3, sang="#C2641E")], troi=[to("#5A2F6E/#E0813A")], xe=[to("#FFB05A")], nui=[to("#1E0E2C", a=.6)])
NHA_GIAO = dict(
    w=2, quang=(TONE, .38), than=[to("#FFF6DF/#E6CF9C", "#DCC184"), net("#3F5F4A", 1.2)], phu=[to("#C9633F/#8F3B22"), net("#FFE0B4", 1.1, sang="#6E2A17")], toi=[to("#17302A")],
    sang=[to("#5C7264", show="off"), to(TONE, show="on"), net("#F0DDAA", 1.4, sang="#3F5F4A")], day=[to("#E5B85C")], ngoai=[net("#B9CF9E", sang="#4F7A58")], net=[net("#3F5F4A")], tru=[net("#E6C67E", sang="#9A7434")], song=[net(TONE, 2.8)],
    canh=[to("#6F9A6C/#3E6450"), net("#E4EED2", 1.1, sang="#2C4A3A")], tam=[to("#E5B85C")], vong=[net("#E6C67E", 2.8, sang="#9A7434")], troi=[to("#F6E7BC/#BDBE86")], xe=[to("#C9633F")], nui=[to("#254638", a=.55)])
