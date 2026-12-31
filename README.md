# Lumio themes

Theme, bộ biểu tượng và bộ tiếng cho Lumio Panel. App không đóng sẵn theme nào: máy tải gói về qua Home Assistant, kiểm chữ ký rồi mới dùng.

Themes, icon sets and sound sets for Lumio Panel. None is built into the app: a panel downloads them through Home Assistant and uses only what is signed by Lumio.

## Trong kho có gì

| Thư mục | Nội dung | Dạng gói |
|---|---|---|
| `themes/<mã gói>/` | Màu, ảnh nền | `theme`, format 1 (một nền) hoặc 2 (nửa ngày và nửa đêm) |
| `icons/<mã gói>/` | Biểu tượng | `icons`, format 1 |
| `sfx/<mã gói>/` | Tiếng phản hồi | `sfx`, dành sẵn chỗ, app chưa đọc |
| `tools/` | Mã vẽ ảnh nền | |

Theme đang có: [Ngày và Đêm](themes/theme-ngay-dem), cần Lumio Panel sau bản 1.1.0.

Mỗi gói là một thư mục có `pack.json`, tệp nội dung, `NGUON.md` (nguồn và giấy phép của từng tệp), `thumb.jpg` 320×180 và ảnh xem trước 960×540. Luật đầy đủ: mục C-036 trong tài liệu hợp đồng của Lumio Panel.

## Đăng một đợt

Làm trên máy tính có khóa ký gói, trong kho `lumio-panel`:

1. Đóng từng gói: `python -I tools/release/look_pack.py build <thư mục gói> <thư mục ra>`
2. Lần đầu: điền tên bản app cho số `min_panel` vào `panels` trong `tools/release/ledger-packs.json`.
3. Ký cả danh sách: `python -I tools/release/look_pack.py sign --packs <thư mục ra> --keys-dir <thư mục khóa> --out <bản phát>`
4. Đăng: `tools/release/publish_release.ps1` với tag `packs-YYMMDDNN`, kiểu `normal`. Script tự chọn kho này.

Kho phải công khai thì máy mới tải được. Khóa ký không bao giờ nằm trong kho.

Bản quyền © Lumio. Theme, biểu tượng và tiếng ở đây dùng cho Lumio Panel; tệp lấy từ nguồn khác ghi giấy phép riêng trong `NGUON.md`.
