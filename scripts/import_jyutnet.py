#!/usr/bin/env python3
"""Import pinned Jyut.net syllables without a runtime manifest.

Requires Python 3, ffmpeg and ffprobe. Source metadata and the archive are
temporary; --verify-only rechecks existing outputs against upstream hashes.
"""
import argparse
import concurrent.futures
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
REVISION = '4f4204b03a3694cb4451ffeda064bc1e6c71629f'
REPO = 'jyutnet/jyutnet-cantonese-syllables'
OPUS = ROOT / 'cantonese_syllables_voice1_opus_24k'
AAC = ROOT / 'cantonese_syllables_voice1_aac_48k'
COUNT = 5358
ATTRIBUTION = f'''Cantonese syllable recordings — 粵音資料集叢 (Jyut.net)

Attribution: 粵音資料集叢
Source: https://github.com/{REPO}
Pinned revision: {REVISION}
License: Creative Commons Attribution-ShareAlike 4.0 International
https://creativecommons.org/licenses/by-sa/4.0/
Full legal text: CC-BY-SA-4.0.txt (included in this directory)

Speaker: native Hong Kong male, upstream speaker ID kt (voice 1 here).
Filenames preserve the upstream Jyutping syllable and tone; directories flattened.
Opus edition: original Ogg Opus files, mono, 24 kbps; bytes unchanged.
AAC edition: converted from those Opus files to AAC-LC, mono, 24 kHz, 48 kbps.
No trimming, normalization, spelling corrections or gap substitutions applied.
This repository is not affiliated with the original provider.
'''


def download(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def blob_hash(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def run(*args):
    return subprocess.run(args, capture_output=True, check=True).stdout


def check_pair(item):
    name, expected = item
    opus = OPUS / name
    aac = AAC / (Path(name).stem + '.m4a')
    assert blob_hash(opus.read_bytes()) == expected, f'Source changed: {name}'
    durations = []
    for path in (opus, aac):
        info = json.loads(run('ffprobe', '-v', 'error', '-show_streams',
                              '-show_format', '-of', 'json', str(path)))
        assert len(info['streams']) == 1, path
        stream = info['streams'][0]
        assert stream['channels'] == 1, path
        assert stream['codec_name'] == ('opus' if path == opus else 'aac'), path
        if path == aac:
            assert stream['profile'] == 'LC' and stream['sample_rate'] == '24000', path
        # Decode the complete clip. Count actual samples, excluding codec metadata.
        raw = run('ffmpeg', '-v', 'error', '-xerror', '-threads', '1',
                  '-i', str(path), '-ac', '1', '-ar', '24000', '-f', 's16le', '-')
        assert raw, f'Empty audio: {path}'
        durations.append(len(raw) / (2 * 24000))
    delta = abs(durations[1] - durations[0])
    # One AAC frame at 24 kHz is 42.7 ms; allow at most two padding frames.
    assert delta <= 2 * 1024 / 24000, (name, durations)
    return delta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-only', action='store_true')
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    for program in ('ffmpeg', 'ffprobe'):
        if not shutil.which(program):
            parser.error(f'{program} is required')
    tree = json.loads(download(f'https://api.github.com/repos/{REPO}/git/trees/{REVISION}?recursive=1'))
    assert not tree.get('truncated'), 'Incomplete upstream inventory'
    entries = [x for x in tree['tree'] if x['path'].startswith('sound/') and x['path'].endswith('.opus')]
    expected = {Path(x['path']).name: x['sha'] for x in entries}
    assert len(entries) == len(expected) == COUNT, 'Unexpected count or filename collision'
    if not args.verify_only:
        OPUS.mkdir(exist_ok=True)
        AAC.mkdir(exist_ok=True)
        archive = download(f'https://codeload.github.com/{REPO}/tar.gz/{REVISION}')
        with tarfile.open(fileobj=io.BytesIO(archive), mode='r:gz') as source:
            members = {m.name.split('/', 1)[1]: m for m in source.getmembers() if '/' in m.name}
            for entry in entries:
                data = source.extractfile(members[entry['path']]).read()
                assert blob_hash(data) == entry['sha'], entry['path']
                dest = OPUS / Path(entry['path']).name
                dest.write_bytes(data)
        print(f'Imported and hash-verified {COUNT} original Opus files.', flush=True)

        def encode(name):
            dest = AAC / (Path(name).stem + '.m4a')
            # Atomic replacement prevents a partial encoder output appearing complete.
            with tempfile.TemporaryDirectory() as temp:
                output = Path(temp) / dest.name
                run('ffmpeg', '-v', 'error', '-xerror', '-y', '-threads', '1',
                    '-i', str(OPUS / name), '-map_metadata', '-1', '-vn',
                    '-ac', '1', '-ar', '24000', '-c:a', 'aac', '-profile:a', 'aac_low',
                    '-b:a', '48k', '-movflags', '+faststart', str(output))
                shutil.copyfile(output, dest)

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for i, _ in enumerate(pool.map(encode, sorted(expected)), 1):
                if i % 1000 == 0:
                    print(f'Encoded {i}/{COUNT} AAC files.', flush=True)
        license_text = download('https://raw.githubusercontent.com/spdx/license-list-data/main/text/CC-BY-SA-4.0.txt')
        assert b'Attribution-ShareAlike 4.0' in license_text
        for folder in (OPUS, AAC):
            (folder / 'ATTRIBUTION.txt').write_text(ATTRIBUTION, encoding='utf-8')
            (folder / 'CC-BY-SA-4.0.txt').write_bytes(license_text)
    assert {p.name for p in OPUS.glob('*.opus')} == set(expected)
    assert {p.stem for p in AAC.glob('*.m4a')} == {Path(n).stem for n in expected}
    for folder in (OPUS, AAC):
        assert (folder / 'ATTRIBUTION.txt').read_text(encoding='utf-8') == ATTRIBUTION
        assert b'Attribution-ShareAlike 4.0' in (folder / 'CC-BY-SA-4.0.txt').read_bytes()
    deltas = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for i, delta in enumerate(pool.map(check_pair, sorted(expected.items())), 1):
            deltas.append(delta)
            if i % 1000 == 0:
                print(f'Verified {i}/{COUNT} pairs.', flush=True)
    print(json.dumps(dict(files_per_format=COUNT,
                         opus_bytes=sum(p.stat().st_size for p in OPUS.glob('*.opus')),
                         aac_bytes=sum(p.stat().st_size for p in AAC.glob('*.m4a')),
                         max_decoded_duration_delta_ms=round(max(deltas) * 1000, 3)), indent=2))


if __name__ == '__main__':
    main()
