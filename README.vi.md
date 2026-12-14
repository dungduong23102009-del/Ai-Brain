# Ai-Brain · Motion Shorts

[English](README.md) · **Tiếng Việt**

**Biến một câu hỏi thành Short có mở đầu muốn xem tiếp, câu chốt đáng xem và storyboard đủ rõ để dựng.**

Ai-Brain là bộ skill mã nguồn mở cho Codex và Antigravity. Thay vì yêu cầu agent “làm một video hay” rồi đợi cả bản render, bạn nhận **3 cách mở để chọn, timeline từng cảnh và một đoạn thử đúng chỗ khó**. Thấy vấn đề ở cảnh thử thì sửa cảnh đó trước, không phải làm lại cả phim.

[**Xem đầu ra mẫu**](#ví-dụ-vì-sao-băng-nổi) · [**Cài trong 2 bước**](#cài-trong-2-bước) · [Mở SKILL.md](skills/motion-shorts/SKILL.md) · [Giấy phép MIT](LICENSE)

## Ví dụ: Vì sao băng nổi?

> **Bạn nhập:** “Làm kế hoạch Short dọc 35 giây giải thích vì sao băng nổi. Cho 3 hook, chưa chốt phong cách và chưa render.”

**Một hook đáng thử:** mở ngang mặt ly. Viên bi chìm, viên nước đá nổi ngay bên cạnh. Người xem thấy hai kết quả trái ngược trước khi nghe lời giải thích.

![Ba khung storyboard: bi chìm bên cạnh băng nổi; mạng tinh thể băng có nhiều khoảng trống hơn; trở lại mặt ly để chốt lý do băng nổi.](docs/media/ice-storyboard.vi.svg)

*Minh họa storyboard, không phải ảnh trích từ video đã render.*

- **00:00–00:03.5 · Mở:** giữ hai vật trong cùng một khung để sự khác nhau tự đặt câu hỏi.
- **00:03.5–00:10.5 · Dẫn:** cho thấy cùng một lượng nước trước và sau khi đông.
- **00:10.5–00:23.5 · Giải thích:** cho hình thấy phân tử xếp thưa hơn. Giữ máy đủ lâu để đọc ý “cùng khối lượng, thể tích lớn hơn”.
- **00:23.5–00:35 · Chốt:** trở lại ly ban đầu. Băng có khối lượng riêng thấp hơn nước lỏng, nên nổi.

[Đọc bản mẫu có lời kể, camera và SFX](skills/motion-shorts/references/example-plan.json) · [Xem cách chọn hook và cảnh thử](skills/motion-shorts/references/playbook.md)

## Bạn nhận được gì?

1. **Hook để so sánh, không chỉ một câu giật tít.** Mỗi phương án cho biết khung hình đầu tiên, lời đầu và câu hỏi người xem muốn được trả lời.
2. **Kịch bản và storyboard có thể bàn giao.** Mỗi cảnh chỉ rõ mốc, hành động cần thấy, góc máy, lời kể, caption và điểm đặt âm thanh phù hợp. Người viết và người dựng cùng nhìn một timeline.
3. **Một bài thử thay vì render đi render lại.** Chọn cảnh có rủi ro thật: tay nắm tay lái khi xe nghiêng, hoặc góc nhìn chỉ nên thấy màn hình từ phía người cầm. Kiểm hình ở tốc độ thật rồi mới ráp tiếp.
4. **Kiểm timeline trước khi dựng.** Script Python đi kèm bắt lỗi mốc chồng nhau, mốc bị hở, trùng ID và thiếu đoạn chốt. Script không chấm hình đẹp, nội dung chính xác hay audio đã nghe.
5. **Tích lũy lỗi để tập sau không lặp.** Sổ lỗi chia theo phong cách. Khi có dữ liệu từ YouTube Studio, dùng tỷ lệ người chọn xem và thời lượng xem để chọn một thay đổi cho tập tiếp theo, không để suy ra công thức viral.

## Cài trong 2 bước

1. Sao chép **cả thư mục** [`skills/motion-shorts`](skills/motion-shorts/) vào `.agents/skills/` của workspace. Giữ cả `references/` và `scripts/`.
2. Gọi **`$motion-shorts`** trong Codex hoặc **`/motion-shorts`** trong Antigravity App. Nếu chưa nhận skill, chỉ agent tới file [SKILL.md](skills/motion-shorts/SKILL.md). [Hướng dẫn theo trình khách](docs/USING_SKILLS.md).

**Prompt thử có thể sao chép:**

```text
Dùng motion-shorts lập kế hoạch Short 9:16, 35 giây:
“Vì sao băng nổi?”

Đề xuất 3 hình mở và lời mở. Chọn cách rõ nhất khi tắt tiếng.
Viết lời kể, storyboard từng cảnh, camera, caption và SFX.
Chỉ ra cảnh khó nhất nên thử trước và tiêu chí để biết cảnh đó đạt.
Tôi chưa chọn phong cách. Chỉ lập kế hoạch, không render hay gọi dịch vụ.
```

Muốn kiểm timeline mẫu bằng Python 3.10+? Chạy từ gốc kho:

```bash
python skills/motion-shorts/scripts/check_timeline.py skills/motion-shorts/references/example-plan.json
```

## Khi nào dùng từng phần?

- **Có đề tài nhưng chưa có kịch bản:** dùng [`motion-shorts`](skills/motion-shorts/SKILL.md) để chọn cách mở và xây toàn bộ kế hoạch.
- **Đã có script, chỉ cần giao việc hoặc rà yêu cầu:** dùng [`motion-brief`](skills/motion-brief/SKILL.md) để khóa giọng, tài sản, phiên bản và tiêu chí kiểm.
- **Cần sửa một bản đang dựng:** tra [danh mục và sổ lỗi Motion](MOTION/INDEX.md) để biết lỗi thuộc style nào, rồi thử đúng cảnh đó.

**Ba hồ sơ phong cách, không có style mặc định:**

- [`stick-figure-2p5d`](MOTION/styles/stick-figure-2p5d/PROFILE.md): nhân vật 2D, thế giới 3D. Quy trình sản xuất Motion dùng Animated Shorts Kit v4 riêng.
- [`explainer3d-cutaway`](MOTION/styles/explainer3d-cutaway/PROFILE.md): mặt cắt 3D để giải thích cơ chế bên trong. Hồ sơ nháp.
- [`roblox-town-3d`](MOTION/styles/roblox-town-3d/PROFILE.md): truyện ngắn về một quy luật kỳ lạ trong thị trấn. Hồ sơ nháp.

## Miễn phí đến đâu? Có xuất video ngay không?

**Miễn phí:** mã, skill, tài liệu gốc và script kiểm timeline theo [MIT](LICENSE). Chế độ lập kế hoạch không cần API key riêng; ứng dụng AI bạn dùng vẫn có thể tính quota.

**Để có MP4:** cần môi trường dựng, engine và tài sản bạn có quyền dùng. Kho không phân phối engine, giọng, nhạc hay tài sản bên thứ ba. Khi chưa có môi trường phù hợp, skill giao gói kế hoạch và nói rõ chưa render. Không tự gọi dịch vụ trả phí, đăng video hay hứa lượt xem. [Chi tiết quyền bên thứ ba](docs/THIRD_PARTY.md).

**Đã kiểm thử:** cấu trúc hai skill, liên kết tài liệu và timeline mẫu 35 giây. Ví dụ trên chưa được render thành video.

## Đóng góp

Giữ clip, timestamp và bằng chứng từng video ở workspace riêng. Chỉ đóng góp quy tắc phòng ngừa tổng quát và phép thử độc lập, không ghi chi tiết từng video. Xem [cách đóng góp](CONTRIBUTING.md), [quy tắc cho agent](AGENTS.md) và [lịch sử thay đổi](CHANGELOG.md). Không đưa tài sản riêng hoặc thông tin nhạy cảm vào issue, PR hay commit công khai.
