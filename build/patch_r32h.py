"""Round 32: refresh the mGBA cart assertion to current title/about/sea strings."""
from pathlib import Path

p = Path("src/game/check_mgba.py")
t = p.read_text(encoding="utf-8")
old = "    assert b'12 MAPS / 4 REGIONS / 30 BIRDS' in (ROOT/'build/feather.gba').read_bytes(), 'old title screen in cartridge'"
new = """    cart = (ROOT/'build/feather.gba').read_bytes()
    for marker in (b'FEATHER FIELD', b'BIRDING NOTES', b'CROWPAW@2026', b'SEAWATCH'):
        assert marker in cart, 'cartridge is missing current screen text: ' + marker.decode()"""
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("mgba assertion refreshed")
