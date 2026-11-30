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

## Tên mặc định "NAOTA" (luật trong `naoai/doi_ten.py`, mục `MAC_DINH_TEN`, 30/11/2026)
Không phải file `.patch`: do `doi_ten.py` tự đổi mỗi lần đồng bộ và khi dựng image. Lỗi gốc: máy mới cài NAOAI, trang Tài khoản, ô "Tên NAOAI của bạn" hiện sẵn "NAOTA"
vì script đổi chữ trên trình duyệt bỏ qua ô nhập (INPUT), còn tên mặc định `workspace_name = "NAOTA"` nằm cứng trong code.
- Đã đổi sang NAOAI (bám đúng ngữ cảnh): `server/config.py` (giá trị mặc định), `server/main.py` (FastAPI title, các `workspace_name ... or`, `WORKSPACE_NAME`, `brand =`, tiêu đề thông báo cập nhật),
  `messenger_oauth.py`, `totp.py`, `engine.py` (X-Title), `oauth_mcp.py`, `dashboard/*.js` (`workspace_name ||`, `.value.trim() ||`), `dashboard/index.html` (placeholder bộ cài),
  `dashboard/i18n/*.json` (hộp thoại confirm, thông báo hệ điều hành không đi qua script đổi chữ), vài câu trang chia sẻ, báo lỗi và lời nhắc giọng nói, hộp thoại `bin/naota-start.sh`, dòng `bin/naota-stop.sh`.
- Cố ý giữ: biến `NAOTA_*`, tên service/volume/mạng `naota`, đường dẫn, LICENSE, khoá nội bộ (`# === NĂNG LỰC NAOTA` trong `context_runtime.py`, khối `[GỬI QUA NAOTA GATE:`, `NAOTA_*` điều khiển),
  `install.sh` và `bin/naota-autostart.sh` (bản vá 01 cần nguyên dòng cũ), tên GitHub App "NAOTA" của nhà phát triển, tiêu đề giao thức Codex (`codex_models.py`, `codex_realtime.py`), User-Agent `packs_fetch.py`,
  lời nhắc nội bộ (`background_prompt.py`...), ghi chú và docstring, ô mồi bộ não (`brain_seed_i18n.py`, `main.py` seed: có thể được so sánh nội dung khi cập nhật).

### Máy đã cài NAOAI cũ, đang lưu tên "NAOTA"
Code mới chỉ đổi giá trị MẶC ĐỊNH cho máy mới. Máy cũ đã lưu `workspace_name = "NAOTA"` trong settings thì giữ nguyên, KHÔNG tự đổi dữ liệu người dùng.
Đổi tay: mở **Tài khoản** > ô **Tên** > gõ `NAOAI` > **Lưu**.
