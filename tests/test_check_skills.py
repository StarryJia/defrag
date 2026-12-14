"""从命令行验证仓库检查器，所有破坏用例只修改临时副本。"""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = Path("skills/defrag")
ENTRY = PACKAGE / "SKILL.md"
PROFILE = PACKAGE / "references/profile.md"
REFERENCES = ("discovery", "import", "profile", "icon")


def run_checker(root):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, str(root / "tools/check_skills.py")],
        cwd=root, capture_output=True, text=True, encoding="utf-8", env=env, timeout=20,
    )


class RepositoryTests(unittest.TestCase):
    def test_real_repository(self):
        result = run_checker(ROOT)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "静态校验通过（1 个技能）。")


class PackageTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(prefix=".defrag-check-", dir=ROOT)
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        shutil.copytree(ROOT / "skills", self.root / "skills",
                        ignore=shutil.ignore_patterns("mbti"))
        (self.root / "tools").mkdir()
        for path in ("README.md", "LICENSE", "tools/check_skills.py"):
            shutil.copyfile(ROOT / path, self.root / path)

    def replace(self, relative, before, after):
        path = self.root / relative
        original = path.read_text(encoding="utf-8")
        self.assertIn(before, original)
        path.write_text(original.replace(before, after), encoding="utf-8")

    def append(self, relative, lines):
        with (self.root / relative).open("a", encoding="utf-8") as handle:
            handle.write("\n" + lines + "\n")

    def assert_problem(self, file, message):
        result = run_checker(self.root)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        diagnostics = result.stderr.splitlines()
        self.assertTrue(any(line.startswith(str(file) + ":") and message in line
                            for line in diagnostics), result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_wrong_name(self):
        self.replace(ENTRY, "name: defrag", "name: other")
        self.assert_problem(ENTRY.as_posix(), "name")

    def test_missing_entry(self):
        (self.root / ENTRY).unlink()
        self.assert_problem(ENTRY.as_posix(), "补齐")

    def test_invalid_frontmatter(self):
        skill = ENTRY
        original = (self.root / skill).read_bytes()
        for before, after, message in (
            ("description:", "description: [", "description"),
            ("version:", "release:", "metadata.version"),
            ("name: defrag", "name: defrag\nname: duplicate", "重复"),
            ("license: MIT", "license: Apache", "license"),
        ):
            with self.subTest(edit=after):
                (self.root / skill).write_bytes(original)
                self.replace(skill, before, after)
                self.assert_problem(skill.as_posix(), message)

    def test_single_discoverable_entry(self):
        for path in ("SKILL.md", "skills/defrag-import/SKILL.md",
                     "skills/defrag/extra/SKILL.md"):
            with self.subTest(path=path):
                target = self.root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(self.root / ENTRY, target)
                self.assert_problem(path, "入口")
                target.unlink()

    def test_profile_compatibility(self):
        original = (self.root / PROFILE).read_bytes()
        for term in ("schema_version: 1", "soul_id", "display_name", "current-soul.txt",
                     "other-readable", "mbti/icons/", "mbti.type", "mbti.dimensions",
                     "basis_revisions", "portrait_cues"):
            with self.subTest(term=term):
                (self.root / PROFILE).write_bytes(original)
                self.replace(PROFILE, term, "changed")
                self.assert_problem(PROFILE.as_posix(), term)

    def test_missing_package_license(self):
        (self.root / PACKAGE / "LICENSE").unlink()
        self.assert_problem("skills/defrag/LICENSE", "补齐")

    def test_license_byte_mismatch(self):
        self.append(PACKAGE / "LICENSE", "")
        self.assert_problem("skills/defrag/LICENSE", "同步")

    def test_link_outside_package(self):
        self.append(ENTRY, "[仓库文件](../../README.md)")
        self.assert_problem(ENTRY.as_posix(), "越界")

    def test_broken_nested_link(self):
        path = PACKAGE / "references/discovery.md"
        self.append(path, "[来源](missing.md#位置)")
        self.assert_problem(path.as_posix(), "missing.md")

    def test_all_guides_reachable_from_entry(self):
        original = (self.root / ENTRY).read_bytes()
        for name in REFERENCES:
            with self.subTest(name=name):
                (self.root / ENTRY).write_bytes(original)
                ref = f"references/{name}.md"
                self.replace(ENTRY, f"({ref})", "(LICENSE)")
                self.assert_problem(ENTRY.as_posix(), ref)

    def test_missing_guide(self):
        for name in REFERENCES:
            with self.subTest(name=name):
                path = PACKAGE / f"references/{name}.md"
                original = (self.root / path).read_bytes()
                (self.root / path).unlink()
                self.assert_problem(path.as_posix(), "补齐")
                (self.root / path).write_bytes(original)

    def test_empty_guide(self):
        (self.root / PROFILE.parent / "import.md").write_text("   ", encoding="utf-8")
        self.assert_problem("skills/defrag/references/import.md", "内容")

    def test_readme_must_link_to_entry(self):
        self.replace("README.md", "(skills/defrag/SKILL.md)", "(LICENSE)")
        self.assert_problem("README.md", ENTRY.as_posix())

    def test_link_in_example_does_not_supply_entry(self):
        self.replace("README.md", "(skills/defrag/SKILL.md)", "(LICENSE)")
        self.append("README.md", "\n```md\n[入口](skills/defrag/SKILL.md)\n```")
        self.assert_problem("README.md", ENTRY.as_posix())

    def test_private_profiles_and_originals_are_excluded(self):
        for folder in (Path(".defrag/souls/test"), PACKAGE / "assets/mbti"):
            (self.root / folder).mkdir(parents=True, exist_ok=True)
            private = self.root / folder / "personal.md"
            private.write_text("/" + "home/example/private.md", encoding="utf-8")
        result = run_checker(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_readme_reference_link(self):
        self.append("README.md", "[资料][sample]\n\n[sample]: <missing file.md>")
        self.assert_problem("README.md", "missing file.md")

    def test_machine_paths_in_repository_files(self):
        file = self.root / "fixture.txt"
        for example in ("Q" + r":\Users\Example\notes.txt", "/".join(("Z:", "Example", "test")),
                        "/" + "home/example/test", "/" + "custom/example/private.md",
                        "/" + "资料/归档/示例.md", "缓存位于" + "/" + "home/example/test"):
            with self.subTest(example=example):
                file.write_text("example\n" + example, encoding="utf-8")
                self.assert_problem("fixture.txt:2", "本机绝对路径")

    def test_slash_separated_chinese_labels(self):
        self.append("README.md", "来源编号/消息号/段落位置")
        result = run_checker(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_valid_links_and_folded_description(self):
        self.replace(ENTRY, "description: ", "description: >-\n  ")
        (self.root / PACKAGE / "两份 (材料).md").touch()
        self.append(ENTRY,
                    '[本地](<两份 (材料).md> "说明") 与 [许可](LIC%45NSE)。\n'
                    '`[内联示例](missing.md)`\n~~~md\n[代码示例](missing.md)\n~~~\n'
                    r'\[字面括号](missing.md)' + '\n<!-- [注释](missing.md) -->')
        result = run_checker(self.root)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
