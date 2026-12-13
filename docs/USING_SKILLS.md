# Dùng Agent Skills từ Ai-Brain

Chọn [Motion Shorts](../skills/motion-shorts/SKILL.md) cho kịch bản, storyboard, dựng thử và QA; chọn [Motion Brief](../skills/motion-brief/SKILL.md) nếu chỉ cần chốt brief. Sao chép nguyên thư mục skill đã chọn, gồm `SKILL.md` và các thư mục đi kèm, từ revision đã đọc. Không tải lại hoặc đóng gói lại kit sản xuất của bên thứ ba từ kho này.

| Môi trường | Cách thử |
| --- | --- |
| Codex | Sao chép cả thư mục skill vào `.agents/skills/` của workspace, sau đó gọi `$motion-shorts` hoặc `$motion-brief` trong Codex nếu trình khách đã nhận ra skill. |
| Antigravity | Sao chép cả thư mục skill vào `.agents/skills/` của workspace rồi dùng `/motion-shorts` hoặc `/motion-brief` trong Antigravity App hoặc gọi theo tên trong trình khách đang dùng. |
| Trình khách không nạp skill | Mở nguyên [thư mục nguồn](../skills/) và yêu cầu agent đọc `SKILL.md` cùng tài liệu liên quan trong `references/`. |

Nếu workspace làm phim và checkout Ai-Brain tách rời, chỉ rõ vị trí checkout hoặc cung cấp URL GitHub và phiên bản cần đọc. Không sao chép toàn bộ kho vào mỗi workspace. Với lần thử đầu, yêu cầu **chỉ lập brief** và kiểm rằng agent không tự chốt phong cách hoặc phát sinh chi phí. Nếu không có repo hoặc tài liệu, brief phải ghi thiếu dữ liệu, không điền một SHA đoán.

Nguồn chính thức: [Agent Skills](https://agentskills.io/specification), [Codex](https://developers.openai.com/codex/skills/), [Antigravity](https://antigravity.google/docs/skills/). Cấu trúc danh mục và hướng dẫn bắt đầu tham chiếu [Anthropic Skills](https://github.com/anthropics/skills) và [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills); không sao chép mã, nội dung hoặc giấy phép.
