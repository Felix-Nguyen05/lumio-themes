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
| `scenes/<mã gói>/` | Màn chờ có chuyển động | `scene`, format 1; cần Lumio Panel sau 1.1.1 |
| `intros/<mã gói>/` | Đoạn giới thiệu 4,6 giây có tiếng, máy tải kèm theme cùng tên | `intro`, format 1; cần Lumio Panel sau 1.1.1 |
| `intro/<theme>/` | Tiếng gốc của đoạn giới thiệu theme: `intro.ogg` dài 4,6 giây, `moc.json` là mốc để khớp hình | Không phải gói; gói nằm ở `intros/` |
| `sets/<mã gói>/` | Bộ theo dịp: danh sách gói đi cùng nhau và ngày tự bật | `set`, format 1; cần Lumio Panel sau 1.1.1 |
| `tools/` | Mã vẽ ảnh nền và biểu tượng (`tools/ve-viet/`) và bộ thẻ (`tools/ve-the/`); mã dựng màn chờ, đoạn giới thiệu, theme dịp lễ (`tools/canh/`); `tools/sfx/` là mã dựng, tệp gốc và bài kiểm bộ tiếng | |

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
| ![](themes/theme-tet/thumb.jpg) | [Tết](themes/theme-tet) | Dê giấy đỏ trong vầng trăng vàng |
| ![](themes/theme-trung-thu/thumb.jpg) | [Trung thu](themes/theme-trung-thu) | Trăng rằm, gốc đa, thỏ ngọc |
| ![](themes/theme-giang-sinh/thumb.jpg) | [Giáng sinh](themes/theme-giang-sinh) | Nhà gỗ dưới tán thông tuyết |
| ![](themes/theme-nam-moi/thumb.jpg) | [Năm mới](themes/theme-nam-moi) | Thành phố giao thừa trong vòm giấy |
| ![](themes/theme-gio-to/thumb.jpg) | [Giỗ Tổ](themes/theme-gio-to) | Trống đồng và chim lạc trước vầng sáng |
| ![](themes/theme-quoc-khanh/thumb.jpg) | [Quốc khánh](themes/theme-quoc-khanh) | Sao vàng, bồ câu và hoa sen |
| ![](themes/theme-hoa/thumb.jpg) | [Ngày hoa](themes/theme-hoa) | Mẫu đơn giấy cho ngày của phụ nữ |
| ![](themes/theme-sinh-nhat/thumb.jpg) | [Sinh nhật](themes/theme-sinh-nhat) | Bánh ba tầng, bóng bay, dây cờ |
| ![](themes/theme-tinh-nhan/thumb.jpg) | [Tình nhân](themes/theme-tinh-nhan) | Hai thiên nga giấy trong trái tim nhiều lớp |
| ![](themes/theme-thieu-nhi/thumb.jpg) | [Thiếu nhi](themes/theme-thieu-nhi) | Cầu vồng giấy, chong chóng, diều |
| ![](themes/theme-vu-lan/thumb.jpg) | [Vu Lan](themes/theme-vu-lan) | Hoa đăng trôi dưới trăng rằm |
| ![](themes/theme-halloween/thumb.jpg) | [Halloween](themes/theme-halloween) | Bí ngô thắp đèn trước trăng cam |
| ![](themes/theme-nha-giao/thumb.jpg) | [Nhà giáo](themes/theme-nha-giao) | Sách mở và hạc giấy bay ra |

Bộ theo dịp, chọn một lần là đổi màu, hình nền, thẻ, biểu tượng, tiếng và màn chờ; tới dịp máy tự bật (tắt được trong Cài đặt), hết dịp tự về giao diện cũ:

| | Bộ | Tự bật |
|---|---|---|
| ![](sets/set-tet/thumb.jpg) | [Bộ Tết](sets/set-tet) | Từ 8 ngày trước tới 9 ngày sau mùng 1 tháng Giêng |
| ![](sets/set-trung-thu/thumb.jpg) | [Bộ Trung thu](sets/set-trung-thu) | Từ 10 ngày trước tới 1 ngày sau rằm tháng Tám |
| ![](sets/set-giang-sinh/thumb.jpg) | [Bộ Giáng sinh](sets/set-giang-sinh) | Từ 10/12 tới 26/12 |
| ![](sets/set-nam-moi/thumb.jpg) | [Bộ Năm mới](sets/set-nam-moi) | Từ 27/12 tới 4/1 |
| ![](sets/set-gio-to/thumb.jpg) | [Bộ Giỗ Tổ](sets/set-gio-to) | Từ 2 ngày trước tới mùng 10 tháng Ba âm lịch |
| ![](sets/set-quoc-khanh/thumb.jpg) | [Bộ Quốc khánh](sets/set-quoc-khanh) | Từ 28/4 tới 1/5 và từ 30/8 tới 3/9 |
| ![](sets/set-hoa/thumb.jpg) | [Bộ Ngày hoa](sets/set-hoa) | Từ 6/3 tới 8/3 và từ 18/10 tới 20/10 |
| ![](sets/set-sinh-nhat/thumb.jpg) | [Bộ Sinh nhật](sets/set-sinh-nhat) | Không tự bật, chọn khi nhà có sinh nhật |
| ![](sets/set-tinh-nhan/thumb.jpg) | [Bộ Tình nhân](sets/set-tinh-nhan) | Ngày 14/2 |
| ![](sets/set-thieu-nhi/thumb.jpg) | [Bộ Thiếu nhi](sets/set-thieu-nhi) | Từ 30/5 tới 1/6 |
| ![](sets/set-vu-lan/thumb.jpg) | [Bộ Vu Lan](sets/set-vu-lan) | Từ 3 ngày trước tới rằm tháng Bảy |
| ![](sets/set-halloween/thumb.jpg) | [Bộ Halloween](sets/set-halloween) | Từ 28/10 tới 31/10 |
| ![](sets/set-nha-giao/thumb.jpg) | [Bộ Nhà giáo](sets/set-nha-giao) | Từ 18/11 tới 20/11 |

