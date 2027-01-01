from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")

pairs = [
    ('"THE OLD WHARF BOAT HAS RIDDEN OUT FORTY STORMS.",',
     '"THE OLD BOAT HAS SEEN FORTY STORMS.",'),
    ('"A STIFF WIND IS RUNNING OFF THE FLATS. GOOD WEATHER FOR THE RUN.",',
     '"A STIFF WIND RUNS OFF THE FLATS. GOOD WEATHER FOR THE RUN.",'),
]
for old, new in pairs:
    assert old in t, old
    t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("sea lines tightened")
