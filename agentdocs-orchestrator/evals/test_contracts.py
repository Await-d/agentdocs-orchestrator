"""Negative checks for the package checker; all mutations stay in memory."""

import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location("contracts", Path(__file__).with_name("check_contracts.py"))
CONTRACTS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONTRACTS)
READ_TEXT = Path.read_text


class ContractCheckerTests(unittest.TestCase):
    def setUp(self):
        CONTRACTS.ERRORS.clear()

    def tearDown(self):
        CONTRACTS.ERRORS.clear()

    def test_unclosed_fence_is_rejected(self):
        CONTRACTS.outside_fences("```markdown\nmissing close", "bad.md")
        self.assertIn("bad.md: unclosed fence", CONTRACTS.ERRORS)

    def test_missing_verification_is_rejected(self):
        def changed(path, *args, **kwargs):
            text = READ_TEXT(path, *args, **kwargs)
            return text.replace("## Verification", "## Missing Evidence") if path.name == "templates.md" else text

        with patch.object(Path, "read_text", changed):
            CONTRACTS.check_templates()
        self.assertTrue(any("missing Verification" in error for error in CONTRACTS.ERRORS))

    def test_broken_document_link_is_rejected(self):
        def changed(path, *args, **kwargs):
            text = READ_TEXT(path, *args, **kwargs)
            return text + "\n[broken](does-not-exist.md)\n" if path.name == "SKILL.md" else text

        with patch.object(Path, "read_text", changed):
            CONTRACTS.check_docs()
        self.assertTrue(any("broken link" in error for error in CONTRACTS.ERRORS))

    def test_missing_cleanup_route_is_rejected(self):
        def changed(path, *args, **kwargs):
            text = READ_TEXT(path, *args, **kwargs)
            return text.replace("(cleanup-policy.md)", "(workflow.md)") if path.name == "SKILL.md" else text

        with patch.object(Path, "read_text", changed):
            CONTRACTS.check_docs()
        self.assertIn("entry: missing route cleanup-policy.md", CONTRACTS.ERRORS)

    def test_closure_contract_regressions_are_rejected(self):
        mutations = [
            ("cleanup-policy.md", "Direct 的清单、验收、句柄释放证据和收尾结果记录在当前上下文", "Direct 必须创建 workflow", "Direct context scope"),
            ("cleanup-policy.md", "缺少授权时不删除", "归档即可删除", "deletion authorization"),
            ("cleanup-policy.md", "复用成员保持在线，不删除或关闭", "所有写入者已关闭", "reused member lifetime"),
            ("memory-policy.md", "Direct 在当前上下文记录记忆决定", "Direct 写入 workflow", "Direct context scope"),
            ("workflow.md", "共享 workflow 和 master plan 仅由协调者验收后更新", "除非被明确分配此职责", "coordinator authority"),
        ]
        for filename, before, after, expected in mutations:
            with self.subTest(filename=filename, expected=expected):
                CONTRACTS.ERRORS.clear()

                def changed(path, *args, **kwargs):
                    text = READ_TEXT(path, *args, **kwargs)
                    return text.replace(before, after) if path.name == filename else text

                with patch.object(Path, "read_text", changed):
                    CONTRACTS.check_closure_contracts()
                self.assertTrue(any(expected in error for error in CONTRACTS.ERRORS))


    def test_staging_contract_regressions_are_rejected(self):
        mutations = [
            ("cleanup-policy.md", "正常收尾直接删除核验通过的 runtime，无须经过暂存", "所有任务先暂存", "default direct deletion"),
            ("cleanup-policy.md", "未知归属、未知写入者或检查失败均阻止整目录移动", "忽略未知归属", "staging ownership gate"),
            ("cleanup-policy.md", "仅以不覆盖、不合并的 MOVE 执行", "覆盖已有目标", "staging collision gate"),
            ("cleanup-policy.md", "部分移动、两处并存或身份不明均记 retained", "中断后重复移动", "staging recovery gate"),
            ("cleanup-policy.md", "以及 `runtime/done/` 下的实际任务子目录", "忽略暂存区", "staging audit scope"),
            ("cleanup-policy.md", "`runtime/`、`runtime/done/`、根级 `done/` 本身绝非删除目标", "允许删除容器", "staging root boundary"),
            ("templates.md", "verification_after", "missing_after", "staging field verification_after"),
        ]
        for filename, before, after, expected in mutations:
            with self.subTest(filename=filename, expected=expected):
                CONTRACTS.ERRORS.clear()

                def changed(path, *args, **kwargs):
                    text = READ_TEXT(path, *args, **kwargs)
                    return text.replace(before, after) if path.name == filename else text

                with patch.object(Path, "read_text", changed):
                    CONTRACTS.check_closure_contracts()
                self.assertTrue(any(expected in error for error in CONTRACTS.ERRORS))


if __name__ == "__main__":
    unittest.main()
