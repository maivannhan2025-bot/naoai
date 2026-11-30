# Bản vá của NAOAI (naoai/va-loi)

Cầu nối `.github/workflows/naoai-dong-bo.yml` xoá toàn bộ mã rồi chép code gốc `vuongtex/naota` đè lên mỗi khi gốc có bản mới,
nên mọi sửa trực tiếp vào file gốc sẽ mất. Thư mục này nằm trong `naoai/` (được giữ lại), chứa các file `*.patch`.
Sau bước `python3 naoai/doi_ten.py .`, workflow áp từng patch bằng `git apply --3way`, theo thứ tự tên file.
Patch nào không áp được (code gốc đổi đúng chỗ đó): workflow ghi cảnh báo vào Summary rồi đi tiếp, không làm hỏng lần đồng bộ.
Patch được tạo SAU khi đổi tên (chữ NAOAI), nên chỉ áp được lên mã đã chạy `doi_ten.py`.
Khi có patch không áp được: mở bản gốc mới, sửa tay chỗ lệch, tạo lại patch bằng `git diff`.

## 01-mac-launchagent.patch
Sửa `install.sh` và `bin/naota-autostart.sh`. Lỗi thật gặp trên Mac (30/11/2026): macOS còn cờ `com.naota.os => disabled`
từ bản cài cũ, `launchctl load` báo "Load failed: 5: Input/output error", server không chạy nhưng `install.sh` vẫn in "OK NAOTA is up".
- `naota-autostart.sh`: dùng `launchctl enable` (xoá cờ chặn) + `bootout` + `bootstrap` thay cho `load/unload`; lỗi thì in cách tự sửa bằng tiếng Việt và thoát 1.
  Gỡ cài (`uninstall`) chỉ `bootout`, không `disable`, để lần cài sau không bị chặn.
- `install.sh`: trước khi báo "up", chờ `/health` tối đa 60 giây (VPS khởi động chậm). Không lên thì in đỏ "NAOAI chưa chạy được",
  30 dòng cuối `server/naota.log` và lệnh sửa; KHÔNG thoát ngay mà đặt `NAOAI_LOI=1`, chạy tiếp để vẫn in mật khẩu admin tự sinh
  (chỉ hiện một lần) và phần Cloudflare; `exit 1` ở dòng cuối file.
