# Style selection — cổng chọn phong cách
Phạm vi: global. Nguồn: yêu cầu trực tiếp của người dùng 2026-12-11 (user-confirmed).
Ai-Brain là thư viện tri thức đa phong cách video, không phải bộ hướng dẫn riêng của một phong cách. Không có phong cách mặc định toàn dự án.

## Quyết định bắt buộc
Trước khi sản xuất video mới, xác định style ID từ yêu cầu hiện tại hoặc lựa chọn đã được người dùng xác nhận cho chính video đó. Nếu chưa chọn hoặc còn mơ hồ, hỏi người dùng chọn phong cách (đề xuất 2–3 lựa chọn phù hợp từ INDEX hoặc phong cách mới); không tự chọn, không bắt đầu dựng hay gọi dịch vụ tính phí khi chưa rõ. Nếu đã chọn rõ bằng tên, ID, mô tả không mơ hồ hoặc tham chiếu đã xác nhận, không hỏi lại. Khi chỉnh sửa/tiếp tục video, giữ phong cách đã khóa của video đó trừ khi người dùng yêu cầu đổi. Việc nghiên cứu, so sánh, đánh giá skill hay đề xuất phong cách không phải lựa chọn sản xuất và không cần hỏi trước.

| Tình huống | Hành động |
|---|---|
| Video mới, chỉ có đề tài hoặc nền tảng | Hỏi một câu chọn style; đưa lựa chọn phù hợp từ thư viện. |
| Video mới, tên/ID/phong cách rõ | Dùng style đó, không hỏi lại. |
| Video mới, người dùng gửi reference chưa nói muốn áp dụng | Hỏi nếu ý định chọn style chưa rõ. |
| Sửa/tiếp tục video đã có style | Đọc hồ sơ đã khóa, không hỏi lại. |
| Yêu cầu đổi style hoặc kết hợp nhiều style rõ ràng | Dùng style mới hoặc từng style được chọn, ghi phạm vi từng phần; không trộn mặc định. |
| Style rõ nhưng chưa đăng ký | Tạo hồ sơ draft theo template, giữ lựa chọn của người dùng; nghiên cứu thiếu sót, không hỏi lại chỉ vì chưa có hồ sơ. |
| Nghiên cứu/so sánh/nhập skill, chưa yêu cầu dựng | Nghiên cứu trực tiếp, không ép người dùng chọn style. |

## Handoff và kiểm tra
Ghi trong brief/manifest riêng tư: video ID, style ID hoặc style IDs, nguồn lựa chọn, trạng thái confirmed/unresolved, SHA đọc, phạm vi style theo cảnh nếu hybrid. Agent sản xuất và QA dùng cùng lựa chọn. Nếu unresolved thì chỉ phân tích/đề xuất, không dựng. Đọc hồ sơ style được chọn và các quy tắc global; không áp preset âm thanh, caption, render hay tạo hình của style khác. Không tự đổi style ở lượt sau. Kiểm tra các tình huống trong bảng và GLOBAL_REGRESSIONS.md trước bàn giao.
