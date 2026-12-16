#!/usr/bin/env python3
"""Build the compact Opus sets: 24 kbps speech encoding with leading and trailing silence trimmed.

Requires Python 3, ffmpeg (with libopus) and ffprobe. Each compact folder is derived from the
48 kbps Opus folder of the same set; the source folders are never modified. A file is re-encoded
only when its output is missing or older than its source, so the script can be rerun after a
source changes.

Trimming keeps 50 ms before the first and 100 ms after the last sound above -50 dBFS, so the
attack and release of every syllable stay intact. Clips that would come out shorter than 150 ms
are encoded untrimmed instead.

    python3 scripts/encode_compact.py            # all sets
    python3 scripts/encode_compact.py --check    # verify outputs only
"""
import argparse
import concurrent.futures
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SETS = {
    'mandarin_syllables_voice1_opus_48k': 'mandarin_syllables_voice1_opus_24k',
    'mandarin_syllables_voice2_opus_48k': 'mandarin_syllables_voice2_opus_24k',
    'mandarin_words_opus_48k': 'mandarin_words_opus_24k',
}
BITRATE = '24k'
TRIM = ('silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,'
        'areverse,'
        'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.1,'
        'areverse')
MIN_SECONDS = 0.15


def run(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def duration(path: Path) -> float:
    info = json.loads(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', str(path)))
    return float(info['format']['duration'])


def encode(source: Path, dest: Path) -> tuple[float, float]:
    """Encodes [source] into [dest]; returns (source seconds, output seconds)."""
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp) / dest.name
        for trim in (True, False):
            args = ['ffmpeg', '-v', 'error', '-xerror', '-y', '-threads', '1', '-i', str(source)]
            if trim:
                args += ['-af', TRIM]
            args += ['-map_metadata', '-1', '-vn', '-ac', '1', '-c:a', 'libopus', '-b:a', BITRATE,
                     '-application', 'voip', str(out)]
            run(*args)
            if not trim or duration(out) >= MIN_SECONDS:
                break
        shutil.copyfile(out, dest)   # atomic enough: a partial output never has the final name
    return duration(source), duration(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--check', action='store_true', help='only verify that every source has an output')
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    for program in ('ffmpeg', 'ffprobe'):
        if not shutil.which(program):
            parser.error(f'{program} is required')

    for src_name, dst_name in SETS.items():
        src, dst = ROOT / src_name, ROOT / dst_name
        sources = sorted(src.glob('*.opus'))
        if args.check:
            missing = [p.name for p in sources if not (dst / p.name).exists()]
            extra = sorted({p.name for p in dst.glob('*.opus')} - {p.name for p in sources})
            assert not missing and not extra, (dst_name, missing[:5], extra[:5])
            print(f'{dst_name}: {len(sources)} files OK')
            continue
        dst.mkdir(exist_ok=True)
        for stale in sorted({p.name for p in dst.glob('*.opus')} - {p.name for p in sources}):
            (dst / stale).unlink()
        todo = [p for p in sources if not (dst / p.name).exists() or (dst / p.name).stat().st_mtime < p.stat().st_mtime]
        before = after = 0.0
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for i, (a, b) in enumerate(pool.map(lambda p: encode(p, dst / p.name), todo), 1):
                before += a
                after += b
                if i % 1000 == 0:
                    print(f'{dst_name}: {i}/{len(todo)}', flush=True)
        for extra in ('ATTRIBUTION.txt', 'LICENSE', 'LICENSE.txt', 'README.md'):
            if (src / extra).exists():
                shutil.copyfile(src / extra, dst / extra)
        size_src = sum(p.stat().st_size for p in sources)
        size_dst = sum(p.stat().st_size for p in dst.glob('*.opus'))
        print(f'{dst_name}: encoded {len(todo)} of {len(sources)}; '
              f'{size_dst / 1e6:.1f} MB from {size_src / 1e6:.1f} MB ({100 * size_dst / max(size_src, 1):.0f}%)'
              + (f'; {before:.0f} s of audio trimmed to {after:.0f} s' if todo else ''), flush=True)


if __name__ == '__main__':
    main()
