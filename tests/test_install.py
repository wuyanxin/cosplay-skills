import importlib.util
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("cosplay_installer", ROOT / "scripts/install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="cosplay-install-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_default_english_and_chinese_switch(self):
        target = self.root / "user" / "skills"
        actions = installer.install(target=target)
        self.assertEqual(len(actions), 29)
        self.assertEqual((target / "cosplay").resolve(), (ROOT / "skills/cosplay").resolve())
        installer.install(language="zh", target=target)
        self.assertEqual((target / "cosplay").resolve(), (ROOT / "locales/zh-CN/skills/cosplay").resolve())
        installer.install(language="en", target=target)
        self.assertEqual((target / "cos-designer").resolve(), (ROOT / "skills/cos-designer").resolve())

    def test_project_bundle_link_can_switch(self):
        project = self.root / "project"
        project.mkdir()
        target = project / ".agents" / "skills"
        installer.install(scope="project", project_root=project)
        self.assertTrue(target.is_symlink())
        self.assertEqual(target.resolve(), (ROOT / "skills").resolve())
        installer.install(language="zh-CN", scope="project", project_root=project)
        self.assertEqual(target.resolve(), (ROOT / "locales/zh-CN/skills").resolve())
        self.assertTrue((target / "cos-coder/SKILL.md").is_file())

    def test_existing_bundle_link_rejects_partial_install(self):
        target = self.root / "skills"
        target.symlink_to(ROOT / "skills", target_is_directory=True)
        with self.assertRaises(ValueError):
            installer.install(language="zh", target=target, selected=["cosplay"])
        self.assertEqual(target.resolve(), (ROOT / "skills").resolve())

    def test_subset_and_dry_run(self):
        target = self.root / "skills"
        installer.install(language="zh", target=target, selected=["cosplay", "cos-coder"], dry_run=True)
        self.assertFalse(target.exists())
        installer.install(language="zh", target=target, selected=["cosplay", "cos-coder"])
        self.assertEqual(sorted(path.name for path in target.iterdir()), ["cos-coder", "cosplay"])

    def test_foreign_collision_aborts_before_any_change(self):
        target = self.root / "skills"
        target.mkdir()
        (target / "cos-z-foreign").mkdir()
        (target / "cosplay").mkdir()
        with self.assertRaises(FileExistsError):
            installer.install(target=target)
        self.assertEqual(sorted(path.name for path in target.iterdir()), ["cos-z-foreign", "cosplay"])

    def test_foreign_symlink_is_preserved(self):
        target = self.root / "skills"
        target.mkdir()
        other = self.root / "other"
        other.mkdir()
        (target / "cos-coder").symlink_to(other, target_is_directory=True)
        with self.assertRaises(FileExistsError):
            installer.install(target=target)
        self.assertEqual((target / "cos-coder").resolve(), other.resolve())

    def test_unknown_skill_is_rejected(self):
        target = self.root / "skills"
        with self.assertRaises(ValueError):
            installer.install(target=target, selected=["cos-nonexistent"])
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
