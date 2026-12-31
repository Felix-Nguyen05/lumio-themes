# Lumio themes

Theme, bộ biểu tượng, bộ thẻ và bộ tiếng cho Lumio Panel. App không đóng sẵn theme nào: máy tải gói về qua Home Assistant, kiểm chữ ký rồi mới dùng.

Themes, icon sets, card sets and sound sets for Lumio Panel. None is built into the app: a panel downloads them through Home Assistant and uses only what is signed by Lumio.

## Trong kho có gì

| Thư mục | Nội dung | Dạng gói |
|---|---|---|
| `themes/<mã gói>/` | Màu, ảnh nền | `theme`, format 1 (một nền) hoặc 2 (nửa ngày và nửa đêm) |
| `icons/<mã gói>/` | Biểu tượng | `icons`, format 1 |
| `tiles/<mã gói>/` | Kiểu thẻ thiết bị: khung, hình, nút, chữ | `tiles`, format 1; cần bản Lumio Panel sau 1.1.1 |
| `sfx/<mã gói>/` | Tiếng phản hồi, mỗi bộ 28 tiếng | `sfx`, format 1; cần Lumio Panel 1.1.0 (mã 26123113) trở lên |
| `intro/<theme>/` | Tiếng cho đoạn giới thiệu theme: `intro.ogg` dài 4,6 giây, `moc.json` là mốc để khớp hình | Chưa phải gói, chưa app nào đọc |
| `tools/` | Mã vẽ ảnh nền và biểu tượng (`tools/ve-viet/`) và bộ thẻ (`tools/ve-the/`); `tools/sfx/` là mã dựng, tệp gốc và bài kiểm bộ tiếng | |

Theme đang có, theme nào cũng đủ nền sáng và nền tối:

| | Theme | |
|---|---|---|
| ![](themes/theme-ngay-dem/thumb.jpg) | [Ngày và Đêm](themes/theme-ngay-dem) | Mặc định của máy đã nối Home Assistant |
| ![](themes/theme-gach-bong/thumb.jpg) | [Gạch bông](themes/theme-gach-bong) | Nền gạch bông nhà phố cũ |
| ![](themes/theme-gom-xanh/thumb.jpg) | [Gốm xanh](themes/theme-gom-xanh) | Hoa sen vẽ màu lam trên men gốm |
| ![](themes/theme-vuon-la/thumb.jpg) | [Vườn lá](themes/theme-vuon-la) | Trầu bà, lá chuối, lá cọ |
| ![](themes/theme-den-long/thumb.jpg) | [Đèn lồng](themes/theme-den-long) | Đèn lồng phố cổ |
| ![](themes/theme-hoa-dao/thumb.jpg) | [Hoa đào](themes/theme-hoa-dao) | Cành đào ngày Tết |
| ![](themes/theme-doi-chieu/thumb.jpg) | [Đồi chiều](themes/theme-doi-chieu) | Mặt trời thấp trên năm lớp đồi |
| ![](themes/theme-vinh-dem/thumb.jpg) | [Vịnh đêm](themes/theme-vinh-dem) | Trăng non trên mặt nước |
| ![](themes/theme-dong-muc/thumb.jpg) | [Đồng mức](themes/theme-dong-muc) | Đường đồng mức như trên bản đồ |
| ![](themes/theme-ro-xa/thumb.jpg) | [Rõ từ xa](themes/theme-ro-xa) | Nền trơn, chữ tương phản cao |

Bộ biểu tượng đang có: [Nét mảnh](icons/icons-net-manh), [Nét đậm](icons/icons-net-dam), [Thanh đậm](icons/icons-thanh-dam) (mỗi bộ 154 hình), [Hai lớp](icons/icons-hai-lop), [Khối đặc](icons/icons-khoi) (mỗi bộ 56 hình). Biểu tượng khóa, báo động và cảnh báo luôn là của app, gói không thay được.

Theme và biểu tượng đều do Lumio vẽ bằng mã, không dùng ảnh hay bộ biểu tượng của bên khác. Dựng lại ảnh nền: `python tools/ve-viet/goi.py themes [mã gói]` (cần numpy, shapely, pillow, resvg_py). Theme và biểu tượng cần Lumio Panel 1.1.0 (mã 26123113) trở lên.

Bộ thẻ đang có, bộ nào cũng dùng được với mọi theme, nền sáng và nền tối:

