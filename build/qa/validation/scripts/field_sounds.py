"""Original field Foley. Render a small, deterministic mono sample bank at build time."""
import math
import random
import struct

RATE = 22050
# A layer is (start in seconds, length, opening Hz, closing Hz, level, timbre).
def tone(at, length, low, high, level=.4):
    return (at, length, low, high, level, "tone")

def rustle(at, length, low, high, level=.4):
    return (at, length, low, high, level, "noise")

def chord(notes, gap=.066):
    return [tone(i * gap, .13, hz, hz * .99, .45) for i, hz in enumerate(notes)]

click = [rustle(0,.022,3100,880,.85), tone(.004,.027,370,165,.45),
         rustle(.047,.026,2200,610,.52)]
cues = {
    "PAGE": [rustle(0,.055,2800,1100), rustle(.028,.044,1200,300,.32)],
    "CLOTH": [rustle(0,.09,1400,380,.5), tone(.035,.04,660,720,.12)],
    "STEP": [rustle(0,.048,850,220,.35),tone(0,.038,110,67,.28)],
    "WATER": [rustle(0,.082,1250,250,.28),tone(.025,.085,480,1080,.29)],
    "WINGS": [rustle(i*.079,.075,1700-i*190,290,.69-i*.10) for i in range(4)],
    "CALL": [tone(0,.09,1450,2300,.32),tone(.133,.100,2150,1350,.26)],
    "TALK": [tone(0,.039,360,480,.30),tone(.046,.036,520,430,.19)],
    "LOCK": chord([740,1110],.042),
    "SHUTTER": click,
    "GOLD": click + [tone(.079,.15,1046,1046),tone(.16,.20,1568,1568,.32)],
    "BADGE": click + [tone(.09+i*.081,.17,h,h*.998,.36) for i,h in enumerate([659,831,988,1318])],
    "MISS": [tone(0,.09,328,196,.45), rustle(.07,.055,560,140,.27)],
    "REST": chord([440,370,294],.10),
    "TRAVEL": chord([392,494,587,784],.074),
    "FREE": chord([523,659,784,1046],.06),
    "PEEK": [tone(0,.052,570,860,.36),rustle(.01,.053,2700,800,.2)],
    # The swell under the deck: a deep wash that builds and falls away.
    "SURF": [tone(0,.95,86,62,.20),rustle(.06,.88,520,150,.22),rustle(.34,.56,1150,240,.13)],
    # The keepsake chime: three glassy notes that ring out, unlike the badge fanfare.
    "GIFT": [tone(0,.13,1320,1300,.30),tone(.085,.19,1760,1740,.26),
             tone(.19,.34,2640,2600,.17),rustle(.02,.10,5200,2600,.09)],
}

def write_bank(out):
    # The offset list starts with an empty cue for FX_NONE.
    offsets = [0, 0]
    bank = bytearray()
    for seed, layers in enumerate(cues.values()):
        rng = random.Random(201 + seed)
        size = 1 + int(RATE * max(at + duration for at,duration,*_ in layers))
        sound = [0.] * size
        for at,duration,low,high,level,timbre in layers:
            start = round(at * RATE)
            samples = int(duration * RATE)
            phase = filtered = 0.
            for n in range(min(samples, size-start)):
                t = n / samples
                frequency = low + (high-low)*t
                phase += 2 * math.pi * frequency / RATE
                if timbre == 'noise':
                    filtered += min(.9,2*math.pi*frequency/RATE)*(rng.uniform(-1,1)-filtered)
                    signal = filtered * 2.4
                else:
                    signal = math.sin(phase) + .09*math.sin(phase*2)
                env = min(1,n/45) * (1-t)**1.35
                sound[start+n] += signal * env * level
        bank.extend(struct.pack('<' + str(size) + 'h',
                    *(round(max(-1,min(1,value))*11800) for value in sound)))
        offsets.append(len(bank)//2)
    (out/'effects.pcm').write_bytes(bank)
    (out/'effects_bank.h').write_text('static const unsigned fx_offsets[] = {'+
                                       ','.join(map(str,offsets))+'};\n')
