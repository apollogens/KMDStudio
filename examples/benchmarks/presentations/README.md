# Presentation benchmarks

Four eight-slide briefs exercise the native presentation profile. The [frozen source and acceptance criteria](source.md) define the content, reading tasks, exact transcripts, table data and approved picture descriptions. All scenarios are synthetic.

| Brief | Audience and design | What to verify |
| --- | --- | --- |
| [Web request](web-request.json) | Live technical lesson in Russian. Dark question and practice slides frame a quiet explanatory sequence. | Read the URL decomposition, DNS exchange and exact HTTP/1.1 paragraphs. Check the edited answer on the final slide, both presenter notes, Cyrillic, and the contrast and effective face of the technical examples. |
| [Exhibition gallery](edge-gallery.json) | Self-guided dark editorial treatment. A large print carries the opening, images enter from alternating edges, and a same-scale pair fills the comparison. | Find the descending steps, the widening gap and the returning strip. Check the opening crop and exact captions. |
| [Exhibition study](edge-study.json) | Self-guided typographic treatment. A broad title opens on white, a left rail holds the observations, and the comparison stacks within the study grid. | Answer the same comparison question. Confirm the opening, grid, typography and image scales differ when both versions are anonymous and grayscale. Verify ordered native content and image bytes match the gallery edition. |
| [Refill pilot](refill-pilot.json) | Self-guided decision brief. An editable process sequence leads to scoped evidence, service time and the next action. | Check that the bars share a visible zero, measure 420 and 168 points, and represent 4.0 and 1.6 kg per 100 completed uses. Check the 42 s median and 45 s ceiling against the native decision table. |

## Reproduce

Run from the repository root with the supported local interpreter. The shell commands stage input copies in a new temporary workspace and leave the original briefs untouched. The output gates run as part of the normal CLI.

```sh
repo=$(pwd -P)
kmd_python="$repo/.venv/bin/python"
skill="$repo/skills/kmdstudio"
qa=$(mktemp -d)
base=examples/benchmarks/presentations
assets=examples/benchmarks/design-knowledge/assets
manifest_sha=2a765a55978a9940ec41e1085a61ceadd187b3269ab5ba896d7fe862c07995fc
mkdir -p "$qa/examples/benchmarks/design-knowledge"
cp -R "$base" "$qa/examples/benchmarks/"
cp -R "$assets" "$qa/examples/benchmarks/design-knowledge/"
for deck in web-request refill-pilot; do
  "$kmd_python" -E -s -S -B "$skill/scripts/generate.py" --root "$qa" \
    --format pptx --spec "$base/$deck.json" --output "$deck.pptx" || exit 1
done
for deck in edge-gallery edge-study; do
  "$kmd_python" -E -s -S -B "$skill/scripts/generate.py" --root "$qa" \
    --format pptx --spec "$base/$deck.json" --output "$deck.pptx" \
    --asset-manifest "$assets/manifest.json" --asset-manifest-sha256 "$manifest_sha" || exit 1
done
printf '%s\n' "$qa"
```

## Review

Open the four complete results in the intended presentation application where available. Use a slide contact sheet to check the hierarchy and sequence, then inspect the visuals, technical examples, table and notes at presentation size. Edit a representative title, transcript line, table cell and bar in separate copies, save and reopen to test native editing.

For a macOS Quick Look diagnostic of all slides, generate one-slide probes from the same briefs with the required IDs filtered to each slide. Compare the bytes of the probe’s `ppt/slides/slide1.xml` with the original deck’s corresponding slide part and confirm the supporting theme, master, layout and image bytes match. Render the verified probes with `qlmanage -t -s 960 -o PREVIEW_DIRECTORY PROBE_PATHS`. Record substitutions, layout and crop observations against the renderer. Use the complete deck to check slide navigation, presenter notes and application accessibility.

For a blinded design review, hide the file names and profile identifiers. Ask readers where they looked first on each exhibition cover and how they found the gap and strip in the comparison. Record the response and defects at slide IDs before revealing the treatments.
