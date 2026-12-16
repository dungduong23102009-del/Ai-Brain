# Style regressions — Ricks Clips 2.5D

Chỉ lưu lỗi có thể tái diễn giữa nhiều video. Không lưu nhật ký từng video, kể cả ẩn danh.

| ID | Nhóm lỗi | Phòng ngừa | Test | Severity |
|---|---|---|---|---|
| ST-001 | Nhận diện nhân vật không ổn định hoặc lệch ngôn ngữ tạo hình | Một canonical spec theo từng kit revision thống nhất giữa profile/shape guide/code; khóa silhouette, head-to-torso balance, jaw, eye/mouth grammar, line weight, limb taper, hair và headwear; không chỉ đổi màu để phân biệt; neutral/working face phải tiết chế, wide eyes/O-mouth/teeth và blush chỉ dùng khi có chủ đích; headwear phải bám anchor và kích thước đầu đã biến dạng theo SHAPES | Render lineup neutral + peak ở front/3/4/side/full-body; kiểm tỷ lệ, silhouette, mắt/miệng, blush, kích thước/góc mũ, điểm nối rig; kiểm Lite/Full parity và frame production; so với ít nhất 3 reference frame thật có timestamp khi có. Thiếu render/reference thật = NOT TESTED | P1 |

- User feedback 2026-12-16: character appearance has repeatedly drifted from the intended 2.5D reference style. Current evidence identifies conflicting shape specifications and missing production validation as contributing risks; whether a particular producer bypassed the canonical rig remains unverified. Keep root cause OPEN until source-project inspection and lineup regression test.

