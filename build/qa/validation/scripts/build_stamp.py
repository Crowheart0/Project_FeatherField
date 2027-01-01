"""Bind the ARM image to its source inputs, including the linked test code."""
import hashlib
import json
from pathlib import Path

ARTIFACTS=('kernel.elf','feather.gba','music.pcm','effects.pcm')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs(root):
    patterns=('src/*/*.c','src/*/*.h','src/*/*.S','src/*/*.ld','tests/*.c','tests/*.h',
              'resources/game/*.py','resources/music/*.wav','docs/province-bird-catalog.json',
              'scripts/build*.py','scripts/check_species.py','scripts/compose_region_music.py',
              'scripts/generate_resources.py','scripts/field_sounds.py','scripts/import_music.py')
    files=sorted({p for pattern in patterns for p in root.glob(pattern)})
    return {p.relative_to(root).as_posix():digest(p) for p in files}


def test_inputs(root):
    patterns=('scripts/*cases.py','scripts/test.py','scripts/device_audit.py','scripts/qemu_session.py',
              'scripts/run.py','scripts/evidence.py','scripts/check_collection.py','scripts/check_rewards.py',
              'tests/*.json')
    return {p.relative_to(root).as_posix():digest(p) for pattern in patterns for p in sorted(root.glob(pattern))}


def artifacts(root):
    return {n:digest(root/'build'/n) for n in ARTIFACTS}


def current(root):
    try:
        stamp=json.loads((root/'build/inputs.json').read_text())
        return stamp==dict(sources=inputs(root),sha256=artifacts(root))
    except (FileNotFoundError,ValueError):
        return False

