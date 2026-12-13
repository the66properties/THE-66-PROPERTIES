#!/usr/bin/env python3
"""Generate one image-conditioned Jun performance clip through public LTX Space."""
import os
import shutil
from pathlib import Path
from gradio_client import Client, handle_file

BASE = 'https://lightricks-ltx-video-distilled.hf.space'
REFERENCE = Path('V2/film_bible/characters/jun_1910_video_reference.png')
OUT = Path('V2/remote_ai_video_raw.mp4')


def main():
    prompt = os.environ.get('PROMPT', '').strip()
    if not prompt:
        raise SystemExit('PROMPT input is required')
    if not REFERENCE.is_file():
        raise SystemExit(f'Missing character reference image: {REFERENCE}')
    token = os.environ.get('HF_TOKEN') or None
    try:
        client = Client(BASE, hf_token=token, verbose=False)
        result = client.predict(
            prompt,
            'worst quality, blurry, distorted, inconsistent face, costume change, deformed hands, text, watermark',
            handle_file(str(REFERENCE)),
            None,
            512,
            704,
            'image-to-video',
            8.5,
            9,
            20261211,
            True,
            1.0,
            True,
            api_name='/image_to_video',
        )
    except Exception as exc:
        message = f'{type(exc).__name__}: {str(exc)[:400]}'
        print(f'::error title=Image-conditioned generation failed::{message}')
        summary = os.environ.get('GITHUB_STEP_SUMMARY')
        if summary:
            with open(summary, 'a', encoding='utf-8') as report:
                report.write(f'## Image-conditioned generation error\\n\\n`{message}`\\n')
        raise
    video = result[0] if isinstance(result, (tuple, list)) else result
    if isinstance(video, dict):
        video = video.get('video') or video.get('path')
        if isinstance(video, dict):
            video = video.get('path') or video.get('url')
    source = Path(str(video))
    if not source.is_file() or source.stat().st_size < 10_000:
        raise SystemExit('Image-to-video service did not return a usable MP4 file')
    data = source.read_bytes()
    if b'ftyp' not in data[:64]:
        raise SystemExit('Returned file does not look like an MP4 container')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if source.resolve() != OUT.resolve():
        shutil.copyfile(source, OUT)
    print(f'Image-conditioned AI video saved: {OUT} ({OUT.stat().st_size} bytes)')


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        detail = f'{type(exc).__name__}: {str(exc)}'
        Path('V2/generation_error.txt').write_text(detail, encoding='utf-8')
        print(f'Image-conditioned generation failed: {detail[:500]}')
        raise
