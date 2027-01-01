from pathlib import Path

root = Path(__file__).resolve().parent.parent
p=root/'scripts/generate_resources.py'; t=p.read_text(encoding='utf-8')
old="""def pack_music(out):
    offsets=[0]
    bank=bytearray()
    for index, name in enumerate(TRACKS):
        path=ROOT/'resources/music'/name
        if index==0 and not path.exists():
            print('Music: nature-loop.wav missing; using procedural Quiet Canopy fallback')
            pcm=canopy_fallback()
        else:
            pcm=load_pcm(path).tobytes()
        bank.extend(pcm)
        offsets.append(len(bank))
        print(f'Music {index}: {name}, {len(pcm)//2} frames')"""
new="""def pack_music(out):
    offsets=[0]
    bank=bytearray()
    for index, name in enumerate(TRACKS):
        path=ROOT/'resources/music'/name
        if index==0 and not path.exists():
            print('Music: nature-loop.wav missing; using procedural Quiet Canopy fallback')
            pcm=canopy_fallback()
        else:
            pcm=load_pcm(path).tobytes()
        # Signed 8-bit mono PCM halves the embedded ROM size; the kernel shifts
        # each byte back up to the 16-bit mixer scale.
        count=len(pcm)//2
        for i in range(0,len(pcm),2):
            v=pcm[i]|(pcm[i+1]<<8)
            if v>=32768:v-=65536
            q=(v+128)>>8
            if q>127:q=127
            if q<-128:q=-128
            bank.append(q&255)
        offsets.append(len(bank))
        print(f'Music {index}: {name}, {count} frames, 8-bit')"""
assert old in t
p.write_text(t.replace(old,new,1),encoding='utf-8')

p=root/'tests/regional_music_test.py'; t=p.read_text(encoding='utf-8')
t=t.replace("            self.assertEqual((len(offsets), offsets[0], offsets[-1]), (6, 0, len(bank)))",
            "            self.assertEqual((len(offsets), offsets[0], offsets[-1]), (len(TRACKS)+1, 0, len(bank)))")
t=t.replace("""                    raw = track.readframes(track.getnframes())
                    self.assertEqual(raw, bank[offsets[index]:offsets[index+1]])
                    hashes.add(hashlib.sha256(raw).digest())
                    samples = array.array('h')
                    samples.frombytes(raw)
                    if sys.byteorder!='little':
                        samples.byteswap()
                    self.assertLess(max(map(abs, samples)), 32000)""",
"""                    raw = track.readframes(track.getnframes())
                    samples = array.array('h')
                    samples.frombytes(raw)
                    if sys.byteorder!='little':
                        samples.byteswap()
                    packed = bytes(max(-128,min(127,(n+128)>>8)) & 255 for n in samples)
                    self.assertEqual(packed, bank[offsets[index]:offsets[index+1]])
                    hashes.add(hashlib.sha256(packed).digest())
                    self.assertLess(max(map(abs, samples)), 32000)""")
t=t.replace("            self.assertEqual(len(hashes), 5)", "            self.assertEqual(len(hashes), len(TRACKS))")
p.write_text(t,encoding='utf-8')
print('music generator updated')
