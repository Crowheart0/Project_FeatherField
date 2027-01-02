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
TRACKS = ('nature-loop.wav', 'lake-reeds.wav', 'mountain-echo.wav', 'snow-bells.wav',
          'homeward.wav', 'seawatch.wav', 'red-tide.wav')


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


def surf(phase, t, duration):
    """A breaker: low swells under a skin of hiss, never pitched enough to clash."""
    swell = .55 + .45 * math.sin(phase)
    grain = math.sin(phase * 19.7 + .31 * t) * math.sin(phase * 13.1 - .77 * t)
    edge = min(1, t * 2.2, (duration - t) * 1.4)
    return edge * swell * (.40 * grain + .60 * math.sin(phase * .5))


def mountain_echo():
    # Eight bars of slow 4/4 in G major pentatonic. Root, arpeggio and flute
    # all draw from the same five notes and the same I-IV-V cycle, so the
    # voices cannot rub against each other the way the old 5/4 draft did.
    score = Score(.88, 34)
    roots = [43, 48, 43, 50, 43, 48, 50, 43]
    harmony = [(59, 62), (60, 64), (59, 62), (57, 62),
               (59, 62), (60, 64), (57, 62), (59, 62)]
    melody = [[74, 71, 69], [67, 69, 71], [74, 76, 74], [71, 69, 67],
              [69, 71, 74], [76, 74, 67], [74, 71, 69], [67]]
    for bar, (root, (third, fifth), phrase) in enumerate(zip(roots, harmony, melody)):
        at = 4 * bar
        score.note(at - .9, root, 5.2, air, .26)
        for off, pitch, gain in ((0, root + 12, .44), (1, fifth, .26),
                                 (2, third + 12, .22), (3, fifth, .26)):
            score.note(at + off, pitch, 1.5, pluck, gain)
        if len(phrase) > 1:
            for i, pitch in enumerate(phrase):
                score.note(at + .5 + i * 1.15, pitch, 1.5, flute, .40)
        else:
            score.note(at + .5, phrase[0], 3.2, flute, .40)
        if bar in (3, 6):
            score.note(at + 3.2, 86, .30, birdcall, .07)
    # Carry a soft G under the last bell until the first bar returns.
    score.note(31.0, 43, 3.6, air, .065)
    score.note(31.0, 79, 3.2, bell, .22)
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


def homeward():
    # A parting song shared by two guides: slow 3/4, warm flute over soft air.
    score = Score(.92, 36)
    roots = [55, 53, 50, 55, 48, 50, 55, 53]
    melody = [[67, 69, 71], [72, 69, 67], [65, 67, 65], [62, 64, 67],
              [60, 62, 64], [65, 67, 69], [71, 69, 67], [64, 62, 60]]
    for bar, (root, phrase) in enumerate(zip(roots, melody)):
        at = 4*bar
        score.note(at-1.6, root-12, 6.4, air, .34)
        # Surf under the parting song: one long breaker per bar, overlapping the
        # next so the water never stops between phrases.
        score.note(at-.4, 30, 4.6, surf, .16)
        for off, interval in [(0,0), (1,7), (2.5,12)]:
            score.note(at+off, root+interval, 1.9, drop, .15)
        for off, pitch in enumerate(phrase):
            score.note(at+off*.92, pitch, 1.3, flute, .52)
        if bar in (2, 5):
            score.note(at+3.1, 90, .44, birdcall, .09)
            score.note(at+3.6, 94, .38, birdcall, .075)
        if bar in (6, 7):
            # The outro pads overlap the seam so every 200 ms window stays voiced.
            score.note(at+2.0, root-12, 6.0, air, .36)
            score.note(at+3.0, root+12, 2.8, flute, .36)
        if bar == 7:
            score.note(at+4.2, root+12, 2.6, bell, .30)
    return score


def seawatch():
    # A slow lilt in D major pentatonic for the pelagic run. A drone and one
    # breaker per bar hold the water under a flute that keeps returning to the
    # same three notes, so the loop can turn without a seam.
    score = Score(.86, 32)
    roots = [50, 55, 50, 57, 50, 55, 57, 50]
    melody = [[69, 71, 74], [71, 69, 66], [64, 66, 69], [71, 74, 76],
              [74, 71, 69], [66, 64, 62], [64, 66, 69], [74, 71, 69]]
    for bar, (root, phrase) in enumerate(zip(roots, melody)):
        at = 4 * bar
        score.note(at - 1.2, root - 12, 6.0, air, .30)
        score.note(at - .5, 27, 4.4, surf, .13)
        for off, interval in ((0, 0), (1.5, 7), (2.5, 12)):
            score.note(at + off, root + interval, 1.4, drop, .13)
        for i, pitch in enumerate(phrase):
            score.note(at + .4 + i * .95, pitch, 1.5, flute, .46)
        if bar in (3, 7):
            score.note(at + 3.2, 88, .40, birdcall, .075)
            score.note(at + 3.7, 91, .34, birdcall, .06)
    score.note(30.4, 62, 3.0, bell, .22)
    return score


def red_tide():
    """Liaoning radio. Eight bars of 6/8, paired whistles and a returning swell."""
    score=Score(.37,48)
    # D, Bm, G, Asus. The whistled answer descends into the opening D.
    chords=[(50,57,62),(47,54,59),(43,50,55),(45,52,57),
            (50,57,62),(43,50,55),(45,52,57),(50,57,62)]
    calls=[(74,78,81),(83,81,78),(79,76,74),(76,81,76),
           (78,81,86),(83,79,74),(81,76,74),(78,76,74)]
    for i,((root,fifth,octave),phrase) in enumerate(zip(chords,calls)):
        t=i*6
        score.note(t-.85,root,7.6,air,.34)
        score.note(t-1,26,8,surf,.067)
        for beat,pitch in [(0,octave),(2,fifth+12),(3,octave+12),(5,fifth+12)]:
            score.note(t+beat,pitch,2.8,pluck,.29 if beat==0 else .14)
        for beat,pitch,length in zip((.35,2.3,3.45),phrase,(2.1,1.05,2.25)):
            score.note(t+beat,pitch,length,flute,.35 if i%2==0 else .25)
        if i in (1,5):
            score.note(t+4.9,93,.48,birdcall,.085)
            score.note(t+5.5,90,.42,birdcall,.065)
        if i in (0,4,7): score.note(t,octave+12,4.7,bell,.11)
    return score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT/'resources/music')
    destination = parser.parse_args().output_dir
    destination.mkdir(exist_ok=True, parents=True)
    for filename, compose in zip(TRACKS[1:], (lake_reeds, mountain_echo, snow_bells,
                                              homeward, seawatch, red_tide)):
        path = destination / filename
        compose().write(path)
        print(path)


if __name__ == '__main__':
    main()
