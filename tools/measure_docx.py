"""Measure local DOCX generation phases with frozen representative briefs."""

import argparse
import cProfile
import json
import platform
import pstats
import subprocess
import sys
import timeit
import tracemalloc
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/kmdstudio/scripts/generate.py"
FIXTURES = {
    "small": ("examples/benchmarks/document-excellence/baseline/reading-room-booking.json", None),
    "medium": ("examples/benchmarks/visual-intelligence/dispatch-readiness.json", None),
    "large": (
        "examples/benchmarks/document-excellence-ii/integrated/edge-of-the-water.json",
        ("examples/benchmarks/design-knowledge/assets/manifest.json",
         "2a765a55978a9940ec41e1085a61ceadd187b3269ab5ba896d7fe862c07995fc"),
    ),
}


def timings(action, repeats):
    samples = timeit.repeat(action, number=1, repeat=repeats)
    milliseconds = [round(sample * 1000, 3) for sample in samples]
    return {"median": median(milliseconds), "min": min(milliseconds),
            "max": max(milliseconds), "samples": milliseconds}


def measure(repeats):
    # Imports happen outside the in-process phase measurements.
    sys.path.insert(0, str(SCRIPT.parent))
    from guard import read_json, verified_assets
    from layout import WordLayout
    from raster import verified_rasters
    from review_docx import check_docx
    from spec import validate_spec

    def launch_cli():
        subprocess.run(
            [sys.executable, "-E", "-s", "-S", "-B", str(SCRIPT), "--help"],
            stdout=subprocess.DEVNULL, check=True,
        )

    result = {
        "host": platform.platform(),
        "python": sys.version.split()[0],
        "repeats": repeats,
        "cli_help_startup_ms": timings(launch_cli, repeats),
        "fixtures": {},
    }
    for size, (relative_path, manifest) in FIXTURES.items():
        assets = verified_assets()
        if manifest:
            assets.update(verified_rasters(ROOT, *manifest))

        def parse_and_validate():
            brief = read_json(ROOT / relative_path)
            return brief, validate_spec(brief, assets)

        spec, design = parse_and_validate()

        def generate():
            return WordLayout(spec, assets, design).build()

        document = generate()

        def verify():
            check_docx(document, assets, spec=spec)

        def pipeline():
            brief, tokens = parse_and_validate()
            data = WordLayout(brief, assets, tokens).build()
            check_docx(data, assets, spec=brief)

        observed = {
            "brief": relative_path,
            "blocks": len(spec["blocks"]),
            "docx_bytes": len(document),
            "parse_validate_ms": timings(parse_and_validate, repeats),
            "generate_ms": timings(generate, repeats),
            "verify_ms": timings(verify, repeats),
        }
        tracemalloc.start()
        pipeline()
        _, observed["python_peak_bytes"] = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        profiler = cProfile.Profile()
        profiler.runcall(pipeline)
        stats = pstats.Stats(profiler)
        observed["profile_cumulative_top"] = [
            {"function": f"{Path(location[0]).name}:{location[2]}",
             "cumulative_ms": round(values[3] * 1000, 3)}
            for location, values in sorted(stats.stats.items(), key=lambda item: -item[1][3])[:12]
        ]
        result["fixtures"][size] = observed
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeats", type=int, default=15)
    args = parser.parse_args()
    if args.repeats < 3:
        parser.error("use at least three repeats")
    print(json.dumps(measure(args.repeats), indent=2))