Hai dịp trùng ngày thì máy dùng bộ của dịp gần hơn.

Màn chờ: 23 cảnh giấy cắt lớp (mười theme thường ngày và mười ba dịp trên) và năm cảnh vật liệu: [Vòng ngọc](scenes/scene-vong-ngoc), [Bát men rạn](scenes/scene-men-ran), [Vòm đá ong](scenes/scene-da-ong), [Lam gỗ](scenes/scene-lam-go), [Vành thép](scenes/scene-vanh-thep).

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
| ![](tiles/tiles-gio-to/thumb.jpg) | [Giỗ Tổ](tiles/tiles-gio-to) | Mặt trống đồng, chim lạc |
| ![](tiles/tiles-quoc-khanh/thumb.jpg) | [Quốc khánh](tiles/tiles-quoc-khanh) | Tia nắng, hoa sen |
| ![](tiles/tiles-hoa/thumb.jpg) | [Ngày hoa](tiles/tiles-hoa) | Mẫu đơn giấy, hồng phấn |
| ![](tiles/tiles-sinh-nhat/thumb.jpg) | [Sinh nhật](tiles/tiles-sinh-nhat) | Viền như đường khâu, dây cờ, bóng bay |
| ![](tiles/tiles-tinh-nhan/thumb.jpg) | [Tình nhân](tiles/tiles-tinh-nhan) | Tim giấy, đỏ rượu và kem hồng |
| ![](tiles/tiles-thieu-nhi/thumb.jpg) | [Thiếu nhi](tiles/tiles-thieu-nhi) | Viền đứt, diều và chong chóng |
| ![](tiles/tiles-vu-lan/thumb.jpg) | [Vu Lan](tiles/tiles-vu-lan) | Đèn hoa sen trên gợn nước |
| ![](tiles/tiles-halloween/thumb.jpg) | [Halloween](tiles/tiles-halloween) | Bí ngô cười, mạng nhện, dơi giấy |
| ![](tiles/tiles-nha-giao/thumb.jpg) | [Nhà giáo](tiles/tiles-nha-giao) | Sách mở, hạc giấy |

Thẻ khóa cửa, báo động, báo khói, gas và rò nước luôn là của app, gói không thay được. Hình trong bộ thẻ do Lumio vẽ bằng mã. Dựng lại: `python tools/ve-the/goi.py [mã gói]`; ảnh xem trước cắt từ ảnh chụp app bằng `tools/ve-the/anh.py`.

Bộ tiếng đang có: [Pha lê](sfx/sfx-pha-le), [Phím nỉ](sfx/sfx-phim-ni), [Tre Việt](sfx/sfx-tre-viet), [Đồ thật](sfx/sfx-do-that), [Tối giản](sfx/sfx-toi-gian), [Viễn tưởng](sfx/sfx-vien-tuong), [Trò chơi](sfx/sfx-tro-choi), [Điện tử](sfx/sfx-dien-tu). Theo dịp: [Tết](sfx/sfx-tet), [Trung thu](sfx/sfx-trung-thu), [Giáng sinh](sfx/sfx-giang-sinh), [Năm mới](sfx/sfx-nam-moi), [Giỗ Tổ](sfx/sfx-gio-to), [Quốc khánh](sfx/sfx-quoc-khanh), [Ngày hoa](sfx/sfx-hoa) (8/3 và 20/10), [Sinh nhật](sfx/sfx-sinh-nhat). Theo dịp, chưa phát: [Tình nhân](sfx/sfx-tinh-nhan), [Thiếu nhi](sfx/sfx-thieu-nhi), [Vu Lan](sfx/sfx-vu-lan), [Halloween](sfx/sfx-halloween), [Nhà giáo](sfx/sfx-nha-giao). Bộ mặc định Gỗ ấm nằm sẵn trong app. Tiếng báo động không bao giờ nằm trong gói, máy luôn dùng tiếng trong app.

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
