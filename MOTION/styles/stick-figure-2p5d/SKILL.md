---
name: animated-shorts-kit
description: Primary production entry point for Ricks Clips-inspired Vietnamese 2.5D shorts (stick-figure-2p5d), using the supplied Animated Shorts Kit v4 as the required production engine and workflow.
---

# Animated Shorts Kit v4 — nguồn sản xuất chính cho Ricks Clips
**User-confirmed 2026-12-12.** Thay thế hoàn toàn playbook Motion 2.5D cũ. Không tích hợp chọn lọc vào renderer cũ, không lấy skill cũ làm nền, không tự viết một engine khác rồi gọi là Animated Shorts Kit. Chỉ áp dụng khi style ID là `stick-figure-2p5d`. Hai style Ricks Clips và Roblox vẫn độc lập.

## 1. Nguồn bắt buộc và cài đặt
Gói chính xác: `animated-shorts-kit.zip`, Animated Shorts Kit v4 — Vietnamese-ready edition.
SHA-256: `b3c7c70d61239300eed1af29128198a535cd080bbb0d686879c3215ec3ebea4e`.
Gói đã được kiểm CRC (128 mục, không lỗi). Bản đầy đủ nằm trong ZIP người dùng cung cấp; không công bố mã nguồn/asset bên thứ ba chưa xác minh quyền phân phối trên repo public. Tài liệu này là entry point, không thay thế nội dung đầy đủ của kit.

Agent phải:
1. Đọc AGENTS, INDEX, LEARNING_PROTOCOL, các quy định global và PROFILE/QA mới, REGRESSIONS, SOURCES của style ở revision main mới nhất. Lịch sử lỗi là dữ liệu kiểm tra, không phải playbook thiết kế cũ.
2. Tìm đúng ZIP hoặc bản giải nén đã được xác minh trong workspace riêng. Giải nén vào thư mục riêng cho kit (không chép đè engine cũ); đọc nguyên văn `animated-shorts-kit/SKILL.md` và các reference được định tuyến bên dưới. Kiểm version/hash, đường dẫn và quyền sử dụng. Nếu thiếu gói thật, báo BLOCKED_KIT_MISSING; không tự dùng renderer Motion cũ hoặc thay thế bằng mô phỏng. Chỉ dùng engine khác nếu người dùng yêu cầu rõ.
3. Dùng `code/` của kit làm project base. Node.js LTS, ffmpeg, Python 3; kiểm môi trường, xem package.json rồi cài dependencies. Dùng `01_example` làm proof Ricks Clips hoặc `_template` cho video mới; không dùng các ví dụ Roblox. Giữ engine và episode tách rời, không fork engine trong mỗi video.

## 2. Router tài liệu gốc (đọc trước khi thực hiện)
| Phạm vi | Đường dẫn tương đối từ kit |
|---|---|
| Quy trình | references/01_WORKFLOW.md |
| Story | references/02_STORY_FORMULA.md |
| Camera | references/03_CAMERA_GRAMMAR.md |
| Nhân vật | references/04_SHAPE_GUIDE.md; library/ricks-clips/characters/ |
| Môi trường | library/ricks-clips/environments/ |
| Ánh sáng | references/07_BASIC_LIGHT.md; references/08_PREMIUM_LIGHT.md |
| Đội agent | references/05_AGENT_TEAM.md (phân quyền thực tế theo MOTION/AGENT_ROLES.md) |
| QA | references/06_CHECKS.md (chỉ áp dụng phần chung và Ricks Clips, không ép story Roblox) |
| Tiếng Việt | references/roblox/R8_VIETNAMESE_LOCALIZATION.md (chỉ phần ngôn ngữ dùng chung) |
| Engine | code/CODE_README.md; code/src/engine/ENGINE.md |

## 3. Production workflow theo kit
- Chốt brief, aspect ratio, mục đích, audience, ngôn ngữ và bối cảnh. Không bắt buộc Việt Nam hóa bối cảnh vì VO tiếng Việt.
- Story trước kit: hook nghịch lý một câu, hành động/bằng chứng nhìn thấy, tăng tiến và giải thích, payoff/twist/callback. Nghiên cứu và kiểm chứng fact. Dùng 3–5 reference hoặc 10–20 frame tương đương khi cần; không sao chép chuỗi shot, nhân vật, media hay soundtrack. Chỉ số đo tiếng Anh không ép lên tiếng Việt.
- Trình script + hình ảnh dự kiến theo beat để duyệt; nếu user đã cho phép làm full thì không lặp câu hỏi hoặc gate duyệt không cần thiết. Shot plan gồm subject, framing, move, hành động, cue, why, transition, continuity, cast, set, light, props, audio.
- Vibi-first theo VOICE_POLICY: khóa voice ID, pronunciation và chi phí; không tự đổi provider. Align final processed VO với Whisper tiếng Việt. Chạy timeline.py với `vi`, rà unmatched/ambiguous tokens và shot markers; sửa caption theo cụm nghĩa, giữ chữ duyệt.
- Episode dùng timeline.ts, stage.ts, takes.ts, set.tsx, look.ts, solids.ts, VERSION, ENGINE, tsconfig.json. Phát triển rig/camera/look/kits/checkers trong engine; chỉ sửa shared engine khi cần, bump version và kiểm các video đang mở. Không ép story vào bộ set có sẵn.
- Dựng proof khoảng 10 giây đầu với camera, acting, ánh sáng và vật thể cơ chế. So sánh Lite/Full ở cùng moment; chạy gates và xem proof ở tốc độ thật. Chờ duyệt nếu chưa được phép mở rộng. Bản full version riêng, không ghi đè.
- Kiểm toàn bộ output theo QA mới, lưu evidence; kỹ thuật đạt không đồng nghĩa thẩm mỹ duyệt.

## 4. Lệnh tham khảo cho Windows PowerShell
Từ thư mục `code/`, sau khi xác minh dependency:
```powershell
npm install
$env:VIDEO="01_example"
npm run gates
npm run preview
```
Đặt VIDEO đúng episode thực tế. Các lệnh render full và Lite/Full: đọc package.json, remotion.config.ts, render.command và CODE_README trước khi chạy; render.command là shell script, không mặc định chạy trực tiếp trên Windows.
Timing: `python src/engine/tools/timeline.py script.txt words.json public/<id>/voice.wav src/videos/<id>/timeline.ts vi`.
Không dùng audio mẫu làm audio xuất bản. Không khẳng định lệnh đã chạy hoặc render thành công nếu chỉ đọc tài liệu.

## 5. Thứ tự ưu tiên
Yêu cầu hiện tại/asset đã khóa + global policy (Vibi, quyền asset, bảo mật, phân công) → bản SKILL.md và references thật của kit Ricks Clips → PROFILE/QA mới → REGRESSIONS chỉ để phát hiện lỗi. Các tài liệu Motion 2.5D trước 2026-12-12 và bản adoption chọn lọc đã superseded; chỉ dùng để truy vết lịch sử. Không mặc định kéo quy tắc thẩm mỹ cũ trở lại.
