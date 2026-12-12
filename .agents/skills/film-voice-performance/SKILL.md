---
name: film-voice-performance
description: Plan film dialogue and narration recordings with consistent character voices, readable pauses, clear diction, accurate script-to-audio alignment, and honest duration checks.
---

# Film voice performance

Use this skill when casting or generating dialogue, narration, radio voices, or voice tracks for an original film.

## Voice and script preparation

1. Make a cast/voice map before recording: character, voice identity, accent, emotional baseline, speaking pace, and relationship to other speakers.
2. Honor explicit voice choices and accent requirements. For this project, Mio uses the approved feminine standard-English voice; Kenji/father/radio uses the approved masculine standard-English voice. Keep dialogue in simple English.
3. Write short, speakable turns. Mark who speaks and whether a line is narration, live dialogue, a recording, or radio audio. Avoid assigning different characters the same unmarked voice line.
4. Leave a clear pause at every speaker change (about 0.7 seconds when requested), and use shorter natural pauses between turns by the same speaker. Preserve intentional silence without using it to inflate runtime.
5. Generate in scene/turn-sized chunks with consistent speaker IDs and filenames. Keep a manifest mapping each clip to exact script text, speaker, scene, and order.

## Recording and sync

- Verify every clip exists and plays; inspect durations and listen for truncation, clipping, mispronunciation, and inconsistent names.
- Assemble from the manifest, not filesystem order. Measure final track duration and compare it to the script's target runtime.
- Build subtitle timings from recorded audio or a verified transcript. Mark script-derived estimates as estimates and require a sync pass.
- Do not present a partial voice track or silence-padded master as a fully voiced 40-minute film.
