<p align="center">
  <img src="./assets/banner.png" alt="Panda-Voice-Dataset" width="100%" />
</p>

<div align="center">

| ![Author](https://img.shields.io/badge/Author-Aditya%20Panda-1D4E89?style=for-the-badge&labelColor=111827) | [![ORCID](https://img.shields.io/badge/ORCID-0009--0009--4376--1743-2A6F5E?style=for-the-badge&labelColor=111827&logo=orcid&logoColor=A6CE39)](https://orcid.org/0009-0009-4376-1743) | [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25519594-0F4C81?style=for-the-badge&labelColor=111827)](https://doi.org/10.5281/zenodo.25519594) |
| :---: | :---: | :---: |

| ![Version](https://img.shields.io/badge/Version-v1.4.0-374151?style=for-the-badge&labelColor=111827) | ![Languages](https://img.shields.io/badge/Languages-28-1D4E89?style=for-the-badge&labelColor=111827) | ![Archives](https://img.shields.io/badge/Archives-1%2C305-374151?style=for-the-badge&labelColor=111827) |
| :---: | :---: | :---: |

| ![Size](https://img.shields.io/badge/Size-680.25%20GB-2A6F5E?style=for-the-badge&labelColor=111827) | ![Format](https://img.shields.io/badge/Audio-48%20kHz%20Mono%20PCM__16-1D4E89?style=for-the-badge&labelColor=111827) | [![License](https://img.shields.io/badge/License-PVRL--1.0-92400E?style=for-the-badge&labelColor=111827)](./LICENSE) |
| :---: | :---: | :---: |

</div>

<br/>

Official documentation, schema specification, licensing, citation metadata, quality benchmark artifacts, and validation tooling for **[Panda-Voice-Dataset](https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset)** — a standardized multilingual and emotive **`48 kHz Mono PCM_16`** speech corpus curated by **Aditya Panda**.

> **Audio Hosting:** Full `.tar.gz` archives (`680.25 GB` / `633.53 GiB`, `1,305` single-speaker archives across `28` languages) are hosted on Hugging Face at [`adityapanda2608112/Panda-Voice-Dataset`](https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset).

## Repository Contents

| Path | Purpose |
| :--- | :--- |
| [`LICENSE`](./LICENSE) | Panda Voice Research License (`PVRL-1.0`, effective Dec 22, 2026) |
| [`CITATION.cff`](./CITATION.cff) | Machine-readable citation metadata (GitHub Cite button + Zenodo) |
| [`.zenodo.json`](./.zenodo.json) | Zenodo archival & DOI metadata with ORCID linking |
| [`CHANGELOG.md`](./CHANGELOG.md) | Release history (`v1.0.0`, `v1.1.0`, `v1.2.0`, `v1.4.0`) |
| [`validate_archive.py`](./validate_archive.py) | Standalone archive & WAV header validator (`48 kHz Mono PCM_16`, 9-column schema) |
| [`benchmarks/`](./benchmarks/) | Reproducible `v1.3.0` baseline quality audit outputs (`overall_kpis.json`, CSVs, summary report) |
| [`assets/benchmarks/`](./assets/benchmarks/) | Editorial 300-DPI quality benchmark figures (`fig1`–`fig6`) |
| [`paper/`](./paper/) | 17-page vector Technical Report PDF, Overleaf LaTeX source bundle, and update guide |

## Technical Report (`v1.4.0` — 17-Page Vector PDF)

A full publication-grade technical report documenting the corpus anatomy, deterministic DSP mastering equations, multi-metric quality audit (`n = 1,125`), limitations, Datasheet, and living-corpus versioning protocol is published directly with this release:

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.5281%2Fzenodo.25617179-2A6F5E?style=for-the-badge&labelColor=111827)](https://doi.org/10.5281/zenodo.25617179) [![Read PDF](https://img.shields.io/badge/Read%20PDF-Preview%20Online-1D4E89?style=for-the-badge&labelColor=111827)](https://zenodo.org/records/25713091/preview/Panda-Voice-Dataset_v1.4.0_Research_Paper.pdf) [![Download PDF](https://img.shields.io/badge/Download%20PDF-1.88%20MB-B84A27?style=for-the-badge&labelColor=111827)](https://github.com/codingwithpanda/Panda-Voice-Dataset/releases/download/v1.4.0/Panda-Voice-Dataset_v1.4.0_Research_Paper.pdf)

- **Paper (Zenodo, always latest):** [`10.5281/zenodo.25617179`](https://doi.org/10.5281/zenodo.25617179)
- **Read PDF Online:** [Zenodo Preview](https://zenodo.org/records/25713091/preview/Panda-Voice-Dataset_v1.4.0_Research_Paper.pdf) · **Direct Download:** [Download PDF (`1.88 MB`)](https://github.com/codingwithpanda/Panda-Voice-Dataset/releases/download/v1.4.0/Panda-Voice-Dataset_v1.4.0_Research_Paper.pdf) (`17` pages · `STIX Two` / `IBM Plex` · `10` vector plates · `144` interactive links)
- **Overleaf / LaTeX Source Bundle:** [`Panda-Voice-Dataset_v1.4.0_Overleaf_LaTeX.zip`](https://github.com/codingwithpanda/Panda-Voice-Dataset/releases/download/v1.4.0/Panda-Voice-Dataset_v1.4.0_Overleaf_LaTeX.zip)
- **Dataset (Zenodo, always latest):** [`10.5281/zenodo.25519594`](https://doi.org/10.5281/zenodo.25519594)

## Verified Summary (`v1.4.0` — December 28, 2026)

| Metric | Value | Target / Notes |
| :--- | :--- | :--- |
| **Total Archives** | `1,305` (`584` Male / `721` Female) | `0` bad paths · `0` sequence gaps |
| **Total Storage** | `680.25 GB` (`633.53 GiB`) | `680,250,387,088` bytes · `+271` English archives |
| **Languages** | `28` (`28` No Emotive / `23` Emotive) | All 22 Indian scheduled + 3 Indic + EN / ZH / JA |
| **Format Integrity** | **`100.00%`** | Verified `48,000 Hz`, Mono, `PCM_16` |
| **Hard Clipping** | **`0.0000%`** | `-1.0 dBFS` strict peak ceiling |
| **DNSMOS `OVRL / SIG / BAK`** | **`3.265 / 3.532 / 4.088`** | Clean studio range (`3.1–3.5 OVRL`) |
| **SQUIM `PESQ / STOI / SI-SDR`** | **`3.893 / 0.9928 / 26.41 dB`** | Broadcast-grade objective quality |
| **Estimated `SNR` / Speech Ratio** | **`44.75 dB` / `75.21%`** | Quiet studio floor (`92.2% >= 30 dB`) |
| **Speaker Purity (`WavLM-SV`)** | **`0.9519`** | High isolation (`>= 0.80` target) |

## Quality Benchmark Overview

<p align="center">
  <img src="./assets/benchmarks/fig1_corpus_overview.png" alt="Corpus Quality Overview" width="100%" />
</p>

See the full 6-figure analysis in the [Hugging Face Dataset Card](https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset) and raw outputs under [`benchmarks/`](./benchmarks/).

## Validate an Archive

```bash
python validate_archive.py path/to/Panda_Hindi_Male_1.tar.gz --check-all-wavs
```

## Citation

```bibtex
@dataset{panda_voice_dataset_2026,
  author    = {Panda, Aditya},
  title     = {Panda-Voice-Dataset: A Standardized Multilingual and Emotive 48 kHz Speech Corpus},
  year      = {2026},
  version   = {1.4.0},
  publisher = {Zenodo / Hugging Face},
  doi       = {10.5281/zenodo.25519594},
  url       = {https://doi.org/10.5281/zenodo.25519594},
  note      = {Hosted on Hugging Face (https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset). Curated by Aditya Panda (ORCID: 0009-0009-4376-1743).}
}
```

## License

Released under the **[Panda Voice Research License (PVRL-1.0)](./LICENSE)** for non-commercial academic research, evaluation, and educational use. Commercial use requires written authorization from **Aditya Panda**.
