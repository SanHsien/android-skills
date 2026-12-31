from __future__ import annotations

import json
import py_compile
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_divergence
import check_links

LINK_RE = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")


class AndroidSkillsForkTests(unittest.TestCase):
    def test_upstream_baseline_has_full_url_and_watermarks(self) -> None:
        data = json.loads((ROOT / "tools" / "upstream_baseline.json").read_text(encoding="utf-8"))
        self.assertTrue(data["repo"].startswith("https://github.com/"))
        self.assertTrue(data["repo"].endswith(".git"))
        self.assertEqual(len(data["reviewed_through"]), 40)
        for key in ("reviewed_pr_through", "reviewed_issue_through"):
            self.assertIsInstance(data[key], int)

    def test_plugin_manifests_match_disk_skills(self) -> None:
        on_disk = sorted(
            f"./{p.parent.as_posix()}"
            for p in (x.relative_to(ROOT) for x in ROOT.rglob("SKILL.md"))
            if ".git" not in p.parts and not any(part.startswith(".") for part in p.parts[:-1])
        )
        self.assertGreater(len(on_disk), 0)
        for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
            with self.subTest(manifest=rel):
                data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
                self.assertEqual(sorted(data.get("skills", [])), on_disk)

    def test_all_json_files_parse(self) -> None:
        for path in sorted(ROOT.rglob("*.json")):
            if ".git" in path.parts:
                continue
            with self.subTest(file=str(path.relative_to(ROOT))):
                json.loads(path.read_text(encoding="utf-8"))

    def test_all_skill_frontmatters_and_relative_links(self) -> None:
        skills = sorted(
            p for p in ROOT.rglob("SKILL.md")
            if ".git" not in p.parts and not any(part.startswith(".") for part in p.relative_to(ROOT).parts[:-1])
        )
        for md in skills:
            rel = str(md.relative_to(ROOT))
            with self.subTest(skill=rel):
                txt = md.read_text(encoding="utf-8")
                m = re.match(r"^---\r?\n(.*?)\r?\n---", txt, re.DOTALL)
                self.assertIsNotNone(m, f"unclosed or missing frontmatter: {rel}")
                cleaned = re.sub(r"```.*?```", "", txt, flags=re.DOTALL)
                cleaned = re.sub(r"`[^`\n]+`", "", cleaned)
                for target in LINK_RE.findall(cleaned):
                    file_part = target.split("#", 1)[0].split("?", 1)[0]
                    if file_part and not file_part.startswith("<"):
                        self.assertTrue((md.parent / file_part).exists(), f"broken link in {rel}: {target}")

    def test_all_python_scripts_compile(self) -> None:
        for py_file in sorted(ROOT.rglob("*.py")):
            if any(part in (".git", "tests_fork", "tools") for part in py_file.parts):
                continue
            with self.subTest(file=str(py_file.relative_to(ROOT))):
                py_compile.compile(str(py_file), doraise=True)

    def test_known_upstream_defects_stay_fixed(self) -> None:
        """A sync that brings an upstream defect back must fail here (docs/DIVERGENCE.md)."""
        cli = (ROOT / "devtools/android-cli/SKILL.md").read_text(encoding="utf-8")
        for broken in ("\\| bash", "\\&\\&", "%TEMP%\\\\", "install it. To install"):
            self.assertNotIn(broken, cli)
        self.assertEqual(cli.count("install.sh | bash`"), 4)
        compose = ROOT / "jetpack-compose/jetpack-compose-performance/references/android/develop/ui/compose"
        self.assertNotIn("OkCounter", (compose / "performance/backwards-write.md").read_text(encoding="utf-8"))
        rules = (ROOT / "performance/r8-analyzer/references/inspect-rules.md").read_text(encoding="utf-8")
        self.assertIn("API 33", rules.split("## Case: Parcelable and enums", 1)[1].split("\n## ", 1)[0])

    def test_upstream_workflows_have_repo_guard(self) -> None:
        for wf in ("create-release.yml", "update-skills.yml"):
            with self.subTest(workflow=wf):
                txt = (ROOT / ".github" / "workflows" / wf).read_text(encoding="utf-8")
                self.assertIn("if: github.repository == 'android/skills'", txt)

    def test_check_links_and_divergence_pass(self) -> None:
        self.assertEqual(check_links.main(ROOT), 0)
        with mock.patch.object(sys, "argv", ["check_divergence.py"]):
            self.assertEqual(check_divergence.main(), 0)


if __name__ == "__main__":
    unittest.main()
