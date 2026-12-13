# V2 — GitHub animation-skill review

**Purpose:** Find a production workflow for a finished sample with visibly moving, acting characters and spoken dialogue—not a still-image slideshow.

**Review date:** 2026-12-11

## Best-fit starting point: Animation-skill

[GitHub: yourquirey-gif/Animation-skill](https://github.com/yourquirey-gif/Animation-skill)

This is the closest match to a complete story-driven animated film pipeline. Its repository describes a code-first workflow using Blender for 3D assets, rigs, character animation and rendering, Python for scene/audio/subtitle orchestration, and FFmpeg/ffprobe for final assembly and validation. Recent repository updates include a runtime smoke test and a Panda3D storyboard/MP4 path. It explicitly distinguishes a smoke test from a finished story render and warns against calling still-image motion real character animation.

**Caution:** This is a relatively new, small community repository and a workflow/skill—not a hosted render service or a guarantee of film-quality output. Its instructions and scripts need review before installation or execution. Required dependencies include Blender and FFmpeg; achievable quality and render time depend on assets, animation work, and hardware.

## Character-performance specialist: 3d-animator-skill

[GitHub: studioigor/3d-animator-skill](https://github.com/studioigor/3d-animator-skill)

Useful as a specialist alongside the end-to-end workflow: character rigging, motion retargeting, locomotion/foot contact, facial performance and lip-sync curves applied to Blender rigs. It requires Python 3.9+ and Blender 4.2+; FFmpeg and other utilities are task-dependent. The repository is MIT-licensed. It focuses on technical animation and review, not producing the whole film by itself.

## Optional previs/animation skill suite

[GitHub: scenario-labs/skills](https://github.com/scenario-labs/skills)

The repository lists separate skills for Blender previs/storyboards, rigging, animation, video-to-motion and video workflows. These can help divide a larger pipeline into tasks, but parts depend on Scenario services/extensions and should not be assumed to work offline or without accounts. Treat this as optional, not the baseline dependency.

## Recommendation for this project

1. Use **Animation-skill** as the candidate end-to-end production workflow for a short pilot.
2. Add **3d-animator-skill** selectively for acting, rigging, locomotion, and face/lip-sync quality control.
3. Keep the first deliverable to a short moving-character test from the existing Jun scene; inspect acting, spoken line/lip sync, consistent character appearance, render quality, and export before attempting 30 seconds.
4. Only proceed to the 30-second scene after the test passes. A full 40-minute film would require substantially more assets, shots, render time, and review.
5. Review repository code and licenses; install required tools; run a smoke test; confirm commercial-use terms for any external assets, voices, or models. Do not spend on paid services without approval.

## Environment status

The workspace has no system `ffmpeg` or `blender` executable on PATH. A custom 2D pilot was later rendered with Pillow and an FFmpeg binary bundled by the Python `imageio-ffmpeg` package; no GitHub skill was installed or executed. That pilot is a limited proof-of-concept, not the intended cinematic 3D style. The GitHub skills remain candidates for future production work.

## Source links

- https://github.com/yourquirey-gif/Animation-skill
- https://github.com/studioigor/3d-animator-skill
- https://github.com/scenario-labs/skills
