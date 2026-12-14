# Ai-Brain · Motion Shorts

**Turn a topic into a Short you can actually storyboard, test, and produce.**

Ai-Brain is an open-source Agent Skill library for short-form video. Give it a topic, a script, or a rough cut. Get three opening ideas to compare, a timed shot plan, and a clear test for the hardest shot before you commit to a full render.

[See a worked example](#worked-example-why-does-ice-float) · [Quickstart](#quickstart) · [Read the skill](skills/motion-shorts/SKILL.md) · [Tiếng Việt](README.vi.md) · [MIT license](LICENSE)

## Worked example: Why does ice float?

**The brief:** Explain why ice floats in a 35-second vertical Short. Draft the plan before choosing a visual style or rendering.

**The opening:** Two objects hit the water. The marble sinks; the ice cube stays at the surface. The viewer sees the question before the narrator asks it.

![Three storyboard panels: a marble sinks beside floating ice, an open crystal lattice appears, and the final shot returns to the glass.](docs/media/ice-storyboard.svg)

*Storyboard illustration, not frames from a rendered video.*

- **0:00–0:03.5 · Hook.** Keep both objects in the same frame so the contrast is immediate.
- **0:03.5–0:10.5 · Set up the comparison.** Show the same amount of water before and after freezing.
- **0:10.5–0:23.5 · Show the mechanism.** Move in on the more open arrangement of molecules. Hold the frame for “same mass, more volume.”
- **0:23.5–0:35 · Pay off the opening.** Return to the glass: ice is less dense than liquid water, so it floats.

[Inspect the timed shot plan](skills/motion-shorts/references/example-plan.json) or [read the production playbook](skills/motion-shorts/references/playbook.md). These reference files are currently in Vietnamese.

## What you get

- **Hooks you can compare.** Each option names the opening image, the first line, and the question it gives viewers a reason to keep watching.
- **A storyboard someone else can build.** Each shot specifies what changes on screen, where the camera goes, what the viewer hears or reads, and how to check the result.
- **A smaller, more useful test render.** Test the difficult moment first: a rider's hands staying on the handlebars as the bike leans, or a private phone screen appearing only from the right point of view.
- **Checks that catch preventable mistakes.** The included Python checker flags timeline gaps, overlaps, duplicate shot IDs, and missing payoff beats. The Motion library records recurring problems by style so the next video can test for them early.

After publishing, use actual YouTube Studio data to decide what to change next. Compare similar Shorts on the same channel, then test one change, such as a different opening image. The skill helps you run the experiment; it cannot guarantee reach.

## Quickstart

1. Copy the whole [`skills/motion-shorts/`](skills/motion-shorts/) directory into your workspace's `.agents/skills/` folder. Keep `references/` and `scripts/` with `SKILL.md`.
2. Invoke **`$motion-shorts`** in Codex or **`/motion-shorts`** in the Antigravity app. If your client does not discover skills, point it to [`SKILL.md`](skills/motion-shorts/SKILL.md). The [setup guide](docs/USING_SKILLS.md) has more detail in Vietnamese.

**Copy this prompt to try it without rendering:**

```text
Use motion-shorts to plan a 35-second vertical Short:
“Why does ice float?”

Give me three openings. Pick the one that reads best without sound.
Write the narration and a timed storyboard with camera notes, captions,
and sound cues. Identify the hardest shot to test and what a pass looks like.
Visual style is not decided. Plan only: do not render or call paid services.
Respond in English.
```

**Validate the included example** from the repository root with Python 3.10+:

```bash
python skills/motion-shorts/scripts/check_timeline.py skills/motion-shorts/references/example-plan.json
```

Expected: four shots covering 35,000 ms. This checks timeline structure, not the science, edit quality, or audio.

## Choose the right starting point

- [**Motion Shorts**](skills/motion-shorts/SKILL.md) for a new Short, from the opening beat to a production and review plan.
- [**Motion Brief**](skills/motion-brief/SKILL.md) when you already have the idea or script and need to define the scope, locked assets, revision, and acceptance checks.
- [**Motion Style Library**](MOTION/INDEX.md) when you already have a style and need its production guidance or known failure cases.

There is no default visual style. [2.5D stick figures](MOTION/styles/stick-figure-2p5d/PROFILE.md) use Animated Shorts Kit v4 separately in the Motion pipeline. [3D cutaway](MOTION/styles/explainer3d-cutaway/PROFILE.md) and [Roblox-style story shorts](MOTION/styles/roblox-town-3d/PROFILE.md) are draft profiles, not bundled production engines.

## What is free, and what is not included?

**The original skills, documentation, and timeline checker are free to use and modify under MIT.** Planning does not require a separate API key, although your AI client may have its own quotas. Rendering requires a compatible engine and assets you have permission to use. Voices, music, sound effects, and third-party engines are not included. [See third-party rights](docs/THIRD_PARTY.md).

Repository checks cover documentation links, the style inventory, and the example timeline. The example is a plan, not a finished MP4. Ai-Brain does not publish or call paid services on its own.

## Contributing

Keep concrete failures, timestamps and revision evidence in the private production workspace. Contribute only reusable prevention rules and independent regression tests, without episode details. Start with the [contribution guide](CONTRIBUTING.md), [agent instructions](AGENTS.md), or [changelog](CHANGELOG.md). Keep private scripts, credentials, and unlicensed assets out of the public repository.
