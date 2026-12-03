# Oness.one — Repository Source Index

**Purpose:** Repository-level locator for the historical Oness.one collection and its use as a research source.  
**Repository:** https://github.com/shifter888ai/Oness.one  
**Canonical branch:** `main`  
**Recursive manifest baseline commit:** `301402933bb35a95fb4791622870dc5e4cc2b170`  
**Baseline commit date:** 2026-10-13  
**Index status:** Complete recursive path manifest; initial navigation catalogue; full semantic/content-level review remains in progress.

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

The complete tracked-path inventory is now recorded in `indexes/README.md` and the five CSV manifests under `indexes/`. Direct navigation from the four language landing pages has also been recorded in `indexes/navigation-catalogue.md`. Semantic review of every page, asset relationships, authorship, dates, and source provenance remains in progress.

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
| Navigation/content catalogue | Partial | Four language landing pages, one representative book, and selected English category/frame menus inspected; full page-level semantic catalogue pending |
| Image/media catalogue | Inventory only | Recursive manifest includes assets; parent-page relationship extraction remains pending |
| Link and external-resource inventory | Initial | Direct links from four language landing pages recorded; recursive link crawl and availability checks pending |
| Passage/record-level index | Pending | Build source-linked extracts by topic and exact source location |
| Rights/privacy review | Pending | Do not infer permissions from public repository visibility |

## 6. Relationship to Science of Origin

Science of Origin's research library may use this repository as an external source collection. Repository-level registration does not mean every item has been reviewed, verified, or adopted as a research finding. Any later extraction must retain its exact Oness.one path, language, revision, and surrounding context, and distinguish source statements from subsequent interpretation.

## 7. Change history

- 2026-12-03 — Initial repository-level index created.
- 2026-12-03 — Complete recursive Git-tree inventory captured at `301402933bb35a95fb4791622870dc5e4cc2b170`; 10,902 original blobs, 479 directories, 940,031,821 bytes; tree response not truncated.
- 2026-12-03 — Five path/blob/size manifests and an initial four-language navigation catalogue added.
- 2026-12-03 — Selected English category menus inspected with frameset-aware navigation; category catalogue mirrored to Science of Origin. Full page-level semantic, media-relationship, and passage-level indexing remains open.
