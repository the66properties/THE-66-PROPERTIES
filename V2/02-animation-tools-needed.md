# V2 — Tools required for a real animated sample

## Current capability and limitation

A first 30-second pilot has now been rendered as a custom, stylized 2D animation using Python/Pillow and a bundled FFmpeg encoder, with generated dialogue voices and subtitles. See `last-waterwheel-sample.mp4` and `05-sample-delivery-notes.md`. It contains visibly moving, drawn characters and scene action, but is not the originally envisioned cinematic 3D animation or polished feature-film output. Blender and system FFmpeg are not installed in the workspace; the pilot does not depend on Blender.

## Required capabilities and candidate tool

The current workspace has no connected video-generation or character-animation renderer. A candidate to evaluate is **Kling AI 4.0**: its official user guide describes 3–30 second generations and up to 15 reference assets (images, video, elements, and voice styles). That makes it a possible fit for a 30-second character-consistency test, but does not guarantee good acting, character stability, usable lip-sync, access in the user's account/region, or commercial rights. Check the current product interface and terms before subscribing or publishing: https://kling.ai/quickstart/kling-4-model-user-guide

Before production, the project needs access to a toolchain with:

1. **Character animation/video generation** capable of coherent motion, repeatable character identity/reference, several shots, and export without an unwanted watermark.
2. **Performance and dialogue controls** for body acting, facial expressions, eyelines, prop interaction, and visible dialogue/lip-sync. A static-image camera move is not sufficient.
3. **Timeline editing** to join shots, add licensed music/effects, captions, titles, and a brand end card.
4. **Review access** to inspect the rendered clip frame by frame and check visual consistency, lip-sync, audio, and duration.
5. **Commercial-use terms** appropriate for the intended social monetization; check each provider's current terms and each asset's licenses before release.

## Pilot acceptance test

Render one test sequence with Jun and his sister in the same scene. Pass only if the characters visibly act and move; identities and wardrobe remain stable between shots; dialogue mouth movement is plausible; the bamboo wheel behaves coherently; and the final edit is exactly 30 seconds. If it fails, fix the model/shot workflow before scaling to a longer film.

## Monetization caution

Platform eligibility, music rights, synthetic-media disclosure, originality, and reused-content rules can affect monetization. Review the current rules for each target platform before posting. Strong view performance in examples is not a promise of reach or income.
