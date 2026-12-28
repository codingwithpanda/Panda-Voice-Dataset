# Changelog

All notable releases and structural updates to **Panda-Voice-Dataset** are documented in this file.

## [v1.4.0] - 2026-12-28
- **Concept DOI (always latest):** `10.5281/zenodo.25519594` *(version DOI minted automatically upon GitHub release)*

### English Multi-Speaker Expansion (`100+ M / 100+ F` in BOTH Partitions)
- **Total Archives:** `1,034` -> **`1,305`** (`584` Male / `721` Female) — **`+271` new English archives**, **`0` gaps, `0` bad paths**
- **Total Storage:** `657.67 GB` -> **`680.25 GB`** (`633.53 GiB` / `680,250,387,088` bytes)
- **No Emotive Dataset (`English/`):** `49 M / 64 F` -> **`107 M / 139 F`** (**`246` archives**, **`40.65 GB`**; **`+133`** single-speaker archives)
- **Emotive Dataset (`English/`):** `48 M / 64 F` -> **`121 M / 129 F`** (**`250` archives**, **`26.27 GB`**; **`+138`** single-speaker archives, **strictly zero `neutral` clips**, SHA-256 deduplicated removing `14,000` exact duplicates)
- **Combined English:** **`228 M / 268 F` = `496` single-speaker archives (`66.92 GB`)**
- **Standardization & Verification:** Every new archive mastered through the exact 6-stage **`48,000 Hz Mono PCM_16`** DSP pipeline (`40 Hz` zero-phase HPF, `-42 dB` trim w/ `150 ms` pad, `-20 dBFS` RMS / `+12 dB` cap, `-1.0 dBFS` peak ceiling), verified `0.0000%` clipping, exact 9-column UTF-8 manifests, and live remote byte-size checks.
- **Technical Report (`v1.4.0`):** Rebuilt 17-page vector PDF (`STIX Two` / `IBM Plex`, 10 vector plates, 144 interactive links) + synced Overleaf LaTeX bundle.

## [v1.3.0] - 2026-12-24
- **Concept DOI (always latest):** `10.5281/zenodo.25519594` *(version DOI minted automatically upon GitHub release)*

### Full-Corpus Standardization, Studio Mastering & Quality Benchmark
- **100.00% Format Integrity Verified (`1,034 / 1,034` archives):**
  - Full first-header scan identified `18` `PCM_24` archives (`427.25 GB`) and `2` `44.1 kHz` archives (`English_Male_1`, `Gujarati_Male_1`).
  - Converted all `20` non-standard archives to lossless **`48,000 Hz`, Mono, `PCM_16`** RIFF `.wav`.
- **Storage Optimization:** `834.85 GB` -> **`657.67 GB`** (`612.50 GiB`) — **`-177.18 GB` reclaimed** with zero loss in perceptual quality.
- **Non-Destructive Studio Mastering (`34` targeted archives):**
  - Zero-phase `40 Hz` high-pass rumble/DC removal, conservative silence trimming (`150 ms` padding retained), gentle `-20 dBFS` RMS leveling (`+12 dB` cap), and strict `-1.0 dBFS` peak ceiling.
  - Hard clipping eliminated: `0.0006%` -> **`0.0000%`**.
  - Key outlier gains: `English No Emotive` `DNSMOS OVRL` **`2.82 -> 3.13`**, `SI-SDR` **`6.2 -> 23.8 dB`**, `SNR` **`19.9 -> 40.5 dB`**, `Active Speech` **`55.6% -> 73.2%`**.
- **28-Language Self-Contained Quality Benchmark (`n = 1,125` utterances, `53` archives):**
  - `DNSMOS P.835`: `OVRL 3.265`, `SIG 3.532`, `BAK 4.088`
  - `SQUIM_OBJECTIVE`: `PESQ 3.893`, `STOI 0.9928`, `SI-SDR 26.41 dB`
  - `SNR`: `44.75 dB` (`92.2% >= 30 dB`), `Active Speech`: `75.21%`, `WavLM-SV Speaker Purity`: `0.9519`
- **Documentation & Visual Redesign:**
  - Replaced dark neon pill SVG headers and animated dividers with clean, publication-grade native Markdown headings compatible with both light and dark modes.
  - Added 6 editorial 300-DPI benchmark figures (`assets/benchmarks/fig1`–`fig6`) and reproducible CSV/JSON outputs (`benchmarks/`) with full metric interpretation and ideal target references.

## [v1.2.0] - 2026-12-23
- **Concept DOI (always latest):** `10.5281/zenodo.25519594` *(version DOI minted automatically upon GitHub release)*

