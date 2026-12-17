#!/usr/bin/env python3
"""Read-only checks for this skill package, not a project lifecycle CLI."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
ERRORS = []


def require(condition, message):
    if not condition:
        ERRORS.append(message)


def outside_fences(text, name):
    output, marker = [], None
    for line in text.splitlines():
        match = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if match:
            fence, suffix = match.groups()
            if marker is None:
                marker = fence
            elif fence[0] == marker[0] and len(fence) >= len(marker) and not suffix.strip():
                marker = None
            continue
        if marker is None:
            output.append(line)
    require(marker is None, f"{name}: unclosed fence")
    return "\n".join(output)


def headings(text):
    return set(re.findall(r"^## (.+)$", text, re.M))


def check_templates():
    text = (ROOT / "templates.md").read_text()
    blocks = dict(re.findall(r"^## ([^\n]+)\n.*?```markdown\n(.*?)\n```", text, re.M | re.S))
    expected = {
        "Workflow Document": ["Task Overview", "Current Analysis", "Solution Design", "Complexity Assessment", "Implementation Plan", "Notes", "Closure"],
        "Runtime Master Plan": ["Workflow Reference", "Task Decomposition", "Execution Log", "Verification", "Final Output"],
        "Worker Task": ["Task Information", "Input", "Task Description", "Expected Output", "Constraints"],
        "Worker Result": ["Execution Summary", "Output Result", "Verification", "Warnings and Errors", "Plan Sync Confirmation"],
        "Final Output": ["Execution Summary", "Original Goal", "Completion Status", "Integrated Results", "Verification", "Notes"],
        "Index Navigation": ["Global Rules", "Knowledge", "Current Task", "Archive"],
        "Topic Knowledge": ["Provenance", "Current Conclusions", "Scope", "Verification", "Replaced Rules", "References"],
    }
    schema = (ROOT / "schemas.md").read_text()
    for name, sections in expected.items():
        block = blocks.get(name, "")
        require(bool(block), f"template missing: {name}")
        for section in sections:
            require(section in headings(block), f"{name}: missing {section}")
            require(section in schema, f"schema missing section: {section}")
    workflow = blocks.get("Workflow Document", "")
    for field in ("atomic_steps", "parallel_streams", "persistence_needed", "runtime_needed", "chosen_mode", "routing_rationale", "executor_capabilities", "exact path/handle", "owner", "action", "actual result", "evidence_destination", "archive_path", "next_action"):
        require(field in workflow, f"workflow missing field: {field}")
    require("pending coordinator" in blocks.get("Worker Result", ""), "worker must defer sync")
    index = blocks.get("Index Navigation", "")
    require(len([line for line in index.splitlines() if line.strip()]) <= 80, "index template over budget")
    require("Completed Tasks" not in index, "index must not accumulate completed tasks")


def check_docs():
    files = [ROOT.parent / "README.md", *sorted(ROOT.glob("*.md"))]
    forbidden = ("Score ≤", "Score 0–2", "score ≥ 3", "score = 0–2", "Wait for **explicit user approval**", "before reporting success, update the workflow checkbox")
    for path in files:
        text = path.read_text()
        visible = outside_fences(text, path.name)
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", visible):
            if "://" in target or target.startswith("#"):
                continue
            relative = unquote(target.split("#", 1)[0])
            require((path.parent / relative).exists(), f"{path.name}: broken link {target}")
        for old in forbidden:
            require(old not in text, f"{path.name}: obsolete instruction {old}")
    skill = (ROOT / "SKILL.md").read_text()
    require(skill.startswith("---\nname: agentdocs-orchestrator\n"), "skill identity changed")
    require(len(skill.splitlines()) <= 150, "entry exceeds 150 lines")
    entry_text = outside_fences(skill, "SKILL.md")
    for resource in ("RULES.md", "execution-adapters.md", "workflow.md", "state-machine.md",
                     "schemas.md", "templates.md", "plan-maintenance-policy.md", "memory-policy.md",
                     "cleanup-policy.md", "validation.md", "cli-integration.md", "examples.md"):
        require(f"({resource})" in entry_text, f"entry: missing route {resource}")
    for alias in ("member", "teammate", "worker", "成员", "队友", "子代理"):
        require(alias in skill, f"missing executor alias: {alias}")


def check_closure_contracts():
    cleanup = (ROOT / "cleanup-policy.md").read_text()
    workflow = (ROOT / "workflow.md").read_text()
    memory = (ROOT / "memory-policy.md").read_text()
    require("Direct 的清单、验收、句柄释放证据和收尾结果记录在当前上下文" in cleanup, "closure: Direct context scope missing")
    require("复用成员保持在线，不删除或关闭" in cleanup and "所有写入者已关闭" not in cleanup, "closure: reused member lifetime conflict")
    require("Direct 在当前上下文记录记忆决定" in memory, "memory: Direct context scope missing")
    require("共享 workflow 和 master plan 仅由协调者验收后更新" in workflow and "除非被明确分配此职责" not in workflow, "workflow: coordinator authority conflict")
    require("删除前确认用户已明确授权目标和范围" in cleanup and "缺少授权时不删除" in cleanup,
            "closure: deletion authorization missing")
    staging_rules = {
        "正常收尾直接删除核验通过的 runtime，无须经过暂存": "default direct deletion",
        "未知归属、未知写入者或检查失败均阻止整目录移动": "staging ownership gate",
        "仅以不覆盖、不合并的 MOVE 执行": "staging collision gate",
        "部分移动、两处并存或身份不明均记 retained": "staging recovery gate",
        "以及 `runtime/done/` 下的实际任务子目录": "staging audit scope",
        "`runtime/`、`runtime/done/`、根级 `done/` 本身绝非删除目标": "staging root boundary",
    }
    for clause, label in staging_rules.items():
        require(clause in cleanup, f"closure: {label} missing")
    for filename in ("schemas.md", "templates.md"):
        text = (ROOT / filename).read_text()
        for field in ("runtime_path", "relocation", "move_status", "verification_before", "verification_after"):
            require(field in text, f"{filename}: staging field {field} missing")


def check_evals():
    data = json.loads((ROOT / "evals/evals.json").read_text())
    cases = data["evals"]
    require(data["skill_name"] == "agentdocs-orchestrator", "eval skill mismatch")
    require(len({case["id"] for case in cases}) == len(cases), "duplicate eval ids")
    for case in cases:
        require(all(key in case for key in ("prompt", "expected_output", "files", "fixture", "expectations")), f"case {case['id']}: incomplete")
        require(4 <= len(case["expectations"]) <= 6, f"case {case['id']}: assertions missing")
        require(isinstance(case["fixture"], dict) and bool(case["fixture"]), f"case {case['id']}: fixture missing")
    triggers = json.loads((ROOT / "evals/trigger-evals.json").read_text())
    require(len({item["query"] for item in triggers}) == len(triggers), "duplicate triggers")
    require(all(type(item["should_trigger"]) is bool for item in triggers), "invalid trigger label")
    require(any(item["should_trigger"] for item in triggers) and any(not item["should_trigger"] for item in triggers), "trigger classes incomplete")
    for case in cases:
        fixture = case["fixture"]
        require('"status": "blocked"' not in json.dumps(fixture), f"case {case['id']}: use canonical waiting status")
        inputs = fixture.get("state", {}).get("independent_inputs", fixture.get("state", {}).get("inputs", []))
        for path in inputs:
            require(path in fixture.get("initial_text", {}), f"case {case['id']}: missing input {path}")
    return len(cases), sum(len(case["expectations"]) for case in cases), len(triggers)


def main():
    check_docs()
    check_templates()
    check_closure_contracts()
    counts = check_evals()
    if ERRORS:
        print("\n".join(f"FAIL: {error}" for error in ERRORS))
        return 1
    print(f"PASS: links, fences, 7 templates, routing fields; {counts[0]} cases / {counts[1]} expectations / {counts[2]} triggers")
    print("Static contracts only; host execution and semantic migration require behavioral evaluation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
