#!/usr/bin/env python3
"""Create two short original dialogue lines and mix them into a generated clip."""
import asyncio
import subprocess
from pathlib import Path
import edge_tts

RAW = Path('V2/remote_ai_video_raw.mp4')
OUT = Path('V2/remote_ai_video_sample.mp4')

async def speak(text: str, voice: str, target: Path) -> None:
    await edge_tts.Communicate(text, voice, rate='-8%', volume='+0%').save(str(target))

async def main() -> None:
    if not RAW.exists():
        raise SystemExit(f'Missing generated video: {RAW}')
    mei = Path('V2/dialogue_mei.mp3')
    jun = Path('V2/dialogue_jun.mp3')
    # Spoken as natural, restrained off-camera lines over a back-view composition.
    await speak('The wheel stopped before the stream dried.', 'en-US-JennyNeural', mei)
    await speak('Then someone closed the upper gate.', 'en-US-GuyNeural', jun)
    cmd = [
        'ffmpeg', '-y', '-i', str(RAW), '-i', str(mei), '-i', str(jun),
        '-filter_complex',
        '[1:a]adelay=900|900,volume=0.88[a1];'
        '[2:a]adelay=4400|4400,volume=0.88[a2];'
        '[a1][a2]amix=inputs=2:duration=longest:normalize=0,apad[a]',
        '-map', '0:v:0', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac',
        '-b:a', '128k', '-t', '8.5', '-movflags', '+faststart', str(OUT),
    ]
    subprocess.run(cmd, check=True)
    for temp in (mei, jun):
        temp.unlink(missing_ok=True)
    print(f'Added original dialogue track to {OUT}')

if __name__ == '__main__':
    asyncio.run(main())
