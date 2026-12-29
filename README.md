# File-Processing — Webtoon Library Organizer

Scripts I wrote to keep my offline webtoon / manga library clean.
The library is downloaded with Tachiyomi / Aniyomi and stored as one folder per source and per series, with one `.cbz` archive per chapter:

```
Webtoons.com (EN)/
└── Some Series/
    ├── Ch. 1.cbz
    ├── Ch. 2.cbz
    ├── Ch. 2 (2).cbz        ← duplicate download
    └── Ch. 4_tmp/           ← interrupted download
Webtoons.com (FR)/
└── ...
```

With hundreds of series, duplicates, interrupted downloads and missing chapters pile up quickly. These scripts find them and write a report.

## What it does

| Script | Role |
|---|---|
| `python/Organisation.py` | Entry point: runs the other scripts and merges their output into `Rapport.txt` |
| `python/Anti_Doublons.py` | Detects duplicate chapters (`… (2).cbz`), moves them to `Organisation/Doublons/` for review and generates `Sup_Doublons.py` to delete them |
| `python/Sup_Doublons.py` | Deletes the reviewed duplicates |
| `python/Anti_Temporaire.py` | Removes `*_tmp` folders left by interrupted downloads and logs them |
| `python/Serie_en_Doublons.py` | Finds series downloaded from several sources |
| `python/Recherche_Chapitre_absent.py` | Extracts chapter numbers and lists missing ones *(work in progress)* |
| `bash/orga.sh` | Bash rewrite: per-series chapter count and temporary-file detection |

Nothing is deleted without a review step: duplicates are first moved aside, then removed by a separate script.

## Usage

Run from the root of the library (the folder containing the `… (EN)` / `… (FR)` sources):

```bash
mkdir -p Organisation
python python/Organisation.py
bash bash/orga.sh
```

## History

- **2024** (last year of high school): first Python scripts — duplicates, temporary files, series in several sources.
- **2025**: missing-chapter detection and a single report.
- **2026**: started porting the logic to Bash, with a C version planned.

This is my original code, kept as written: it shows where I started.

## Known limitations & roadmap

- [ ] Port to Python 3 (`exec open(...).read()` and `.decode()` are Python 2 leftovers)
- [ ] Replace hard-coded Windows paths (`"Organisation\\..."`) with `pathlib` so it runs on Linux, macOS and Windows
- [ ] Finish `Recherche_Chapitre_absent.py` (the read/compare step is incomplete)
- [ ] Turn the scripts into functions with a `main()` instead of chaining them with `exec`
- [ ] Add a `--dry-run` mode and unit tests on a fake library
- [ ] C version of the scan for very large libraries

## Author

Arthur Youinou — computer engineering student at EPITA · [LinkedIn](https://www.linkedin.com/in/arthur-youinou-448667290/)
