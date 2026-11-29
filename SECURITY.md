# Security

The supported workflow accepts a UTF-8 JSON brief, verified packaged PNGs, and normalized illustrations approved by the operator. It writes new DOCX and PPTX files and offers an optional DOCX-to-PDF workflow. Keep the skill and manifest in a trusted, reviewed location. Use an approved host sandbox and an owner-controlled workspace for native decoding and rendering.

Use the [local security contract](skills/kmdstudio/references/security.md) for operational rules and the [threat model](docs/threatmodel.md) for controls and residual risks. The DOCX, PPTX and PDF checks are scoped to generated packages. The optional importer handles explicitly authorized PNG and JPEG files. Independent release review remains open.

Report suspected vulnerabilities privately to the project owner or maintainer through the channel where you obtained KMDStudio. Include the affected version, expected behavior, and sanitized evidence. Share any potentially sensitive material only with the maintainer's authorization. No public security reporting address has been designated for this milestone.
