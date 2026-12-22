"""Validate a Panda-Voice-Dataset .tar.gz archive against the MUST standard.

Checks:
  1. Single root prefix: panda_<noemotive|emotive>_<m|f>_<lang>_<spk_n>
  2. Required files: metadata.csv, metadata.jsonl, stats.json, wavs/*.wav
  3. Exact 9-column schema in metadata.csv (pipe-delimited, QUOTE_NONE)
  4. Spot-checked (or full) WAV headers: 48,000 Hz, Mono (1 ch), PCM_16

Usage:
  python validate_archive.py path/to/Panda_Hindi_Male_1.tar.gz
  python validate_archive.py path/to/archive.tar.gz --check-all-wavs
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import tarfile
import wave

EXPECTED_COLS = [
    "audio_path",
    "text",
    "speaker_id",
    "gender",
    "language",
    "emotion",
    "style",
    "duration",
    "sample_rate",
]
PREFIX_RE = re.compile(r"^panda_(noemotive|emotive)_(m|f)_[a-z]+_[1-9][0-9]*$")


def validate_tar(tar_path: str, check_all_wavs: bool = False) -> None:
    issues: list[str] = []
    wav_checked = 0

    with tarfile.open(tar_path, "r:gz") as tf:
        members = tf.getmembers()
        names = [m.name for m in members if m.isfile()]
        roots = {n.split("/", 1)[0] for n in names if "/" in n}

        if len(roots) != 1:
            issues.append(f"Expected 1 root prefix folder, found: {sorted(roots)}")
            prefix = sorted(roots)[0] if roots else ""
        else:
            prefix = next(iter(roots))
            if not PREFIX_RE.match(prefix):
                issues.append(f"Root prefix '{prefix}' does not match standard pattern.")

        required = {
            f"{prefix}/metadata.csv",
            f"{prefix}/metadata.jsonl",
            f"{prefix}/stats.json",
        }
        missing = sorted(required - set(names))
        if missing:
            issues.append(f"Missing required files: {missing}")

        csv_member = f"{prefix}/metadata.csv"
        if csv_member in names:
            raw = tf.extractfile(csv_member).read().decode("utf-8")
            reader = csv.DictReader(io.StringIO(raw), delimiter="|", quoting=csv.QUOTE_NONE)
            if reader.fieldnames != EXPECTED_COLS:
                issues.append(f"Invalid CSV header: {reader.fieldnames} (expected {EXPECTED_COLS})")
            rows = list(reader)
            print(f"metadata.csv rows: {len(rows)}")

        stats_member = f"{prefix}/stats.json"
        if stats_member in names:
            stats = json.loads(tf.extractfile(stats_member).read().decode("utf-8"))
            print(f"stats.json clips={stats.get('total_clips')} hours={stats.get('total_hours')}")

        wav_members = [m for m in members if m.isfile() and m.name.startswith(f"{prefix}/wavs/") and m.name.endswith(".wav")]
        print(f"wavs found: {len(wav_members)}")
        limit = len(wav_members) if check_all_wavs else min(20, len(wav_members))

        for m in wav_members[:limit]:
            with wave.open(io.BytesIO(tf.extractfile(m).read()), "rb") as wf:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                sw = wf.getsampwidth()
                if (sr, ch, sw) != (48000, 1, 2):
                    issues.append(f"Bad WAV spec in {m.name}: sr={sr}, ch={ch}, sampwidth={sw}")
            wav_checked += 1

    print(f"WAV headers verified: {wav_checked}")
    if issues:
        print("FAILED:")
        for item in issues:
            print("  -", item)
        sys.exit(1)
    print("PASS: Archive matches Panda-Voice-Dataset MUST standard.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("tar_path", help="Path to .tar.gz archive")
    parser.add_argument("--check-all-wavs", action="store_true", help="Verify every WAV header")
    args = parser.parse_args()
    validate_tar(args.tar_path, check_all_wavs=args.check_all_wavs)

