# Changelog
## 2026-12-09 — v1.0.0
Khởi tạo giao thức dùng chung, hướng dẫn ChatGPT Project, profile 2.5D, 24 lỗi phòng hồi quy và QA, nguồn nội bộ đã đọc, mẫu mở rộng. Chưa có kiểm thử video mới; đây là khởi tạo tri thức, không phải sửa video. Repo public nên chỉ lưu kiến thức đã ẩn danh.

## 2026-12-09 — micro-animation / sound design
Bổ sung phản hồi user-confirmed vào ST-015: action-driven Foley, nhịp hài, tiết chế hiệu ứng và kiểm thử playback. Trạng thái open, chưa chứng nhận chất lượng mix hoặc video cuối.

## 2026-12-09 — dialogue fidelity and camera setup recurrence
Ghi nhận ST-016, ST-002/017/018 tái phạm: thay đổi thoại chưa đi vào bản xuất và hành động setup/di chuyển quá gấp. Bổ sung tiêu chí chặn xuất khi take chưa thay, staging setup và kiểm tốc độ thực. Trạng thái open; chưa kiểm thử video sửa.

## 2026-12-09 — technical correction checkpoint
ST-016: xác minh timeline/manifest/audio PCM và bản render sửa một đoạn. ST-002/017/018: proof setup, return, continuity và build bản ghép. Fixed-unverified cho episode; nghe thực, alignment từ, grip/foot plant và full playback còn mở.

## 2026-12-09 — recovered episode feedback and V4 sampled audit
Recovered original user corrections and current request for character-driven humour and lighting. Recorded recurrence ST-001/002/015, ST-004/021, ST-011; added ST-025 prop/layout and ST-026 staging/storytelling. Updated profile and QA. Source video sampled at 31 frames; no continuous playback/listening or repaired render asserted. All new checks open. Public entries anonymized.

## 2026-12-09 — stop-motion continuity and outdoor reference
User-confirmed recurrence ST-002/015 and ST-021/026: abrupt dance-to-hold and sparse outdoor set. Added pose continuity and layered blue-sky/cloud reference tests. Status open pending rendered verification.

## 2026-12-09 — corrected outdoor hold presentation checkpoint
Source patch, 342 newly rendered frames, preserved full 7332-frame presentation timeline and identical encoded audio; integrated six prior caption-corrected clips. Full decode passed. ST-002/015/021/026 fixed-unverified for episode, pending continuous playback, contact and user aesthetic review.


## 2026-12-10 — V6 acting and outdoor-set recurrence
- User-confirmed recurrence under ST-002/ST-015: the dance-to-still transition in a three-second challenge reads as an unnatural freeze. Prevention now requires an eased settle, foot plant before timing the hold, at least 90 native 30-fps frames held after settling, only subtle breathing/gaze/blink, a delayed partner reaction, and an 8–12-frame release. This timing is episode-specific, not a universal default.
- User-confirmed recurrence under ST-021/ST-026: the outdoor school background is too sparse. Reaffirm the user-provided cyan-to-turquoise sky, irregular layered cumulus, richer school/landscape dressing, foreground/midground/far depth and restrained parallax; do not add sea/water or repeated circular cloud stamps.
- Added a Ricks Clips STEM visualization reference to SOURCES.md. Current Codex candidate passes numerical foot-anchor and determinism checks; rendered playback, shadow/contact, background visual QA and user aesthetic approval remain open.


## 2026-12-10 — V6 integrated render and delivery
- Combined the Codex acting patch with the sky/campus patch authored in the Antigravity workspace via Gemini CLI fallback; Codex reviewed the integration. The Antigravity IDE agent panel itself did not run in this remote session.
- Acting beat: 16-frame eased settle, 90-frame planted hold (3 seconds at 30 fps), 10-frame release; numerical sole-anchor drift 0 and deterministic model check passed.
- EFG scene: 1,039 frames; 342 affected yard frames newly rendered and 697 unchanged frames reused; cue alignment and full decode passed.
- Full 11-segment presentation: 7,332 frames, 244.4 seconds, 30 fps. Native 854x480 SHA-256 0aca16ca651191576d9356e6f80741d26c85ce6a8aaf6fdc63eb1f9f4dfc85d0; 1080p 1920x1080 SHA-256 0795f40e5d2404c2e4011ac7779c2279936fae90d4fc139f50c0cab0447b7e00; both decode checks passed; audio bitstream identical to V4.
- Static proof frames and final contact sheets inspected. Continuous real-time playback/listening and user aesthetic approval remain pending. See style QA and delivery-v6/DELIVERY_QA.json in the production workspace.

