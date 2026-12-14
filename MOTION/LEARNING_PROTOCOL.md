# Vòng lặp học tập

Read → Resolve scope/style → Plan → Produce → Review → Generalize → Verify → Commit.

## Phạm vi tri thức
- **Global:** nguyên tắc độc lập phong cách.
- **Style:** nguyên tắc tái sử dụng trong một phong cách.
- **Episode-private:** script, nhân vật, cảnh, timecode, asset, feedback và lỗi chỉ của một video; chỉ lưu trong workspace riêng tư.
- Phân biệt proposed, observed, user-confirmed và superseded.

## Cổng khái quát hóa
Chỉ ghi vào repo nếu bài học áp dụng được cho nhiều video, có thể diễn đạt không nhắc chi tiết video cụ thể, và có phép thử tái sử dụng. Nếu không đạt đủ ba điều kiện, giữ riêng tư; không tạo regression chung.

## Regression
Chỉ chứa ID, phạm vi, triệu chứng khái quát, nguồn loại, nguyên nhân đã xác định, phòng ngừa, test, severity và trạng thái. Không chứa episode ID, tên video/người, thoại, timecode, cast map, asset riêng hoặc lịch sử sửa một bản cụ thể. Chỉ ghi tái phạm khi lỗi chung xuất hiện độc lập qua nhiều trường hợp.

## Review và commit
Tách technical PASS, visual QA, audio QA và user aesthetic approval. Không đóng regression vĩnh viễn vì một video đã sửa. Đọc lại file sau cập nhật và xác minh SHA/commit. Không rewrite history/force-push. Nếu không có quyền ghi, cung cấp patch.

## Handoff
Ghi Ai-Brain URL, SHA, style ID, brief/script revision, asset khóa, source/output path, QA evidence và blocker. Codex và Antigravity tự đọc repo; không coi tóm tắt là nguồn duy nhất. Không commit nội dung episode-private.
