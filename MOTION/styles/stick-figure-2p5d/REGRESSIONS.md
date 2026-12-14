# Sổ lỗi hồi quy — Ricks Clips 2.5D

Phạm vi: `stick-figure-2p5d`. Đây là danh mục lỗi tổng quát, không phải nhật ký từng video. ID ổn định ST-001–033, giữ tương thích lịch sử. Nguồn: tổng hợp phản hồi người dùng, quan sát kỹ thuật và hồ sơ trước 2026-12-14; các nguyên tắc dưới đây không chứng minh mọi nguyên nhân đã xác định hoặc lỗi đã được sửa. Tất cả là kiểm tra phòng tái phạm thường trực; trạng thái sửa và bằng chứng từng bản chỉ lưu trong workspace riêng. Áp dụng khi phù hợp cảnh, không ép mọi video dùng cùng đạo cụ, nội dung hoặc kỹ thuật.

| ID | Dạng lỗi | Phòng ngừa | Test hồi quy | Mức |
|---|---|---|---|---|
| ST-001 | Nhận diện nhân vật lệch phong cách | Khóa silhouette, tỷ lệ, nét, phục trang và scale theo cast guide; phân biệt nhân vật bằng hình dáng, không chỉ màu. | So turnaround, key pose, wide/close với reference đã khóa. | P1 |
| ST-002 | Diễn xuất cứng, sai tiếp xúc hoặc continuity | Anticipation → action → follow-through → settle; chân bám nền, khớp nối liền, gaze và trọng tâm hợp lý; seated rig thực, không đặt torso đứng lên ghế. | Xem 1× và frame liên tiếp tại chuyển động, ngồi, đứng, với, cười; kiểm silhouette và depth order. | P1 |
| ST-003 | Camera chật hoặc cut thiếu động cơ | Framing giữ subject/evidence, trục nhìn và hướng hành động; camera land đúng cue. | So frame trước/trong/sau cut, kiểm crop và occlusion. | P1 |
| ST-004 | Ánh sáng và bóng không gắn với môi trường | Key/fill có hướng, contact shadow đúng receiver, vật liệu phân biệt; so Lite/Full cùng shot. | Proof cùng góc, kiểm bóng, mặt, silhouette và receiver. | P1 |
| ST-005 | Cơ chế hoặc quan hệ nhân quả khó hiểu | Cho thấy nguyên nhân, thao tác, thay đổi trạng thái và kết quả bằng hình; đạo cụ có người vận hành hoặc nguồn lực rõ. | Mute test, đối chiếu fact và payoff; người xem giải thích được cơ chế. | P0 |
| ST-006 | Tương tác chất lỏng thiếu thuyết phục | Dùng drag, ripple, splash/bubble theo vận tốc, vật liệu và tiếp xúc. | Frame liên tiếp quanh mặt nước và kiểm onset. | P1 |
| ST-007 | Thao tác biến dạng không đọc được | Cho thấy điểm giữ, lực tác động, hình dạng thay đổi liên tục và phản lực. | Kiểm grip, biến dạng và continuity ở native fps. | P1 |
| ST-008 | Thoại bị cắt hoặc thay đổi giọng ngoài yêu cầu | Khóa take, speaker, pronunciation và timing; không cắt âm tiết hoặc thay giọng ngầm. | Đối chiếu script, WAV, cue và nghe join/final mix. | P0 |
| ST-009 | Occlusion chất lỏng hoặc vùng chứa sai | Duy trì mặt phân cách, thể tích và depth/cutout đúng hình học. | Kiểm trên/dưới waterline và mặt cắt. | P1 |
| ST-010 | Quỹ đạo rơi, nổi, chìm hoặc va chạm sai | Dùng trọng lực, lực nổi, quán tính và biến đổi trạng thái phù hợp; không teleport. | Kiểm trajectory, contact, recoil và waterline qua frame liên tiếp. | P1 |
| ST-011 | Caption hoặc đồ họa chữ khó đọc | Tiếng Việt đủ dấu, font phù hợp, cụm nghĩa rõ, safe zone; không che evidence. | So script/caption, timing và đọc ở cỡ điện thoại. | P1 |
| ST-012 | Phương tiện hoặc mô hình cơ chế thiếu cấu trúc | Giữ tỷ lệ, bộ phận chức năng, nguồn lực và liên kết vật lý phù hợp loại phương tiện. | Kiểm silhouette, operator, attachment và cơ chế từ nhiều góc. | P1 |
| ST-013 | Foley sai vật liệu hoặc thời điểm | Chọn và nghe thử SFX phù hợp sự kiện; đồng bộ onset với contact. | Nghe riêng cue và mix, so frame event. | P1 |
| ST-014 | Mix quá lớn hoặc che thoại | Cân gain, ducking, ambience và peak; nhạc có quyền; không lặp gain hoặc SFX vô cớ. | Nghe final mix, đo LUFS/true peak thực tế. | P1 |
| ST-015 | Thiếu nhịp diễn, micro-animation hoặc sound design | Dùng phản ứng, blink, gesture, pause và Foley có mục đích; tiếng cười solo/nhóm nếu cần phải khớp vai và cue, không thay thoại. | Xem/nghe 1×, kiểm cue, khoảng lặng và nhịp phản ứng. | P2 |
| ST-016 | Yêu cầu thoại/speaker không đi vào bản xuất | Manifest theo cue khóa text, speaker và take; phân biệt text hiển thị với TTS; retake cập nhật caption/lip sync. | Diff yêu cầu → script → take → timeline → final mix; nghe từng cue sửa. | P0 |
| ST-017 | Actor hoặc prop xuất hiện/biến mất vô cớ | Quản lý lifetime, state và attachment xuyên cut; chỉ hide khi có động cơ. | Kiểm frame liền trước/sau entrance, exit, cut và release. | P1 |
| ST-018 | Góc nhìn hoặc staging thiết bị không hợp lý | Chứng minh setup, eye level, hướng nhìn, người thấy/không thấy thông tin; không dùng insert thay cho logic sightline. | So master/POV/insert/reaction; kiểm vị trí và trục nhìn. | P1 |
| ST-019 | Hiệu ứng sự kiện không khớp hành động | Trigger VFX/SFX tại event, tiết chế và giữ continuity. | Kiểm frame cue và onset. | P2 |
| ST-020 | Transition chỉ tồn tại trong metadata | Thực thi transition trong renderer, giữ hướng chuyển động và continuity. | Kiểm frame join/overlap trong export thật. | P1 |
| ST-021 | Màu, contrast hoặc môi trường thiếu chiều sâu | So palette/material cùng loại shot; phân tầng foreground/midground/background có mục đích, tránh nền lặp và darken máy móc. | A/B proof, kiểm silhouette, luma/sat bổ trợ quan sát. | P1 |
| ST-022 | Chi tiết cơ khí hoặc graphic surface sai | Ràng buộc rotation/translation theo cơ chế, bám bề mặt, tránh z-fighting; ánh sáng hiệu ứng có receiver. | Kiểm axle, contact, surface normal và framing. | P1 |
| ST-023 | Alignment tiếng Việt hoặc sampling sai | Dùng Unicode/Whisper vi, giữ dấu hiển thị, rà token mismatch; lấy native fps thực thay vì áp lưới checker khác. | Fixture tiếng Việt, kiểm cue theo audio thật và native-frame strips. | P0 |
| ST-024 | So sánh A/B thiếu bằng chứng | Giữ biến đối chứng, identity và trạng thái rõ; tránh dùng cảnh lặp thay cho dữ kiện. | Mute test và kiểm chuỗi nhân quả/so sánh. | P0 |
| ST-025 | Actor/prop xuyên, dính, che nhau hoặc sai grip | Kiểm pelvis/seat, chân, tay, attachment, grip–transport–contact–release; lực theo vai/thân, phản lực và độ trễ phù hợp; label không che evidence. Native gate không thay manual. | Kiểm bounds và frame liên tiếp, wide/close, silhouette, depth order; đối chiếu hình học chưa được checker bao phủ. | P1 |
| ST-026 | Bối cảnh hoặc giới thiệu thiếu logic kể chuyện | Thiết kế set theo vai trò, địa điểm và nội dung; staging chuyển động có mục đích, giữ môi trường đã khóa; background population phù hợp quy mô. | So shotbook, continuity, độ đọc hành động khi mute và độ đặc thù bối cảnh. | P1 |
| ST-027 | Backend render không khởi tạo hoặc khác môi trường | Preflight WebGL và actual scene trong đúng execution context; ưu tiên backend hoạt động, không hạ bảo mật hay đổi driver tùy tiện. | Draw/readback, scene screenshot, log và decode; phân biệt direct shell với sandbox. | P1 |
| ST-028 | Sai provider hoặc thiếu nhận diện giọng | Theo Vibi-first; lưu provider/model/voice ID, audition, credit và alignment; không tự fallback. Dùng pronunciation override tách text hiển thị. | Kiểm manifest và nghe mẫu/final; không suy ra provider từ model string. | P1 |
| ST-029 | Mô hình lý tưởng thay thế vật thể thật | Phân biệt reconstruction có nguồn với abstraction; giữ tỷ lệ, vật liệu và dữ kiện đo. | So nhiều góc với nguồn, kiểm mô hình trừu tượng và nhãn phân biệt. | P1 |
| ST-030 | Engine hoặc phong cách lệch chuẩn | Kit v4 thật là primary engine; kiểm provenance và source; không blend/fallback ngầm. Đồng bộ custom pose/prop ở chars và chars_full nếu dùng cả hai. | Hash, native gates, Lite/Full proof và kiểm visual reference trước full render. | P0 |
| ST-031 | Thumbnail lệch nhận diện video | Dùng frame/keyframe thật; giữ cast, environment, palette, hero object và vật liệu; không thêm nội dung sai. | So cạnh frame gốc, crop/safe area và legibility. | P1 |
| ST-032 | Thông tin lịch sử hoặc ký hiệu lịch sai | Xác minh nguồn tin cậy, ghi rõ hệ lịch, đơn vị và mốc; không trộn lịch hoặc suy diễn hình ảnh. | Đối chiếu fact sheet, script, voice, caption và visual. | P1 |
| ST-033 | Cao trào hài không có setup/payoff rõ | Một comic engine, setup → escalation → payoff có bằng chứng hình; giữ blocking và sightline, không ép gag riêng tập thành mẫu chung; thoại/tiếng cười chỉ hỗ trợ. | Cold-read, mute animatic, playback 1×; người xem giải thích được nguyên nhân và cú chốt. | P1 |

## Bảo trì
- Chỉ bổ sung bài học có thể áp dụng lại, điều kiện kích hoạt và test. Không ghi tên tập, nhân vật, mốc video, thoại, số đo export, patch hay trạng thái sửa riêng tập.
- Nếu chỉ tái phạm mà không có bài học mới, ghi vào báo cáo QA riêng, không tạo commit vào sổ lỗi chung.
- Ghi trạng thái kiểm chứng quy tắc riêng với trạng thái video. Không mặc định PASS từ native gate hoặc CI. Xem [giao thức học](../../LEARNING_PROTOCOL.md).
