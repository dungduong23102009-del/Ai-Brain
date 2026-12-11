# Voice policy — Vibi first
Phạm vi: global. Nguồn: yêu cầu trực tiếp của người dùng ngày 2026-12-11 (user-confirmed).
Vibi là nhà cung cấp giọng nói chính cho mọi video Motion có lời kể hoặc thoại, áp dụng cho tất cả phong cách hiện tại và tương lai (user-confirmed 2026-12-11). Đọc MOTION/VOICE_POLICY.md; không tự chuyển sang ElevenLabs, Piper hay TTS khác khi Vibi không khả dụng. Chỉ dùng ngoại lệ do người dùng chấp thuận; bảo toàn audio đã duyệt và xin duyệt chi phí trước khi gọi dịch vụ tính phí.

## Production and QA
- Chọn giọng Vibi phù hợp thể loại, ngôn ngữ, vai nhân vật và cảm xúc; không bắt buộc một voice ID chung. Xác minh model, voice ID, tính năng và tag thực sự được hỗ trợ trong môi trường hiện tại; không tự giả định API hoặc quyền truy cập.
- Ưu tiên tái sử dụng take đã duyệt cho thoại không đổi. Trước synthesis mới, kiểm tra quyền, credit và báo giá; không coi lựa chọn Vibi là quyền chi tiêu. Nếu Vibi bị chặn, thông báo nguyên nhân và chỉ đề xuất phương án thay thế để người dùng quyết định; có thể tiếp tục các phần không phụ thuộc audio.
- Khóa script/speaker/voice mapping. Lưu manifest riêng tư: provider, model, voice ID, delivery settings, take version, duration, alignment, receipt và nguồn phê duyệt ngoại lệ nếu có. Không lưu khóa API hoặc nội dung riêng tư trên repo.
- Nghe mẫu giọng và bản mix, kiểm tra phát âm, cảm xúc, đúng người nói, thời lượng và word timing từ audio thật; cập nhật cue/caption/timeline sau retake. Nếu chưa nghe hoặc chưa tạo audio, ghi unknown. Video không lời không cần tạo TTS.
- Regression: video mới ở mỗi style → Vibi; Vibi không khả dụng → báo và không tự fallback; video đã khóa audio → giữ take; ngoại lệ do người dùng chỉ định → ghi phạm vi; không có lời → không gọi TTS. Liên kết GL-002 và ST-028; không coi thay đổi tài liệu là kiểm thử voice.
