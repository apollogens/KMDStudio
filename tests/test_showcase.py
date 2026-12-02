import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.verify_bundle import SHOWCASE_ARTIFACTS, verify_showcase_receipt


class ShowcaseReceiptTests(unittest.TestCase):
    def test_retained_receipt_binds_package_and_ordered_page_files(self):
        name = "saturday-repair-table"
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            receipt = folder / f"{name}-word.json"
            docx = folder / f"{name}.docx"
            pages = folder / f"{name}-pages"
            for path in (receipt, docx):
                shutil.copyfile(SHOWCASE_ARTIFACTS / path.name, path)
            shutil.copytree(SHOWCASE_ARTIFACTS / pages.name, pages)
            verify_showcase_receipt(folder, name, 2)

            evidence = json.loads(receipt.read_bytes())
            evidence["pages"][0]["dimensions_px"] = [900, 1200]
            original = receipt.read_bytes()
            receipt.write_text(json.dumps(evidence), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "page dimensions"):
                verify_showcase_receipt(folder, name, 2)
            receipt.write_bytes(original)

            extra = pages / "page-03.png"
            extra.write_bytes(b"extra page")
            with self.assertRaisesRegex(ValueError, "page files"):
                verify_showcase_receipt(folder, name, 2)
            extra.unlink()
            (pages / "page-01.png").write_bytes((pages / "page-02.png").read_bytes())
            with self.assertRaisesRegex(ValueError, "page receipt"):
                verify_showcase_receipt(folder, name, 2)

            docx.write_bytes(docx.read_bytes() + b"extra")
            with self.assertRaisesRegex(ValueError, "DOCX receipt"):
                verify_showcase_receipt(folder, name, 2)
