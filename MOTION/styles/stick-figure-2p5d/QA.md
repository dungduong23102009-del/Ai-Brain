# QA — Animated Shorts Kit v4 / Ricks Clips
User-confirmed 2026-12-12: thay QA cũ; áp dụng checks từ kit thật, không coi kiểm tra Motion cũ là quy trình chính. Đọc `references/06_CHECKS.md`, ENGINE.md và PROFILE/SKILL mới; không áp các điều kiện story chỉ dành Roblox.

## Q0 — kit, brief, source
- Xác minh đúng ZIP/hash hoặc workspace có provenance, engine version và style; đọc source documents, kiểm quyền asset. Thiếu kit → BLOCKED_KIT_MISSING. Không ghi đè engine hoặc video cũ.
- Script/shotbook có cue, why, evidence, continuity; kiểm fact/đơn vị, yêu cầu đã khóa, Vibi và chi phí.

## Q1 — native kit gates
Chạy từ `code/` với VIDEO là ID thật: `npm run gates` (PowerShell: `$env:VIDEO="<id>"`). Hoặc lệnh gốc trong references/06_CHECKS.md:
```bash
VIDEO=<video_id> npx tsx --tsconfig src/videos/<video_id>/tsconfig.json src/engine/check/gates.ts
```
Hard gates: LOGIC (collision), FLOOR (floor contact), CAMIN (camera inside geometry), CAMFACE (camera sát mặt), CROP (đầu/mặt bị cắt), OCCL (chủ thể che liên tục >=5 frame), FGBLOCK (foreground che subject). Warnings: EDGE/OFFC/SIZE/HANDS/FEET/HEADROOM/CAPT/SIGN theo engine.
- Không render nếu hard gate fail trừ waiver người dùng duyệt, nêu lý do và phạm vi trong solids.ts. Không tạo waiver chỉ để báo PASS.
- Liệt kê actor/prop/collision geometry thật có trong checker và phần bỏ sót. Custom geometry/actor không nằm trong stage cần kiểm manual. Green report không chứng minh mọi tương tác đúng.

## Q2 — proof hình ảnh và chuyển động (~10 s)
- Hook frame 0, evidence chính đọc được khi mute, mỗi beat có hình ảnh tương ứng. Không ép Roblox lore vào explainer.
- Turnaround/scale/pose, mặt/gaze/biểu cảm, tay không méo/xuyên/dính vật, foot plant, không trượt; lifetime/state của mọi actor/prop hợp lý. Anticipation → action → follow-through → settle. Kiểm frame liên tiếp ở native fps quanh contact, entrance/exit, cut, camera move; physics phù hợp cơ chế và tỷ lệ. Không chỉ contact sheet.
- A/B Lite và Full cùng shot; so reference cùng loại frame/head size; xem cast shadows toàn set, mirrored face shading, crowd AO/purple half-face, highlight roll-off, màu vật liệu, sign, sunset riêng. Không sao chép asset tham chiếu. Camera phục vụ câu chuyện, framing/occlusion đúng.
- Xem proof tốc độ thật, ghi evidence và duyệt trước mở rộng nếu chưa được phép full.

## Q3 — ngôn ngữ, voice, audio

- Nếu có tiếng cười, chọn SFX đúng vai, âm sắc và ngữ cảnh; phân biệt solo/nhóm khi phù hợp. Dùng kho dự án nếu được yêu cầu; không tải hoặc synthesize thay thế trái brief. Tiếng cười không thay thoại.
- Maintain a laugh cue sheet with asset filename/path, source/provenance, duration, trim, gain, pan and cue in/out. Time laughs after the triggering action, stagger individual reactions before group laughter, avoid obvious repeated loops, duck music, preserve dialogue intelligibility and punchline silence; audition isolated assets and final encoded mix at real speed.
- Vibi provenance và voice mapping; không đổi thoại/speaker đã khóa. Final processed voice + Whisper language vi; timeline.py vi chỉ là draft. Kiểm từng unmatched/ambiguous token, repeated words, shot markers, số, đơn vị, acronym/code-switch, âm tiết có dấu; caption đúng script duyệt, theo cụm nghĩa và đúng timestamp. Font đầy đủ glyph và đọc được ở cỡ cuối. Retake cập nhật timeline/caption/lip sync.
- Nghe mẫu và final mix; SFX đúng vật liệu và onset hành động, không chói/lấn voice; nhạc có quyền. Đo loudness và true peak trên encode cuối, báo số thực, không áp gain cũ tự động.

