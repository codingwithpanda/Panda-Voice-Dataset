# Panda-Voice-Dataset — Future Release & Living-Corpus Update Playbook

Whenever you expand the dataset (e.g., adding proper **Female Drama-3 Hindi**, new languages, more speakers, or an **ASR WER/CER audit**), follow this exact order so **Hugging Face, GitHub, Zenodo, and ResearchGate** stay 100% synchronized with **zero broken DOIs**.

---

## Golden Rule: Concept DOI vs. Version DOI
- **Concept DOI (`10.5281/zenodo.25519594`)**: **NEVER changes.** Always redirects to the *latest* released version. Put this on your main HF card, resume, portfolio, and general citations.
- **Version DOI (auto-minted per GitHub Release)**: **Immutable snapshot** (e.g., `v1.0.0 → 25519595`, `v1.1.0 → 25540484`, etc.). Cite this inside a specific paper PDF so experiments stay reproducible forever.

---

## Step-by-Step Order for Every New Release (e.g., `v1.4.0` or `v2.0.0`)

### 1. Hugging Face (`adityapanda2608112/Panda-Voice-Dataset`)
- Append new speakers strictly at `max_existing + 1` (unpadded integers `1, 2, 3...`).
- Master new audio to **48 kHz Mono `PCM_16`** (`-20 dBFS` RMS, `-1.0 dBFS` peak ceiling, `40 Hz` HPF).
- Run a fresh live byte audit (`total_archives`, `total_bytes`, per-language counts) and quality benchmark (`panda_quality_benchmark.ipynb`).
- Update `README.md` to the new version tag (keep clean generic commit messages).

### 2. GitHub (`codingwithpanda/Panda-Voice-Dataset`)
- Replace `benchmarks/` CSV/JSON + regenerated editorial charts in `assets/benchmarks/`.
- Update `CHANGELOG.md` (put any before/after deltas **only** here), `CITATION.cff` (`version`, `date-released`), and `.zenodo.json`.
- Publish a new **GitHub Release** with tag **`v1.4.0`** (or **`v2.0.0`**).

### 3. Zenodo (Automatic!)
- Wait ~1–3 minutes after the GitHub Release — Zenodo auto-archives that tag and mints a **new Version DOI** (`v1.4.0`).
- Confirm the **Concept DOI** (`10.5281/zenodo.25519594`) now points to `v1.4.0`.
- *(Optional)* Upload the matching research paper PDF as a separate Zenodo **Preprint / Technical Report** linked as *Is supplement to* the Concept DOI.

### 4. ResearchGate (2 Clean Options!)
Choose based on how big the update is:

| Update Size | Example | What to Do on ResearchGate |
| :--- | :--- | :--- |
| **Minor / Patch** (`v1.3.1`, `v1.4.0`) | Adding 1–2 speakers (e.g., Hindi Female Drama-3), fixing metadata, refreshing charts | Open your **existing** Preprint/Technical Report → **`More → Update / Add new version`** (uploads new PDF on the **same ResearchGate page** — keeps all reads, citations, and followers!) |
| **Major Milestone** (`v2.0.0`) | Adding 10+ new languages, doubling corpus size, full ASR WER/CER benchmark, human MUSHRA listening test | Publish a **new** Technical Report / Preprint titled *"... (v2.0)"* linked to the `v2.0.0` Version DOI, and list both under one ResearchGate **Project** (*Panda-Voice-Dataset*) |

### 5. Rebuilding This Paper PDF in 2 Seconds
1. Replace `live_v130_audit.json` & `panda_quality_report_v1.3.0/` CSVs with the new release files.
2. Re-run `rebuild_all_figures.py` + `build_tables_data.py` (auto-updates ALL 10 vector plates + Table 1 + Appendix A!).
3. Update the version string & key prose deltas in `paper_v1.3.0/typst/paper.typ`.
4. Run `typst.compile(...)` → fresh vector PDF in **< 1 second**.

---

## ResearchGate First-Time Upload Checklist (`v1.3.0`)
- **Type:** `Preprint` (or `Technical Report`)
- **File:** `Panda-Voice-Dataset_v1.3.0_Research_Paper.pdf`
- **Title:** `Panda-Voice-Dataset: A Standardized 48 kHz Multilingual and Expressive Speech Corpus Across 28 Languages`
- **Author:** `Aditya Panda` (link ORCID `0009-0009-4376-1743`)
- **DOI:** `10.5281/zenodo.25519594` (link only if ResearchGate accepts external Concept DOI; otherwise paste in description/links!)
- **Keywords:** `Speech Corpus`, `Text-to-Speech`, `Multilingual Speech`, `Expressive Prosody`, `Indic Languages`, `48 kHz Audio`, `DNSMOS P.835`, `Speaker Verification`
- **Date:** `December 24, 2026`
- **License / Access Note:** `PVRL-1.0 (Non-commercial research; dataset hosted under gated access on Hugging Face)`