## 2026-12-10 — Full-film renovation feedback
Recorded expanded episode scope under existing ST-001/002/004/015/021/025/026 IDs: all-scene environments, distinct cast heights/accessories, situational pair comedy, upward eyeline to taller peer, richer academic staging. Require segment-by-segment coverage and actual render evidence; status open. Previous revision remains backup.

## 2026-12-10 — Render environment recovery
Added ST-027 and backend preflight QA: browser subprocess failure is distinct from physical GPU health. Project-local capture/QA scripts changed from forced SwiftShader to default hardware acceleration; isolated WebGL2 draw/readback, three scene screenshots, academic layout QA, and 17-frame ensemble review passed in direct shell. No system driver or security setting changed. Full-film rendering and agent-sandbox execution still need independent checks.

## 2026-12-10 — V7 direct proof findings
Recorded observed proof failures under existing ST-025 and ST-001/002/015 IDs: formula overlays are visually crossed by background set dressing in academic frames 3020/3350/3500; taller-peer introduction does not visibly communicate the host's upward eyeline and has partial character occlusion at ensemble frames 239/248/264. Source/QA fixes and new proof are pending; no SOURCE_READY or full render authorized.

## 2026-12-10 — V7 eyeline post-patch proof
Fresh neighbor-frame proof confirms improved upward eyeline and full supporting-character visibility at 238–278, but finds the host crosses into the taller peer at frames 299–300. Recorded under existing ST-001/002/015 IDs; status remains open. Further source patch and direct proof required before SOURCE_READY.

## 2026-12-10 — V7 source-level visual proof passed
- ST-025: verified the opaque formula panel on direct WebGL raster at 854×480, 1280×720 and 1920×1080; 30 academic layout samples passed and frames 3020/3350/3500 were visually checked.
- ST-001/002/015: verified Kiệt's upward eyeline toward Huy, Hơn's visibility, and full-card separation across 58 contiguous 30-fps frames 278–335; frames 239/250/264 inspected.
- Twelve cast lineups and 15 motion proof clips across seven modules were reviewed; all clips decode at 30 fps. This is source-level proof only. Full 7,332-frame V7 render, locked-audio identity check, full decode, continuous playback/listening and user aesthetic approval remain pending.


## 2026-12-10 — V8 full-film renovation feedback and research
- Added user-confirmed recurrences under ST-001/002/004/005/011/015/025/026 for character scale, pacing/comedy, lighting, hook clarity, captions, actual 3D product representation, coordinate evidence and distinct environments.
- Added ST-028 for Vibi provider provenance and per-character voice identity; added ST-029 for separating the actual handmade 3D product from its idealized Oxyz model.
- Added a five-pass full-film QA gate covering story/math, cast/acting, environments/camera, audio/captions and the assembled export.
- Read current Ricks Clips references and the named open-source animation/lighting skills; recorded source limits and licensing notes. No third-party code or reference media copied.
- Status of all new V8 findings: open. No new video render, paid voice synthesis or user aesthetic approval is claimed by this knowledge update.


## 2026-12-10 — next full-film revision clarification
Corrected ending ensemble-introduction placement (supersedes prior opening interpretation), V7 baseline preference and selective V8 math reuse; refined caption/no-UI requirements, consistent character height and lead voice direction, multi-angle product reference and coordinate checks. Appended to existing regression IDs and QA. User-confirmed requirements only; no new media or paid synthesis verified. Private names, files, paths and dialogue excluded from this update.


