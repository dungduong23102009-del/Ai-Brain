# Provenance
Nguồn nội bộ đã đọc ngày 09/12/2026: Motion Explainer SKILL.md v2.0.0 (07/12), MOTION_2P5D_PRODUCTION.md, MOTION_2P5D_QA.md, cases/001-steel-ships/feedback.md trên máy dự án. Ngữ cảnh chat 06–08/12: audio/camera polish, V5 nhanh hơn 60s, prop camera/group photo, script fidelity. Không có toàn văn mọi chat; cần bổ sung bằng chứng khi truy cập được.
Skill ghi nghiên cứu 10 reference mới (5 Nguyen Van Ke, 5 RicksClips), 23,924 frame được trích chứ không phải xem thủ công toàn bộ; 3 tutorial Mr omi OtbLL6OBNE4, ReachMora kDcxEIDC5NA, Crom OHOZY7CejfI; Higgsfield pipeline V2; Beerwerd checker https://github.com/Beerwerd/ricks-clips-checker và mromidev https://github.com/mromidev/claude-animated-shorts. Các nguồn này được ghi lại theo skill nội bộ, chưa xác minh lại trực tiếp trong lượt tạo repo. Tôn trọng license, không sao chép media.
V4 audit theo skill: 10/24 numerical checks trong sample range, 8/21 measured patterns, không phải tỷ lệ similarity. Mean luma 191 vs sample 60–129, sat .14 vs .31–.57, loudness -19.1 LUFS vs -15.6 đến -14.0. Không dùng range làm luật cứng; so cùng loại shot. Checker 24fps, production 30fps; English ASR không phù hợp tiếng Việt. Không coi kết quả đo là duyệt thẩm mỹ.


## Episode reference added 2026-12-10
- Ricks Clips, “This Shape Saved Roller Coasters” (1:04): https://www.youtube.com/watch?v=QlDPMzGmYac. Use as a high-level STEM storytelling/physical-demonstration reference: make a physical principle visible before explaining it, and let the model reveal the geometry. Do not copy its shots, characters, models, dialogue, assets, audio or edit sequence.


## Full-film renovation research added 2026-12-10
### Selected video references
The following six were selected as transferable references, not templates to copy. Five Ricks Clips items have local MP4/frame and/or script-analysis material in the project's private reference workspace; the sixth is a complementary geometry/character-animation reference whose full frame-by-frame analysis was not performed in this session.
- Ricks Clips, “Why Perfect Railroads Don't Work” (65 s): https://www.youtube.com/watch?v=7xS87iActkU — use terrain depth, camera following the physical mechanism, warm interior lighting and close-up evidence inserts.
- Ricks Clips, “This Shape Saved Roller Coasters” (63 s): https://www.youtube.com/watch?v=QlDPMzGmYac — use physical demonstration before explanation, a clear wide-to-close camera path and a visible geometry payoff.
- Ricks Clips, “Why the Second Draw Always Wins” (56 s): https://www.youtube.com/watch?v=LC8hYwUZ-kU — use a paradoxical opening, delayed explanation and a strong narrative payoff; adapt pacing for a longer Vietnamese ensemble film.
- Ricks Clips, “Why Sailors Carried Storm Oil” (65 s): https://www.youtube.com/watch?v=Mz72MuPgnGY — use warm/cool environmental contrast, material texture and effects that communicate physical action.
- Ricks Clips, “Your Brain's Secret Idea Zone” (39 s): https://www.youtube.com/watch?v=PL-Yro2meY4 — use focused light, controlled overlays and a clear visual hierarchy for abstract concepts.
- Alan Becker, “Animation vs. Geometry” (9:02): https://www.youtube.com/watch?v=VEJWE6cpqw0 — complementary reference for character-driven interaction with geometric concepts, not for the 2.5D environment style.

TubeAlfred supplied current titles, channel and duration metadata for these six. Its transcript field was empty for these videos; detailed Ricks script/visual observations therefore rely on the existing private local dataset and its reports, not on a claimed new full transcript review. Do not infer retention or causation from view counts. Do not copy scripts, characters, shot sequences, models, music or assets.