| ST-002 | Diễn xuất cứng/khựng, thiếu trọng lượng | Anticipation, action, follow-through, settle | Native-frame strip và playback | P1 |
| ST-003 | Camera/framing thiếu chủ đích | Camera theo evidence, giữ headroom/sightline | Kiểm trước/trong/sau move/cut | P1 |
| ST-004 | Ánh sáng/bóng phẳng | Key/fill, cast/contact shadow, vật liệu rõ | Look A/B cùng shot | P1 |
| ST-005 | Hook/cơ chế/payoff khó hiểu; kịch bản giải thích chưa truyền tải được thông tin | Hook từ tình huống thực tế; biểu diễn kết quả trước rồi nối nguyên nhân → cơ chế → kết quả bằng hành động cụ thể; mỗi thuật ngữ mới có giải nghĩa ngay; tránh ẩn dụ thay thế cơ chế | Cold-read trước TTS: người đọc trả lời được hiện tượng, cơ chế và lý do payoff chỉ từ script; fact-to-shot và mute animatic | P0 |
| ST-006 | Chất lỏng/vật liệu thiếu tính chất | Drag, splash, ripple, opacity, weight hợp lý | Frame test quanh contact | P1 |
| ST-007 | Biến dạng không liên tục | Duy trì state/mesh/prop và contact | Native-frame continuity | P1 |
| ST-008 | Thoại/voice lệch script khóa | Lock cue/speaker/text/take | Script-to-export audit | P0 |
| ST-009 | Occlusion/cutaway sai logic | Waterline/layer/receiver đúng hình học | Wide/close/cross-section | P1 |
| ST-010 | Quỹ đạo/vật lý thiếu nguyên nhân | Gravity, inertia, collision, reaction | Native-frame contact test | P1 |
| ST-011 | Caption khó đọc | Font đủ dấu, safe zone, tương phản | Kiểm trên điện thoại | P1 |
| ST-012 | Bối cảnh/evidence khó đọc | Set có chiều sâu, không che evidence | Wide/close, mute test | P1 |
| ST-013 | Foley/SFX không khớp | Âm theo vật liệu, onset, cường độ | Nghe sync với hình | P1 |
| ST-014 | Mix lấn thoại/mất khoảng lặng | Voice priority, ducking, peak/loudness | Nghe encode cuối, đo | P1 |
| ST-015 | Thiếu polish hoặc FX tùy tiện | Micro-animation/FX có động cơ | Playback tốc độ thật | P2 |
| ST-016 | Script sửa không vào output | Cue-level diff, single source of truth | So script/timeline/audio/caption | P0 |
| ST-017 | Prop/actor lifetime sai | Quản lý state/visibility/continuity | Theo dõi qua cảnh/cut | P1 |
| ST-018 | Scale/eyeline sai | Camera và staging theo tỷ lệ | Proof wide/close | P1 |
| ST-019 | Event SFX/visual lệch sync | Trigger chung event/timeline | Frame/audio sync | P2 |
| ST-020 | Transition chỉ khai báo hoặc gây cảm giác lỗi crop/render | Xác minh transition thực sự hiện hữu, có động cơ và không tạo band/crop bất ngờ | Inspect frames quanh join ở native fps và playback tốc độ thật | P1 |
| ST-021 | Màu/vật liệu/contrast thiếu kiểm soát | So cùng loại shot | Look A/B cùng framing | P1 |
| ST-022 | Hình học/đạo cụ sai cơ chế | Kiểm pivot, axle, receiver, scale | Scene + frame test | P1 |
| ST-023 | QA sai ngôn ngữ/fps/timebase | Alignment đúng ngôn ngữ/native fps | Cue/frame-index audit | P0 |
| ST-024 | Claim thiếu visual proof | Mỗi claim có evidence | Fact-to-shot audit | P0 |
| ST-025 | Nhân vật/đạo cụ hoặc tương tác actor–actor dính/xuyên/thiếu điểm tựa | Grip/contact/release/occlusion/support rõ; xác định khoảng hở khi gesture gần mặt; pelvis-seat-backrest-foot support đúng | Native-frame + silhouette review; kiểm chuỗi frame quanh tiếp xúc và pose ngồi | P1 |
| ST-026 | Staging/bối cảnh lặp, thiếu mục đích, thiếu diễn xuất và sức sống | Phân beat theo thay đổi địa điểm/trạng thái/nhân vật; mỗi set có chức năng kể chuyện, vật thể bằng chứng, hành động nền có động cơ; không đổi góc máy rồi tính là set mới, không thêm set chỉ để đạt quota | Shotbook-to-render audit: đối chiếu map set–beat–evidence, contact sheet và playback; phát hiện set tái sử dụng vô cớ, shot lặp thông tin và nền tĩnh thiếu phản ứng; mute test phải đọc được tiến trình | P1 |
| ST-027 | Render backend không ổn định | Preflight môi trường thực | Real-scene smoke render | P1 |
| ST-028 | Provider/voice mapping sai | Manifest provider/model/voice/take | Voice provenance audit | P0 |
| ST-029 | Hình/âm thanh lệch sync | Một timeline và cue validation | Sync check encode cuối | P1 |
| ST-030 | Dùng sai engine/trộn renderer | Xác minh engine/version; không fallback | Source/runtime provenance | P0 |
| ST-031 | Thumbnail lệch identity video | Dùng frame thật làm reference | Side-by-side audit | P1 |
| ST-032 | Dữ kiện/nhãn thời gian sai | Fact-check, rõ đơn vị/lịch, nguồn | Claim-to-source audit | P0 |
| ST-033 | Comedy engine/payoff yếu | Tương tác có động cơ, setup → escalation → causal turn → callback; mỗi gag phải thay đổi tình huống hoặc minh họa dữ kiện, không lấn giải thích | Cold-read và mute animatic; xác định setup/payoff và kiểm khoảng nghỉ cho reaction, không đánh đồng nhiều SFX với hài hước | P1 |
| ST-034 | Thế giới 2.5D bị giản lược thành nền 2D phẳng | Giữ phân vai rõ: character card có thể phẳng 2D, nhưng set và props chủ đạo phải là hình học 3D toon; bố trí foreground/midground/background, occlusion, ánh sáng và bóng có tương tác thực | Render camera truck/arc ngắn; xác minh parallax, perspective, occlusion, cast/contact shadows và sự hòa nhập của nhân vật vào set; graphic insert phẳng phải là ngoại lệ có chủ đích | P1 |
| ST-035 | Hành động đổi trạng thái không có hậu quả hình/âm nhất quán | Mọi thao tác công tắc, nút bấm hoặc thiết bị phải có action cue, feedback và state change nhìn/nghe được; quản lý tất cả nguồn sáng/thiết bị liên quan qua cut | So sánh trước/sau thao tác; kiểm vị trí công tắc, emission của practical lights, mức chiếu sáng môi trường, âm click và continuity ở các góc máy | P1 |

Các ID là taxonomy phòng ngừa, không phải trạng thái sửa của video. Bằng chứng từng sản phẩm nằm trong QA report riêng tư.

- Phản hồi người dùng 2026-12-15 (phạm vi tái sử dụng): chất lượng kịch bản giải thích chưa nhất quán; tăng trọng tâm ST-005/ST-033. Nguyên nhân gốc chưa được xác định; cần kiểm chứng trên script và animatic thực tế. Không đóng regression chỉ vì đã cập nhật quy tắc.

- Phản hồi tái phạm ST-026 (2026-12-16, user-reported, khái quát): bối cảnh và staging lặp lại qua nhiều sản phẩm; yêu cầu đa dạng không gian theo diễn biến và tăng sức sống. Nguyên nhân gốc chưa xác định; kiểm thử production còn OPEN.
