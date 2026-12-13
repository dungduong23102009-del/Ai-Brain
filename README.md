# Ai-Brain · Motion Shorts

**Skill mã nguồn mở giúp biến một chủ đề thành video Shorts có hook rõ, storyboard quay được và tiêu chí kiểm trước khi render.** Dùng với Codex, Antigravity hoặc agent hỗ trợ chuẩn Agent Skills.

[Thử Motion Shorts](#thử-ngay-không-cần-api-key) · [Cài skill](docs/USING_SKILLS.md) · [Xem ví dụ](skills/motion-shorts/references/example-plan.json) · [Danh mục phong cách](MOTION/INDEX.md) · [Giấy phép MIT](LICENSE)

## Vì sao dùng Ai-Brain?

- **Biết sửa gì trước khi render cả phim.** So sánh vài hook bằng hình ảnh, chọn cảnh khó để dựng thử, rồi mới mở rộng.
- **Từ ý tưởng ra tài liệu giao việc.** Mỗi cảnh có mốc, hành động, camera, thoại/caption, SFX và đích kiểm. Agent thiết kế và agent dựng có thể dùng cùng brief và revision thay vì đoán lại yêu cầu.
- **Đỡ lặp lại lỗi giữa các tập.** Hồ sơ Motion lưu lỗi thường gặp theo từng phong cách, như tay không chạm đạo cụ hoặc điện thoại quay mặt sai người xem. Lỗi QA kỹ thuật và đánh giá thẩm mỹ được tách riêng.
- **Tinh chỉnh bằng số liệu thật.** Sau khi video đã đăng và có số liệu hợp lệ, dùng tỷ lệ người chọn xem và thời lượng xem để quyết định lần thử tiếp theo. Không hứa video viral, không tự đăng.

## Thử ngay, không cần API key

1. Sao chép cả thư mục [`skills/motion-shorts`](skills/motion-shorts/) vào `.agents/skills/` của workspace ([hướng dẫn theo công cụ](docs/USING_SKILLS.md)).
2. Trong Codex dùng `$motion-shorts`; trong Antigravity App dùng `/motion-shorts`. Hoặc chỉ agent tới [SKILL.md](skills/motion-shorts/SKILL.md).
3. Thử một yêu cầu chỉ lập kế hoạch:

> Dùng motion-shorts lập kế hoạch Short dọc 35 giây: Vì sao băng nổi? Cho 3 hook, chọn 1 theo độ rõ hình ảnh, rồi viết lời kể và storyboard có mốc, camera, SFX và cách kiểm. Tôi chưa chọn style. Chưa render, không gọi dịch vụ.

Khi chưa chốt phong cách, skill chỉ lập bản nháp trung tính và đưa lựa chọn. Khi sản xuất thật, chọn phong cách, kiểm quyền tài sản, thử một cảnh đại diện trước rồi dùng **engine bạn có quyền dùng**. Không có engine thì skill giao gói kế hoạch và ghi rõ chưa render, không giả vờ đã xuất MP4.

## Chọn đúng công cụ

| Công cụ | Dùng khi cần |
| --- | --- |
| [`motion-shorts`](skills/motion-shorts/SKILL.md) | Từ đề tài đến hook, kịch bản, storyboard, thử cảnh, render nếu đã có môi trường, và kiểm bản giao |
| [`motion-brief`](skills/motion-brief/SKILL.md) | Chỉ chốt brief, revision, tài sản khóa và tiêu chí QA |
| [Kho tri thức Motion](MOTION/INDEX.md) | Chọn style và đọc quy trình chuyên biệt; không phải gói cài engine |

| Phong cách | Dùng cho |
| --- | --- |
| [`stick-figure-2p5d`](MOTION/styles/stick-figure-2p5d/PROFILE.md) | Người que 2D trong bối cảnh 3D, ưu tiên camera và tiếp xúc vật thể. Sản xuất Motion theo style này cần Animated Shorts Kit v4 riêng. |
| [`explainer3d-cutaway`](MOTION/styles/explainer3d-cutaway/PROFILE.md) | Giải thích cơ chế bằng mặt cắt 3D. Hồ sơ nháp. |
| [`roblox-town-3d`](MOTION/styles/roblox-town-3d/PROFILE.md) | Short kể chuyện về quy luật lạ trong một thị trấn. Hồ sơ nháp. |

## Miễn phí đến đâu?

**Skill, tài liệu gốc và công cụ kiểm timeline là mã nguồn mở theo MIT, không thu phí cấp phép.** Bước lập kế hoạch không cần khóa API riêng; trình khách AI của bạn vẫn có thể tính quota. Kho không kèm engine bên thứ ba, giọng, nhạc, SFX hay video tham chiếu. Render, tạo giọng và công cụ ngoài có điều khoản riêng; skill không gọi dịch vụ tốn phí khi chưa được phép. Xem [phạm vi giấy phép](docs/THIRD_PARTY.md).

[AGENTS.md](AGENTS.md) · [Đóng góp](CONTRIBUTING.md) · [Lịch sử thay đổi](CHANGELOG.md)
