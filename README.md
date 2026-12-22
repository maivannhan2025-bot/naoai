<!-- naoai-ghi-cong -->
> **NAOAI** do Mai Văn Nhận (maivannhan.com) phát hành, dựa trên phần mềm miễn phí NAOTA của Hoàng Ngọc Vương (vuong.ai). Bản quyền phần mềm gốc thuộc Hoàng Ngọc Vương, xem LICENSE. NAOAI được tặng miễn phí; học phí khoá học của Nhận là phí hướng dẫn cài đặt, không phải phí phần mềm. Tự động cập nhật theo bản mới.
>
> *NAOAI is published free of charge by Mai Van Nhan, based on NAOTA by Hoang Ngoc Vuong (vuong.ai), who holds the copyright of the original software. See LICENSE.*

<div align="center">

<img src="dashboard/logo.svg" width="88" alt="Logo NAOAI">

# NAOAI

### Não Ta: bộ não AI của riêng bạn

Trợ lý AI chạy trên máy bạn hoặc VPS riêng, đổi được bộ não (Claude, ChatGPT, Grok, Gemini...) mà không mất công cụ nào, có giọng nói, và có Second Brain thông minh dần lên mỗi ngày.

Phát hành bởi **[Mai Văn Nhận](https://maivannhan.com)** · phần mềm gốc NAOTA của **[Hoàng Ngọc Vương](https://vuong.ai)**

NAOAI do Hoàng Ngọc Vương làm ra, AI (Claude) viết mã. Có dùng một số phần mã nguồn mở được phép dùng, ghi ở [LICENSE](LICENSE).

[Hướng dẫn đầy đủ](docs/i18n/vi/README.md) · [Cài nhanh](QUICKSTART.md) · [Lên VPS](DEPLOY.md) · [Tài liệu](docs/README.md) · [English](README.en.md)

</div>

---

## NAOAI là gì?

NAOAI không phải chatbot. Nó là một **AI làm việc thay bạn**: đọc, ghi file, gọi các kết nối (bán hàng, quảng cáo, lịch, email, Zalo...), chạy kỹ năng, giao việc chạy nền và tự đặt lịch. Mọi thứ gói trong một bảng điều khiển nói chuyện được bằng giọng.

- **Bộ não do bạn chọn, đổi lúc nào cũng được.** Dùng gói Claude, ChatGPT, Grok, Antigravity bạn đang có, hoặc chỉ cần một API key. Năng lực nằm ở NAOAI, không nằm ở model.
- **Second Brain của chính bạn.** Ký ức, wiki, kỹ năng lưu thành file chữ trên máy bạn, có lịch sử, mang đi đâu cũng được.
- **Báo cáo bằng số thật.** Đấu kết nối nào thì NAOAI báo cáo kinh doanh và cuộc sống từ nguồn đó, không bịa số.

## Hai cách dùng

| Cách | Hợp với ai |
|---|---|
| **Cài trên máy** Windows, macOS, Linux | Muốn dữ liệu nằm ở máy mình |
| **Đưa lên VPS riêng** | Muốn chạy 24/7, gọi từ điện thoại |

## Cài trên máy bằng một lệnh

Cần có Git (Windows: `winget install -e --id Git.Git`). Mở PowerShell hoặc Terminal, dán đúng một dòng:

| Máy | Lệnh |
|---|---|
| **Windows** | `git clone https://github.com/maivannhan2025-bot/naoai.git naoai; cd naoai; powershell -ExecutionPolicy Bypass -File install.ps1` |
| **Linux / macOS** | `git clone https://github.com/maivannhan2025-bot/naoai.git naoai && cd naoai && chmod +x install.sh && ./install.sh` |

Lệnh cài Python, thư viện, các bộ não CLI, rồi mở NAOAI ở `http://localhost:7777`. Có bản mới thì bấm nút **Có bản mới** ở đáy cột bên trái trong app. Phải tải bằng `git clone` như trên: tải file ZIP vẫn chạy được nhưng **không cập nhật được**. Trên Windows, lần sau chỉ cần bấm đúp **`NAOAI.bat`**. Các bước chi tiết ở [QUICKSTART.md](QUICKSTART.md), lên VPS xem [DEPLOY.md](DEPLOY.md).

## Bản quyền

Phần mềm gốc NAOTA: Bản quyền © 2026 Hoàng Ngọc Vương ([vuong.ai](https://vuong.ai)). Bảo lưu mọi quyền. NAOAI là bản đổi tên do Mai Văn Nhận ([maivannhan.com](https://maivannhan.com)) phát hành miễn phí. Thành viên cộng đồng được tải về, cài đặt và dùng miễn phí. Xem [LICENSE](LICENSE).
