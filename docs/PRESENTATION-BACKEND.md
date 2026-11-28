# Presentation backend decision

The goal is a small, reproducible, editable Office package from a bounded offline brief on Python 3.11 and later. The Word path retains its flow schema and standard-library execution. Presentation-specific generation and validation use fixed-canvas geometry and logical reading order.

| Candidate | Evaluation | Decision |
| --- | --- | --- |
| python-pptx 1.0.2 | MIT package with portable Python API and native shapes, tables, images, notes and charts. Its declared closure includes Pillow, lxml, XlsxWriter and typing-extensions. An ARM64 deployment must review platform wheels and the bundled blank template. A separate output profile would still be required. | Keep as an adapter candidate if the native profile needs materially broader Office features. [Project documentation](https://python-pptx.readthedocs.io/en/latest/) · [Registry metadata](https://pypi.org/pypi/python-pptx/json) |
| PptxGenJS 4.0.1 | MIT package, broad slide support, JavaScript runtime and npm closure. Keep its remote media and embedding features outside the authorized workflow. | No runtime adoption for this milestone. [Library guide](https://gitbrent.github.io/PptxGenJS/) · [Pinned manifest](https://github.com/gitbrent/PptxGenJS/blob/v4.0.1/package.json) |
| Bounded PresentationML | Python XML generation and stored classic ZIP. No extra runtime, binary decoder or active templates. Limited Office feature scope and direct responsibility for conformance. The spike demonstrated a native title, Cyrillic text and table in Quick Look. | Chosen for brief-controlled packages. Read-only validator and application checks are separate gates. [Microsoft PresentationML model](https://learn.microsoft.com/en-us/office/open-xml/presentation/structure-of-a-presentationml-document) |

No package installation, runtime lock, font install, native chart workbook or downloaded design asset was needed. The output validator owns archive, relationship, markup and fidelity verification separately from construction. The milestone verification records the actual application and SDK outcomes.
