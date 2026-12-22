# Changelog

All notable releases and structural updates to **Panda-Voice-Dataset** are documented in this file.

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
