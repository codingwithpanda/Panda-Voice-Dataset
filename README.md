<p align="center">
  <img src="./assets/banner.png" alt="Panda Voice — Panda-Voice-Dataset" width="100%" />
</p>

<div align="center">

| ![Author](https://img.shields.io/badge/Author-Aditya%20Panda-10B981?style=for-the-badge&labelColor=0F172A) | [![ORCID](https://img.shields.io/badge/ORCID-0009--0009--4376--1743-A6CE39?style=for-the-badge&labelColor=0F172A&logo=orcid&logoColor=A6CE39)](https://orcid.org/0009-0009-4376-1743) | [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25519595-0EA5E9?style=for-the-badge&labelColor=0F172A&logo=zenodo&logoColor=38BDF8)](https://doi.org/10.5281/zenodo.25519595) |
| :---: | :---: | :---: |

| ![Languages](https://img.shields.io/badge/Languages-28-2DD4BF?style=for-the-badge&labelColor=0F172A) | ![Archives](https://img.shields.io/badge/Archives-1%2C031-6366F1?style=for-the-badge&labelColor=0F172A) | ![Size](https://img.shields.io/badge/Size-817.08%20GB-38BDF8?style=for-the-badge&labelColor=0F172A) | ![Audio](https://img.shields.io/badge/Audio-48%20kHz%20Mono-10B981?style=for-the-badge&labelColor=0F172A) | [![License](https://img.shields.io/badge/License-PVRL--1.0-F59E0B?style=for-the-badge&labelColor=0F172A)](./LICENSE) |
| :---: | :---: | :---: | :---: | :---: |

</div>

<br/>

Official documentation, schema specification, licensing, citation metadata, and validation tooling for **[Panda-Voice-Dataset](https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset)** — a standardized multilingual and emotive **48 kHz Mono `PCM_16`** speech corpus curated by **Aditya Panda**.

> **Audio Hosting:** Full `.tar.gz` archives (`817.08 GB` / `760.97 GiB`, `1,031` single-speaker archives across `28` languages) are hosted on Hugging Face at [`adityapanda2608112/Panda-Voice-Dataset`](https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset). This companion repository tracks versioned documentation, licensing, citation metadata, visual assets, and validation tooling.

## Repository Contents

| File / Folder | Purpose |
| :--- | :--- |
| [`LICENSE`](./LICENSE) | Panda Voice Research License (`PVRL-1.0`, v1.0, effective Dec 22, 2026) |
| [`CITATION.cff`](./CITATION.cff) | Machine-readable citation metadata (GitHub Cite button + Zenodo) |
| [`.zenodo.json`](./.zenodo.json) | Zenodo archival & DOI metadata with ORCID linking |
| [`CHANGELOG.md`](./CHANGELOG.md) | Versioned release history (`v1.0.0`, `v1.1.0`) |
| [`validate_archive.py`](./validate_archive.py) | Standalone validator for `48 kHz Mono PCM_16` & 9-column schema |
| [`assets/`](./assets/) | Public banner and inline animated SVG section headers |

## Quick Summary (`v1.1.0`)

| Metric | Value |
| :--- | :--- |
| **Curator** | Aditya Panda ([ORCID: `0009-0009-4376-1743`](https://orcid.org/0009-0009-4376-1743)) |
| **DOI (Zenodo)** | [`10.5281/zenodo.25519595`](https://doi.org/10.5281/zenodo.25519595) |
| **Total Archives** | `1,031` (`451` Male / `580` Female) |
| **Total Storage** | `817.08 GB` (`760.97 GiB`, `.tar.gz`) |
| **Languages (`28`)** | All 22 official Indian scheduled languages (Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Kashmiri, Konkani, Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu) + Bhojpuri, Chhattisgarhi, Magahi, English, Mandarin Chinese, Japanese |
| **Partitions** | `No Emotive Dataset` (`875` / `715.07 GB` / `28` langs) · `Emotive Dataset` (`156` / `102.01 GB` / `23` langs) |
| **Audio Spec** | `48,000 Hz`, Mono (1 ch), RIFF `.wav` (`PCM_16`) |
| **Metadata Schema** | `audio_path\|text\|speaker_id\|gender\|language\|emotion\|style\|duration\|sample_rate` |

## Validate an Archive

```bash
python validate_archive.py path/to/Panda_Hindi_Male_1.tar.gz
# Verify every WAV header inside the archive:
python validate_archive.py path/to/Panda_Hindi_Male_1.tar.gz --check-all-wavs
```

## Citation

```bibtex
@dataset{panda_voice_dataset_2026,
  author    = {Panda, Aditya},
  title     = {Panda-Voice-Dataset: A Standardized Multilingual and Emotive 48 kHz Speech Corpus},
  year      = {2026},
  version   = {1.1.0},
  publisher = {Zenodo / Hugging Face},
  doi       = {10.5281/zenodo.25519595},
  url       = {https://doi.org/10.5281/zenodo.25519595},
  note      = {Hosted on Hugging Face (https://huggingface.co/datasets/adityapanda2608112/Panda-Voice-Dataset). Curated by Aditya Panda (ORCID: 0009-0009-4376-1743).}
}
```

## License

Released under the **[Panda Voice Research License (PVRL-1.0)](./LICENSE)** for non-commercial academic research, evaluation, and educational use. Commercial use requires written authorization from **Aditya Panda**.
