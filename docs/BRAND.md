# KMDStudio identity

![KMDStudio mark, a split ink K on a lime square](../artifacts/brand/mark.svg)

## Direction

| Study | Treatment | Decision |
| --- | --- | --- |
| Editorial Technology | Oversized serif, sharply angled K, a paper-and-ink palette, and offset examples on an editorial grid. | Selected. The mark stays simple at small sizes, and the page images carry the visual evidence. |
| Typesetting Workshop | A monochrome grotesque wordmark with method annotations on a neutral modular grid. | A clear technical direction with less separation between the product identity, document pages and GitHub chrome. |

Use the [K mark](../artifacts/brand/mark.svg) on its lime square at 24 px or larger. Leave a quarter of its width clear around it. The split diagonal, vertical stem and their spacing are part of the mark. Set the name as **KMDStudio** in adjacent accessible text when the mark is used alone.

| Role | Specification |
| --- | --- |
| Brand name and captions | Manrope Bold |
| Supporting text | Manrope Regular |
| Display | Cormorant Garamond Regular and Italic, at large sizes |
| Ink and paper | `#252341` and `#F5F1E8` |
| Accent | `#D9EC95` against ink |
| Secondary copy | `#CECAD6` against ink |
| Decorative rules | `#59566C` |

On ink, paper text has 13.35:1 contrast, lime 11.74:1, and secondary copy 9.35:1.

The brand palette frames the preview. Each document keeps its own typography and colors. Use one cover or opening and one interior for a pair. Keep the entire page visible with the same page scale and mat. Use the complete page files for reading and the editable DOCX for inspecting structure.

The mark geometry and artwork composition were created for KMDStudio. The product images are composites of retained renders. No font files are included in the images or distributed beside them. Font sources, pins and licenses are recorded in the [Type Library](TYPE-LIBRARY.md) and [font lock](../tools/editorial_fonts.lock.json).

## Rebuild the preview images

Run from the repository root with Pillow from the existing raster lock and the locked Cormorant Garamond and Manrope files staged locally. The script composes the JPEGs from the retained PNGs at their original page proportions. [Raster dependency lock](../skills/kmdstudio/requirements-raster.lock) · [Word renders](../artifacts/showcase)

```sh
pages=artifacts/showcase
.venv/bin/python -E -s -B tools/build_brand_previews.py \
  --hero "$pages/a-doorway-in-the-rain-pages/page-01.png" "$pages/contour-reading-pages/page-04.png" \
  --social "$pages/contour-reading-pages/page-01.png" "$pages/a-doorway-in-the-rain-pages/page-04.png" \
  --specimen a-doorway-in-the-rain "$pages/a-doorway-in-the-rain-pages/page-01.png" "$pages/a-doorway-in-the-rain-pages/page-04.png" \
  --specimen contour-reading "$pages/contour-reading-pages/page-01.png" "$pages/contour-reading-pages/page-04.png" \
  --specimen last-mile-handoff "$pages/last-mile-handoff-pages/page-01.png" "$pages/last-mile-handoff-pages/page-02.png" \
  --specimen saturday-repair-table "$pages/saturday-repair-table-pages/page-01.png" "$pages/saturday-repair-table-pages/page-02.png"
```

## Repository settings proposal

- **Description** · Design intelligence for editable Word documents. A portable Agent Skill and deterministic Python engine.
- **Topics** · `agent-skills`, `document-generation`, `docx`, `ooxml`, `typography`, `python`.
- **Social preview** · [github-social.jpg](../artifacts/brand/github-social.jpg), 1280 × 640 with an opaque ink background. Upload under the repository's Social preview setting after owner approval. [GitHub social preview settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)

## Evidence and decisions

| Source | Finding | Observed project problem | Change | Check |
| --- | --- | --- | --- | --- |
| [GitHub repository customization](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository) · official guidance | State the project's utility and how to use it. Licensing is a separate repository decision. | Status and milestone detail compete with the purpose. | Lead with editable Word, real work and a runnable example. Keep the license status explicit. | Assemble the example with the normal CLI and follow relative links. |
| [GitHub formatting](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) and [social preview guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) · official guidance | Relative links resolve within the current branch. GitHub recommends a 1280 × 640 social image under 1 MB. | Historical gallery previews use several crops and visual proportions. | Use branch-relative links, a consistent full-page preview pair, and a dedicated social export. | Check headings, asset paths, image dimensions, alt text and byte size. |
| [Open Source Guides maintainer guidance](https://opensource.guide/best-practices/) · official guidance | Keep public purpose and status current and document project scope. | Improvements and open gates are scattered across versions. | Link to project status, the verification report and versioned artifacts from the README. | Trace each public capability to its evidence. |
| [Typst](https://github.com/typst/typst) and [Quarto CLI](https://github.com/quarto-dev/quarto-cli) · observations of original project repositories | Product definitions and audience tasks appear early. Implementation and contribution detail have their own destinations. | The README reads like a cumulative development report. | Place the showcase before quick start and keep the architecture concise. | Find the product format, an editable example and generation command by scanning headings. |
| Owner references 1 and 2 · visual interpretation | The identity uses strong figure/ground. The repository header shows the product in use. | The old root reads as documentation before it shows an identifiable product. | Use a compact original K and a hero built from real pages. | Inspect the mark and hero at thumbnail and README size. |
| Owner references 3 and 6 · visual interpretation | Grid and asymmetry organize large display type. Serif and sans have distinct reading roles. | Similar weights and linear layout flatten the opening. | Align a serif promise with an independent, staggered raster stage. Use sans for navigation and captions. | Check text measure, alignment and the mobile-sized crop. |
| Owner references 4 and 5 · visual interpretation | Analytical pages show labeled evidence. Learning pages give practice its own space. | The old gallery emphasized milestones and openings. | Include interiors that show analysis or practice. | Follow the preview to the full page and editable file. |

[Rendered README before and after](../artifacts/showcase/evidence/readme/before-after.jpg)