### Open-source skills and technical references read
- mromidev/claude-animated-shorts: https://github.com/mromidev/claude-animated-shorts — read the root skill and STYLE_BIBLE; adapt the story-beat, 2D-card/3D-world, camera and lighting concepts. Its short vertical format, English-only/no-caption defaults do not override the user's horizontal Vietnamese brief. Reference media is for private study; do not copy.
- OpenMontage: https://github.com/OpenMontageInc/OpenMontage — inspected repository overview and production-skill structure; use only the relevant script/scene-plan/math-animation workflow. Repository is AGPL-3.0; do not import code without license review.
- HyperFrames: https://github.com/heygen-com/hyperframes — inspected repository overview; use its agentic video workflow and HTML-to-video production concepts only where they fit the existing project. Repository is Apache-2.0.
- iart-ai/motion-skills: https://github.com/iart-ai/motion-skills — inspected repository overview; relevant packs are explainer-video, isometric-animation and diagram-animation. Repository is MIT.
- video-talkcraft: https://github.com/Vincentwei1021/video-talkcraft — read the skill and README; adopt voice-first SHOTBOOK planning, word-level timing, semantic beats, anti-slideshow camera and staged QA. License is PolyForm Noncommercial 1.0.0; review terms before copying code.
- Three.js materials and lighting: https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/web-engines/threejs-materials-lighting/SKILL.md — use PBR materials, hemisphere fill plus directional key, fitted PCF shadow camera, sRGB color textures and one deliberate tone-mapping/output owner.
- Three.js ambient contact shading: https://github.com/linegel/threejs-complete-set-of-skill/blob/main/skills/threejs-ambient-contact-shading/SKILL.md — treat AO as indirect-light visibility only; do not multiply direct light, emission or UI; omit expensive screen AO if its edge/cost gates fail; avoid black halos.

These sources were read as references on 2026-12-10. No third-party code or media was copied into the project in this research pass. User-specific caption, voice, aspect-ratio, pacing and duration requirements take precedence over external skill defaults.

## Final audiovisual research — editor tutorials (2026-12-10)
- [Jacob Nordin — Sound Design for Cinematic Filmmaking](https://www.youtube.com/watch?v=I66_LmOTlSk), transcript and chapter markers inspected: keep dialogue dominant, layer environmental tone and synchronized props separately, use sound bridges and quiet moments to shape transitions.
- [Nick Lov — How to layer sound design, foley, and ambience](https://www.youtube.com/watch?v=7oaxMU0Dukk) and [Foley Artists](https://www.youtube.com/watch?v=U_tqB4IZvMk), transcripts inspected: audition individual layers and their combined effect, and perform contact sounds against picture with a clear sync point.
- [Ben Marriott — This Animation Technique Works Every Time](https://www.youtube.com/watch?v=ythBGTLjot8), transcript inspected: connect shots through a shared shape, composition or direction of travel. Reserve pronounced moves for useful connections.
- [Film Riot — 5 Overlooked Tips for VFX](https://www.youtube.com/watch?v=y3Kt1XfUHAo), transcript inspected: visible illumination and material or actor reaction help an effect belong to its shot. Adapt this to small contact shadows, local reflections and consistent occlusion in stylized 2.5D.

## Animated Shorts Kit Vietnamese Edition v4 (2026-12-11)
User supplied the adapted package and a 2.5D pilot described as produced independently with Antigravity and this skill. Source scope: outer README, optimization report and Vietnamese master prompt; inner SKILL/engine documentation, workflow, story/camera/shape/lighting/agent/check guides, timeline.py and synthetic test. Kit contains separate Rick Clips and Roblox branches; prior Roblox source record remains independent. Outer package SHA-256: e4fa5bd8151fbce044f5860a5f0d42f2a6ce0e1e58a4ac427606efe8bd918b4a. Package CRC passed; fixture rerun passed. Sample inspected at 26 still timestamps, full media decode passed; no audio listening, continuous viewing, source code of sample, factual verification or aesthetic approval. Reference measurements in kit are author-reported, not independently replicated. See KIT_V4_ADOPTION.md. No third-party source/assets or private video/script reproduced here; original package is a local/user-held dependency, rights and installation environment must be checked before reuse or distribution.


## 2026-12-12 — Primary kit replacement
User-supplied animated-shorts-kit.zip (v4 Vietnamese-ready), SHA-256 b3c7c70d61239300eed1af29128198a535cd080bbb0d686879c3215ec3ebea4e; 128 archive entries, CRC test passed. Read SKILL.md, common workflow/story/camera/shape/check/light references, CODE_README, ENGINE and Ricks Clips character/environment banks. Source metrics remain descriptive. No license file located in archive; do not redistribute bundled code or media via public Ai-Brain. Use original package in private workspace. This replaces old playbook, not prior regression history; actual engine installation/runtime and renders not verified.
