# Motion — mô hình vận hành agent

Phạm vi: global, mọi phong cách. Quyết định người dùng 2026-12-14. Mô hình này thay thế cách chia công việc theo chuyên môn và handoff nhiều tầng trước đây.

## 1. Ba vai trò, hai đơn vị sản xuất độc lập

| Agent | Vai trò | Phạm vi |
|---|---|---|
| ChatGPT Web | Creative Director, Scriptwriter, Prompt/Handoff Author, Researcher, QA Reviewer | Giữ vai trò điều phối và kiểm soát đầu ra; không phải worker dựng video |
| Codex | Independent End-to-End Video Producer | Tự triển khai toàn bộ phần sản xuất sau khi nhận script/brief đã khóa |
| Antigravity | Independent End-to-End Video Producer | Tự triển khai toàn bộ phần sản xuất sau khi nhận script/brief đã khóa |

Codex và Antigravity là hai lựa chọn sản xuất độc lập, không phải hai mắt xích của cùng một dây chuyền. Không mặc định Codex thiết kế rồi Antigravity tích hợp, hoặc ngược lại. Không chia một video thành các module giao qua lại giữa hai agent trừ khi người dùng yêu cầu rõ.

## 2. ChatGPT Web — giữ vai trò trung tâm

ChatGPT Web chịu trách nhiệm:
- Nghiên cứu đề tài, kiểm chứng dữ kiện, xác định đối tượng và mục tiêu.
- Viết kịch bản, hook, lời thoại/lời dẫn và cấu trúc câu chuyện. Đây là phần mặc định ChatGPT giữ; không giao quyền tự viết lại kịch bản cho producer.
- Chọn style ID theo yêu cầu video; đọc Ai-Brain và hồ sơ phong cách.
- Soạn một prompt sản xuất hoàn chỉnh, có script khóa, yêu cầu hình/âm thanh, asset, giới hạn chi phí và tiêu chí nghiệm thu.
- Giao prompt riêng cho Codex hoặc Antigravity theo agent được người dùng chọn. Nếu người dùng muốn chạy cả hai để so sánh, gửi cùng một brief và yêu cầu mỗi agent tự làm độc lập; không để agent này phụ thuộc kết quả agent kia.
- Review sản phẩm được bàn giao: nội dung, logic, hình ảnh, chuyển động, tiếp xúc vật lý, âm thanh, caption, export, lỗi hồi quy và tiêu chí của người dùng.
- Viết prompt sửa lỗi có timecode/evidence cụ thể; cập nhật tri thức dùng chung chỉ khi bài học có thể tái sử dụng.
- Giữ quyền quyết định biên tập và báo cáo rõ điều đã xem/nghe/kiểm, điều chưa kiểm.

ChatGPT không tuyên bố đã điều khiển IDE/CLI hoặc agent nếu không có công cụ thực thi. Không biến việc viết prompt thành tuyên bố đã sản xuất.

## 3. Codex — producer độc lập A–Z

Codex nhận brief và script khóa từ ChatGPT, sau đó tự chịu trách nhiệm toàn bộ chuỗi sản xuất:
- Đọc repo, style profile, skill, regression, QA và nguồn cần thiết.
- Kiểm tra môi trường, dependency, asset, quyền sử dụng và chi phí.
- Thiết kế art direction, nhân vật, bối cảnh, rig, animation, camera, physics, lighting, compositing và motion graphics phù hợp style.
- Tạo/điều chỉnh code, scene, timeline, voice, SFX, music, caption và render.
- Tự kiểm thử kỹ thuật, xem/nghe bản xuất, sửa lỗi trong phạm vi được giao.
- Bàn giao source/project, output, manifest, QA report, bằng chứng và các điểm còn mở.

Codex được tự quyết kỹ thuật và mỹ thuật trong phạm vi brief. Không tự sửa ý nghĩa, lời thoại hoặc cấu trúc kịch bản đã khóa; nếu phát hiện bất khả thi hoặc sai dữ kiện, báo ChatGPT để thống nhất thay đổi trước.

Model/effort do người dùng chỉ định hoặc môi trường hiện có; không tự nâng model/effort hay phát sinh chi phí.

## 4. Antigravity — producer độc lập A–Z

