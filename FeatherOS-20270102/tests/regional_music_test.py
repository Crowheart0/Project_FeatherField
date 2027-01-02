"""Offline verification of the seven PCM loops and their playback boundaries."""
import array
import hashlib
import math
import re
import struct
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from compose_region_music import RATE, TRACKS, lake_reeds, mountain_echo, snow_bells, homeward, seawatch, red_tide
from generate_resources import pack_music


class RegionMusicTest(unittest.TestCase):
    def test_bank_and_loops(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            pack_music(out)
            self.assertEqual(len(TRACKS),7)
            bank = (out/'music.pcm').read_bytes()
            offsets = [int(n) for n in re.findall(r'(\d+)u', (out/'music_bank.h').read_text())]
            self.assertEqual((len(offsets), offsets[0], offsets[-1]), (len(TRACKS)+1, 0, len(bank)))
            hashes = set()
            for index, name in enumerate(TRACKS):
                with self.subTest(name=name), wave.open(str(ROOT/'resources/music'/name)) as track:
                    self.assertEqual((track.getnchannels(), track.getsampwidth(), track.getframerate()), (1, 2, RATE))
                    self.assertGreater(track.getnframes(), RATE*8)
                    raw = track.readframes(track.getnframes())
                    samples = array.array('h')
                    samples.frombytes(raw)
                    if sys.byteorder!='little':
                        samples.byteswap()
                    packed = bytes(max(-128,min(127,(n+128)>>8)) & 255 for n in samples)
                    self.assertEqual(packed, bank[offsets[index]:offsets[index+1]])
                    hashes.add(hashlib.sha256(packed).digest())
                    self.assertLess(max(map(abs, samples)), 32000)
                    self.assertLess(abs(samples[0] - samples[-1]), 1000)
                    # Detect audible dropouts inside the loop as well as a dead track.
                    window = RATE//5
                    levels=[]
                    for i in range(0, len(samples)-window+1, window):
                        rms = math.sqrt(sum(n*n for n in samples[i:i+window])/window)
                        self.assertGreater(rms, 100)
                        levels.append(rms)
                    print(f'{name} minimum 200 ms RMS = {min(levels):.2f}')
            self.assertEqual(len(hashes), len(TRACKS))

    def test_procedural_scores_reproduce(self):
        with tempfile.TemporaryDirectory() as temp:
            composers=(lake_reeds, mountain_echo, snow_bells, homeward, seawatch, red_tide)
            self.assertEqual(len(TRACKS)-1, len(composers))
            for name, compose in zip(TRACKS[1:], composers):
                with self.subTest(name=name):
                    path = Path(temp)/name
                    compose().write(path)
                    with wave.open(str(path)) as generated, wave.open(str(ROOT/'resources/music'/name)) as published:
                        left = generated.readframes(generated.getnframes())
                        right = published.readframes(published.getnframes())
                    # Some libm implementations round a half-integer differently.
                    # Compare actual decoded samples to a one-quantization-step tolerance.
                    self.assertEqual(len(left), len(right))
                    for (a,), (b,) in zip(struct.iter_unpack('<h', left), struct.iter_unpack('<h', right)):
                        self.assertLessEqual(abs(a-b), 1)


if __name__ == '__main__':
    unittest.main()
