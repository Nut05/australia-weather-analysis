---
name: handoff
description: Ghi lại tiến độ cuối phiên để agent của thành viên khác làm tiếp được. Dùng khi người dùng gọi /handoff, nói "lưu tiến độ", "kết thúc phiên", "ghi log", hoặc khi vừa xong một hạng mục trong agent/progress.md.
---

# Handoff cuối phiên

Mục tiêu: người tiếp theo (người hoặc agent) đọc `agent/` là biết chính xác chỗ đang dừng, không cần hỏi lại.

## Các bước

1. **Hỏi tên thành viên** (`thanh` hoặc `binh`) nếu chưa biết trong phiên này. Không đoán.

2. **Tạo file log mới** `agent/log/YYYY-MM-DD_<thanh-vien>_<chu-de>.md` theo mẫu `agent/log/_TEMPLATE.md`.
   - `<thanh-vien>` và `<chu-de>`: chữ thường, không dấu, nối bằng `-` (vd. `2026-11-23_binh_q3-seasonal-rain.md`).
   - Nếu tên file đã tồn tại thì thêm hậu tố `-2`, `-3`. **Không sửa log của người khác.**
   - Ghi cụ thể: notebook / cell đã làm, kết quả (số dòng, con số chính, lỗi), file đã đổi. Gì chưa chạy hoặc chưa kiểm tra thì ghi rõ.

3. **Cập nhật `agent/progress.md`:** chỉ sửa những dòng liên quan việc vừa làm (`[ ]` → `[~]` hoặc `[x]`, kèm `— <tên>`).
   Thiếu hạng mục thì thêm vào đúng mục.

4. **Quyết định mới** (chốt câu hỏi, quy tắc làm sạch, cách chia train/test, metric…) → thêm `D-xxx` tiếp theo vào `agent/decisions.md`.
   Chỉ ghi những gì người dùng đã đồng ý, không ghi đề xuất chưa chốt.

5. **Phát hiện về dữ liệu** → bổ sung vào `agent/context/data_notes.md`.

6. **Nhắc người dùng:**
   - thêm dòng vào `LLM_USAGE.md` nếu phiên có dùng AI đáng kể (người dùng tự ghi phần "đã dùng / chỉnh sửa thế nào");
   - commit (tiếng Anh, Conventional Commits, không ghi tên AI) và push để cả nhóm thấy.

7. Báo lại cho người dùng danh sách file đã cập nhật.
