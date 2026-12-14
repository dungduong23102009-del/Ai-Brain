# Global regressions — lỗi độc lập phong cách

## GL-001 — mặc định hóa một phong cách
- Phạm vi: global; user-confirmed.
- Phòng ngừa: không có default toàn dự án; hỏi khi style video mới chưa rõ; giữ style đã khóa khi sửa.
- Test: video mới có/không có style, tiếp tục video cũ, nghiên cứu skill, hybrid.
- Trạng thái: policy cập nhật; cần kiểm tra hành vi định kỳ.

## GL-002 — thay đổi voice provider/take ngoài ý muốn
- Phạm vi: global; user-confirmed.
- Phòng ngừa: Vibi-first, không tự fallback, giữ take khóa, kiểm credit và xin phép chi phí.
- Test: Vibi khả dụng/không khả dụng, audio khóa, video không có lời.
- Trạng thái: policy cập nhật; không phải bằng chứng synthesis.

## GL-003 — phân mảnh ngữ cảnh giữa producer
- Phạm vi: global; user feedback.
- Triệu chứng: handoff chuyên môn nhiều tầng khiến agent thiếu bối cảnh và sản phẩm không nhất quán.
- Phòng ngừa: ChatGPT giữ script/brief/review; Codex và Antigravity đều producer A–Z; một owner/video; không chia design/build/integration; A/B độc lập.
- Test: mỗi producer tự đọc cùng revision, giữ script, bàn giao source/output/QA evidence.
- Trạng thái: policy cập nhật; cần benchmark thực tế.
