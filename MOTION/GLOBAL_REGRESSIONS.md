# Global regressions — lỗi độc lập phong cách
## GL-001 — mặc định hóa một phong cách
- Ngày: 2026-12-11. Nguồn: phản hồi trực tiếp của người dùng (user-confirmed).
- Phạm vi: global. Severity P1.
- Triệu chứng: cách diễn đạt và quy trình có thể khiến AI hiểu Ai-Brain chỉ tập trung vào một style hoặc coi style đầu tiên là mặc định. Người dùng yêu cầu thư viện nhiều style ngang hàng và hỏi lựa chọn khi video mới chưa rõ style.
- Nguyên nhân: thiếu cổng xác định style rõ ràng trong tài liệu chung; không quy kết lỗi render.
- Phòng ngừa: STYLE_SELECTION.md; không có default toàn dự án; khi chưa chọn, hỏi trước dựng; khi đã chọn hoặc đang tiếp tục video đã khóa style, không hỏi lại. Không áp luật riêng style lên style khác.
- Regression: video mới chưa style → hỏi; video mới nêu style → không hỏi; sửa video có style → giữ style; style mới rõ → tạo draft; chỉ nghiên cứu skill → không ép chọn; hybrid rõ → ghi phạm vi; video mới sau một video khác → không kế thừa ngầm.
- Trạng thái: fixed-unverified (đã cập nhật quy tắc tài liệu; chưa kiểm thử hành vi thực tế của các agent qua phiên mới). Kiểm tra lại file và commit không thay thế kiểm thử hành vi.
