# Đóng góp cho Ai-Brain

1. Đọc [AGENTS.md](AGENTS.md), đi theo [danh mục Motion](MOTION/INDEX.md) và tạo nhánh từ `main` mới nhất.
2. Chọn đúng phạm vi: quy tắc chung ở Motion, quy tắc hình ảnh riêng ở hồ sơ style, việc chỉ liên quan một video để trong hồ sơ dự án riêng. Nếu có bài học tái sử dụng mới, cập nhật ID cũ. Không đăng nhật ký lỗi từng video, kể cả ẩn danh; giữ chúng trong workspace riêng. Không commit chỉ để ghi tái phạm.
3. Ghi nguồn và phân biệt **đã quan sát**, **được người dùng xác nhận** và **đề xuất chưa kiểm**. Đừng ghi “đã sửa” chỉ vì tài liệu đã cập nhật. Khi thêm style mới, dùng [mẫu hồ sơ](MOTION/templates/STYLE_TEMPLATE.md).
4. Chạy `python scripts/check_repo.py` (Windows: `py -3 scripts/check_repo.py`). Với thay đổi hành vi sản xuất, kèm cách thử và bằng chứng phù hợp; kiểm repo không chứng minh phim đã xem hay nghe.
5. Mở pull request nhỏ, ghi thay đổi, điều giữ nguyên và phần chưa kiểm. Chỉ đóng góp nội dung bạn có quyền cấp phép theo [MIT](LICENSE). Không đưa dữ liệu cá nhân, bí mật, asset hoặc trích đoạn chưa có quyền phân phối vào commit, issue hay PR công khai.

Nếu phát hiện dữ liệu nhạy cảm đã nằm trong lịch sử, báo riêng cho người duy trì bằng kênh đã được xác nhận. Không đăng lại dữ liệu đó trong issue và không tự viết lại lịch sử Git. Người có quyền cần thu hồi hoặc thay khóa lộ lọt nếu có.
