#!/usr/bin/env python3
"""Generate the original short narration track for the 2D sunlight reel."""
import asyncio
from pathlib import Path
import edge_tts

TEXT = (
    'The sunlight on you right now began its trip from the Sun about eight minutes and twenty seconds ago. '
    'Light moves incredibly fast, but Earth is about one hundred and fifty million kilometers away. '
    'So the Sun you see is a little late. '
    'Moonlight? About one-point-three seconds from the Moon to Earth. '
    'Space is a little bit of time travel.'
)

async def main():
    output = Path('V2/quick_2d/narration.mp3')
    await edge_tts.Communicate(TEXT, 'en-US-AriaNeural', rate='+2%', volume='+0%').save(str(output))
    print(f'Voiceover saved: {output} ({output.stat().st_size} bytes)')

if __name__ == '__main__':
    asyncio.run(main())
