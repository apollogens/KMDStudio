# Implementation plan

| Responsibility | Existing owner and change |
| --- | --- |
| Host reasoning and references | `skills/kmdstudio/SKILL.md` and the Word workflow route the first design decisions. Existing creative, planning, typography, illustration and design card references retain their specialist detail. |
| Schema and semantics | `document.schema.json`, `spec.py` and `design.py` remain the contract. Reuse validation and resolved KDL tokens in read-only preflight. Existing shape and semantic rules remain authoritative. |
| Native components and serialization | `layout.py` and `ooxml.py` own DOCX emission. Reuse native geometry calculations when needed. Compare outputs before considering a layout behavior change. |
| Assets and authority | `guard.py`, `raster.py` and the CLI workspace/manifest inputs retain their limits. Diagnostic messages use stable, bounded identifiers and controlled details. |
| Package verification | `review_docx.py` independently checks content and structure. `review_quality.py` verifies bounded correction records and layout-only content preservation. |
| Word diagnostics | `tools/word_qa.zsh` opens independently checked local Word files read-only, with fonts and version recorded for affected cases. |
| Evaluation | `evals/run.py`, `evals/judge.py`, `evals/cases.json`, driver tests and the operator guide own qualification, isolation, metrics and frozen tasks. |
| Evidence and publication | Preserve the portfolio and past evidence. Extend project status, architecture, roadmap and the current PR. Run the existing suite from a clean checkout and keep specifications out of the bundle. |

## Decisions

- **Early feedback.** IV verifies accepted inputs and final files but provides no design-pressure signal before writing. Retain the canonical gate and add an optional CLI operation with separate advisory categories. A parallel validator or mandatory aesthetic gate would duplicate the contract or reject valid designs. Verify shared negative cases, no writes, and success with warnings.
- **Composition.** Compare existing native components on the frozen challenge first. Attempt source-preserving brief controls when a rendered defect is attributable to geometry or grouping. Extend native serialization only if a remaining reader task cannot be solved through the current brief and has matched proof.
- **Model evidence.** The available environment can validate the runner and archive contracts. Live evidence requires a separate authorized host that passes a real capability smoke. Keep frozen arms, paired configuration, trace evidence and human acceptance distinct.

## Sources consulted on 2026-12-04

The first four sources describe the lifecycle, bounded existing-project adoption, and read-only analysis. This repository uses the lifecycle with Markdown and its existing tools. [Spec Kit repository](https://github.com/github/spec-kit) · [Quickstart](https://github.github.com/spec-kit/quickstart) · [Existing projects](https://github.github.com/spec-kit/how-to/existing-projects.html) · [Agentic SDD](https://github.github.com/spec-kit/reference/agentic-sdd.html)

The remaining sources inform phase checks, realistic skill evaluations, progressive disclosure and the native package/runtime boundaries. The Microsoft entry point redirects to the Open XML SDK page. The moving Python 3 landing page was checked, with Python 3.11 remaining the compatibility floor. [Codex workflow iteration](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) · [Skill evaluation](https://developers.openai.com/blog/eval-skills) · [Agent Skills specification](https://agentskills.io/specification) · [Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/open-xml-sdk) · [Python 3 docs](https://docs.python.org/3/) · [Python 3.11 docs](https://docs.python.org/3.11/)
