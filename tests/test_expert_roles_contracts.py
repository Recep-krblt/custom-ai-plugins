"""Contract tests for expert-roles agents, /denetle, /cerrah, and skill path integrity."""

from __future__ import annotations

import json
import os
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def expert_roles_dir() -> Path:
    override = os.environ.get("EXPERT_ROLES_ROOT")
    if override:
        return Path(override).resolve()
    return (REPO_ROOT / "expert-roles").resolve()


class TestExpertRolesContracts(unittest.TestCase):
    def test_manifest_and_rules_hygiene(self) -> None:
        root = expert_roles_dir()
        manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "expert-roles")
        self.assertEqual(manifest["version"], "1.4.1")
        self.assertEqual(len(manifest.get("suggestedPrompts", [])), 3)

        rules_txt = (root / "rules" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertFalse(rules_txt.lstrip().startswith("---"), "rules/AGENTS.md must not have YAML frontmatter")

    def test_all_four_agents_share_unified_audit_and_reaudit_contracts(self) -> None:
        root = expert_roles_dir()
        agents = {
            "principal-architect": (root / "agents" / "principal-architect.md").read_text(encoding="utf-8"),
            "security-auditor": (root / "agents" / "security-auditor.md").read_text(encoding="utf-8"),
            "perf-simplifier": (root / "agents" / "perf-simplifier.md").read_text(encoding="utf-8"),
            "design-architect": (root / "agents" / "design-architect.md").read_text(encoding="utf-8"),
        }

        for name, txt in agents.items():
            fm = re.match(r"^---\r?\n(.*?)\r?\n---", txt, re.S)
            self.assertIsNotNone(fm, f"Missing YAML frontmatter in {name}")
            header = fm.group(1)  # type: ignore[union-attr]
            self.assertIn(f"name: {name}", header)
            self.assertIn("subagent: true", header)
            self.assertIn("mainAgent: false", header)

            # Token-economy: Required Skill Loading replaced by On-Demand Skill Lookup
            self.assertNotIn("Required Skill Loading", txt, f"{name} still uses Required Skill Loading")
            self.assertIn("On-Demand Skill Lookup", txt, f"{name} missing On-Demand Skill Lookup")

            # Unified Audit + Re-Audit contracts
            self.assertIn("Verification / Missing Test", txt, f"{name} missing Verification / Missing Test field")
            self.assertIn("Re-Audit Mode", txt, f"{name} missing Re-Audit Mode")
            self.assertIn("ADDRESSED | NOT ADDRESSED", txt, f"{name} missing binary verdict contract")
            self.assertIn("New Breakage in Fix Diff", txt, f"{name} missing New Breakage in Fix Diff check")

            if name == "design-architect":
                self.assertIn("tools: [read_file, write_file, edit_file, run_command]", header)
                # Must explicitly lock write_file and edit_file out of Audit and Re-Audit modes
                self.assertRegex(txt, r"never call `write_file` or `edit_file`")
            else:
                self.assertIn("tools: [read_file, run_command]", header)

    def test_role_specific_wirings_and_orchestrator_guards(self) -> None:
        root = expert_roles_dir()
        pa = (root / "agents" / "principal-architect.md").read_text(encoding="utf-8")
        sa = (root / "agents" / "security-auditor.md").read_text(encoding="utf-8")
        ps = (root / "agents" / "perf-simplifier.md").read_text(encoding="utf-8")
        da = (root / "agents" / "design-architect.md").read_text(encoding="utf-8")
        denetle = (root / "skills" / "denetle" / "SKILL.md").read_text(encoding="utf-8")
        cerrah = (root / "skills" / "cerrah" / "SKILL.md").read_text(encoding="utf-8")

        for req in ("documentation-and-adrs.md", "devops-git-cicd", "skill-and-mcp-tools", "--depth 2", "Contract Drift"):
            self.assertIn(req, pa)

        for req in (
            "github-actions-and-cicd.md",
            "docker-and-compose.md",
            "cookie-debugging",
            "mcp_best_practices.md",
            "--depth 2",
            "TOCTOU",
        ):
            self.assertIn(req, sa)

        for req in (
            "profiling-and-heap-analysis.md",
            "react-nextjs-and-web-vitals.md",
            "astro-framework.md",
            "Dynamic-Reference Lock",
        ):
            self.assertIn(req, ps)

        for req in ("checklist.md", "with_server.py", "prefers-reduced-motion"):
            self.assertIn(req, da)

        for req in ("Pre-Flight Once", "15", "CLEAN", "Coordinate-First"):
            self.assertIn(req, denetle)

        for req in (
            "dirty_before",
            "Coordinate-First Fast-Path",
            "±25",
            "--in",
            "<=15s",
            "Schema & Migration Guard",
            "--depth 2",
            "token-and-context-ops/scripts/generate_repo_map.py",
            "run_with_timeout.py",
            "root-cause-tracing.md",
            "defense-in-depth.md",
            "find_polluter.py",
            "condition-based-waiting.md",
            "with_server.py",
        ):
            self.assertIn(req, cerrah)
        self.assertNotIn("`generate_repo_map.py .", cerrah, "cerrah must not invoke bare CWD generate_repo_map.py")

    def test_referenced_local_paths_exist_when_config_present(self) -> None:
        config_root = os.environ.get("AGY_CONFIG_ROOT")
        if not config_root:
            return
        cfg = Path(config_root).resolve()
        if not (cfg / "skills").is_dir():
            return

        root = expert_roles_dir()
        path_re = re.compile(r"`((?:~/.gemini/config|[A-Za-z]:/Users/[^/`]+/\.gemini/config)/[^`*]+)`")
        files_to_scan = list((root / "agents").glob("*.md")) + [
            root / "skills" / "denetle" / "SKILL.md",
            root / "skills" / "cerrah" / "SKILL.md",
        ]
        checked = 0
        for doc in files_to_scan:
            txt = doc.read_text(encoding="utf-8")
            for m in path_re.finditer(txt):
                raw = m.group(1)
                rel = re.sub(r"^(?:~/.gemini/config|[A-Za-z]:/Users/[^/]+/\.gemini/config)/", "", raw)
                target = cfg / rel
                self.assertTrue(target.exists(), f"Broken path reference in {doc.name}: {raw} -> {target}")
                checked += 1
        self.assertGreaterEqual(checked, 15)


if __name__ == "__main__":
    unittest.main()
