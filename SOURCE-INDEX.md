# Oness.one — Repository Source Index

**Purpose:** Repository-level locator for the historical Oness.one collection and its use as a research source.  
**Repository:** https://github.com/shifter888ai/Oness.one  
**Canonical branch:** `main`  
**Recursive manifest baseline commit:** `301402933bb35a95fb4791622870dc5e4cc2b170`  
**Baseline commit date:** 2026-10-13  
**Index status:** Complete recursive path manifest and structural HTML/link/media extraction; semantic review, source verification, and rights review remain in progress.

## 1. Source identity

Oness.one is a historical collection assembled by the project owner approximately 20 years ago. It is preserved as a separate source collection and is now maintained in this Git repository. The repository's own master rules identify the Git history as the working baseline and the original source archive as a recovery/reference source.

This index is a navigation and provenance aid. It does not replace, rewrite, normalize, translate, or restructure the original collection.

## 2. Repository baseline

- GitHub repository size reported by the GitHub repository API: **700,394 KB** (repository-size metadata; not a measured local archive size).
- Default branch: `main`.
- Baseline revision: `590117d2abd8b214e1c7efeb32580b4cdfa1cc74`.
- Visibility: public.
- Hosting/runtime references recorded in the repository's `MASTER-RULES.md`: Cloudflare Worker project `oness-one`; known preview URL `https://oness-one.shifter888.workers.dev`.
- The custom domain was recorded as detached pending audit and explicit approval. This index does not authorize deployment, DNS, nameserver, or domain changes.

## 3. Initial top-level collection map

The following top-level content areas were identified from the repository's root inventory:

| Path | Initial classification |
|---|---|
| `english/` | English-language historical collection |
| `chinese/` | Chinese-language historical collection |
| `japanese/` | Japanese-language historical collection |
| `french/` | French-language historical collection |
| `images/` | Shared image and media assets |
| `index.html` | Collection entry page |
| `site-controls.js` | Shared site interaction/control script |
| `worker.js` | Hosting/runtime code |
| `wrangler.jsonc` | Cloudflare Worker configuration |
| `.github/` | Repository automation and workflow configuration |
| `AUDIT.md` | Historical audit record |
| `BACKLOG.md` | Project backlog |
| `MASTER-RULES.md` | Preservation and change-control rules |


## Generated structural datasets

- [Generated index overview](indexes/generated/README.md)
- [Page catalogue](indexes/generated/page-catalogue.csv)
- [Complete extracted link inventory](indexes/generated/link-inventory.csv)
- [Parent-page media relationships](indexes/generated/media-relationships.csv)
- [Unresolved local targets for review](indexes/generated/missing-local-targets.csv)
- [Category navigation catalogue](indexes/category-catalogue.md)

The complete tracked-path inventory is recorded in `indexes/README.md` and five CSV manifests. Generated structural indexes under `indexes/generated/` cover all 7,261 HTML/HTM pages, 154,837 anchor references, and 14,869 image/media references. A separate missing-local-targets report records 7,359 unresolved local references for review. Navigation catalogues are also maintained. Semantic claim review, external URL availability, OCR, authorship, dates, rights, and provenance review remain separate tasks.

## 4. Preservation and research-use rules

1. Preserve original wording, language, structure, images, links, and historical artifacts.
2. Do not treat different language versions as exact equivalents without comparison.
3. Keep original source content distinct from extracted text, summaries, translations, annotations, and interpretations.
4. Record exact repository revision and source path for every extracted passage or asset.
5. Keep unavailable, deleted, external, or unverified linked material explicitly identified; do not silently reconstruct it.
6. Review rights, attribution, privacy, and access conditions before redistribution or republication.
7. Follow the repository's `MASTER-RULES.md`; do not make production deployment or custom-domain changes without explicit approval.

## 5. Indexing plan and status

| Layer | Status | Notes |
|---|---|---|
| Repository identity and baseline revision | Registered | Exact repository and commit recorded above |
| Top-level directory map | Initial | Based on root inventory; not a recursive manifest |
| Recursive file/path manifest | Complete | 10,902 original file blobs; 479 directories; tree response not truncated; five CSV manifests |
| Structural HTML/page catalogue | Complete | All 7,261 HTML/HTM pages; title, detected encoding, headings, text preview, blob SHA, and link/media counts recorded |
| Link inventory | Complete extraction | 154,837 anchor references extracted; 7,359 local targets unresolved and require classification |
| Media relationships | Complete extraction | 14,869 image/media references mapped to parent pages; binary assets not OCR/vision-reviewed |
| Navigation/content catalogue | Partial | Four language landing pages and selected English category/frame menus inspected; semantic content review remains open |
| Image/media catalogue | Structural mapping complete | Media references mapped to source HTML; binary content and visual meaning not reviewed |
| Link and external-resource inventory | Structural extraction complete | All parsed anchors classified as local/external; external URL availability not checked; unresolved local references listed |
| Passage/record-level index | Pending | Build source-linked extracts by topic and exact source location |
| Rights/privacy review | Pending | Do not infer permissions from public repository visibility |

## 6. Relationship to Science of Origin

Science of Origin's research library may use this repository as an external source collection. Repository-level registration does not mean every item has been reviewed, verified, or adopted as a research finding. Any later extraction must retain its exact Oness.one path, language, revision, and surrounding context, and distinguish source statements from subsequent interpretation.

## 7. Change history

- 2026-12-03 — Initial repository-level index created.
- 2026-12-03 — Complete recursive Git-tree inventory captured at `301402933bb35a95fb4791622870dc5e4cc2b170`; 10,902 original blobs, 479 directories, 940,031,821 bytes; tree response not truncated.
- 2026-12-03 — Five path/blob/size manifests and an initial four-language navigation catalogue added.
- 2026-12-03 — Selected English category menus inspected with frameset-aware navigation; category catalogue mirrored to Science of Origin.
- 2026-12-03 — Automated structural extraction completed for all 7,261 HTML/HTM pages: 154,837 anchor references and 14,869 image/media references; unresolved local targets separately listed. Full semantic and passage-level research, external URL checks, OCR, and rights review remain open.
