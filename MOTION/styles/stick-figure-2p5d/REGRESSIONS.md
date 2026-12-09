# Sổ lỗi hồi quy — 2.5D
Nguồn: skill Motion Explainer v2, case Steel Ships feedback và ngữ cảnh chat 06–08/12/2026. Trạng thái mặc định: open để phòng tái phạm; các sửa đổi từng được báo cáo không đồng nghĩa đã kiểm độc lập. Mức P0 nội dung/thoại nghiêm trọng, P1 hình/âm thanh, P2 polish.
| ID | Nguồn / triệu chứng | Quy tắc phòng ngừa | Test hồi quy | Mức |
|---|---|---|---|---|
| ST-001 | Steel V1: silhouette khác mẫu | Giữ nhận diện được duyệt, original card nhiều góc | So turnaround/pose với bản khóa | P1 |
| ST-002 | Steel V1–2 và 07/12: nhân vật cứng, chậm | Anticipation, action nhanh, follow-through, hold có ý nghĩa; không tăng tốc đều | Xem clip có tiếng ở tốc độ thật và frame liên tiếp | P1 |
| ST-003 | Steel V1: camera quá chật; 0:04 cut gượng | Camera có không gian, cut có động cơ, giữ liên tục tay/hướng nhìn | So trước/trong/sau cut, mặt/tay không bị cắt | P1 |
| ST-004 | Steel V1–2: bóng thiếu, ánh sáng nhạt | Contact/dynamic shadow, key/fill và vật liệu phân biệt | Proof ánh sáng và silhouette, kiểm bóng trên receiver | P1 |
| ST-005 | Steel V1: giải thích yếu | Show cơ chế bằng hành động, hook/payoff rõ | Xem không tiếng và kiểm logic theo thoại | P0 |
| ST-006 | Steel 0:06 đất sét nhanh, bọt xấu | Drag, ripple, bọt đa dạng, timing vật lý | Xem frame chạm mặt nước và chìm | P1 |
| ST-007 | Steel 0:11/0:21 nặn không thấy | Hai tay, bàn xoay, mesh biến dạng liên tục | Tay tiếp xúc và vật thể biến dạng đọc được | P1 |
| ST-008 | Steel 0:17 thoại bị cắt; V2 tone đổi | Lock voice, không cắt câu, giữ giọng | Đối chiếu script/WAV và nghe join | P0 |
| ST-009 | Steel 0:25/0:43 nước trong bát khô | Occlusion/cutout thật, không fill trang trí | Frame trên/dưới waterline, lòng bát khô đúng | P1 |
| ST-010 | Steel 0:27/0:31 vật rơi/chìm thiếu logic | Quỹ đạo cong, bob khi chạm, freeboard giảm rồi tràn | Frame liên tiếp quanh contact, waterline | P1 |
| ST-011 | Steel 0:34 typography yếu | Tiếng Việt đủ dấu, viền rõ, safe zone | So script/caption, xem kích thước điện thoại | P1 |
| ST-012 | Steel 0:50–58 cảnh tàu yếu | Waterline, biển cyan, cutaway ngập nước có logic | Kiểm silhouette, waterline và cơ chế | P1 |
| ST-013 | 06/12: tiếng nước kiểu bùm/chói | Foley splash đúng vật liệu; thay cue sai | Nghe lúc ném/chìm, so onset với contact | P1 |
| ST-014 | 06/12: biển và FX quá lớn/chói | Gain theo mix gốc, không cộng lặp; ducking/peak check | Nghe thoại, đo loudness và true peak file cuối | P1 |
| ST-015 | 06–08/12: thiếu camera polish và micro-animation | Reaction, blink, gesture, camera nhỏ, SFX có động cơ | Playback tốc độ thật; không rung/FX tùy tiện | P2 |
| ST-016 | 08/12: lời thoại/speaker/dấu câu bị đổi | Lock từng câu, speaker và punctuation theo yêu cầu; không tự sửa | Diff script với bản duyệt và xác nhận audio | P0 |
| ST-017 | 08/12: máy ảnh biến mất sau ~1 giây | Theo dõi lifetime/state của prop, chỉ hide/cut có lý do | Xem liên tục cảnh cuối và khoảng sau 1 giây | P1 |
| ST-018 | 08/12: máy ảnh chụp nhóm không ngang tầm | Đặt prop camera eye-level theo bố cục nhóm | Proof góc nhìn và tương quan chiều cao | P1 |
| ST-019 | 08/12: thiếu hiệu ứng chụp ảnh | Trigger shutter/flash nhẹ cùng event chụp | Frame cue sync; không flash tùy tiện | P2 |
| ST-020 | V4 audit: transitionOut chỉ metadata | Render join thật, không chỉ khai báo | Xem frame overlap trước/trong/sau | P1 |
| ST-021 | V4 audit: màu bạc/contrast yếu | Tăng contrast vật liệu, saturation hợp cảnh, không darken để khớp aggregate | So cùng loại shot, đo luma/sat kèm nhìn | P1 |
| ST-022 | V4 audit: bánh xe, dấu đỏ, đèn ý tưởng | Bánh theta=s/r, dấu bề mặt phẳng, lamp gần đầu/gaze/spill hợp lý | Kiểm axle, contact, z-fight, receiver và framing | P1 |
| ST-023 | V4 audit: ASR tiếng Anh cho Việt, checker 24fps | Alignment Việt; native 30fps contact strips; phân biệt checker grid | Xác thực từng cue, ghi giới hạn | P0 |
| ST-024 | V4 audit: A/B logic thiếu quan sát, board lặp | Minh họa missing sample rõ bằng hành động; giữ identity | Kiểm logic nhân quả và payoff | P0 |
Mỗi lần tái phạm bổ sung ngày/phiên bản/bằng chứng dưới ID. Trạng thái sửa theo từng episode, không đóng vĩnh viễn quy tắc phòng ngừa. Không lưu thông tin nhóm hoặc thoại riêng vào repo public.

