# Global regressions — lỗi độc lập phong cách
## GL-001 — mặc định hóa một phong cách
- Ngày: 2026-12-11. Nguồn: phản hồi trực tiếp của người dùng (user-confirmed).
- Phạm vi: global. Severity P1.
- Triệu chứng: cách diễn đạt và quy trình có thể khiến AI hiểu Ai-Brain chỉ tập trung vào một style hoặc coi style đầu tiên là mặc định. Người dùng yêu cầu thư viện nhiều style ngang hàng và hỏi lựa chọn khi video mới chưa rõ style.
- Nguyên nhân: thiếu cổng xác định style rõ ràng trong tài liệu chung; không quy kết lỗi render.
- Phòng ngừa: STYLE_SELECTION.md; không có default toàn dự án; khi chưa chọn, hỏi trước dựng; khi đã chọn hoặc đang tiếp tục video đã khóa style, không hỏi lại. Không áp luật riêng style lên style khác.
- Regression: video mới chưa style → hỏi; video mới nêu style → không hỏi; sửa video có style → giữ style; style mới rõ → tạo draft; chỉ nghiên cứu skill → không ép chọn; hybrid rõ → ghi phạm vi; video mới sau một video khác → không kế thừa ngầm.
- Trạng thái: fixed-unverified (đã cập nhật quy tắc tài liệu; chưa kiểm thử hành vi thực tế của các agent qua phiên mới). Kiểm tra lại file và commit không thay thế kiểm thử hành vi.

## GL-002 — lựa chọn nhà cung cấp giọng nói
- Ngày: 2026-12-11; nguồn: yêu cầu trực tiếp người dùng (user-confirmed), scope global, P1. Phản hồi xác định Vibi là nhà cung cấp chính cho mọi video; trước đó hồ sơ Cutaway để nhà cung cấp tùy chọn. ST-028 ghi quy tắc kiểm provider và nhận diện giọng ở style 2.5D.
- Phòng ngừa và regression: VOICE_POLICY.md; mặc định Vibi, không tự fallback, kiểm provider provenance, credit, voice mapping, audio/timing. Không thay giọng hoặc audio đã duyệt nếu không được yêu cầu.
- Trạng thái: fixed-unverified (quy tắc tài liệu được sửa; chưa thực hiện synthesis hoặc kiểm thử hành vi agent).

## GL-003 — lẫn dữ liệu episode vào tri thức chung
- Ngày: 2026-12-14; nguồn user-confirmed; global, P1.
- Dạng lỗi: ghi diễn biến, phản hồi hoặc tiêu chí riêng của một video vào hồ sơ style/QA/changelog, khiến agent áp nhầm vào video khác.
- Phòng ngừa: cổng tổng quát hóa theo LEARNING_PROTOCOL; chi tiết chỉ ở workspace riêng; giữ ID lỗi ổn định, không commit khi không có bài học mới.
- Test: đổi tên, cast, prop và tình huống trong một brief giả định; quy tắc phải vẫn hữu ích nếu điều kiện kích hoạt còn đúng. Rà nội dung PR, không có nhật ký tập hoặc thông số export riêng.
- Trạng thái: cập nhật tài liệu, chưa kiểm thử hành vi đa agent.
