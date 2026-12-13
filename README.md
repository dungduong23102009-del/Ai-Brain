# Ai-Brain

**Thư viện tri thức có phiên bản cho đội làm video Motion.** Ai-Brain giúp ChatGPT, Antigravity và Codex đọc cùng một bộ quy tắc, bàn giao đúng phiên bản và tránh lặp lại lỗi giữa các video. Đây không phải model, phần mềm dựng phim hay bộ asset.

[Đọc quy tắc cho agent](AGENTS.md) · [Danh mục Motion](MOTION/INDEX.md) · [Skill lập brief](skills/motion-brief/SKILL.md) · [Đóng góp](CONTRIBUTING.md) · [Lịch sử](CHANGELOG.md)

## Bắt đầu trong 3 bước

1. **Đọc quy tắc chung.** Nếu dùng ChatGPT Project, tham khảo [cách thiết lập](MOTION/CHATGPT_PROJECT_INSTRUCTIONS.md). Nếu làm việc với checkout Git, mở [AGENTS.md](AGENTS.md) và ghi lại SHA đang dùng.
2. **Chọn đúng hồ sơ.** Tra [danh mục Motion](MOTION/INDEX.md). Khi làm video mới mà chưa chốt phong cách, đưa các lựa chọn để người dùng quyết định; không mặc định lấy style của video trước.
3. **Chốt brief và cách kiểm.** Dùng [mẫu bàn giao](skills/motion-brief/references/brief-template.md). Ghi tài sản khóa, bằng chứng kiểm tra và những mục chưa xác minh trước khi bàn giao.

## Danh mục phong cách

| ID | Mục đích | Tình trạng tài liệu |
| --- | --- | --- |
| [`stick-figure-2p5d`](MOTION/styles/stick-figure-2p5d/PROFILE.md) | Người que 2D trong bối cảnh 3D, mở bằng hành động, chú trọng camera và tiếp xúc vật thể | Animated Shorts Kit v4 là quy trình chính; xem bằng chứng từng bản trong hồ sơ |
| [`explainer3d-cutaway`](MOTION/styles/explainer3d-cutaway/PROFILE.md) | Giải thích cơ chế bằng mặt cắt 3D | Hồ sơ nháp |
| [`roblox-town-3d`](MOTION/styles/roblox-town-3d/PROFILE.md) | Shorts kể chuyện về một quy luật lạ trong thị trấn Roblox | Hồ sơ nháp |

`MOTION/styles/` là kho hồ sơ sản xuất, không phải tất cả đều là gói cài độc lập. `skills/` chứa các skill tách riêng để chạy tác vụ cụ thể.

## Thử skill Motion Brief

[Motion Brief](skills/motion-brief/SKILL.md) chỉ lập hồ sơ chuẩn bị: mục tiêu, phong cách, revision, tài sản khóa và tiêu chí QA. Skill không cần API key, không dựng video và không thay thế bộ quy tắc Motion.

> Dùng motion-brief để lên brief cho Short 45 giây giải thích vì sao băng nổi. Tôi chưa chọn phong cách. Chỉ lập kế hoạch, không render hay gọi dịch vụ.

Xem [cách dùng trong Codex và Antigravity](docs/USING_SKILLS.md) và [ví dụ brief chưa chốt style](skills/motion-brief/references/brief-template.md).

## Bảo trì và quyền sử dụng

Xem [quy trình đóng góp](CONTRIBUTING.md) để ghi nguồn, lỗi hồi quy và kiểm tra thay đổi. Kho công khai chỉ chứa kiến thức đã lọc riêng tư. Không đưa khóa API, đường dẫn máy cá nhân, kịch bản riêng hoặc tài sản chưa có quyền phân phối lên GitHub. Kho chưa công bố giấy phép sử dụng chung; việc xem được mã hoặc tài liệu không tự cấp quyền tái phân phối.
