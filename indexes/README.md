# Oness.one — Recursive Repository Inventory

**Inventory revision:** `c97c5ab5fa6f9bd8f5207d324747fc72979eab68`  
**Manifest baseline revision:** `301402933bb35a95fb4791622870dc5e4cc2b170`  
**Tree response:** Complete (`truncated: false`)  
**Inventory date:** 2026-12-03

## Verified repository totals

- **11,381** entries in the recursive Git tree at the manifest baseline.
- **10,902** original file blobs and **479** directories at that baseline.
- **940,031,821 bytes** across original file blobs at that baseline.
- **7,261** HTML/HTM pages.
- The current revision adds five CSV manifest files: one per language collection and one for shared/site files. Current tree: 11,387 entries, 10,907 file blobs, 480 directories, 941,434,108 bytes.

## Files by language/area (original baseline)

| Area | Files |
|---|---:|
| Chinese | 7,718 |
| English | 2,940 |
| Japanese | 211 |
| French | 10 |
| Shared images | 10 |
| Repository governance/site files and automation | 13 |

## Original file types (original baseline)

| Extension | Files |
|---|---:|
| HTM | 5,507 |
| HTML | 1,754 |
| JPG | 2,386 |
| GIF | 1,091 |
| PDF | 72 |
| PNG | 25 |
| FLV | 18 |
| XML | 14 |
| MOV | 11 |
| Other extensions | 24 |

The exact path, Git mode, blob SHA, byte size, and extension for every file are recorded in the five CSV manifests. They are split by collection area to keep each file manageable.

## Manifest files

- [English file manifest](file-manifest-english.csv)
- [Chinese file manifest](file-manifest-chinese.csv)
- [Japanese file manifest](file-manifest-japanese.csv)
- [French file manifest](file-manifest-french.csv)
- [Shared and site file manifest](file-manifest-shared_and_site.csv)


## Navigation catalogues

- [Selected English category navigation catalogue](category-catalogue.md)

## Generated structural indexes\n\nThe frame-aware extraction workflow produces the following datasets in `generated/`:\n\n- [Generated index overview](generated/README.md)\n- [Page catalogue — all 7,261 HTML/HTM pages](generated/page-catalogue.csv)\n- [Link inventory — 154,837 anchor references](generated/link-inventory.csv)\n- [Media relationships — 14,869 image/media references](generated/media-relationships.csv)\n- [Unresolved local targets — 7,359 references](generated/missing-local-targets.csv)\n\nThe extraction records source paths and Git blob SHAs. Unresolved local targets are leads for review, not automatically confirmed broken links.\n\n## Important boundaries

- The recursive Git tree was not truncated; this is a complete inventory of tracked paths at the stated commit, not of all historical Git objects or the separate original archive.
- File counts and paths do not establish semantic content, authorship, publication dates, or rights.
- Binary file contents were not downloaded or OCR-processed for this inventory.
- External links, unavailable pages, and untracked local/cloud-drive materials are not included in this Git-tree inventory.
- No legacy source file was modified.
