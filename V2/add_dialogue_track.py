#!/usr/bin/env python3
"""Add one original character line to the generated film sample."""
import asyncio
import subprocess
from pathlib import Path
import edge_tts

RAW = Path('V2/remote_ai_video_raw.mp4')
OUT = Path('V2/remote_ai_video_sample.mp4')
LINE = Path('V2/dialogue_jun.mp3')

async def main() -> None:
    if not RAW.exists():
        raise SystemExit(f'Missing generated video: {RAW}')
    # Jun's voice direction: young adult masculine, calm mid-register, neutral English.
    await edge_tts.Communicate(
        'Mei, I think I know how to fix it.',
        'en-US-GuyNeural', rate='-12%', volume='+0%'
    ).save(str(LINE))
    cmd = [
        'ffmpeg', '-y', '-i', str(RAW), '-i', str(LINE),
        '-filter_complex', '[1:a]adelay=850|850,volume=0.90,apad[a]',
        '-map', '0:v:0', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac',
        '-b:a', '128k', '-t', '8.5', '-movflags', '+faststart', str(OUT),
    ]
    subprocess.run(cmd, check=True)
    LINE.unlink(missing_ok=True)
    print(f'Added Jun dialogue track to {OUT}')

if __name__ == '__main__':
    asyncio.run(main())
