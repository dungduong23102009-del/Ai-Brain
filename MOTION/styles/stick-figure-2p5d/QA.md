# QA — Animated Shorts Kit v4 / Ricks Clips

Checklist này chỉ chứa tiêu chí tái sử dụng; acceptance criteria riêng từng video nằm trong project-private brief.

## Q0 — source, brief, rights
- Xác minh kit/version/hash, engine, dependency, asset provenance và quyền sử dụng.
- Đọc script/shotbook đã khóa; kiểm fact, đơn vị, continuity, hook và payoff.
- Không render nếu thiếu engine/asset bắt buộc hoặc quyền chưa rõ; không fallback ngầm.
- Giữ revision trước và audio/asset đã duyệt.

## Q1 — engine gates
- Chạy hard gates theo kit: collision/contact, floor, camera/geometry, crop, occlusion, foreground blocking.
- Không tạo waiver để biến FAIL thành PASS; waiver cần lý do, phạm vi và chấp thuận.
- Ghi rõ phần checker bao phủ và phần phải kiểm thủ công.
- Gate PASS không chứng minh mọi tiếp xúc hoặc cảm nhận thị giác đúng.

## Q2 — hình ảnh, nhân vật, vật lý
- Character card 2D hòa nhập thế giới low-poly 3D; silhouette, tỷ lệ, costume/phụ kiện nhất quán.
- Trước full render, xuất lineup neutral + peak expressions ở front/3/4/side/full-body. Đối chiếu canonical spec của đúng kit revision và ít nhất 3 reference frame thật có timestamp khi có. Kiểm head-to-torso balance, jaw/near-egg silhouette, eye/mouth scale, brow taper, limb taper, hair/headwear silhouette và rig anchoring. Neutral/working face không được thường trực wide eyes/O-mouth/teeth; blush phải opt-in. Headwear phải được dựng trong rig và fit theo SHAPES của đầu, không phải overlay tự do. Kiểm Lite/Full identity parity. Nếu chưa có reference frames hoặc render proof, style fidelity phải là NOT TESTED, không PASS.
- Kiểm rig, khớp, tay/chân, scale, foot plant; không méo, trượt, biến mất hoặc xuyên.
- Kiểm grip/release/contact/receiver, trọng tâm, quỹ đạo, va chạm và phản lực ở native fps.
- Với tương tác actor–actor, xác định rõ điểm chạm hoặc khoảng hở; bàn tay đưa gần mặt/mắt không được vô tình xuyên hay che đặc điểm mặt. Kiểm tra occlusion và khoảng cách ở chuỗi frame liên tiếp.
- Với tư thế ngồi, pelvis phải được seat đỡ; backrest nằm sau thân; chân chạm sàn/footrest hoặc được staging rõ là đang đung đưa. Không để silhouette thân, ghế và bàn nhập làm một.
- Khi một hành động đổi trạng thái môi trường (công tắc, đèn, màn hình, thiết bị), phải thấy thao tác và hậu quả tương ứng; kiểm mọi nguồn sáng/thiết bị còn hoạt động và giữ state nhất quán qua cut.
- Prop không tự di chuyển, bay, dính hoặc đổi trạng thái vô cớ.
- Pose/depth-order thuyết phục ở wide/close; anticipation → action → follow-through → settle.
- Camera, framing, ánh sáng, contact shadow, vật liệu, tương phản và safe area rõ; không dùng FX che lỗi.
- **2.5D depth integrity:** nhân vật có thể là character card 2D, nhưng set/đạo cụ chính phải là hình học 3D toon thực, không thay bằng tranh nền 2D có bóng giả hoặc các lớp sprite. Chứng minh chiều sâu bằng ít nhất một camera translation/truck/arc có parallax giữa foreground–midground–background, occlusion đúng, perspective và cast/contact shadows. Graphic insert/cutaway phẳng chỉ được dùng có chủ đích và phải chuyển về không gian câu chuyện mạch lạc.

## Q3 — story và readability
- Mỗi cảnh thêm thông tin hoặc thay đổi tình huống. Lập map set–beat–evidence; thay đổi không gian theo diễn biến khi phù hợp, kiểm hành động nền có động cơ, không tính góc máy mới là set mới. Đối chiếu contact sheet và playback để phát hiện staging lặp hoặc nền tĩnh vô cớ; không áp quota set cứng.
- Cơ chế chính đọc được bằng hình; cold-read/mute test thể hiện nhân quả.
- Video hài có comic engine, setup → escalation → payoff; kết thúc trả lời hook.
- Kiểm eyeline, sightline, hướng prop/màn hình và động cơ hành động.
- Người xem độc lập phải mô tả được điều gì xảy ra và vì sao.

## Q4 — voice, audio, captions
- Vibi-first; kiểm provider/model/voice ID, quyền, credit, phát âm, speaker mapping và timing từ audio thật.
- Không thay take/thoại khóa; audition retake.
- Dialogue, narration, SFX, Foley, music có cue riêng; không che lời hoặc punchline.
- SFX/music có quyền và provenance; Foley khớp vật liệu, hành động, contact.
- Caption khớp script/audio, đủ dấu, đúng cụm nghĩa/timing, không che evidence, đọc được trên điện thoại.
- Nghe encode cuối; đo loudness/true peak. Nếu không nghe được, UNKNOWN.

## Q5 — camera, transitions, polish
- Camera phục vụ reveal/evidence, có easing và điểm dừng hợp lý.
- Transition phải hiện hữu và có động cơ kể chuyện; kiểm frame quanh join. Không để wipe/crop/letterbox bất ngờ trông như lỗi render.
- Micro-animation/FX có động cơ; giữ khoảng lặng.
- So look cùng shot; không biến số đo aggregate thành preset cứng.

## Q6 — export và bàn giao
- Kiểm resolution, aspect ratio, fps, duration, streams, full decode và frame đầu/cuối.
- Xem output tốc độ thật; kiểm shot start/mid/end, joins và continuity; nghe audio nếu có.
- Đối chiếu style regressions; acceptance checklist riêng nằm trong workspace riêng tư.
- Bàn giao source, output, manifest, revision, log, evidence và mục chưa kiểm.
- Technical PASS khác user aesthetic approval.

QA report ghi PASS / FAIL / NOT RUN / UNKNOWN cùng evidence. Không tuyên bố kiểm tra nếu chưa thực hiện.
