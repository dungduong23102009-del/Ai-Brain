# Giao thức phối hợp và tiết kiệm quota
1. Đọc main và AGENTS.md, WEB/INDEX.md, task hiện hành; ghi commit SHA. Chỉ đọc thêm file liên quan.
2. ChatGPT giao task với ID, mục tiêu, phạm vi file, input, tiêu chí nghiệm thu, phụ thuộc, owner và giới hạn chi phí. Agent báo blocker thay vì tự mở rộng.
3. Neon chuẩn bị reference, assets, scaffold, fixture và ảnh chụp baseline. Astra chỉ nhận gói ngữ cảnh ngắn gồm spec đã khóa, ảnh reference/baseline, file đích, tiêu chí. Tập trung một vertical slice chuyển động mỗi lượt, tránh quét toàn repo, tránh lặp sinh nhiều biến thể. Dừng khi đạt hoặc có blocker; không đặt quota token giả định.
4. Branch riêng feat/<task-id>-<owner>, không force-push, không ghi cùng file. Chỉ cập nhật main sau review; repo source code tách brain. Khi chưa có repo source, không giả định đã tạo.
5. Handoff: ID, SHA, branch/commit, file đổi, quyết định, lệnh test và kết quả thật, ảnh/video QA nếu được phép, blocker, bước kế tiếp. ChatGPT tổng hợp trạng thái. Không tuyên bố test nếu chưa chạy.
6. Flow MCP local stdio; kiểm tra session, model, quyền và credit trước khi sinh. Không công khai thông tin phiên; chi phí ngoài phạm vi phải xin duyệt. Website runtime chỉ dùng asset xuất sẵn.
7. Khi có lỗi thẩm mỹ/kỹ thuật: lưu mô tả ẩn danh, nguyên nhân đã xác minh hoặc giả thuyết, tiêu chí chống tái diễn, bằng chứng kiểm thử vào QA hoặc REGRESSIONS.md. Không ghi dữ liệu riêng vào public brain.
