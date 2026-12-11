# Roblox “In This Town…” — sources and provenance

## User-provided source package
- Uploaded 2026-12-11: `Episode 4 - Roblox Kit (Skill v3 + Master Prompt)-20261211T082823Z-1-001.zip`.
- Outer contents: `README.md`, `MASTER_PROMPT.md`, `animated-shorts-kit.zip`.
- Nested kit identifies itself as `animated-shorts-kit` v3 and includes:
  - `references/roblox/R1_STORY.md` through `R7_BUILD_YOUR_WORLD.md`
  - shared workflow, camera, shape, agent and check references
  - Roblox and Ricks Clips character/environment libraries
  - Three.js + Remotion engine and four sample story folders
- The source README says the kit combines Roblox “in this town…” and Ricks Clips style. This profile separates Roblox into its own Motion style; Ricks Clips remains `stick-figure-2p5d`.

## YouTube reference
- User-supplied URL: https://youtu.be/zftGKJcFh7A?si=TGpkLtfQhHn-BwSR
- Video ID: `zftGKJcFh7A`.
- Attempted page access and transcript retrieval on 2026-12-11; neither returned video content. Do not claim the video was watched or transcribed. Revisit if the user provides a transcript or accessible copy.

## Technical observations from the uploaded kit
- `code/src/engine/ENGINE.md`: notes Roblox actors inserted via `SetAfter` are not visible to the generic stage-based gates.
- `code/src/engine/check/gates.ts`: hard gates inspect `stage.people`, carts and cars; no direct proof of full Roblox actor coverage.
- Original `timeline.py`: ASCII-only token normalizer; fixed in the Vietnamese adaptation candidate.
- Original `R6_VOICE_SOUND.md`: fixed pitch/speed processing and alternative TTS providers; adapted to Motion's Vibi-first policy.

## Adaptation record
- The Vietnamese `timeline.py` fixture test used synthetic text/timestamps and a generated WAV. It passed 17/17 normalized token matches, generated two shot markers and five caption groups.
- No Vibi synthesis, real Whisper audio, full sample render, continuous playback/listening or aesthetic approval was performed.
- No third-party source code or media was copied into Ai-Brain. The public brain records methodology, provenance, limits and QA only.
