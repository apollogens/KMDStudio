# Document Excellence III research

Baseline `aab6385a734dd5055fd7fa71709d5b9cf5d99091` on `dev/visual-intelligence`. Package metadata comes from `pyproject.toml` and skill frontmatter. The schema, semantic validator and generator define the supported Word contract. Reproducible evidence lives with the tracked benchmarks, archived bundles, native Word renders and exact-head CI. The README and roadmap explain that evidence.

## Source and decision matrix

| Primary source and standing | Finding | Observed project problem | Decision | Verification |
| --- | --- | --- | --- | --- |
| [Agent Skills specification](https://agentskills.io/specification), format specification. [Codex skills](https://developers.openai.com/codex/skills/), official host guidance | Metadata supports discovery and resources can load progressively. | The entry point directed authors to several references at once. | Route by format and defer specialized planning, typography and visual references to the relevant decision. | Check local resource paths, isolated bundle and explicit/implicit pilot cases. |
| [Codex subagents](https://developers.openai.com/codex/subagents/), official operating guidance | Parallel work suits bounded investigation and independent review. | Showcase authors cannot independently assess their own decisions. | Split authoring ownership and give the independent reviewer anonymous page sets. Keep portable execution independent of orchestration. | Reviewer records scores and evidence separately from author notes. |
| [OpenAI skill eval guidance](https://developers.openai.com/blog/eval-skills), official recommendation | Combine trace-aware deterministic checks with qualitative grading. | Nested run produced no evidence of local tool use. An old explicit case had no required artifact. | Require standalone smoke qualification and add an exact-gated explicit task with a native table. | Judge artifact and trace separately, then apply the visual rubric. |
| [OpenAI GPT-6 Astra skills guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), model-specific recommendation | Tune instructions to demonstrated failure modes and retest actual outcomes. | Structure checks cannot measure design judgment. | Keep compact reader-task planning and conditionally load existing decisions. | Compare frozen skill, candidate and ordinary arm on the same host when qualified. |
| [USWDS typography](https://designsystem.digital.gov/components/typography/) and [GOV.UK typography](https://brand.design-system.service.gov.uk/typography/), official design recommendations | Type roles, measure, scale and weight help readers interpret hierarchy. | Long bold leads fight the opening focal point. Some pages have similar title/lead grids despite different needs. | Separate display, lead, heading, body and caption roles. Use regular and italic leads where they carry sentence-length context. | Inspect all Word pages and actual effective faces. |
| [Microsoft Open XML SDK](https://learn.microsoft.com/en-us/office/open-xml/) and [Word accessibility](https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities), technical and official accessibility guidance | Structured headings, captions, descriptions and native data tables preserve meaning. | Current bars compare only against the largest observed local cell. Layout tables can expose table navigation. | Add a bounded shared axis maximum to an existing native component. Preserve text order and check data cells. | Compare matched tables and exact Word package content. Native structural checks supplement human assistive-technology testing. |
| [OpenType OS/2](https://learn.microsoft.com/en-us/typography/opentype/spec/os2), technical specification. [Microsoft font embedding](https://support.microsoft.com/en-us/office/fonts/benefits-of-embedding-custom-fonts), official host guidance | Font embedding permissions and font availability matter for rendering and editing. | Session availability does not guarantee recipient availability or identical wrapping. | Repeat the locked login-session workflow and render a named fallback edition. Leave package profile closed to font payloads. | Compare effective PostScript faces and page count. Run an embed/edit/save/reopen feasibility trial only when a separate recipient host is available. |
| [cProfile](https://docs.python.org/3.11/library/profile.html), [timeit](https://docs.python.org/3.11/library/timeit.html) and [tracemalloc](https://docs.python.org/3.11/library/tracemalloc.html), standard-library documentation | Timing and diagnostic instrumentation answer different questions. | Earlier findings combined subjective speed and runtime packaging observations. | Measure repeated uninstrumented phases, then collect separate diagnostics. | Preserve raw samples, sizes, environment and phase definitions. |

Repository presentation references, identity choices and role of the supplied branding precedent are in the [brand note](BRAND.md).

## Six supplied design references

| Reference | Visual observation | KMDStudio application | Proof |
| --- | --- | --- | --- |
| Identity | Strong black wordmark, deliberate placement and broad areas of quiet paper. | Compact original mark, open field and consistent brand typography. | README hero, usage proof and social image. |
| Repository | First-screen product proposition is paired with an actual view of the output. | Show genuine rendered editable documents early. Put archival milestones behind evidence links. | Old and new GFM proofs. |
| Editorial | Big and small type share a visible grid. Asymmetry gives each spread a focal point. | Use large entry type and change the region arrangement with the reader's task. | Publication cover and interior sequence. |
| Information design | Measures, labels and color sit within one visual system. | Use large opening finding and editable evidence tables with consistent scale and legible values. | Same-source scale comparison in the verification report. |
| Learning | Large section entry introduces the subject. Worked material, graphic and practice have distinct jobs. | Move from map to profile, practice sheet and keys. Include source numbers and learner retrieval tasks. | Russian guide, table, profile and answer key. |
| English type | A display serif and a readable sans each have a clear role. | Use qualified face pairs, optical size contrast and real rather than simulated weight. | Word face diagnostics and six-page publication. |

## Baseline triage

| Observation | Classification | Treatment |
| --- | --- | --- |
| Long bold leads, similar page starts, weakly differentiated interiors | Design decision | Give lead and heading separate type roles. Plan page tasks and inspect real Word renders. Evidence for autonomous judgment remains open. |
| Several references named in one unconditional workflow | Instruction and retrieval | Narrow the entry route. Keep detail available on demand. |
| 98 and 96 both use full-scale bars in equal-width 100-case cohorts | JSON expressiveness | Add an optional explicit maximum after reproducing the misleading auto scale. |
| A small sidebar pushed to an otherwise sparse page | Document design and pagination | Shorten the headline and summary in the brief, then render again. |
| Narrative block immediately following a table can lack separation | Generator spacing behavior | Use existing caption or heading spacing when it serves a reading purpose. No blanket change to retained document output. |
| Optional faces substitute in an already running or unprepared process | Font session availability | Prepare before launching Word and inspect actual rendered text spans. |
| Recipient layout and production PDF containment unavailable | Rendering and environment limits | Keep evidence scoped to the Mac renderer. |
| Historical hero proportions and stale PR copy | Product presentation | Use a curated preview system and update the existing development review surface where authorized. |
