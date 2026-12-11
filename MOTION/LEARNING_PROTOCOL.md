# Vòng lặp học tập
Read → Resolve style (nếu sản xuất) → Plan → Produce → Review → Learn → Verify → Commit.
Phân loại tri thức: user-confirmed (phản hồi trực tiếp), observed (bằng chứng đo/kiểm tra), proposed (giả thuyết), superseded (đã thay thế). Phân biệt phạm vi global, style, episode; yêu cầu riêng episode không mặc nhiên là mặc định.
Mỗi lỗi có ID ổn định, ngày, nguồn, triệu chứng, nguyên nhân (chưa rõ nếu chưa kiểm tra), quy tắc, phép thử, mức nghiêm trọng, trạng thái open/fixed-unverified/verified, bằng chứng, revision. Một lỗi trùng thì bổ sung lần tái phạm vào ID cũ, không tạo bản sao. Không xóa lịch sử; quy tắc thay đổi phải liên kết ID cũ.
Khi nhận sửa lỗi: ghi nhận ngay bằng commit/PR; sửa sản phẩm nếu được yêu cầu; kiểm tra hồi quy; cập nhật trạng thái và changelog; đọc lại file để xác nhận đồng bộ. Nếu repo không ghi được, giữ patch và thông báo người dùng. Không chờ user nhắc lưu. Không suy diễn tất cả lỗi được sửa chỉ vì một video được duyệt.
Mỗi handoff: style ID, SHA, ID lỗi áp dụng, tài sản khóa, nhiệm vụ, QA evidence, vấn đề mở. Phân quyền module; không ghi chồng nhau; giải quyết conflict theo nguồn mới nhất và phạm vi. Cập nhật repo chỉ với kiến thức đã lọc riêng tư.

## Phạm vi đa phong cách (user-confirmed 2026-12-11)
Lỗi về chọn phong cách, áp nhầm profile hoặc trộn quy tắc ghi vào GLOBAL_REGRESSIONS.md; lỗi riêng style ghi vào REGRESSIONS.md của style đó. Kiến thức riêng một video chỉ có phạm vi episode. Chỉ chuyển quy tắc lên global khi thực sự áp dụng độc lập với phong cách và có căn cứ. Handoff phải mang style ID đã xác nhận của video hoặc trạng thái unresolved khi chỉ nghiên cứu; không dùng style ID của video trước làm mặc định. Tuân thủ STYLE_SELECTION.md.