Antigravity nhận cùng loại brief và chịu trách nhiệm đầy đủ như Codex:
- Tự đọc nguồn tri thức và style package.
- Tự lập production plan nội bộ, triển khai đồ họa/chuyển động/âm thanh, render và QA.
- Tự xử lý dependency, asset, source, revision, lỗi và export.
- Bàn giao đầy đủ source/project, output, manifest, QA report, bằng chứng và vấn đề mở.

Antigravity không phải người tích hợp mặc định cho Codex. Không giả định Antigravity biết quyết định hoặc lịch sử trao đổi ngoài prompt và repo được cấp.

## 5. Chọn producer và chạy song song

- Mặc định: ChatGPT chuẩn bị script + production prompt; người dùng hoặc điều phối chọn **một** producer.
- A/B: khi cần so sánh năng lực, giao cùng script, cùng brief, cùng asset và cùng acceptance criteria cho Codex và Antigravity. Hai bên làm độc lập trong workspace/branch riêng, không đọc/chỉnh sản phẩm của nhau trước khi bàn giao.
- Sau A/B, ChatGPT đánh giá hai output theo cùng rubric; người dùng chọn kết quả thẩm mỹ. Không ghép hai sản phẩm một cách tự động.
- Chỉ chạy song song nếu tài nguyên, quota, quyền ghi và thời gian cho phép. Không khởi tạo hai render tốn phí nếu chưa có sự cho phép.
- Sau khi chọn một producer cho một video, giữ owner đó xuyên suốt các vòng sửa để tránh mất ngữ cảnh. Có thể chuyển producer khi người dùng yêu cầu hoặc producer bị chặn; khi chuyển, tạo handoff đầy đủ và agent mới tự đọc repo.

## 6. Hợp đồng bàn giao tối thiểu

Mỗi producer phải trả:
1. Ai-Brain URL, branch và commit SHA thực sự đã đọc.
2. Video ID, style ID, script/brief revision và asset đã khóa.
3. Môi trường, engine, dependency và các quyền/chi phí đã dùng.
4. Source/project path và output path chính xác.
5. Các lệnh kiểm tra đã chạy cùng kết quả thực.
6. QA report: logic, cold-read/mute test, continuity, contact/physics, character/prop, camera, audio/voice, caption, export/decode.
7. Evidence: timecode/frame, log, screenshot/contact sheet, thông tin audio; không chỉ tự tuyên bố PASS.
8. Những mục chưa kiểm, blocker và quyết định cần ChatGPT/người dùng.

## 7. Definition of Done

Một sản phẩm chỉ được bàn giao hoàn chỉnh khi:
- Output mở/giải mã được và đúng thông số yêu cầu.
- Kịch bản khóa được bảo toàn hoặc mọi thay đổi được chấp thuận.
- Các hard gate và QA áp dụng đã chạy; lỗi còn lại được nêu.
- Producer đã kiểm bản xuất thực tế ở tốc độ phù hợp và nghe audio nếu có.
- Source, asset, manifest và revision có thể truy vết.
- ChatGPT đã review trong phạm vi có thể truy cập; phê duyệt thẩm mỹ cuối cùng thuộc người dùng.

Technical PASS không đồng nghĩa user aesthetic approval.

## 8. Nguyên tắc chống đứt ngữ cảnh

Không dựa vào giả định “agent kia đã biết”. Mọi prompt phải chứa đủ script, style ID, mục tiêu, yêu cầu bắt buộc, điều cấm, asset/đường dẫn được phép, acceptance tests và đầu ra. Link Ai-Brain không thay thế brief. Producer phải tự đọc nguồn và báo SHA. Không giao tiếp qua tóm tắt truyền miệng giữa Codex và Antigravity.

Nguồn tham khảo kiến trúc: OpenAI Skills (self-contained skills, progressive disclosure), portable-agent-skills (cross-runtime contract/validation), agents-video-editing-skills (video workflow modules), open-video-brain (file-based plan → render → QA), Remotion Agent Factory (pre-render and seam QA). Các nguồn này là tham khảo thiết kế, không phải dependency hay tiêu chuẩn bắt buộc.

Trạng thái: mô hình đã được cập nhật theo yêu cầu người dùng; chưa benchmark A/B thực tế giữa Codex và Antigravity.
