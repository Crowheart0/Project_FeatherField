"""Original scores for the three additional travel regions. Uses the standard library."""
import argparse
import array
import math
import sys
import wave
from pathlib import Path

RATE = 22050
TAU = math.tau
ROOT = Path(__file__).resolve().parents[1]
TRACKS = ('nature-loop.wav', 'lake-reeds.wav', 'mountain-echo.wav', 'snow-bells.wav')


class Score:
    def __init__(self, pulse, length):
        self.pulse = pulse
        self.mix = array.array('d', [0]) * round(RATE * pulse * length)

    def note(self, beat, pitch, length, voice, gain):
        start = round(beat * self.pulse * RATE)
        duration = length * self.pulse
        frequency = 440 * 2 ** ((pitch - 69) / 12)
        for i in range(round(duration * RATE)):
            t = i / RATE
            phase = TAU * frequency * t
            # Every note has a short attack and release, even across the repeat.
            edge = min(1, t * 100, (duration - t) * 24)
            self.mix[(start + i) % len(self.mix)] += gain * edge * voice(phase, t, duration)

    def write(self, path):
        # Match the quiet forest recording; keep abundant peak headroom for the mix.
        rms = math.sqrt(sum(v*v for v in self.mix) / len(self.mix))
        scale = min(2300 / rms, 24500 / max(abs(v) for v in self.mix))
        samples = array.array('h', (round(v * scale) for v in self.mix))
        if sys.byteorder != 'little':
            samples.byteswap()
        with wave.open(str(path), 'wb') as target:
            target.setparams((1, 2, RATE, 0, 'NONE', 'not compressed'))
            target.writeframes(samples.tobytes())


def flute(phase, t, duration):
    vibrato = .24 * math.sin(TAU * 4.6 * t) * min(1, t * 3)
    reed = math.sin(phase + vibrato) + .18 * math.sin(2 * phase + vibrato)
    return reed * min(1, t * 9, (duration - t) * 6) * (.96 + .04 * math.cos(29 * t))


def drop(phase, t, duration):
    return math.exp(-12*t) * math.sin(phase + 2.6 * (1 - math.exp(-24*t)))


def pluck(phase, t, duration):
    body = math.sin(phase) + .32 * math.sin(2 * phase)
    string = .25 * math.sin(3 * phase) + .13 * math.sin(5 * phase)
    return math.exp(-3*t) * body + math.exp(-11*t) * string


def bell(phase, t, duration):
    return (math.exp(-1.6*t) * math.sin(phase) +
            .32 * math.exp(-3.9*t) * math.sin(2.71*phase) +
            .17 * math.exp(-6*t) * math.sin(4.16*phase))


def air(phase, t, duration):
    bloom = math.sin(math.pi * t / duration) ** 2
    return bloom * (.65 * math.sin(phase) + .35 * math.sin(phase*1.003 + .5))


def birdcall(phase, t, duration):
    # A short answering whistle with a falling pitch and a second harmonic.
    curve = phase * (1 - .16*t/duration)
    return math.sin(math.pi*t/duration)**2 * (math.sin(curve) + .12*math.sin(2*curve))


def lake_reeds():
    # Eight bars in 6/8. Each bar has two groups of three water drops.
    score = Score(.36, 48)
    roots = [62, 57, 59, 55, 62, 64, 57, 62]
    phrases = [
        [(0,74,2), (2,76,1), (3,78,2.3)], [(1,81,1.4), (3,78,2.4)],
        [(0,76,2.5), (3,74,1), (4,71,1.6)], [(1,69,3.5)],
        [(0,74,1), (1,78,1), (2,81,1), (3,83,2)],
        [(0,81,2.3), (3,76,2)], [(0,74,1.8), (2,71,1), (3,69,2.6)],
        [(0,74,4.4)],
    ]
    for bar, (root, phrase) in enumerate(zip(roots, phrases)):
        at = bar*6
        score.note(at-.55, root-12, 6.9, air, .36)
        for off, degree in [(0,0), (1,7), (2,12), (3,7), (5,14)]:
            score.note(at+off, root+degree, 1.8, drop, .21)
        for off, pitch, length in phrase:
            score.note(at+off, pitch, length, flute, .68)
        if bar in (1, 5):
            score.note(at+5.1, 94, .48, birdcall, .10)
            score.note(at+5.7, 98, .42, birdcall, .09)
    return score


def mountain_echo():
    # Six bars in 5/4. Low flute phrases cross a five-beat plucked ostinato.
    score = Score(.61, 30)
    roots = [50, 53, 48, 50, 55, 50]
    melody = [[62,65,67], [69,67,65], [60,62,65],
              [62,69,72], [70,67,65], [65,62,57]]
    for bar, (root, pitches) in enumerate(zip(roots, melody)):
        at = 5*bar
        for off, interval in [(0,0), (1,7), (1.5,12), (3,5), (4,7)]:
            score.note(at+off, root+interval, 2.2, pluck, .70 if off==0 else .43)
            score.note(at+off+.44, root+interval, 1.8, pluck, .13)
        for off, pitch, length in zip([.4, 2.3, 3.5], pitches, [1.6, .9, 1.3]):
            score.note(at+off, pitch, length, flute, .38)
        score.note(at-.7, root-12, 6.6, air, .23)
    return score


def snow_bells():
    # Six bars in slow 4/4. Off-beat bell answers ring across the bar lines.
    score = Score(.90, 24)
    harmony = [(47,54), (43,50), (50,57), (45,52), (43,54), (47,54)]
    chimes = [[(0,78),(2.5,83)], [(1.5,79)], [(0,81),(3,78)],
              [(.5,76),(2.5,73)], [(1,74),(3.5,78)], [(1,71)]]
    for bar, ((bass, fifth), phrase) in enumerate(zip(harmony, chimes)):
        at = bar*4
        score.note(at-1.25, bass, 6.5, air, .40)
        score.note(at-.65, fifth+12, 5.6, air, .19)
        for off, pitch in phrase:
            score.note(at+off, pitch, 3.5, bell, .57)
            score.note(at+off+.72, pitch, 2.5, bell, .09)
        if bar in (1, 4):
            score.note(at+3.00, 87, .34, birdcall, .08)
            score.note(at+3.46, 90, .30, birdcall, .065)
    return score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT/'resources/music')
    destination = parser.parse_args().output_dir
    destination.mkdir(exist_ok=True, parents=True)
    for filename, compose in zip(TRACKS[1:], (lake_reeds, mountain_echo, snow_bells)):
        path = destination / filename
        compose().write(path)
        print(path)


if __name__ == '__main__':
    main()
