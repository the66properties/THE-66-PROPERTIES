---
name: agnes-video-generator
description: Use the Agnes hosted video-generation service for short text/image-to-video clips and multi-shot web stories when its API is available.
---

# Hosted short-video generator

Reviewed from the MIT-licensed [lcy362/agnes-video-generator](https://github.com/lcy362/agnes-video-generator). Its remote-service route can generate brief clips without local GPU hardware. It is a separate service from the locally installed app and requires a free Agnes AI API key; the public Studio page prompts the operator to create and enter one. Do not invent, scrape, or expose an API key.

## Use
- Build an original prompt from the film bible and keep every generation to a single action, short duration, and one intended shot.
- Use the service's own image-reference/first-last-frame options only after checking current availability, queue limits, data handling, model license, and commercial rights.
- Preserve each returned clip as a separate reviewable take. Inspect motion, identity, props, duration, and defects before any sequence assembly.
- Add story dialogue, captions, sound, titles, credits, logo, and final grade in post; validate the complete MP4 before delivery.

## Limits
- A short-video generator is not a 40-minute feature renderer. A feature still requires many clips, continuity control, retakes, editing, audio, and long-term storage.
- The online service may require user-managed credentials and may have queue/usage limits. The local environment cannot submit a request without the required service key or a directly callable API.
- Never claim a clip was generated until the service returns a real MP4 and it has been inspected. Do not promise monetization.
