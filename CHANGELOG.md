# Changelog

## 2026-12-16 — Character identity and silhouette QA
- Bổ sung guardrails cho silhouette, head-to-torso balance, face grammar, headwear anchoring và lineup proof; tăng cường ST-001. Nguyên nhân của từng sản phẩm vẫn cần source-project evidence; style fidelity không được PASS chỉ bằng unit tests.
- Làm rõ canonical spec phải versioned và đồng bộ `SK/SHAPES/LOOKS/EXPR`; biểu cảm neutral phải tiết chế, blush opt-in, headwear gắn rig; không mô tả ratio nội bộ như số đo kênh nếu thiếu frame/timecode và báo cáo tái lập.

## 2026-12-16 — Purposeful staging variety
- Strengthen ST-026 and QA: map narrative beats to distinct meaningful environments, motivated background action and rendered evidence; no arbitrary location quotas. Production validation remains open.

## 2026-12-15 — Contact and state-change continuity QA
- Mở rộng kiểm tra actor–actor contact, tư thế ngồi/điểm tựa, và hậu quả nhìn/nghe của thao tác đổi trạng thái môi trường.
- Bổ sung ST-035; siết kiểm định transition để tránh crop/wipe gây cảm giác lỗi render.

## 2026-12-15 — 2.5D depth-integrity QA
- Bổ sung ST-034 và tiêu chí QA phân biệt character card 2D với môi trường/đạo cụ 3D toon thực; yêu cầu kiểm parallax, occlusion, perspective và contact shadows. Đây là quy tắc phòng ngừa tổng quát, không phải kết luận nguyên nhân của một episode.

## 2026-12-15 — Script clarity and comedy QA
- Strengthen ST-005/ST-033: concrete causal explanation, cold-read before voice, motivated comic interaction and callback. Root cause and production efficacy not yet verified.

## 2026-12-14 — Agent model and knowledge-scope redesign
- Hai producer độc lập A–Z: Codex hoặc Antigravity. ChatGPT Web giữ research, script, prompt, điều phối và review.
- Một producer owner/video; A/B độc lập chỉ khi được yêu cầu.
- Cấm ghi lỗi, feedback, nhân vật, thoại, timecode, cảnh, asset hoặc nhật ký riêng từng video vào Ai-Brain public.
- Tổng quát hóa QA và regression 2.5D; acceptance criteria theo video ở workspace riêng.
- Tham khảo OpenAI Skills, portable-agent-skills, agents-video-editing-skills, open-video-brain và Remotion Agent Factory.
- Chưa benchmark A/B; chưa tuyên bố chất lượng render cải thiện.

## 2026-12-13 — Public skills and onboarding
- Thêm Motion Shorts, Motion Brief, quickstart song ngữ, storyboard mẫu, timeline validator và CI.
- MIT chỉ áp dụng cho nội dung gốc có quyền cấp phép; quyền bên thứ ba tách riêng.

## 2026-12-12 — Ricks Clips 2.5D engine
- Chỉ định Animated Shorts Kit v4 Vietnamese-ready làm engine/workflow chính cho style stick-figure-2p5d.
- Giữ các style khác độc lập; không fallback renderer ngầm.

## 2026-12-11 — Global policies
- Xác lập thư viện đa phong cách, style selection, Vibi-first, quy chuẩn file/project và bảo mật.

## 2026-12-09 — Initial knowledge base
- Khởi tạo giao thức agent, hồ sơ 2.5D, QA và regression taxonomy.

Changelog public chỉ ghi thay đổi kiến trúc, policy, skill, validator và bài học khái quát hóa. Không ghi nhật ký từng video. Git history cũ có thể còn nội dung trước policy; không rewrite nếu chưa được yêu cầu.
