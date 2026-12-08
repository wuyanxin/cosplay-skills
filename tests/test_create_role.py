import copy
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/cosplay/scripts/create_role.py"
ZH_SCRIPT = ROOT / "locales/zh-CN/skills/cosplay/scripts/create_role.py"
module_spec = importlib.util.spec_from_file_location("create_role", SCRIPT)
generator = importlib.util.module_from_spec(module_spec)
module_spec.loader.exec_module(generator)


class CreateRoleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="cosplay-test-")
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        reference = (ROOT / "skills/cosplay/references/role-spec.md").read_text(encoding="utf-8")
        self.spec = json.loads(re.search(r"```json\n(.*?)\n```", reference, re.S)[1])

    def test_documented_spec_creates_standalone_skill(self):
        target = generator.create_role(self.spec, self.directory)
        body = (target / "SKILL.md").read_text(encoding="utf-8")
        metadata = yaml.safe_load(body.split("---", 2)[1])
        self.assertEqual(metadata["name"], self.spec["name"])
        self.assertEqual(metadata["description"], self.spec["description"])
        for field in generator.LIST_FIELDS:
            for item in self.spec[field]:
                self.assertIn(item, body)
        saved = json.loads((target / "references/role-profile.json").read_text(encoding="utf-8"))
        self.assertEqual(saved, self.spec)
        ui = yaml.safe_load((target / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIn("$" + self.spec["name"], ui["interface"]["default_prompt"])

    def test_chinese_documented_spec_creates_tool_card(self):
        reference = (ROOT / "locales/zh-CN/skills/cosplay/references/role-spec.md").read_text(encoding="utf-8")
        spec = json.loads(re.search(r"```json\n(.*?)\n```", reference, re.S)[1])
        spec_path = self.directory / "zh-spec.json"
        spec_path.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
        result = subprocess.run([sys.executable, str(ZH_SCRIPT), "--spec", str(spec_path), "--output-dir", str(self.directory / "zh")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        body = (self.directory / "zh" / spec["name"] / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## 工具作业卡", body)
        for field in ("toolkit", "verification"):
            for item in spec[field]:
                self.assertIn(item, body)

    def test_existing_skill_is_preserved(self):
        target = generator.create_role(self.spec, self.directory)
        original = (target / "SKILL.md").read_bytes()
        with self.assertRaises(FileExistsError):
            generator.create_role(self.spec, self.directory)
        self.assertEqual((target / "SKILL.md").read_bytes(), original)

    def test_existing_symlink_is_preserved(self):
        other = self.directory / "original"
        other.mkdir()
        target = self.directory / self.spec["name"]
        target.symlink_to(other, target_is_directory=True)
        with self.assertRaises(FileExistsError):
            generator.create_role(self.spec, self.directory)
        self.assertTrue(target.is_symlink())
        self.assertEqual(list(other.iterdir()), [])

    def test_invalid_names_cannot_escape_output(self):
        for name in ("../escape", "cos-../escape", "cos-/escape", "/cos-test", "cos-Test", "cos--test", "cos-", "cos-" + "x" * 60):
            with self.subTest(name=name):
                spec = dict(self.spec, name=name)
                with self.assertRaises(ValueError):
                    generator.create_role(spec, self.directory / "output")
        self.assertFalse((self.directory / "output").exists())

    def test_invalid_spec_leaves_no_output(self):
        variants = [[], {}, dict(self.spec, workflow=[]), dict(self.spec, toolkit=[]), dict(self.spec, verification=[]), dict(self.spec, inputs=[1]), dict(self.spec, surprise="bad"), dict(self.spec, title="two\nlines"), dict(self.spec, mission=" ")]
        for spec in variants:
            with self.subTest(spec=repr(spec)[:50]):
                with self.assertRaises(ValueError):
                    generator.create_role(spec, self.directory / "output")
        self.assertFalse((self.directory / "output").exists())

    def test_yaml_special_characters_are_preserved(self):
        spec = copy.deepcopy(self.spec)
        spec["description"] = '说明: "引号"、#标记、反斜杠 \\ 与中文'
        spec["title"] = '门店: "顾问" #1'
        target = generator.create_role(spec, self.directory)
        body = (target / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(yaml.safe_load(body.split("---", 2)[1])["description"], spec["description"])
        ui = yaml.safe_load((target / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertEqual(ui["interface"]["display_name"], spec["name"] + " · " + spec["title"])

    def test_cli_reports_creation_and_duplicate_failure(self):
        spec_path = self.directory / "spec.json"
        spec_path.write_text(json.dumps(self.spec, ensure_ascii=False), encoding="utf-8")
        command = [sys.executable, str(SCRIPT), "--spec", str(spec_path), "--output-dir", str(self.directory / "output")]
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(Path(result.stdout.strip()).is_dir())
        duplicate = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(duplicate.returncode, 0)
        self.assertIn("Creation failed", duplicate.stderr)

    def test_cli_rejects_malformed_json(self):
        spec_path = self.directory / "broken.json"
        spec_path.write_text("{", encoding="utf-8")
        result = subprocess.run([sys.executable, str(SCRIPT), "--spec", str(spec_path), "--output-dir", str(self.directory / "output")], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.directory / "output").exists())


if __name__ == "__main__":
    unittest.main()