## V7 creative baseline correction
User-confirmed preference for V7 art direction and script; restrict subsequent renovation to targeted environmental, lighting, acting, comic timing, camera, effects and verified corrections. Added recurrence to existing IDs and QA gate. A sampled contact sheet of the delivered V7 was inspected; no continuous playback/listening or new render verified. No private script or asset published.

## 2026-12-10 — V7-based episode visual and caption recurrence
Recorded open recurrences under ST-002/005/011/015/023/025/026/029. Compared seven user image crops with encoded frames and reviewed samples from all 11 matched segments against the V7 baseline. Updated the QA gates for mixed-language word timing, prop function, desk staging, architectural continuity and the physical-to-mathematical reveal. No video changes or user aesthetic approval are claimed.

## 2026-12-10 — Episode shot storyboard handoff
The user requested a shot-by-shot planning pass for the STEM explanation and selected ensemble introductions. Each proposed shot specifies framing, on-screen action and reaction or visual emphasis anchored to the locked baseline dialogue. Timing inside a cue remains provisional until checked against the actual audio. This is an episode-specific planning update. Existing regression statuses remain open pending rendered tests.

## 2026-12-10 — V7-based cut continuity and subtitle feedback
Recorded open recurrences under ST-002/011/015/020/025/026 for ensemble entrances and exits, desk and notebook staging, uneven action and camera craft across the film, and the episode-specific single-row karaoke requirement. Added native-frame continuity, prop orientation and final-size row-fit checks. Sample/source review and full decode were performed. No repaired export is asserted.