- For approved phonetic overrides, separate display text from TTS text and audition the actual pronunciation in context; retain normal spelling in captions unless instructed otherwise. Verify every required speaking character has an intelligible dialogue cue in the encoded mix (laughter is not dialogue). Check source take, track routing, masking, speaker attribution, lip sync and captions. For requested voice/music replacements, verify distinct asset/voice IDs, audition and license/credit evidence; do not mark the revision fixed from metadata alone.

## Q4 — full export
- Run gates cho revision cuối; test mọi shot start/mid/end, join, frame cuối, black/freeze ngoài ý muốn, continuity, actor/prop. Kiểm ffprobe duration/fps/resolution/aspect/audio-video streams và full decode. Xem toàn bộ ở tốc độ thật, nghe mix nếu có thể; nếu chưa ghi unknown. Contact sheet hoặc decode không đồng nghĩa đã xem/nghe.
- So từng regression ST-001–033 có liên quan; yêu cầu riêng video chỉ lấy từ brief/QA riêng; danh mục lỗi không phải preset thẩm mỹ. Kiểm ST-030: engine thực tế là kit, không fallback hoặc blend renderer cũ ngoài yêu cầu. Ghi ID, revision, scene/frame, expected/actual, pass/fail/NA/unknown, evidence, blocker; giữ version trước.
- Technical pass và user aesthetic approval là hai trạng thái riêng. Không chứng nhận final nếu còn blocker/P0; báo mọi lỗi chưa xử lý.

Checklist là tiêu chí kiểm, không phải bằng chứng đã chạy. Ghi bằng chứng của từng video trong workspace riêng.


## Q5 — thumbnail continuity (Ricks Clips)
- Thumbnail phải được tạo từ frame/keyframe thực của chính video đang đăng, hoặc dùng frame đó làm image reference bắt buộc. Không tạo poster lịch sử/AI cinematic độc lập rồi gọi là đồng bộ style.
- Giữ identity của character card 2D, outline, silhouette/tỉ lệ, costume/props, low-poly 3D toon set, hero object, palette, ánh sáng, vật liệu và perspective. Chỉ thay crop/framing/visual emphasis khi không làm sai nội dung. Không thêm nhân vật, đạo cụ, hiệu ứng hoặc bối cảnh không xuất hiện trong video; không biến nhân vật thành realistic 3D.
- Nếu không có frame tham chiếu, ghi REFERENCE_FRAME_MISSING; yêu cầu người dùng cung cấp frame hoặc dùng frame trích xuất từ video khi công cụ truy cập được. Không tự tuyên bố khớp hình ảnh.
- Test: đặt thumbnail cạnh frame gốc; kiểm identity/shape/environment/material/light/palette/hero object; kiểm legibility ở kích thước nhỏ và safe area; xác minh nội dung thumbnail thực sự có trong video. Đánh giá kỹ thuật tách biệt phê duyệt thẩm mỹ của người dùng.

## Q6 — historical-scene addendum (when applicable)
- Fact sheet: verify names, roles, dates and outcomes against authoritative sources. Label Gregorian and lunar dates explicitly; never mix calendar conventions.
- Character identity: use sourced period references for costume, headwear, insignia and silhouette; distinguish factions/ranks without inventing unsupported details. Preserve the selected style's character-card language.
- Geography and scale: use location-specific terrain, waterways and landmarks; represent the documented scale with purposeful formations and background population rather than empty generic scenery or random crowds.
- Physical continuity: every moving vessel/vehicle must have a visible and coherent operator/propulsion cue; props must remain attached to their actors/receivers; no unintended intersections between hulls, terrain and set dressing.
- Mechanism readability: if the explanation depends on a changing natural condition (e.g. water level), show the change against stable landmarks. A narration line alone is not visual proof.
- Outcome and ending: the final visual beat must match the verified historical outcome and resolve the opening question; do not imply an outcome that contradicts the fact sheet.
- Evidence: inspect wide and close shots, native-frame contacts around movement/interaction, captions against the locked script, and the final encoded export. Mark audio/source-engine checks unknown when they were not performed.


