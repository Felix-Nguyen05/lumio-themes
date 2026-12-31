"""Mau ve cua tung tranh, hai nua."""
MAU = {
 "gach_bong": {
  "ngay": dict(a="#F0E9DC", b="#D5DCD5", c="#B9C8C1", d="#DDB093", v="#CDC4B2", s="#FFFFFF", so=.35, t="#B9AE9A", to=.28, lech=.10, phai=.52),
  "dem": dict(a="#1A1816", b="#1E2524", c="#293735", d="#553726", v="#100E0D", s="#8A5A34", so=.16, t="#0A0908", to=.62, lech=.12, phai=.25)},
 "gom_xanh": {
  "ngay": dict(dam=.62, men="#EFF3F7", muc="#5673BC", nen=("#F4F7FA", "#EDF1F6", "#DEE6EF"), s="#FFFFFF", so=.8),
  "dem": dict(dam=.55, men="#0D1C40", muc="#7F9CD6", nen=("#0A1531", "#0D1C40", "#081128"), s="#24479A", so=.35)},
 "vuon_la": {
  "ngay": dict(nen=("#F2F5EC", "#E8EEE0", "#DCE5D2"), tong=(("#D3DFC9", "#C3D3B8", "#FFFFFF"), ("#BBD0AF", "#A3BD98", "#FFFFFF"), ("#96B78D", "#76A072", "#FFFFFF")), nua=.16, gan="#F6FAEF", go=.75, den="#5E7A58", bong=.28, s="#FFFFFF", so=.7, to=.12),
  "dem": dict(nen=("#0A120E", "#0C1611", "#070D0A"), tong=(("#13241A", "#0E1B14", "#2F5A3C"), ("#1B3625", "#13271B", "#3A7048"), ("#28503A", "#1A3626", "#4F9060")), nua=.22, gan="#6FAE7C", go=.5, den="#020504", bong=.6, s="#2C5A44", so=.35, to=.5)},
 "den_long": {
  "dem": dict(nen=("#0F0C14", "#171016", "#0C090B"), mau=(("#C8483A", "#7E1D1A", "#340B0B"), ("#B08224", "#74480C", "#332007"), ("#BE602C", "#7C3214", "#36130A"), ("#B8446E", "#6C1C40", "#2E0A1D"), ("#C66C24", "#84390B", "#3C1705")), sang=.55, day="#4A3A34", go="#2A1B14", tua="#8E3524", den="#050304", bong=0,
              xa=((330, 330, 26, .22), (560, 420, 18, .2), (700, 560, 30, .18), (420, 600, 22, .16), (780, 400, 14, .24), (220, 480, 16, .14), (640, 300, 12, .2), (520, 660, 16, .16)), s="#5A2418", so=.28, to=.5),
  "ngay": dict(nen=("#F8EDD3", "#F4E5C4", "#ECD8B0"), mau=(("#E88A6E", "#D65A42", "#B8402F"), ("#FADB8E", "#F0B94E", "#D4932C"), ("#F3AE86", "#E58552", "#C7652F"), ("#EDA0AC", "#D86F86", "#B74E68"), ("#8FC4B8", "#5BA396", "#3D8177")), sang=0, day="#A98E68", go="#7A5636", tua="#C9553C", den="#9A7A48", bong=.34, xa=(), s="#FFFFFF", so=.45, to=.22)},
 "hoa_dao": {
  "ngay": dict(nen=("#FCF4F0", "#FAEDE8", "#F4DFDA"), canh=(("#E56F92", "#F6A9BD", "#FBD3DC"), ("#DD5F86", "#F297AF", "#F9C4D0"), ("#E987A3", "#F9BFCC", "#FDE3E8")), vien="#D96C8C", vo=.35, tim="#C23A66", nhi="#B9486B", phan="#EFB13E", go="#BC9686", gos="#D8BBAC", dai="#C08A86", la="#B4C79A", lag="#C9D8B2", s="#FFFFFF", so=.6, den="#A0605A", bong=.2, to=.12),
  "dem": dict(nen=("#1C0A0D", "#280E12", "#160709"), canh=(("#7E1A3C", "#A63A60", "#BC5C7C"), ("#701434", "#962E53", "#AE4C6E"), ("#8A2648", "#B24E70", "#C46C89")), vien="#E9A9B4", vo=.28, tim="#560B26", nhi="#D9A05C", phan="#D9A548", go="#6E4428", gos="#A8743C", dai="#6E2A2E", la="#4A5630", lag="#74804A", s="#7A2428", so=.4, den="#050102", bong=.6, to=.55)},
 "doi_chieu": {
  "dem": dict(troi=((0, "#1B1225"), (.34, "#381A34"), (.56, "#5A2236"), (.7, "#6E2C31"), (1, "#6E2C31")), quang="#1A0803", mt="#983A2B", doi=("#54222F", "#43202F", "#32192A", "#231323", "#170E1A")),
  "ngay": dict(troi=((0, "#F6EAF0"), (.34, "#FAE7E2"), (.56, "#FCDCC6"), (.7, "#FBCFAE"), (1, "#FBCFAE")), quang="#201408", mt="#FFF8EC", doi=("#F0BCA6", "#E5A89F", "#D69799", "#C48A94", "#B27F8E"))},
 "vinh_dem": {
  "dem": dict(troi=((0, "#071420"), (.46, "#0C2A3B"), (.58, "#12404F"), (.585, "#0A2733"), (1, "#051019")), quang="#123A4A", trang="#CFE6E4", chua=(850, 12, 950, 112), sao=("#4F7F8E", "#2F5C6C"), bo="#08202C", nuoc="#0E3442", song="#7FB9BE"),
  "ngay": dict(troi=((0, "#CFE4EA"), (.46, "#E0EFF1"), (.58, "#F3F6F0"), (.585, "#B7D6DD"), (1, "#DCEBEE")), quang="#1C1810", trang="#FFFFFF", chua=(850, 12, 950, 112), sao=("#F4FAFB", "#EAF4F6"), bo="#9CC0C9", nuoc="#A9CDD5", song="#FFFFFF")},
 "dong_muc": {
  "dem": dict(nen=((0, "#141517"), (1, "#0C0D0E")), dam="#54575C", nhat="#2C2E32"),
  "ngay": dict(nen=((0, "#F3F3F1"), (1, "#E6E7E6")), dam="#A7AAAE", nhat="#CDCFD1")},
}
