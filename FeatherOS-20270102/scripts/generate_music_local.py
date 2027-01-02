#!/usr/bin/env python3
"""Optional free MusicGen inference. Ordinary Linux game builds never load a model."""
import argparse, datetime, hashlib, json, os, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROMPT=('Peaceful instrumental ambient music for birdwatching in a forest at sunrise. '
        'Soft flute melodies like songbirds answering each other, delicate wooden mallets, '
        'gentle acoustic harp, warm sustained harmonies. Quiet distant birds chirping, '
        'leaves rustling in a soft breeze, a natural woodland atmosphere. Slow spacious '
        'pentatonic melody, calm and curious, soft dynamics, no drums, no vocals, no speech. '
        'A continuous gentle musical bed suitable for a relaxing nature exploration game.')
def main():
    p=argparse.ArgumentParser();p.add_argument('--seconds',type=int,default=24);p.add_argument('--seed',type=int,default=20261127)
    p.add_argument('--threads',type=int,default=6);p.add_argument('--revision');a=p.parse_args()
    if not 10<=a.seconds<=29:p.error('MusicGen single generation must be 10..29 seconds here')
    # Reuse existing numeric/PyTorch installation, isolate optional text-model packages.
    import numpy as np
    import torch
    import soundfile as sf
    local=ROOT/'.local-music-lib'
    if local.exists():sys.path.insert(0,str(local))
    os.environ.setdefault('HF_HUB_DISABLE_XET','1')
    os.environ.setdefault('HF_HUB_DISABLE_SYMLINKS_WARNING','1')
    from huggingface_hub import model_info
    from transformers import T5Tokenizer, MusicgenForConditionalGeneration, set_seed
    model_id='facebook/musicgen-small';revision=a.revision or model_info(model_id).sha
    cache=ROOT/'.cache-music';out=ROOT/'resources/music';out.mkdir(parents=True,exist_ok=True)
    device='cuda' if torch.cuda.is_available() else 'cpu'
    torch.set_num_threads(a.threads);set_seed(a.seed)
    print(f'Loading {model_id}@{revision} on {device}; no API subscription or generation charge.',flush=True)
    tokenizer=T5Tokenizer.from_pretrained(model_id,revision=revision,cache_dir=str(cache))
    model=MusicgenForConditionalGeneration.from_pretrained(model_id,revision=revision,cache_dir=str(cache),use_safetensors=True)
    model=model.to(device).eval()
    inputs=tokenizer([PROMPT],padding=True,return_tensors='pt').to(device)
    print(f'Generating {a.seconds}s; seed={a.seed}',flush=True);start=time.monotonic()
    with torch.inference_mode():
        audio=model.generate(**inputs,do_sample=True,guidance_scale=3,max_new_tokens=a.seconds*50)
    values=audio[0,0].float().cpu().numpy();rate=model.config.audio_encoder.sampling_rate
    if not np.isfinite(values).all() or np.sqrt(np.mean(values**2))<1e-4:raise RuntimeError('Invalid or silent generated audio')
    target=out/'musicgen-original.wav';sf.write(target,values,rate,subtype='PCM_16')
    metadata={'model':model_id,'revision':revision,'seed':a.seed,'prompt':PROMPT,'sample_rate':rate,
              'duration_seconds':len(values)/rate,'elapsed_seconds':time.monotonic()-start,'device':device,
              'torch_version':torch.__version__,'model_weights_license':'CC-BY-NC-4.0',
              'model_card':'https://huggingface.co/facebook/musicgen-small','paid_service_used':False,
              'generated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
    (out/'generation.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
    (out/'generation-prompt.txt').write_text(PROMPT+'\n')
    print(f'Generated {target}: {len(values)/rate:.2f}s in {time.monotonic()-start:.1f}s',flush=True)
if __name__=='__main__':main()