## Q7 — comedy engine, climax and payoff

- Khóa seat map/blocking và quan hệ kề cạnh trước storyboard; kiểm continuity qua master/close-up/OTS/camera move. Không đổi vị trí nhân vật chỉ để tạo bố cục thuận tiện.
- Giữ đặc điểm diễn xuất đã khóa trong brief riêng; kiểm tính nhất quán của hành động và âm thanh.
- Với video hài, viết rõ comic engine trong một câu và khóa chuỗi nhân quả: setup → tín hiệu/hiểu lầm → phản ứng bị khai thác → escalation → payoff. Mỗi beat phải làm tình huống thay đổi; không chỉ tăng số lần nhân vật cười, chỉ tay hoặc nhìn nhau.
- Cao trào phải có bằng chứng hình ảnh cho logic của trò đùa. Một cú lật không được dựa vào bố cục/ngón chỉ/hướng nhìn ngẫu nhiên nếu không có setup, động cơ và kết quả dễ đọc. Payoff phải trả lời hook và khiến chi tiết trước đó có ý nghĩa mới.
- Thực hiện cold-read: người đọc không được giải thích trước; hỏi họ điều gì gây ra phản ứng, ai khai thác nó và vì sao kết thúc buồn cười. Thực hiện animatic/mute test cho hành động chính, sau đó xem ở tốc độ thật có thoại và âm thanh để kiểm timing, pause và reaction. Nếu người xem chỉ nhận ra hình ảnh lạ mà không diễn đạt được trò đùa, sửa script/shotbook trước khi render.
- Phân biệt technical QA với thẩm mỹ: chỉ đóng lỗi sau khi có bằng chứng thử kịch bản/animatic và phản hồi người xem; chưa có thử nghiệm thì giữ open.

- Với cảnh có thông tin hạn chế góc nhìn, kiểm ai nhìn thấy và vì sao; insert không thay bằng chứng sightline. Kiểm wide/insert/reaction, identity đạo cụ, grip → transport → contact → release; không teleport hoặc float vô cớ. Hành động phải có bằng chứng hình ảnh, không chỉ lời thoại.


## Q8 — seated-card / sightline audit (khi có cảnh ngồi hoặc thông tin hạn chế góc nhìn)
- A native collision-gate PASS does not certify that a flat 2D character card is convincingly seated in a 3D chair. Inspect the rendered silhouette and depth order manually.
- Do not use a standing torso card positioned over a stool as a seated pose. The seat must support the pelvis/upper thighs, not cut through the abdomen. Show a connected hip → thigh → knee → lower-leg → foot chain, with feet resting on the floor or footrest. Chair back/seat must be layered behind the actor where appropriate; table occlusion must be intentional. If the existing rig cannot achieve this, change to a chair/pose/set arrangement that can.
- Inspect every cast member in the master wide and close shots, plus consecutive native frames during lean, laugh, reach and turn. Reject detached shoes, missing thighs, seat-through-torso, hovering pelvis, rigid torso glued to seat, and repeated identical sitting poses.
- Với thông tin riêng tư trong câu chuyện, bố trí góc nhìn, hướng màn hình và occlusion để chỉ nhân vật có quyền nhìn theo kịch bản thấy được; dùng POV/insert có động cơ, kiểm sightline ở master và reaction.
- Đối chiếu payoff với premise đã khóa; không thay cú lật bằng phản ứng chung chung nếu không có lý do và phê duyệt phù hợp.
