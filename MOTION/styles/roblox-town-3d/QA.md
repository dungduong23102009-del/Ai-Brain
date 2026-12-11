# Roblox “In This Town…” — QA gates

## G0 — Brief, source and style
- Confirm style ID `roblox-town-3d` for this video; do not inherit the last video's style.
- Read this profile, `REGRESSIONS.md`, this QA file, `SOURCES.md`, Motion `STYLE_SELECTION.md` and `VOICE_POLICY.md`.
- Confirm target language, setting, audience, duration, aspect ratio, reference channel and asset rights.
- Keep story setting independent from narration language.

## G1 — Story and Vietnamese script
- One short strange rule appears at frame 0 and is understandable within 3–5 seconds.
- The cost of breaking the rule is clear by roughly 10 seconds.
- Include 3–5 visual world examples, weak hero, planted advice, inciting event, crisis, visible twist and callback.
- Twist is shown in a readable image, not only explained.
- Narrator pronouns, relationship terms, proper nouns and Roblox glossary are consistent.
- Read the script aloud or audition a short voice sample; remove literal English syntax and tongue-twisting phrases.
- Lock script/speaker mapping before voice synthesis.

## G2 — Voice and captions
- Verify Vibi provider/model/voice ID, actual Vietnamese support, pronunciation and supported delivery tags.
- Obtain explicit cost approval before paid synthesis; no automatic provider fallback.
- Create pronunciation sheet for names, Roblox terms, abbreviations, numbers and units.
- Use final audio for Whisper word/syllable timing; explicitly select Vietnamese.
- Run `timeline.py ... vi`; inspect match coverage and every unmatched token warning.
- Caption groups follow semantic phrases, not arbitrary 1–3 English “words”; preserve diacritics and proper noun spelling.
- Recheck caption alignment and lip sync after any voice retake.
- Listen to the voice and final mix where possible; otherwise mark listening `unknown`.

## G3 — First 10 seconds
- Build only the first ~10 seconds first.
- Check rule-object readability, hook spectacle, narrator/hero identity, light, camera, caption, audio and action continuity.
- Render a contact sheet and inspect frames around every action boundary.
- Obtain user review before extending the film.

## G4 — Roblox character and world proof
- Inspect all ten cast designs or the subset used; expression changes match story beats.
- Check walk distance against stride, planted feet, joints, IK hand targets and mouth activity.
- Check character/prop/wall/table/door/car collisions and contact shadows.
- Verify no face/hero object is hidden by foreground geometry.
- Inspect day/night/room lighting separately; no double lighting in full house; no flat or black faces.
- Inspect windows and set dressing for coherent environment continuity.
- Because `SetAfter` characters are not fully covered by generic gates, perform manual native-frame QA. See RBX-002.

## G5 — Camera, sound and story readability
- Each shot has a reason; camera path follows the action or narrative reveal.
- No camera inside geometry, extreme face proximity, head crop or unexplained screen-direction reversal.
- Mute test confirms the important action and twist are visually understandable.
- SFX match physical source/material and sync point; effects do not mask Vietnamese voice.
- Compare only like-for-like shots and preserve versions.

## G6 — Full export
- Inspect all joins, frame boundaries, final frame, black frames, unintended holds and missing props.
- Verify resolution, aspect ratio, fps, duration, audio/video streams and full decode.
- Watch the entire encoded video at real speed and listen to the full mix when supported.
- Record pass/fail/unknown with frame/time evidence.
- Technical QA is not user aesthetic approval.

## Regression mapping
- RBX-001: G2 script/transcript normalization and Vietnamese alignment.
- RBX-002: G4 manual Roblox actor collision, contact, occlusion and camera QA.
