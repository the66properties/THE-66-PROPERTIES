# Skill index and task recipes

Skills are reusable workflows, not additional software capabilities. Check the relevant skill before execution and combine skills when a task spans more than one area.

## Shared task handling

- `project-intake-and-delivery` — acceptance criteria, dependency order, approvals, file/link verification, status reporting.
- `brand-assets-and-release` — approved brand assets, Drive organization, versioning, and cleanup gates.
- `video-postproduction` — timeline exports, captions, technical validation, and candid production-level labels.

## THE 66 Properties

Recommended bundle for a property campaign:
1. `dubai-property-research-and-compliance` — source and validate every claim.
2. `property-visual-accuracy` — keep renders and listing imagery faithful to verified facts.
3. `real-estate-social-content` — write the post or script.
4. `real-estate-campaign-funnel` — plan channel sequence, lead CTA, and sales handoff.
5. `social-channel-performance` — prepare platform-specific variants and test against real metrics.
6. `brand-assets-and-release` — review and organize approved campaign assets.

Do not invent availability, price, yields, amenities, views, permits, or legal claims. Keep the property facts sheet and approved source documents with the project.

## Original film and character animation

Recommended bundle for a character-animated film:
1. `project-intake-and-delivery` — preserve the brief and approval gates.
2. `original-film-story-development` — original premise, screenplay, continuity, and real runtime.
3. `animated-film-pipeline-readiness` — verify tools and pilot a moving scene before promising full production.
4. `character-animated-film` — make acted moving characters the actual target; stills plus voiceover are not the final substitute.
5. `animated-character-performance` and `character-animation-continuity` — blocking, acting, dialogue sync, and visual consistency.
6. `film-voice-performance` — casting, recording, speaker turns, and audio timing.
7. `film-production-coordinator` — run the complete process and gates.
8. `video-postproduction` plus `social-channel-performance` — captions, validation, and channel-specific release cuts.
9. `brand-assets-and-release` — logo approval, Drive handoff, and only-authorized cleanup.

If the current environment lacks a real video-generation or character-animation tool, stop at a storyboard/animatic unless the user explicitly accepts that fallback. A skill cannot substitute for an animation engine.

## GitHub-sourced animation skill

- `3d-animator` — MIT-licensed character rigging, body/face animation, lip-sync, and measured quality checks sourced from [studioigor/3d-animator-skill](https://github.com/studioigor/3d-animator-skill). This skill needs Blender 4.2+ for its Blender application scripts; it does not provide a renderer by itself. The current workspace lacks Blender, so its Blender tools were reviewed but not run.
- `video-into-blender-model` — Apache-2.0 workflow from [s0ck3t/VideoIntoBlenderModel](https://github.com/s0ck3t/VideoIntoBlenderModel) for retargeting monocular human motion to rigged characters, including optional body/hand/face performance. Installed its Python package into the project venv and inspected its bundled CC0 footage plus Renderpeople-free photorealistic rigs. Execution is blocked here by missing OS libraries (`libEGL.so.1`; Blender's `bpy` wheel also requires `libXrender.so.1`) that cannot be installed because system package host access is blocked. Bundled rig and footage licenses are separate; inspect the upstream `assets/LICENCES.md` before use.
- `ai-video-movie-production` — MIT-licensed chained short-segment method from [jlacroix82/ai-video-movie-production](https://github.com/jlacroix82/ai-video-movie-production): movie bible, canonical character refs, previous-shot references, per-segment prompts, and clip QA. It requires a configured video model/runtime (the upstream example uses ComfyUI/MiniMax H3); the skill itself does not generate video or include the needed model weights. The workflow summary is in `.agents/skills/ai-video-movie-production/SKILL.md`.
- `agnes-video-generator` — workflow from [lcy362/agnes-video-generator](https://github.com/lcy362/agnes-video-generator) for hosted short text/image-to-video generation and multishot edits. Its online route requires a free user-managed Agnes API key; no key is stored in the project, and clips are brief rather than a 40-minute film.
- Also reviewed [yourquirey-gif/Animation-skill](https://github.com/yourquirey-gif/Animation-skill) for end-to-end scene production and its Panda3D render path, and [olatunde85/3d-gen](https://github.com/olatunde85/3d-gen) for realistic rigged humans and dialogue/lip-sync video workflows. Neither was installed as a full app; 3d-gen's asset setup fetches additional files from a non-available host. We avoid copying code with no clearly stated license.

## All skill folders

- `animated-character-performance`
- `animated-film-pipeline-readiness`
- `brand-assets-and-release`
- `character-animation-continuity`
- `character-animated-film`
- `dubai-property-research-and-compliance`
- `film-production-coordinator`
- `film-voice-performance`
- `original-film-story-development`
- `painterly-cinematic-animatic` (animatic fallback only; not equivalent to character animation)
- `project-intake-and-delivery`
- `property-visual-accuracy`
- `real-estate-campaign-funnel`
- `real-estate-social-content`
- `short-form-storytelling`
- `social-channel-performance`
- `video-postproduction`