### Hindi Emotive Multi-Speaker Expansion
- **Total Archives:** `1,031` -> **`1,034`** (`453` Male / `581` Female) — **0 sequence gaps, 0 bad paths**
- **Total Storage:** `817.08 GB` -> **`834.85 GB`** (`777.51 GiB`)
- **Emotive Dataset:** `156` -> **`159`** archives (`72` Male / `87` Female, `102.01 GB` -> **`119.77 GB`** / `111.55 GiB`)
- **Hindi Emotive Expansion (`Emotive Dataset/Hindi/`):**
  - Added **`3`** new standardized `48 kHz Mono PCM_16` single-speaker archives (`2` Male, `1` Female; **`27,834` new clips**; **`+69.50 h`**):
    - `Male/Panda_Hindi_Male_2.tar.gz` (`13,378` clips, `29.51 h`, `7.77 GB`, 8 emotions: `angry, calm, disgust, excited, fear, happy, sad, suspense`)
    - `Male/Panda_Hindi_Male_3.tar.gz` (`1,080` clips, `4.39 h`, `1.18 GB`, 6 emotions: `angry, disgust, fear, happy, sad, surprise`)
    - `Female/Panda_Hindi_Female_2.tar.gz` (`13,376` clips, `35.60 h`, `8.81 GB`, 8 emotions: `angry, calm, disgust, excited, fear, happy, sad, suspense`)
  - Hindi Emotive now spans `1..3` (Male) and `1..2` (Female) — **`56,405` clips**, **`120.33 h`**, **`31.70 GB`**
  - Verified **100% of all new WAV headers (`27,834/27,834`)** for `48,000 Hz`, Mono, `PCM_16`, exact 9-column schema, and exact byte-size integrity on Hugging Face

## [v1.1.0] - 2026-12-23
- **Version DOI:** `10.5281/zenodo.25540484` · **Concept DOI (always latest):** `10.5281/zenodo.25519594`

### Major Multilingual & Multi-Speaker Expansion
- **Total Archives:** `564` -> **`1,031`** (`451` Male / `580` Female) — **0 sequence gaps, 0 bad paths**
- **Total Storage:** `517.88 GB` -> **`817.08 GB`** (`760.97 GiB`)
- **Total Languages:** `13` -> **`28`** (added 15 new languages covering all 22 official Indian scheduled languages!)
- **New Hindi Multi-Speaker Extempore (`No Emotive Dataset/Hindi/`):**
  - Added **`383`** new single-speaker archives (`210` Male, `173` Female; `26,622` clips; `~72.59 h`; `48 kHz Mono PCM_16`)
  - Hindi `No Emotive` now spans `1..211` (Male) and `1..174` (Female)
- **New 21-Language Emotive + Segregated Neutral Release:**
  - Added segregated 6-emotion (`happy`, `sad`, `angry`, `fear`, `disgust`, `surprise`) archives to **`Emotive Dataset/`** (`23` total languages, `156` archives, `102.01 GB`)
  - Added corresponding neutral/read/conversational archives to **`No Emotive Dataset/`** (`28` total languages, `875` archives, `715.07 GB`)
  - New languages added: Assamese, Bodo, Dogri, Kashmiri, Konkani, Malayalam, Manipuri, Nepali, Odia, Punjabi, Sanskrit, Santali, Sindhi, Tamil, Urdu — plus expanded Bengali, Gujarati, Kannada, Maithili, Marathi, and Telugu
- **Dataset Card & Assets:**
  - Upgraded animated section header badge (`h_inventory.svg`) to `28 LANGS`
  - Disabled broken `.tar.gz` Dataset Viewer preview (`viewer: false`)
  - Removed unused duplicate `assets/` folder from Hugging Face repo root (assets served from public GitHub repo with zero `401` errors)

## [v1.0.0] - 2026-12-22

### Initial Standardized Public Release
- **Curator:** Aditya Panda (`adityapanda2608112`, ORCID: `0009-0009-4376-1743`)
- **DOI:** `10.5281/zenodo.25519595`
- **Total Archives:** `564` single-speaker `.tar.gz` archives (`199` Male / `365` Female)
- **Total Storage:** `517.88 GB`
- **Languages (`13`):** Hindi (`hi`), Maithili (`mai`), Telugu (`te`), Magahi (`mag`), Chhattisgarhi (`hne`), Bengali (`bn`), Kannada (`kn`), Marathi (`mr`), Bhojpuri (`bho`), Gujarati (`gu`), English (`en`), Mandarin Chinese (`zh`), Japanese (`ja`)
- **Partitions:**
  - `No Emotive Dataset`: `450` archives (`484.49 GB`)
  - `Emotive Dataset`: `114` archives (`33.39 GB`)
- **Standard Format:** `48,000 Hz`, Mono (`1 ch`), RIFF `.wav` (`PCM_16`), flat `wavs/` layout
- **Metadata Schema:** Unified 9-column pipe-delimited `metadata.csv` (`QUOTE_NONE`), `metadata.jsonl`, and `stats.json`
- **Licensing & Archival:** Published under `PVRL-1.0` with `CITATION.cff` and `.zenodo.json` metadata release specification
