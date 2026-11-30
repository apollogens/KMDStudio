# Roadmap

## Verified foundation

KMDStudio has a dependency-free editable DOCX core, six KDL profiles, structured/creative/hybrid planning, native content components, reviewed raster import, design decision cards, correction records and portable packaging. The v0.8 development implementation adds native editable PPTX and macOS PowerPoint-rendered evidence. The installed skill metadata remains 0.7.0rc1. See [project status](PROJECT_STATUS.md), [document evidence](VERIFICATION-v0.7.0rc1.md) and [presentation evidence](VERIFICATION-PRESENTATION.md).

## Current priority — Document Excellence

The owner has returned the project's focus to professional Word document design. Preserve the existing structured workflow and PPTX implementation, but freeze further presentation expansion and additional formats.

1. Audit actual DOCX pages and distinguish engine constraints, Word limitations, weak design decisions and renderer-specific defects.
2. Select a small number of concrete improvements to native composition, typography and information design. Demonstrate them with demanding frozen-source documents, not additional style presets alone.
3. Produce before/after editable DOCX artifacts and full-page renders where authorized. Preserve source facts, exact code, data and reading order.
4. Obtain independent blinded design feedback and test the packaged skill with realistic user requests, including simpler models. Keep authored generator benchmarks distinct from autonomous evaluations.
5. Preserve seven structured regression fixtures, PPTX compatibility, package checks and the five existing CI job names.

A green build is necessary but does not establish professional visual quality. Prioritize depth over breadth.

[Document Excellence I](VERIFICATION-DOCUMENT-EXCELLENCE-I.md) verified native Word composition. [Document Excellence II](VERIFICATION-DOCUMENT-EXCELLENCE-II.md) adds seven Word-qualified type families, two isolation studies and four same-source editorial comparisons. The most valuable next check is an owner-held unseen document with a decision and dense technical regions. Measure whether a standalone smaller model chooses a coherent type system and preserves exact text, figures and reading order within the same authoring budget. Have the owner score the Word pages before changing additional defaults.

## Open release gates

- Genuine skill activation and matched agent comparisons on a qualified standalone host.
- Owner-held unseen task and independent human visual acceptance.
- Optional-font interoperability and fallback reflow on a separate recipient host.
- Keyboard, reading order and assistive-technology testing.
- Independent security review and owner-approved redistribution license.
- Qualified production PDF renderer isolation, including descendant processes.

ChatGPT/plugin integration, cross-agent expansion and further PPTX development are deferred until the document experience improves. Existing capabilities remain maintained. A stable release is not implied by merging development work into main.