### ST-015 — bổ sung 09/12/2026 (user-confirmed)
Người dùng muốn micro-animation dí dỏm và sound effect gắn với hành động như phim hoạt hình ngắn; áp dụng tiết chế để không lấn nội dung học thuật. Quy tắc: chọn beat có mục đích, anticipation/reaction/settle, giữ khoảng im lặng cho punchline, Foley đúng vật liệu, chung frame event cho hình và tiếng. Không tự thêm lời thoại, không chèn hiệu ứng vào mọi cử động. Test: so clip trước/sau ở tốc độ thật có tiếng; kiểm onset theo frame, đọc thoại/caption, kiểm peak/LUFS, asset provenance và khoảng lặng. Trạng thái: open; pilot kỹ thuật không đồng nghĩa đã duyệt thẩm mỹ hoặc nghe mix.

### ST-016 — tái phạm 09/12/2026 (user-confirmed, P0, open)
Bản polish được gửi khi hai thay đổi thoại đã xác nhận vẫn chỉ nằm trong ghi chú draft; nội dung chính của script còn giữ speaker/câu cũ, audio cũ vẫn được dùng. Nguyên nhân quan sát được: không khóa yêu cầu sửa ở cấp cue trước khi xuất preview. Phòng ngừa: manifest yêu cầu theo cue, diff speaker/text với script, timeline, WAV và caption; chặn bàn giao bản sửa thoại nếu còn take cũ. Nếu thiếu quyền tạo take, ghi rõ preview chỉ là hình, không giả lập thoại mới. Test: đối chiếu từng cue và nghe take thực; giữ các cue không liên quan. Chưa kiểm chứng sửa audio.
### ST-002 / ST-017 / ST-018 — tái phạm 09/12/2026 (user-confirmed, P1, open)
Cảnh chụp nhóm: người vận hành máy ảnh di chuyển quá nhanh, thiếu hành động setup; camera đã dựng sẵn nhưng không cho thấy chỉnh và bật hẹn giờ. Nguyên nhân quan sát: chuyển vị trí từ tiền cảnh về đội hình chỉ trong 18 frame, cut POV trước khi hành động đọc được. Phòng ngừa: staging setup có nhịp đặt/chỉnh máy, kiểm khung, bấm hẹn giờ, bước về vị trí, ổn định trước countdown; không nén toàn bộ vào thời gian thoại. Test: xem tốc độ thật, đo thời lượng và tốc độ di chuyển, kiểm tay/prop, chân tripod trên sàn, continuity và đủ thời gian phản ứng. Chưa xác nhận thẩm mỹ.

#### ST-016 — checkpoint sửa kỹ thuật 09/12/2026
Đã tạo hai retake được xác nhận quyền chi phí, khóa timeline mới theo WAV đo được, kiểm SHA script, đối chiếu từng speaker/cue với manifest và PCM, xác nhận 50 cue không thay đổi bit-exact; bản sửa một đoạn đã render/giải mã. Trạng thái episode: fixed-unverified về nghe thực và alignment từ; không đóng quy tắc chung. Không coi decode là xác nhận phát âm.
#### ST-002 / ST-017 / ST-018 — checkpoint sửa kỹ thuật 09/12/2026
Đã render proof 240 frame cho thao tác setup, thời lượng đi về đội hình 120 frame, đạo cụ tồn tại suốt proof, có đèn hẹn giờ, camera POV sau khi ổn định. Bản ghép mới build và kiểm mẫu được, chưa xác nhận toàn bộ playback hoặc chính xác grip/foot plant; trạng thái fixed-unverified cho episode.

