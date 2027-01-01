from pathlib import Path

p = Path('src/game/field_sound.h')
t = p.read_text()
t2 = t.replace('FX_FREE, FX_PEEK, FX_COUNT', 'FX_FREE, FX_PEEK, FX_SURF, FX_COUNT')
assert t2 != t
p.write_text(t2)

s = Path('scripts/field_sounds.py').read_text()
old = '    "PEEK": [tone(0,.052,570,860,.36),rustle(.01,.053,2700,800,.2)],\n'
new = old + ('    # The swell under the deck: a deep wash that builds and falls away.\n'
             '    "SURF": [tone(0,.95,86,62,.20),rustle(.06,.88,520,150,.22),'
             'rustle(.34,.56,1150,240,.13)],\n')
assert old in s
Path('scripts/field_sounds.py').write_text(s.replace(old, new, 1))
print('enum + cue updated')
