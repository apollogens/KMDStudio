# KMDStudio constitution

1. **Native editability.** Text, data, and document structure MUST remain editable in the target application. Approved illustrations may remain raster assets.
2. **Source fidelity.** Exact source content and required meaning MUST take priority over decorative treatment. Layout-only corrections MUST preserve both.
3. **Separation.** The host agent chooses editorial and visual intent. The generator MUST treat the brief as bounded data and serialize it deterministically.
4. **Canonical skill.** The supported portable implementation MUST remain under `skills/kmdstudio`. Project development records belong outside the distribution.
5. **Core dependencies.** Generation and local preflight MUST use the Python standard library unless a justified architecture change has owner approval.
6. **Security.** Maintain the authority boundaries in [SECURITY.md](../SECURITY.md). The input and artifact gates MUST fail closed. Advisory design judgment MUST remain distinguishable from those gates.
7. **Independent checks.** Verification MUST inspect the built package separately from construction. Material changes SHOULD receive a review by someone who did not author them.
8. **Compatibility.** Keep supported briefs and frozen regressions reproducible. Change a contract only with a documented reason and compatible migration or default.
9. **Evidence.** A visual improvement claim SHOULD be supported by a same-source comparison in the target renderer. Native structure claims require package evidence.
10. **Capability reporting.** Identify unsupported features, incomplete checks, and blocked dependencies explicitly. Separate observed results from hypotheses.
11. **Context efficiency.** The entry point SHOULD route directly to the minimum task-specific guidance. Keep reusable instructions close to their canonical contract.
12. **Human acceptance.** Package checks, visual inspection, model judgments, and owner acceptance MUST be recorded separately.

For a bounded feature, use Constitution → Specify → Clarify → Plan → Tasks → Analyze → Implement → Converge. Freeze acceptance before experiments. Record significant requirement changes and the evidence for each final status.
