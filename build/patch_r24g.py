from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")

pairs = [
    ('"A STIFF WIND IS RUNNING OFF THE FLATS. GOOD WEATHER FOR THE RUN.",',
     '"A STIFF WIND RUNS OFF THE FLATS.",'),
    ('"A STIFF WIND RUNS OFF THE FLATS. GOOD WEATHER FOR THE RUN.",',
     '"A STIFF WIND RUNS OFF THE FLATS.",'),
    ('"THE OLD BOAT HAS SEEN FORTY STORMS.",',
     '"FORTY STORMS BEHIND THIS BOAT.",'),
]
for old, new in pairs:
    if old in t:
        t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("sea greeting and place shortened")
