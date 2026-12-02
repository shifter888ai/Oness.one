# Oness.one — Initial Navigation and Content Catalogue

**Source revision examined:** `c97c5ab5fa6f9bd8f5207d324747fc72979eab68`  
**Method:** Direct inspection of four language landing pages and one representative English book page.  
**Status:** Initial navigation-level catalogue, not a complete semantic review of all 7,261 HTML documents.

## 1. Language landing pages

| Language | Source path | Page title | Direct navigation links observed |
|---|---|---|---:|
| English | `english/index.htm` | Oness.one - English | 15 |
| Chinese | `chinese/index.htm` | Oness.one - Chinese | 7 |
| Japanese | `japanese/index.htm` | Oness.one - Japanese | 4 |
| French | `french/index.htm` | Oness.one - French | 5 |

The counts include external links and the link back to the collection homepage. A link count is not a count of unique documents or subjects.

## 2. English navigation categories

Observed direct links from `english/index.htm`:

| Display text | Target |
|---|---|
| what | `astral/astral-what/index.htm` |
| how | `astral/astral-how/index.htm` |
| what | `astral/obe-what/index.htm` |
| how | `astral/obe-how/index.htm` |
| what | `astral/lucid-what/index.htm` |
| how | `astral/lucid-how/index.htm` |
| Aura & Chakra | `aura-body/index.htm` |
| Telekinesis | `telekinesis/index.htm` |
| Theosophy | `theosophy/index.htm` |
| Prophecies | `prophecies/index.html` |
| Bible | `bible/index.html` |
| Koran | `koran/index.html` |
| Aliens | `aliens/index.htm` |
| Others | `others/index.htm` |

The page also links to the shared homepage. The six short “what/how” labels are separate links and are retained as displayed rather than editorially renamed.

## 3. Chinese navigation categories

Observed direct links from `chinese/index.htm`:

| Display text | Target |
|---|---|
| 大道 | `dadao/index.htm` |
| 性命 | `xingming/index.htm` |
| 养 生 | `yangsheng/index.htm` |
| 功夫 | `kungfu/index.htm` |
| 小 说 | `xiaoshuo/index.htm` |
| 西天取 经 | `western/index.htm` |
| 其它 | `qita/index.htm` |

The page also links to the shared homepage. Display text and spacing are recorded as found in the source.

## 4. Japanese navigation categories

Observed direct links from `japanese/index.htm`:

| Display text | Target |
|---|---|
| 瞑想 | `meisou/index.htm` |
| 寝技 | External link: `http://www.gws.ne.jp/home/demo2/` |
| 合気道 | External link: `http://www.aikido.ne.jp/` |
| 死ぬときに後悔すること25 | `25_regrets_when_dying.htm` |

The page also links to the shared homepage. External targets are recorded as links, not as content verified in this repository.

## 5. French navigation categories

Observed direct links from `french/index.htm`:

| Display text | Target |
|---|---|
| Nostradamus | External link: `http://cercle.nostra.online.fr/` |
| Centuries | `Nostradamus/Complete Prophecies of Nostradamus.pdf` |
| Yoga Sûtra | `sutras/Yoga_Sutras_01.htm` |
| Le Sûtra du Cœur | `sutras/Le_Sutra_du_Coeur.htm` |
| Le Sûtra du Diamant | `sutras/Le_Sutra_du_Diamant.htm` |

The page also links to the shared homepage. External targets are recorded as links, not as content verified in this repository.

## 6. Representative document record: Thought-Forms

- **Repository path:** `english/theosophy/files/Leadbeater/Thought-forms.htm`
- **HTML title:** `Thought-forms, by Annie Besant and C.W.Leadbeater`
- **Source file size:** 168,516 bytes
- **Git blob SHA at inspected revision:** `66df250b296d66d8d0f86958774a86735fc92ce6`
- **Local companion assets:** 53 files under `english/theosophy/files/Leadbeater/Thought-forms.files/`
- **Image references in HTML:** 54 total, including one external tracking GIF and 53 local companion assets.
- **Provenance note:** The HTML contains a saved-from comment referencing the Project Gutenberg HTML source URL. This is a source-file metadata observation, not an independent verification of edition history or rights.

The book and its companion assets must remain linked as one source group. Do not index the HTML while omitting its illustrations.

## 7. What this catalogue establishes — and what it does not

It establishes the visible navigation structure of the four inspected landing pages and a direct inspection record for one representative English document. It does not establish the subjects, authorship, dates, or full contents of every linked page. Filename/path-based classifications in the recursive CSV manifests remain locators, not semantic conclusions.

## 8. Next content-indexing steps

1. Inspect each language's category landing pages and capture their direct navigation links.
2. Build a page-level metadata catalogue from each HTML document's actual title, headings, language, and local asset references.
3. Preserve parent-page relationships for images, PDFs, audio, and video.
4. Record external links separately, with availability checks and capture dates where appropriate.
5. Add passage-level extracts only when the exact source path and location can be retained.
6. Keep automated classifications provisional until reviewed against the source.

All indexing remains additive. The legacy pages and assets are not modified.
