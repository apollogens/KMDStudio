# Document Excellence III review provenance

The original reviewer was a separate **Codex model subagent**. It handled review and evaluation infrastructure and did not author the showcase briefs or pages. The precise model identifier and host rollout were unavailable in the retained record. The original report and scores concern the [published 7b47fa9 edition](https://github.com/apollogens/KMDStudio/blob/7b47fa9ae80490c17402754dfdb36628dff25cc3/docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md). Human owner judging is NOT RUN.

## Original instruction

The available review assignment passed to the subagent was:

> Independent reviewer only, do not author artifacts you evaluate. Read-only baseline and evaluation/security audit first. Own docs/VERIFICATION-DOCUMENT-EXCELLENCE-III.md (or coordinate evidence docs), pinned 100-point visual rubric and randomized visual review of all 4 incoming showcases; content/accessibility and packaging criteria, existing standalone smoke gate investigate exact blocker, use separately authorized host only. Check actual remote PR head/CI if possible and note auth. Do not edit core or other docs or commit. Send findings and scoring anchors early.

The reviewer froze the [category anchors and cutoff](VERIFICATION-DOCUMENT-EXCELLENCE-III.md#showcase-review-protocol) before visual scoring. The threshold was 85/100 with zero critical defects. Text, cell values, editability and package structure were checked separately from visual scores.

## Anonymization record

The working copies preserved full page order. The reviewer copied sets to shuffled neutral directories such as `R01` and `R02`, then matched the page observations against the source sets. Three original label keys and the SHA-256 of every staged page are recorded in the [anonymization evidence](../artifacts/showcase/evidence/review/original-anonymization.json). The key for the six-edition pass includes an interim automatic-scale Word render. The corrected report wording on its outer pages was later checked against the final control. The document subject, title, language and footer remained visible. Author handoffs and known issues were available to the reviewer, and the retained files cannot establish when it first read each key. The procedure reduced label bias.

## Available raw observations

These excerpts are the reviewer's original messages. The complete model event trace and a timestamped per-page scoring worksheet were unavailable. The [published scorecard](VERIFICATION-DOCUMENT-EXCELLENCE-III.md#independent-showcase-results) retains the six criterion scores and totals.

- **Doorway and fallback.** “Final synchronized Doorway primary 93/100 and portable 89/100. All final pages reviewed directly or by identical prior raster hash. P2/P4 short wraps resolved, p3 right column head remains ~14 px higher, no content loss.”
- **Contour.** “Final contour visual gate clears 93/100 (18/18/19/14/14/10). Retrieve side Б 40% vs side А 16% from same 40 m change over 100 m vs 250 m. В–Г steepest 200–240 m at a 50% descent. Map/profile/ledger agree visually. P3 process-to-ledger transition is tight but readable; no clip/overflow on six pages.”
- **Handoffs.** “Report visual review final vs matched auto-scale: 90/100 (17/18/19/14/13/9) vs 87/100 (17/18/19/11/13/9), control fails the critical graphic fidelity gate because both 98 and 96 render 244 px and disagree with retained 0–100 caption; fixed pair 239 and 234 px.”
- **Repair Table.** “Proposal visually passes 92/100 (18/18/19/13/14/10). Confirmed 29 Jan 2027 commitment deadline, Saturday 20 Feb, 12 places, GBP 420=120+110+120+70, ≥8 households and within budget and all incidents resolved for repeat, host can decline at intake.”

The audit's [Word baseline measurements](../artifacts/showcase/evidence/review/word-layout-audit.json) are direct evidence for the narrow post-review corrections. The implementing model inspected the changed pages. No new independent rubric scores were assigned to the corrected edition.
