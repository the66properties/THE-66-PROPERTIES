#!/usr/bin/env python3
"""Submit one short text-to-video sample to the public LTX-Video Gradio Space.

This is a remote-inference fallback for environments with no local GPU. It is
intentionally limited to a single 6-second pilot shot; it is not a feature-film
renderer. Prompt text is read from the PROMPT environment variable and is never
printed to logs.
"""
import json
import os
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

import requests

BASE = 'https://lightricks-ltx-video-distilled.hf.space'
API = f'{BASE}/gradio_api/call/text_to_video'
OUT = Path('V2/remote_ai_video_sample.mp4')


def main():
    prompt = os.environ.get('PROMPT', '').strip()
    if not prompt:
        raise SystemExit('PROMPT input is required')
    # Explicitly constrain generated output to one short, manageable sample.
    payload = {'data': [prompt, 'blurry, distorted limbs, duplicated people, text, watermark', '', '', 512, 704, 'text-to-video', 6.0, 9, 20261211, True, 1.0, True]}
    headers = {'Content-Type': 'application/json'}
    token = os.environ.get('HF_TOKEN')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    submit = requests.post(API, headers=headers, json=payload, timeout=60)
    if not submit.ok:
        raise SystemExit(f'Video Space submit failed: HTTP {submit.status_code}; service may be paused or busy')
    event_id = submit.json().get('event_id')
    if not event_id:
        raise SystemExit('Video Space returned no job id')

    # Gradio returns Server-Sent Events and keeps the response open until completion.
    response = requests.get(f'{API}/{event_id}', headers=headers, stream=True, timeout=(30, 420))
    if not response.ok:
        raise SystemExit(f'Video Space polling failed: HTTP {response.status_code}')
    current_event = None
    data_lines = []
    result = None
    deadline = time.time() + 420
    for raw in response.iter_lines(decode_unicode=True):
        if time.time() > deadline:
            raise SystemExit('Video Space timed out before returning a clip')
        if not raw:
            if current_event == 'error' and data_lines:
                raise SystemExit('Video Space reported a generation error')
            if current_event == 'complete' and data_lines:
                result = json.loads('\n'.join(data_lines))
                break
            current_event, data_lines = None, []
            continue
        if raw.startswith('event:'):
            current_event = raw.split(':', 1)[1].strip()
        elif raw.startswith('data:'):
            data_lines.append(raw.split(':', 1)[1].strip())
    response.close()
    if result is None:
        raise SystemExit('Video Space closed without a completed video event')
    try:
        video_path = result[0]['video']['url']
    except (TypeError, KeyError, IndexError):
        raise SystemExit('Video Space response did not contain a video URL')
    video_url = urljoin(BASE + '/', video_path)
    media = requests.get(video_url, headers=headers, timeout=180)
    if not media.ok or len(media.content) < 10_000:
        raise SystemExit(f'Video download failed or returned an unexpectedly small file (HTTP {media.status_code})')
    if b'ftyp' not in media.content[:64]:
        raise SystemExit('Returned file does not look like an MP4 container')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(media.content)
    print(f'AI video sample saved: {OUT} ({len(media.content)} bytes)')


if __name__ == '__main__':
    main()
