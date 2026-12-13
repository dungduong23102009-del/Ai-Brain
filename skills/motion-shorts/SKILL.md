---
name: motion-shorts
description: Lên ý tưởng, viết hook và lời kể, lập storyboard, dựng thử và kiểm video YouTube Shorts. Dùng khi biến một đề tài thành video dọc có hành động, nhịp dựng và câu chốt rõ. Có thể làm kế hoạch không cần API; chỉ render khi có engine, tài sản và quyền phù hợp.
license: MIT
---

# Motion Shorts

**Đích:** người xem hiểu lời hứa của video từ hành động mở, theo được nguyên nhân–kết quả, và nhận đúng phần thưởng mà hook đã hứa. Không đảm bảo lượt xem hay viral.

## Chọn chế độ

- **Kế hoạch:** Giao 3 hook, lời kể, storyboard và kế hoạch dựng thử. Không cần API key, engine hay tài sản riêng.
- **Sản xuất:** Chỉ làm khi người dùng yêu cầu dựng và môi trường có engine, quyền tài sản và quyền chi phí phù hợp. Nếu đang làm trong Motion, đọc `AGENTS.md` và `MOTION/INDEX.md` của Ai-Brain, sau đó theo hồ sơ style và ghi SHA thực đọc. Nếu chưa chọn style, đưa 2–3 lựa chọn, giữ bản nháp trung tính và chưa dựng. Nếu thiếu nguồn, ghi giới hạn; không giả định engine hay đổi style/voice đã khóa.

## Thực hiện

1. **Chốt lời hứa.** Tóm tắt người xem sẽ thấy hoặc hiểu gì trong một câu. Nếu có dữ kiện, kiểm nguồn đáng tin trước khi biến thành lời kể. Nếu có tham chiếu, rút nguyên tắc nhịp và camera; không sao chép hình, tiếng hay lời.
2. **Thử ba cách mở.** Với mỗi hook ghi hình đầu, câu đầu và điều người xem chờ được giải đáp. Chọn cách mà người xem hiểu ngay cả khi tắt tiếng và có payoff thật; nếu mở hấp dẫn nhưng sai nội dung, bỏ.
3. **Viết và chia cảnh.** Mỗi cảnh phải làm rõ một hành động hoặc thông tin mới. Dùng nhịp chuẩn bị → hành động → phản ứng tại các cảnh chính. Đặt camera theo chi tiết cần nhìn, ưu tiên tiếng khớp hành động và chừa khoảng lặng cho câu chốt. Xem [playbook và mẫu](references/playbook.md).
4. **Kiểm bản kế hoạch.** Khi có Python 3.10+, dùng `python scripts/check_timeline.py <timeline.json>` tính từ thư mục skill hoặc gọi script qua đường dẫn đầy đủ. Kết quả chỉ xác nhận cấu trúc mốc, không xác nhận nội dung, thời lượng giọng thật hoặc chất lượng.
5. **Nếu được giao dựng:** thử cảnh khó trước, như tương tác nhân vật–đạo cụ hoặc đổi góc nhìn. Kiểm phần đọc hình ở 1× và nghe đúng âm thanh nếu có truy cập. Khi qua cổng duyệt của dự án, tiếp tục ráp, xuất tệp mới và đối chiếu thoại, caption, tiếng và toàn bản. Không tự cài engine lạ, gọi dịch vụ trả phí, đổi audio khóa hay đăng video. Nếu bị chặn, giao bước đã làm, bằng chứng và lý do chưa có MP4.
6. **Nếu có dữ liệu sau đăng:** đối chiếu tỷ lệ chọn xem, lượt xem có chủ đích và thời lượng xem với video tương tự trong cùng kênh. Đề xuất một biến để thử tiếp, chẳng hạn đổi hình mở nhưng giữ lời hứa. Không lấy số liệu tham chiếu làm cam kết.

## Bàn giao

Ghi chủ đề, hook chọn và lý do, nguồn kiểm chứng, storyboard, kế hoạch SFX/caption, tài sản khóa, đường dẫn bản thử/bản xuất nếu thật sự có, kiểm thử đã chạy và điểm chưa xác minh. Bản nháp hoặc bản xuất không đồng nghĩa đã được duyệt.
