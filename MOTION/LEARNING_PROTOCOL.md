# Vòng lặp học tập
Read → Resolve style (nếu sản xuất) → Plan → Produce → Review → Learn → Verify → Commit.

## Ranh giới tri thức (user-confirmed 2026-12-14)
- **Global:** quy tắc thực sự áp dụng xuyên phong cách.
- **Style:** dạng lỗi và kỹ thuật tổng quát, điều kiện áp dụng, quy tắc phòng ngừa và test hồi quy của đúng style. ID ổn định; không chép nguyên phản hồi riêng tập.
- **Episode (riêng tư):** tên video, cast, lời thoại, gag, timestamp, revision render, log, số đo, ảnh, nhận xét, trạng thái sửa và bằng chứng. Lưu trong workspace sản xuất, ví dụ `projects/<project-id>/reports/`; không lưu trên Ai-Brain, kể cả đã ẩn danh. Không tự tạo kho public/archive thay thế.

## Cổng học trước commit
1. Khi nhận phản hồi, lưu chi tiết vào QA riêng nếu truy cập được; nếu không, báo giới hạn và giao ghi chú riêng cho người dùng. Không giả vờ đã lưu.
2. Hỏi: quy tắc có còn đúng khi đổi video, nhân vật và đạo cụ không? Có điều kiện áp dụng và test độc lập không? Nếu không, chỉ giữ ở episode. Không tự suy ra sở thích toàn dự án từ một yêu cầu riêng.
3. Nếu có bài học tái sử dụng, cập nhật ID cũ; chỉ tạo ID mới cho dạng lỗi thực sự khác. Ghi nguồn ở mức loại bằng chứng (user-confirmed/observed/proposed), nguyên nhân nếu đã xác định, phạm vi, mức nghiêm trọng, phòng ngừa và test. Nếu không có bài học mới, không commit chỉ để ghi tái phạm.
4. Tách trạng thái kiểm chứng quy tắc khỏi trạng thái bản render. Không xóa ID hoặc coi lỗi đã sửa vì tài liệu/CI pass. CHANGELOG chỉ ghi thay đổi tri thức, schema, workflow hoặc tool; không ghi diễn biến từng video.
5. Đọc HEAD, kiểm scope và quyền riêng tư, chạy kiểm tra repo, commit/PR, xác minh SHA. Nếu không ghi được, giao patch đã tổng quát hóa; không force-push.

## Handoff
Ghi style ID, SHA, ID lỗi áp dụng, tài sản khóa, scope, owner, QA evidence và vấn đề mở trong handoff riêng. Agent tự đọc repo. Không đưa handoff riêng lên Ai-Brain. Không lấy style cũ làm mặc định; theo [STYLE_SELECTION.md](STYLE_SELECTION.md). Không đóng lỗi theo phê duyệt suy diễn.
