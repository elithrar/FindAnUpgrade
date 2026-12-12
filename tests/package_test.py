import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from fau_tools import packaging as package

ROOT = Path(__file__).resolve().parents[1]


class PackageTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=ROOT / ".work")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for file in package.source_files():
            destination = self.root / file.relative_to(ROOT)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, destination)
        self.version = package.validate(self.root)

    def test_optimized_packaging_rejects_changed_library_bytes(self):
        library = self.root / "FindAnUpgrade/Libs/SomethingNeedDoing/Core.lua"
        library.write_bytes(library.read_bytes() + b"\n-- unexpected change\n")
        result = subprocess.run(
            [
                sys.executable,
                "-O",
                "-c",
                "from pathlib import Path; import sys; "
                "from fau_tools.packaging import validate; validate(Path(sys.argv[1]))",
                str(self.root),
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SomethingNeedDoing checksum mismatch: Core.lua", result.stderr)

    def test_candidate_is_reproducible_and_payload_exact(self):
        first = package.build(self.root, self.root / "out1")
        second = package.build(self.root, self.root / "out2")
        self.assertEqual(first, second)
        for filename in first["archives"]:
            self.assertEqual(
                (self.root / "out1" / filename).read_bytes(),
                (self.root / "out2" / filename).read_bytes(),
            )
        addon = self.root / "out1" / f"FindAnUpgrade-{self.version}.zip"
        with zipfile.ZipFile(addon) as z:
            self.assertEqual(
                set(z.namelist()), {"FindAnUpgrade/" + name for name in package.SHIPPED}
            )

    def test_bundled_catalog_and_full_license_survive_both_archives(self):
        package.build(self.root)
        addon = self.root / "dist" / f"FindAnUpgrade-{self.version}.zip"
        source = self.root / "dist" / f"FindAnUpgrade-{self.version}-source.zip"
        with zipfile.ZipFile(addon) as z:
            for name in [
                "Data/Catalog.lua",
                "Data/ATT-LICENSE.txt",
                "LICENSE",
                "XPISLAND-LICENSE.txt",
            ]:
                self.assertEqual(
                    z.read("FindAnUpgrade/" + name),
                    (self.root / "FindAnUpgrade" / name).read_bytes(),
                )
            self.assertEqual(
                package.digest(z.read("FindAnUpgrade/Data/ATT-LICENSE.txt")),
                package.ATT_LICENSE_SHA256,
            )
        with zipfile.ZipFile(source) as z:
            prefix = f"FindAnUpgrade-{self.version}-source/"
            for name in [
                "FindAnUpgrade/Data/Catalog.lua",
                "FindAnUpgrade/Data/ATT-LICENSE.txt",
                "data/catalog-source.json",
                "data/catalog-sources.json",
                "data/catalog-complete-source.json",
                "data/catalog-complete-sources.json",
                "data/catalog-public-records.json",
                "data/catalog-metadata-records.json",
                "data/catalog-compiled-quests.json",
                "data/catalog-primary-records.json",
                "data/catalog-client-evidence.json",
                "fau_tools/catalog.py",
                "fau_tools/importer.py",
                "fau_tools/sources.py",
            ]:
                self.assertEqual(z.read(prefix + name), (self.root / name).read_bytes())

    def test_catalog_load_order_staleness_and_license_loss_are_rejected(self):
        toc = self.root / "FindAnUpgrade/FindAnUpgrade.toc"
        original = toc.read_bytes()
        canonical = original.replace(b"\r\n", b"\n")
        self.assertIn(b"Data/Quests.lua\nData/Catalog.lua", canonical)
        reordered = canonical.replace(
            b"Data/Quests.lua\nData/Catalog.lua", b"Data/Catalog.lua\nData/Quests.lua"
        )
        self.assertNotEqual(reordered, canonical)
        toc.write_bytes(reordered)
        with self.assertRaisesRegex(ValueError, "load order"):
            package.validate(self.root)
        toc.write_bytes(original)
        path = self.root / "FindAnUpgrade/Data/Catalog.lua"
        original = path.read_bytes()
        changed = original.replace(b"schemaVersion=", b"schemaVersion=9", 1)
        self.assertNotEqual(changed, original)
        path.write_bytes(changed)
        with self.assertRaisesRegex(ValueError, "catalog is stale"):
            package.validate(self.root)
        path.write_bytes(original)
        path = self.root / "FindAnUpgrade/Data/ATT-LICENSE.txt"
        path.write_text("MIT label without the copyright, permission or disclaimer")
        with self.assertRaisesRegex(ValueError, "MIT permission"):
            package.validate(self.root)

    def test_source_excludes_dependencies_references_credentials(self):
        for directory in [".work", "references", ".library-transfer", ".git"]:
            path = self.root / directory / "private.txt"
            path.parent.mkdir()
            path.write_text("must not ship")
        incidental = (
            "fau_tools/scratch.py",
            "data/private.json",
            "data/local-review.json",
            "tests/private_test.py",
            ".github/workflows/private.yml",
        )
        for name in incidental:
            path = self.root / name
            path.write_bytes(b"must not ship despite its source-like suffix")
        package.build(self.root)
        with zipfile.ZipFile(
            self.root / f"dist/FindAnUpgrade-{self.version}-source.zip"
        ) as z:
            self.assertFalse(any("private.txt" in name for name in z.namelist()))
            prefix = f"FindAnUpgrade-{self.version}-source/"
            self.assertFalse(
                set(prefix + name for name in incidental) & set(z.namelist())
            )
            self.assertEqual(
                set(z.namelist()),
                {
                    prefix + file.relative_to(ROOT).as_posix()
                    for file in package.source_files()
                },
            )
            for name in ("pyproject.toml", "uv.lock", ".python-version"):
                self.assertEqual(z.read(prefix + name), (ROOT / name).read_bytes())
            self.assertFalse(
                any(".work/" in name or ".venv/" in name for name in z.namelist())
            )

    def test_source_archive_rebuilds_without_git_metadata(self):
        expected = package.build(self.root)
        source = self.root / "dist" / f"FindAnUpgrade-{self.version}-source.zip"
        with zipfile.ZipFile(source) as archive:
            archive.extractall(self.root / "extracted")
        extracted = self.root / "extracted" / f"FindAnUpgrade-{self.version}-source"
        self.assertFalse((extracted / ".git").exists())
        self.assertFalse((extracted / "dist").exists())
        self.assertEqual(package.build(extracted), expected)

    def test_build_regenerates_reports_without_trusting_missing_or_dirty_outputs(self):
        from fau_tools.catalog import build_complete, coverage

        facts = {
            path.relative_to(self.root): path.read_bytes()
            for path in (self.root / "data").glob("*.json")
        }
        self.assertEqual(len(facts), 20)
        self.assertIn(Path("data/catalog-reviewed-updates.json"), facts)
        self.assertIn(Path("data/catalog-starter-roles.json"), facts)
        self.assertFalse((self.root / "dist").exists())
        first = package.build(self.root)
        expected_source, expected_report = build_complete(self.root)
        report = self.root / "dist/catalog-reconciliation.json"
        coverage_path = self.root / "dist/catalog-coverage.json"
        self.assertEqual(json.loads(report.read_bytes()), expected_report)
        self.assertEqual(
            json.loads(coverage_path.read_bytes()),
            coverage(
                expected_source,
                (self.root / "FindAnUpgrade/Data/Catalog.lua").read_bytes(),
                self.root,
            ),
        )
        report.write_bytes(b"invalid diagnostic JSON")
        coverage_path.write_text('{"liveClientVerified": true}', encoding="utf-8")
        self.assertEqual(package.validate(self.root), self.version)
        self.assertEqual(package.build(self.root), first)
        self.assertEqual(json.loads(report.read_bytes()), expected_report)
        self.assertFalse(json.loads(coverage_path.read_bytes())["liveClientVerified"])
        self.assertEqual(
            {
                path.relative_to(self.root): path.read_bytes()
                for path in (self.root / "data").glob("*.json")
            },
            facts,
        )

    def test_missing_declared_source_cannot_produce_a_source_archive(self):
        (self.root / "fau_tools/membership.py").unlink()
        with self.assertRaisesRegex(
            ValueError, "Missing declared source files: fau_tools/membership.py"
        ):
            package.build(self.root)
        self.assertFalse(
            (self.root / "dist" / f"FindAnUpgrade-{self.version}-source.zip").exists()
        )

    def test_source_inventory_covers_every_tracked_maintained_file(self):
        if not (ROOT / ".git").exists():
            self.skipTest("Source snapshots intentionally omit Git metadata")
        tracked = subprocess.check_output(
            ["git", "ls-files", "-z"], cwd=ROOT, text=True, encoding="utf-8"
        ).split("\0")
        maintained = {name for name in tracked if name and (ROOT / name).is_file()}
        declared = {
            path.relative_to(ROOT).as_posix() for path in package.source_files()
        }
        self.assertEqual(maintained - declared, set())

    def test_stray_shipped_file_is_rejected(self):
        (self.root / "FindAnUpgrade/surprise.lua").write_text("print('unreviewed')")
        with self.assertRaisesRegex(ValueError, "Unexpected addon manifest"):
            package.validate(self.root)

    def test_wrong_client_and_load_order_are_rejected(self):
        path = self.root / "FindAnUpgrade/FindAnUpgrade.toc"
        original = path.read_text()
        path.write_text(original.replace("16001", "120001"))
        with self.assertRaisesRegex(ValueError, "interface"):
            package.validate(self.root)
        path.write_text(
            original.replace("Model.lua\nShortlist.lua", "Shortlist.lua\nModel.lua")
        )
        with self.assertRaisesRegex(ValueError, "load order"):
            package.validate(self.root)

    def test_version_mismatch_is_rejected(self):
        path = self.root / "FindAnUpgrade/Core.lua"
        path.write_text(
            path.read_text().replace(
                f'version = "{self.version}"', 'version = "999.999.999"'
            )
        )
        with self.assertRaisesRegex(ValueError, "version mismatch"):
            package.validate(self.root)

    def test_saved_variables_cannot_add_duplicate_or_foreign_owners(self):
        path = self.root / "FindAnUpgrade/FindAnUpgrade.toc"
        original = path.read_text(encoding="utf-8")
        for declaration in [
            "## SavedVariables: FindAnUpgradeDB",
            "## SavedVariables: QuestieDB",
            "## savedvariables : QuestieDB",
            "## SavedVariablesPerCharacter: FindAnUpgradeDB",
            "## SavedVariablesPerCharacter: QuestieDB",
            "## savedvariablespercharacter: ",
        ]:
            with self.subTest(declaration=declaration):
                path.write_text(original + "\n" + declaration + "\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "SavedVariables ownership"):
                    package.build(self.root)
                self.assertFalse(
                    (self.root / "dist").exists(),
                    "Invalid metadata produced package output",
                )
        path.write_text(original, encoding="utf-8")
        self.assertEqual(package.validate(self.root), self.version)

    def test_duplicate_and_flavored_interface_metadata_cannot_package(self):
        path = self.root / "FindAnUpgrade/FindAnUpgrade.toc"
        original = path.read_text(encoding="utf-8")
        for declaration in [
            "## Interface: 16001",
            "## Interface: 120001",
            "## interface : 16001",
            "## Interface-Camelot: 16001",
        ]:
            with self.subTest(declaration=declaration):
                path.write_text(original + "\n" + declaration + "\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "interface"):
                    package.build(self.root)
                self.assertFalse(
                    (self.root / "dist").exists(),
                    "Invalid metadata produced package output",
                )
        path.write_text(original, encoding="utf-8")
        self.assertEqual(package.validate(self.root), self.version)

    def test_duplicate_version_metadata_cannot_package(self):
        path = self.root / "FindAnUpgrade/FindAnUpgrade.toc"
        original = path.read_text(encoding="utf-8")
        for declaration in [
            "## Version: " + self.version,
            "## Version: 999.999.999",
            "## version : " + self.version,
            "## Version: invalid",
        ]:
            with self.subTest(declaration=declaration):
                path.write_text(original + "\n" + declaration + "\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "semantic version"):
                    package.build(self.root)
                self.assertFalse(
                    (self.root / "dist").exists(),
                    "Invalid metadata produced package output",
                )
        path.write_text(original, encoding="utf-8")
        self.assertEqual(package.validate(self.root), self.version)

    def test_syntax_and_stale_classification_are_rejected(self):
        path = self.root / "FindAnUpgrade/Model.lua"
        original = path.read_text()
        path.write_text("this is not lua")
        with self.assertRaisesRegex(ValueError, "syntax"):
            package.validate(self.root)
        path.write_text(original)
        path = self.root / "FindAnUpgrade/Data/Quests.lua"
        path.write_text(
            path.read_text().replace(
                '[286] = "verifiedUnchanged"', '[286] = "verifiedNew"'
            )
        )
        with self.assertRaisesRegex(ValueError, "stale"):
            package.validate(self.root)


if __name__ == "__main__":
    unittest.main()
