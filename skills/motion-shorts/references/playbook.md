# Playbook: thử nhanh trước khi làm toàn Short

| Nhịp | Chứng cứ nên thấy |
| --- | --- |
| Mở | Một hành động, vật thể hoặc mâu thuẫn tạo câu hỏi; không mở bằng logo hay lời dạo đầu nếu chúng không phục vụ câu chuyện |
| Làm rõ | Cảnh tiếp theo cung cấp thêm thông tin, không chỉ nhắc lại lời kể |
| Giải thích | Khán giả thấy bước A tác động thế nào để ra B; giữ khung khi cần đọc hoặc nhìn điểm tiếp xúc |
| Chốt | Trả đúng lời hứa ở đầu, có hành động hoặc kết quả cụ thể thay vì một câu tổng kết chung |

## Mẫu triển khai

Ghi 3 hook theo mẫu “hình mở / câu mở / điều hứa trả lời”, đánh giá bằng độ rõ khi tắt tiếng và khả năng trả lời bằng hình. Bản nháp **không có style** không giả định 2.5D hay 3D. Sau khi style được chốt, dựng thử khoảng 6–10 giây ở cảnh khó nhất nếu phù hợp nhịp dự án; không mặc định phải là cảnh mở. Dùng đúng engine đích để kiểm rig, tiêu điểm, vật liệu và tiếp xúc. Giữ câu chốt đủ lâu để đọc hoặc thấy phản ứng. SFX có mục đích; không thay cho chuyển động mà người xem cần thấy.

[Ví dụ tổng hợp: vì sao băng nổi?](example-plan.json) dùng mốc mili giây rõ ràng. Các cảnh phải phủ kín từ 0 đến `duration_ms`; mỗi cảnh có ID, hành động, máy quay và vai trò trong câu chuyện. Lời kể, caption và SFX là trường bổ sung; có thể để trống khi có chủ đích. Phần khối lượng riêng tham khảo [USGS Water Science School](https://www.usgs.gov/water-science-school/science/water-density). Đây là storyboard, chưa có audio thật hoặc MP4. Khi có giọng khóa, căn lại bằng thời lượng audio thật.

```bash
python scripts/check_timeline.py references/example-plan.json
```

## Đo để cải thiện, không để hứa viral

YouTube phân biệt tỷ lệ chọn xem với tỷ lệ lướt qua, và tính thời lượng/phần trăm xem trung bình của Shorts theo lượt xem có chủ đích. Đọc định nghĩa trong [YouTube Analytics](https://support.google.com/youtube/answer/12220281?hl=vi); không dùng riêng số lượt xem để kết luận hook tốt. [YouTube Shorts deep dive](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/) là gợi ý thực hành hook nhanh, không phải công thức đảm bảo kết quả.
