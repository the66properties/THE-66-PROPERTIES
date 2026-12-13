#!/usr/bin/env python3
"""Generate a warm, expressive English narration track for the 2D reel."""
import asyncio
from pathlib import Path
import edge_tts

TEXT = (
    'You know that warm light on your face? It left the Sun eight minutes and twenty seconds ago. '
    'Light races through space at nearly three hundred thousand kilometers per second. '
    'But Earth is one hundred and fifty million kilometers away. '
    'So this sunlight began its journey before this moment. '
    'Moonlight? Just over one second from the Moon to Earth. '
    'Look up. You are watching the past arrive.'
)

async def main():
    output = Path('V2/quick_2d/narration.mp3')
    await edge_tts.Communicate(
        TEXT, 'en-US-AriaNeural', rate='-3%', volume='+0%', pitch='+3Hz'
    ).save(str(output))
    print(f'Expressive narration saved: {output} ({output.stat().st_size} bytes)')

if __name__ == '__main__':
    asyncio.run(main())
