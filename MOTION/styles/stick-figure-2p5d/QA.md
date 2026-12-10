# QA gates
G0: đọc SHA mới nhất, style/feedback, xác minh scope, fact và quyền asset. G1: khóa thoại/speaker/voice, đo audio, timeline/cue/caption. G2: proof character turnaround, face/gaze/grip/sole, hero object nhiều góc, lighting/material/occlusion.
G3: render thử các beat nhanh, contact, reaction, chuyển cảnh, ending; kiểm native frame liên tiếp và playback với audio. G4: shot start/mid/end và join; state prop, screen direction, camera height, shadow, narrative readability; ST-001–026 áp dụng theo cảnh. G5: picture lock, caption chính xác, SFX đúng chất liệu/cue, nghe mix, đo LUFS/dBTP encoded, tránh double gain.
G6: render version mới; ffprobe exact duration/dimensions/fps/streams, full decode, black/freeze (held pose có chủ đích không là lỗi), kiểm frame cuối, deterministic khi render cùng frame. So reference cùng loại shot và bản trước; không dùng điểm similarity tổng hợp. G7: bàn giao file/source/QA evidence và vấn đề mở; P0 chưa giải quyết chặn claim final; P1/P2 báo rõ. Technical pass không phải user approval.
Mỗi test ghi ID, revision, scene/frame, expected, actual, status pass/fail/NA/unknown, bằng chứng. Không giả vờ nghe/xem. Nếu chưa có media thì chỉ có thể kiểm script/plan, không claim video pass.


Supplemental gates (2026-12-09): G0 compile recovered feedback as a private requirement manifest with ID, source, scene and acceptance criteria; no names/scripts in public brain. G2 lineup at consistent physical scale with original identity accessories and light-direction proofs. G3 comedic beat test at native fps: setup, action, staggered listener reactions, readable pause, natural contact, no foot sliding; check prop volumes and label/leader intersections. G4 distinct approved environments, motivated cuts, shadow direction, all scene joins. G5 final assembled caption audit across each source segment; uppercase/color/line balance and punctuation when required; avoid stale burned captions, validate actual cue timing. G7 versioned final with honest open items; still-frame/technical QA not real-time listening/visual approval.


## V6 outdoor challenge supplemental gates (2026-12-10)
- G3 acting: at native 30 fps, verify 12–18f eased settle, both soles planted before the hold begins, at least 90f held after settling, only subtle breathing/gaze/blink, delayed partner reaction and 8–12f release. Check world-space foot endpoints through billboard rotation and camera movement; inspect consecutive frames around both transitions. A coordinate-only test does not replace playback.
- G4 environment: compare the cyan-to-turquoise sky and irregular layered cumulus against the user reference; verify no repeated circular clouds or added water, visible school/landscape dressing, foreground/midground/far parallax, warm key/cool fill, soft contact shadows and clear caption/face safe zones.
- G6/G7: inspect the assembled 11-segment film, exact frame count and 30-fps duration, segment joins, full decode, audio stream identity/sync, final frames and real-time playback where available. Report unknown when continuous viewing/listening was not performed. Technical pass is not aesthetic approval.


## V6 candidate technical result (2026-12-10)
- Combined source SHA-256: 36d7fa93b056e0f370f71edbf308a714355c565dbae07cb40a4a10ea3fb9e8cd. Acting patch and outdoor environment patch coexist in the render source; dialogue, captions, timeline and audio were not edited.
- Acting: 16f eased settle, 90f planted hold at native 30 fps (3 seconds), 10f release. Numerical check: 90-frame hold; max modeled world-space sole drift 0; deterministic re-evaluation true; no NaN/undefined/Infinity SVG values. This is a transform/model test, not proof of perceived motion.
- EFG scene: 1,039 frames / 34.633s at 30 fps, 854x480; 342 new yard frames and 697 unchanged reused frames; cue alignment all frames true; decode true.
- Full presentation: 7,332 frames / 244.4s at 30 fps. Native 854x480 SHA-256 0aca16ca651191576d9356e6f80741d26c85ce6a8aaf6fdc63eb1f9f4dfc85d0; upscaled 1920x1080 SHA-256 0795f40e5d2404c2e4011ac7779c2279936fae90d4fc139f50c0cab0447b7e00; both full-decode checks passed. Audio bitstream is identical to V4.
- Static proof frames [236,250,452,468,494,508,509,521,525,557,558,568,570] and final full-film/EFG contact sheets inspected. Continuous real-time playback/listening was not performed; user aesthetic approval remains pending. Technical QA is not aesthetic approval.

## Render backend preflight (ST-027; 2026-12-10)
Before long capture, test a fresh isolated browser profile in the intended runtime context: WebGL2 draw/readback without errors, actual scene ready flag, nonblank screenshot and a representative layout/cue test. Prefer default working hardware acceleration; do not force software rendering or weaken sandbox/security without a specific justified requirement. If the agent's isolated environment fails but direct-shell preflight passes, keep source editing inside its authorized workspace and run render/QA separately via the authorized direct shell. Preserve old capture scripts; report untested contexts and do not infer physical GPU failure from a browser subprocess crash.

## V7 visual-proof recurrence gates (2026-12-10)
- ST-025: In addition to DOM bounding boxes, inspect 3D occlusion against every math/formula/table overlay at native raster. Required V7 frames 3020, 3350, 3500 plus adjacent frames, three viewports. No background fixture, shadow or geometry may cross formula glyphs, label leaders or data rows.
- ST-001/002/015: In the taller-peer introduction, inspect the host's visible head orientation and pupil/eye line, lateral separation from the quiet supporting character, relative physical height and camera framing at frames 224–300. A source variable or coordinate test is insufficient; inspect raster and native-rate motion.

- ST-001/002/015 continuation: for the taller-peer introduction, inspect approach and exit frames 278–335, especially 299/300 and 335/336. The host must not cross into the taller peer's silhouette; both faces, height difference and card outlines remain readable. Check world-space separation and rendered silhouette; avoid snap at the scene transition.