### ST-001 / ST-002 / ST-015 — recurrence 2026-12-09 (user-confirmed; observed sampled frames; open)
User again requests distinct character designs/accessories and more comic interaction, not merely standing and talking. Sampled long-format episode shows repeated frontal two-shots and similar faces/poses despite profile differences. Cause: shared rendering/acting defaults overpower profile-specific silhouette and staging; exact motion cause needs continuous review. Prevention: identity-specific shape, body proportions, eye/mouth/pose and signature accessory; alternate gaze, action/reaction, meaningful physical interaction, held beat and payoff. Keep actual approved personality, voice, wardrobe identity. Regression: lineup at same scale under day/cool/warm light, four views; pair interaction at 30fps with staggered reactions and contact; inspect actual playback, not only stills. No claim of aesthetic fix yet.
### ST-004 / ST-021 — recurrence 2026-12-09 (user-confirmed; open)
User reiterates reference-quality lighting/shadow; sampled indoor and outdoor frames have hard shadow edges and flat card lighting. Preserve approved architecture and light direction, implement window-aperture projection, warm key/cool fill, local character shading and soft contact/cast shadows. Test lit vs shadow side, receiver/contact, no double shadow, exposure and shot-matched visual comparison; not blanket bloom/darkening.
### ST-011 — recurrence 2026-12-09 (observed; open)
An assembled presentation uses old burned mixed-case captions in early shots and uppercase active-yellow later. Prevent by checking final export across every source segment, rendering clean source rather than masking existing text. For episode-specific locked typography: uppercase Vietnamese speech, active speech yellow, inactive white, no sentence-final periods when requested, preserve mathematical/decimal punctuation, balanced line breaks without splitting meaning. True word timing not inferred from text length. Test per-cue and sampled boundaries, read at final resolution, check no overlap with evidence.
### ST-025 — academic evidence obscured / prop collision (recovered user feedback 2026-12-09, P1, open)
Reported coordinate labels overlapping edges, oversized subtitle covering proof, unclear math formatting, hero model penetrating desk, detached edge, ruler covering design, scissors intersecting props, actor intersecting table. Prevention: keep math in LaTeX, no redundant labels or decorative middle-dot separators; solve screen-space leader/label and subtitle layout, project receiver/prop volumes, validate grip/attachment and nonpenetration before render. Test source-defined all-frame contact and projected label bounds; inspect contiguous native frames around contact and camera moves. Not all prior fixes independently verified.
### ST-026 — staged introduction / academic storytelling (recovered user feedback 2026-12-09, P1, open)
Mechanical hook/dialogue and repeated backgrounds undermine story; user selected distinct environments tied to roles, moving host, motivated tracking/match/occlusion cuts, window shadows and appropriate set dressing. Keep chosen environments, not replace approved staging with arbitrary style. Alternate serious proof and comic interludes; action should reveal knowledge/character. Test shotbook against each approved environment, same direction/continuity; mute playback for gag and mechanism readability; check academic accuracy and presentation constraints. Avoid using all jokes as new VO.

### ST-002 / ST-015 — tái phạm 09/12/2026 (user-confirmed, open)
Đoạn thử đứng yên ba giây: người dùng nhận xét nhân vật khựng kỳ lạ. Kiểm tra chuyển trạng thái từ dance sang hold: không reset pose tức thời; blend pose theo nhịp giảm động lượng, chân chạm sàn trước hold, ánh mắt và nhịp thở nhẹ, phản ứng người đối diện lệch thời điểm, một cử động nhỏ phá hold rồi payoff. Test native 30fps quanh điểm chuyển, đo continuity và xem tốc độ thật; giữ cue thoại đã khóa.
### ST-021 / ST-026 — tái phạm 09/12/2026 (user-confirmed, open)
Hậu cảnh sân ngoài trời quá đơn sơ. Người dùng cung cấp ảnh tham chiếu trời xanh cyan đậm phía trên, nhạt về chân trời, mây trắng cumulus nhiều lớp mép mềm và bóng xanh nhạt; chỉ lấy bầu trời/mây, không đưa biển vào sân trường. Thêm kiến trúc, foreground/midground/far parallax có mục đích, tránh mây hình tròn lặp. Test khung rộng, chuyển động camera, màu trời/mây và bóng đổ so với reference; không làm lấn nhân vật. Ưu tiên sửa source hiện có, giữ bản cũ và audio khóa.