| | Bộ thẻ | |
|---|---|---|
| ![](tiles/tiles-net-ve/thumb.jpg) | [Nét vẽ](tiles/tiles-net-ve) | Đồ vật vẽ bằng nét, chỗ đang chạy mới lên màu |
| ![](tiles/tiles-khoi-mau/thumb.jpg) | [Khối màu](tiles/tiles-khoi-mau) | Mảng màu phẳng tươi, góc tròn lớn |
| ![](tiles/tiles-bieu-tuong/thumb.jpg) | [Biểu tượng lớn](tiles/tiles-bieu-tuong) | Một biểu tượng trong vòng tròn, đang bật thì sáng lên |
| ![](tiles/tiles-chu-lon/thumb.jpg) | [Chữ lớn](tiles/tiles-chu-lon) | Không hình, số và chữ to |
| ![](tiles/tiles-kinh-mo/thumb.jpg) | [Kính mờ](tiles/tiles-kinh-mo) | Thẻ trong, nhìn thấy ảnh nền |
| ![](tiles/tiles-gach-bong/thumb.jpg) | [Gạch bông](tiles/tiles-gach-bong) | Hoa văn gạch bông, viền đôi |
| ![](tiles/tiles-ban-ve/thumb.jpg) | [Bản vẽ](tiles/tiles-ban-ve) | Góc cắt, dấu góc, lưới ô |
| ![](tiles/tiles-tranh-nen/thumb.jpg) | [Tranh nền](tiles/tiles-tranh-nen) | Hình lớn nằm sau chữ |
| ![](tiles/tiles-tet/thumb.jpg) | [Tết](tiles/tiles-tet) | Viền chỉ vàng, nhành mai |
| ![](tiles/tiles-trung-thu/thumb.jpg) | [Trung thu](tiles/tiles-trung-thu) | Vân mây, đèn ông sao |
| ![](tiles/tiles-giang-sinh/thumb.jpg) | [Giáng sinh](tiles/tiles-giang-sinh) | Cành thông, quả đỏ |
| ![](tiles/tiles-nam-moi/thumb.jpg) | [Năm mới](tiles/tiles-nam-moi) | Vàng champagne, pháo hoa |

Thẻ khóa cửa, báo động, báo khói, gas và rò nước luôn là của app, gói không thay được. Hình trong bộ thẻ do Lumio vẽ bằng mã. Dựng lại: `python tools/ve-the/goi.py [mã gói]`; ảnh xem trước cắt từ ảnh chụp app bằng `tools/ve-the/anh.py`.

Bộ tiếng đang có: [Pha lê](sfx/sfx-pha-le), [Phím nỉ](sfx/sfx-phim-ni), [Tre Việt](sfx/sfx-tre-viet), [Đồ thật](sfx/sfx-do-that), [Tối giản](sfx/sfx-toi-gian), [Viễn tưởng](sfx/sfx-vien-tuong), [Trò chơi](sfx/sfx-tro-choi), [Điện tử](sfx/sfx-dien-tu). Theo dịp lễ, chưa phát: [Tết](sfx/sfx-tet), [Trung thu](sfx/sfx-trung-thu), [Giáng sinh](sfx/sfx-giang-sinh), [Năm mới](sfx/sfx-nam-moi). Bộ mặc định Gỗ ấm nằm sẵn trong app. Tiếng báo động không bao giờ nằm trong gói, máy luôn dùng tiếng trong app.

Kiểm một bộ tiếng: `python -I tools/sfx/ma/sfx_pack.py sfx/<mã gói>` (12 tiếng bắt buộc, OGG Vorbis một kênh, tối đa 30 KB một tệp, độ to lệch không quá 2 dB; phần đo độ to cần numpy, scipy và ffmpeg).

Mỗi gói là một thư mục có `pack.json`, tệp nội dung, `NGUON.md` (nguồn và giấy phép của từng tệp), `thumb.jpg` 320×180 và ảnh xem trước 960×540. Luật đầy đủ: mục C-036 trong tài liệu hợp đồng của Lumio Panel.

## Đăng một đợt

Làm trên máy tính có khóa ký gói, trong kho `lumio-panel`:

1. Đóng từng gói: `python -I tools/release/look_pack.py build <thư mục gói> <thư mục ra>`
2. Lần đầu: điền tên bản app cho số `min_panel` vào `panels` trong `tools/release/ledger-packs.json`.
3. Ký cả danh sách: `python -I tools/release/look_pack.py sign --packs <thư mục ra> --keys-dir <thư mục khóa> --out <bản phát>`
4. Đăng: `tools/release/publish_release.ps1` với tag `packs-YYMMDDNN`, kiểu `normal`. Script tự chọn kho này.

Kho phải công khai thì máy mới tải được. Khóa ký không bao giờ nằm trong kho.

Bản quyền © Lumio. Theme, biểu tượng, bộ thẻ và tiếng ở đây dùng cho Lumio Panel; tệp lấy từ nguồn khác ghi giấy phép riêng trong `NGUON.md`.