## 2026-12-10 — Final-polish episode review
Recorded open recurrences under ST-003/005/025/026 for an exposed rear opening in an ensemble segment, presenter framing during a top-down swing and small academic labels in the review file. Added final-size and adjacent-frame QA. Compared published reference material on staging, physical demonstration and axes-to-components visualization ([staging](https://www.youtube.com/watch?v=u-SXLaQGg50), [physical demo](https://www.youtube.com/watch?v=QlDPMzGmYac), [coordinates](https://www.3blue1brown.com/lessons/vectors)). No new render or artistic approval is asserted.

## 2026-12-10 — Final-pass effects and music feedback
Recorded an open ST-014/ST-015 recurrence for insufficient SFX/VFX in the user's review and a requested playful, gentle replacement score. Added frame-based cue evidence and comparative listening checks. Dialogue, timing and karaoke remain locked independently of the new mix. No render or mix verification is claimed.

## 2026-12-10 — Effects coverage and editor research
Expanded the open ST-014/ST-015 episode feedback into coverage across all 11 scene modules, with scene-based layer checks and comparable playback tests. Added public editor tutorials on Foley layering, audio bridges, match cuts and on-screen interaction. Private library links and assets were excluded. No new mix or render was tested.


## 2026-12-11 — multi-style library and mandatory style selection
User-confirmed GL-001: Ai-Brain is a multi-style video knowledge library, with no global default style. Added selection gate and global regression record, updated root/agent/project/index/learning/template docs. Require one style-selection question before production if unresolved; no repeated question for a confirmed style or an existing video continuation. Keep all existing style files and regression histories unchanged. Documentation change only; cross-agent behavioral regression tests pending.


## 2026-12-11 — draft 3D Cutaway Explainer style
Registered independent explainer3d-cutaway profile, CE-001–010, QA, sources and skill entry point. Adapted user-supplied skill through static source/data/contact-sheet audit; source package has no general code license located, so no third-party code/assets redistributed. Local original offline plan validator passed nine structural cases. No current provider verification, paid API, rendered video, continuous playback, or aesthetic approval. Existing 2.5D and global selection rules unchanged.


## 2026-12-11 — global Vibi-first voice policy
User-confirmed Vibi as primary voice provider for all Motion video styles. Added VOICE_POLICY and GL-002; linked agent/project instructions, style template and both existing profiles/QA; updated Cutaway skill entry. Existing approved audio and ST-028 history preserved. Documentation only; no paid synthesis or provider test.


## 2026-12-11 — draft Roblox “In This Town…” style and Vietnamese adaptation
- Registered independent `roblox-town-3d` style using the user-provided Animated Shorts Kit v3; existing `stick-figure-2p5d` and `explainer3d-cutaway` profiles remain separate.
- Added PROFILE, SKILL entry, REGRESSIONS, QA and SOURCES. Style status remains draft; no Motion video render or aesthetic approval is claimed.
- Recorded RBX-001 (ASCII-only Vietnamese token normalization) and RBX-002 (Roblox `SetAfter` actors are not fully covered by generic stage gates).
- Source YouTube video and transcript were inaccessible in this review; profile provenance is limited to the uploaded ZIP.
- No third-party code or media copied into Ai-Brain. Synthetic fixture test for the adapted timeline normalizer passed 17/17 Vietnamese syllable-token matches; real Vibi/Whisper audio and full-film QA remain open.

## 2026-12-11 — Rick Clips 2.5D: Animated Shorts Kit Vietnamese v4 transfer
- User requested integration based on the supplied adapted skill and independent Antigravity 2.5D sample. Added style-specific SKILL entry and KIT_V4_ADOPTION decision/evidence record, linked from profile/index, updated QA, sources and existing ST-023/ST-011 regression guidance.
- Adopted modular engine/story contract, semantic camera and object proof, staged 10s pilot, Lite/Full-equivalent lighting comparison, hard gate coverage and Vietnamese alignment checks; preserve existing visual identity, episode locks, Vibi-first policy and Roblox independence.
- Outer/inner ZIP CRC checks, synthetic Vietnamese timeline fixture and full sample decode passed. Sample still review only (26 frames); real audio alignment/listening, continuous playback, source integration/render, factual verification and aesthetics remain unverified. Public repo contains original methodology only, not third-party code/media or private scripts.

## 2026-12-11 — three-agent Motion team
User-confirmed team composition: ChatGPT or Dot, Codex, Antigravity only as default roles. Added AGENT_ROLES.md with delegated responsibilities, module ownership, cross-review, handoff and role regression criteria; linked agent/project/index instructions. Gemini/Claude historical records preserved; Vibi voice policy unchanged. Documentation only; actual multi-agent execution not yet tested.


## 2026-12-11 — Motion project file organization
- Added a global file/folder organization standard for the multi-style Motion workspace, including project scaffolding, naming/revision, asset provenance, render output, handoffs and safe migration.
- Required agents to read the standard before Motion work and linked it from the index and ChatGPT Project instructions.
- Local workspace inventory was documented with project indexes. Legacy version folders were not mass-moved or deleted because their path dependencies and approved status were not fully verified. Documentation/indexing only; no render or aesthetic QA claimed.

## 2026-12-12 — quota-aware three-agent routing
User-confirmed GPT-6.3 Astra Low for Codex, quota conservation and three agents (ChatGPT web, Antigravity, Codex). Reassigned standard production/integration/render to Antigravity, high-impact visual design and difficult engineering to Codex; ChatGPT web retains direction and QA. Added conditional routing, proposed task budgets, ownership, evidence and model-effort checks. Updated AGENT_ROLES, AGENTS and ChatGPT project instruction template. Prior roles preserved in Git history. No actual model setting changed, multi-agent run, quota measurement, or render/visual approval claimed.


## 2026-12-12 — replace Rick Clips 2.5D playbook with primary Animated Shorts Kit v4
User explicitly rejected the previous SKILL/PROFILE/QA as not yielding acceptable video. Replaced all three documents, set supplied kit as mandatory primary engine/workflow for this style only, superseded prior selective adoption, updated index/source provenance and added open ST-030. Preserved all prior regression records, other styles and global Vibi/agent policies. Archive CRC passed; no distribution of third-party code/media without verified rights, no npm install, native gate run, video render or aesthetic approval claimed. Base revision 5e56ee6ccfb6ed3e8240f84a6e0d962cfae4d8a6.


## 2026-12-12 — Ricks Clips thumbnail continuity research and regression
- User-confirmed correction: prior Nano Banana thumbnail prompts drifted into generic AI/cinematic historical illustration and did not resemble the video's Ricks Clips 2.5D visual identity. Added ST-031 (open) and QA Q5: derive thumbnail from an actual video frame/keyframe, preserve 2D character cards + low-poly 3D toon world, props, lighting, palette and perspective; do not invent a separate visual universe.
- Firecrawl research reviewed the Ricks Clips channel, “Why Perfect Railroads Don't Work” and “This Shape Saved Roller Coasters” listings, plus adjacent Zack D. Films channel metadata and official YouTube thumbnail guidance. Public listing metadata exposes per-video thumbnail assets and view/like counts but does not establish CTR or prove a fixed overlay template; no performance causation inferred. Official YouTube Help currently documents custom Short thumbnail upload in the Studio mobile app and recommends 2160×3840 for Shorts.
- No new thumbnail generated or visually approved; actual video keyframe was not available in this turn. Commit records documentation-only learning.

## 2026-12-12 — Bạch Đằng historical-scene QA recurrence
- Reviewed a user-provided vertical export (55.3 s, 1080×1920, 30 fps). Full decode passed; sampled frames revealed recurrence in ST-001/002/005/011/012/016/021/025/026 and added ST-032 for calendar notation.
- Recorded issues: Ô Mã Nhi's visual identity lacks sourced period specificity; some vessels lack readable crews/propulsion and have misplaced oar-like props; terrain/prop intersections; sparse formations and generic riverbank; tide change is not visually legible; battle outcome/payoff and day-to-sunset continuity need work. The final caption may omit “triều”, but this remains unverified against locked script/audio.
- Historical verification: 9 April 1288 Gregorian corresponds to the 8th day of the 3rd lunar month in the year Mậu Tý; the on-screen phrase “mùng 9 tháng 4” should be corrected or explicitly re-labeled. Sources: Vietnam National Museum of History (https://baotanglichsu.vn/VI/Articles/3096/18594/tim-hieu-ve-nhung-chiec-coc-bach-djang-nam-1288-hien-djang-trung-bay-o-bao-tang-lich-su-quoc-gia.html), Department of Cultural Heritage (https://dsvh.gov.vn/di-tich-lich-su-bach-dang-2960), Vietnam News Agency (https://nvsk.vnanet.vn/tran-bach-dang-1288-1-34397.vna).
- Limits: source project and kit runtime were not available, so native gates/source-level collision checks were not run; no continuous real-time viewing or audio listening is claimed. No media or private script stored.

## 2026-12-12 — approved single-boat correction scope
- User approved a targeted correction for the small boat shot. The supplied crop shows three oar-like elements on the camera-facing side and one visible crew member. Record this as a visible-side count only; do not infer the total number of oars on the far side.
- Acceptance: every visible oar has a clearly staged operator, grip and pivot; otherwise reduce the oar count to match the crew. No oars under the hull, no self-propelled empty boat, and no change to locked dialogue, surrounding shots or the approved 2.5D kit style.
- Execution status: prompt approved; Antigravity handoff/render not executed because the registered Desktop Commander device is offline. Do not mark the episode fixed.


## 2026-12-13 — comedy climax clarity and payoff regression
- User-confirmed feedback: the climax in a proposed Ricks Clips 2.5D short felt weak and its visual twist did not clearly communicate why it was funny. Added ST-033 (open) and QA Q7.
- Prevention: require a single legible comic engine, causal escalation and a visual payoff that resolves the hook; reject arbitrary reaction tableaux without setup. Add cold-read, animatic/mute and real-time timing checks before production.
- A replacement story direction using a character's involuntary facial reaction as an information signal was proposed. No audience test, animatic, render or aesthetic approval has been performed; episode-specific names and dialogue were not stored.


## 2026-12-13 — cast blocking and signature laugh correction
- User corrected the proposed climax: the user-avatar character is seated directly beside the co-lead; another supporting character is petite but has a notably loud laugh. Recorded this as an episode-scoped recurrence under ST-033 without publishing participant names.
- Added seat-map continuity and character-specific acting-signature checks to QA Q7. The prior under-table phone/victory beat is not retained because it introduced an unsupported second game mechanic.
- No animatic, render, audio test or aesthetic approval has been performed.


## 2026-12-13 — character-specific laughter SFX direction
- User specified that laughter should use suitable sound effects from the project's SFX library: a female laugh SFX for the petite female character with a very loud laugh, distinct individual reactions where useful, and a separate group-laughter SFX for the whole table. Vibi remains for dialogue/narration; do not synthesize laughter or use a male laugh for the female character.
- Added an open episode-specific recurrence under ST-015/ST-033 and an audio QA gate covering asset audition, cue timing, dialogue ducking and provenance. No SFX assets have yet been auditioned, mixed or rendered.


## 2026-12-13 — recurring character gags and final-card auto-play
- User added episode-specific character directions: one friend sings and jokes about letting the game auto-play the final remaining card; one frequently checks a mirror and adjusts hair; one conceals many cards but is caught most often; the petite female friend has a very loud laugh; the narrator sits beside the singer. Names and exact private dialogue were excluded from the public knowledge base.
- Extended ST-033 and QA Q3/Q7 to require a locked seat map, readable game auto-play state, original non-copyrighted singing, distinct female/group laughter SFX and role-matched audio. The “AI” line is treated as character banter, not a factual claim about the game engine.
- Firecrawl research found relevant Mixkit female laughter, crowd laughter and comedy music catalogues; no individual audio asset has been auditioned, downloaded, mixed or rendered in this update.


## 2026-12-13 — ensemble comedy V01 visual audit
- Recorded user-confirmed sightline issue and sampled-export evidence under ST-033/ST-025/ST-002: secret-screen reveal lacks causal staging; inconsistent hand design in insert, unclear phone transfer/contact, stiff seated poses and insufficient action evidence for work/grooming.
- Require native-frame contact checks, consistent sightlines, prop grip/release and mute story proof. Export decode and loudness measured; no source-engine gates or corrected render verified. No private names, script, media or paths stored.


## 2026-12-13 — ensemble comedy audio revision feedback
- Logged user-requested pronunciation override, narrator and music replacement, separate solo/group laughter retakes and audible supporting-character dialogue under existing ST-008/ST-016/ST-028/ST-015/ST-033. Require distinct display/TTS text, speaker-to-export verification, audition and credit tracking. Scope is the current episode; no private dialogue or names stored. No corrected audio or video verified.

## 2026-12-13 — contact and comedy repair
- Appended anonymized observations to ST-025 / ST-002 / ST-015 / ST-005 / ST-033. Separate user-approved story changes from missing dialogue. No new IDs or closures.


## 2026-12-13 — V02 user review: privacy staging, seated rig and comedy payoff
- User rejected the V02 visual result: private phone UI remains audience-facing, seated character cards still read as attached to/intersecting stools, and comedy remains weak. Sampled frames support these observations; native collision hard-gates reported zero but did not cover the perceptual sprite/seat issue.
- Added a recurrence to ST-002/ST-025/ST-015/ST-033 and mandatory QA Q8. Required a genuine seated pose with connected limbs and seat support, private phone UI restricted to motivated narrator POV, and restoration of the original split-table ceiling-look payoff. No private character names, dialogue or local paths recorded. No V03 render verified.

## 2026-12-13 — Làm rõ cách dùng và bảo trì kho
- Thêm lối vào cho người đọc, hướng dẫn đóng góp, mẫu pull request và kiểm tra nhanh cấu trúc tài liệu.
- Thêm `motion-shorts` cho quy trình từ hook đến dựng và QA, ví dụ timeline kiểm được, và `motion-brief` cho bước lập hồ sơ. Công bố MIT cho nội dung gốc, tách rõ quyền bên thứ ba. Không đổi quy tắc Motion, các entry point hoặc lịch sử lỗi.
