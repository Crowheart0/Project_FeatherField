"""Host-only importer tests with synthetic fixtures, not AI model output."""
import array, json, math, subprocess, sys, tempfile, unittest, wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from import_music import load_pcm, RATE
class MusicImportTest(unittest.TestCase):
    def test_conversion_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);source=p/'fixture.wav'
            samples=array.array('h',(int(4000*math.sin(2*math.pi*440*i/44100)) for i in range(441000)))
            with wave.open(str(source),'wb') as w:w.setparams((1,2,44100,0,'NONE','not compressed'));w.writeframes(samples.tobytes())
            subprocess.run([sys.executable,str(ROOT/'scripts/import_music.py'),str(source),'--provider','TestFixture','--output-dir',str(p/'output')],check=True,capture_output=True)
            pcm=load_pcm(p/'output/nature-loop.wav');self.assertEqual(len(pcm),RATE*9)
            self.assertLess(abs(pcm[0]-pcm[-1]),1000)
            meta=json.loads((p/'output/provenance.json').read_text());self.assertEqual(meta['provider'],'TestFixture')
            self.assertEqual(len(meta['output_sha256']),64)
    def test_reject_silence(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'silence.wav'
            with wave.open(str(p),'wb') as w:w.setparams((1,2,RATE,0,'NONE','not compressed'));w.writeframes(bytes(RATE*20))
            with self.assertRaisesRegex(ValueError,'silent'):load_pcm(p)
if __name__=='__main__':unittest.main()
