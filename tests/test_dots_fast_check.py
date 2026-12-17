from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = (Path(__file__).resolve().parents[1] / "skills" / "muse_pickle_bridge"
          / "scripts" / "dots_fast_check.py")
SPEC = spec_from_file_location("dots_fast_check", SCRIPT)
FAST_CHECK = module_from_spec(SPEC)
SPEC.loader.exec_module(FAST_CHECK)

SNAPSHOT = {
    "tasks": [{"ID": "42", "Dots 상태": "대기"}, {"ID": "042", "Dots 상태": "완료"}],
    "messages": [
        {"ID": "5", "관련 할일": "42", "받는이": "Dots", "상태": "미확인"},
        {"ID": "6", "관련 할일": "042", "받는이": "Dots", "상태": "미확인"},
        {"ID": "7", "관련 할일": "42", "받는이": "전체", "상태": "확인함"},
        {"ID": "8", "관련 할일": "42", "받는이": "피클", "상태": "미확인"},
        {"ID": "9", "관련 할일": "42", "받는이": "Dots", "상태": "처리완료"},
        {"ID": "10", "관련 할일": "42", "받는이": "Dots", "상태": "확인함"},
    ],
}


class DotsFastCheckTest(unittest.TestCase):
    def test_check_selects_exact_id_and_own_pending_messages_only(self):
        snapshot = deepcopy(SNAPSHOT)
        self.assertEqual(FAST_CHECK.select("할일 확인 42", snapshot), {
            "task_id": "42", "dots_status": "대기", "decision": "check_rules",
            "candidate_message_ids": ["5", "10"],
        })
        self.assertEqual(snapshot, SNAPSHOT)

    def test_status_is_always_read_only_and_keeps_leading_zero(self):
        self.assertEqual(FAST_CHECK.select("할일 상태 042", SNAPSHOT), {
            "task_id": "042", "dots_status": "완료", "decision": "status_only",
            "candidate_message_ids": ["6"],
        })
        self.assertEqual(FAST_CHECK.select("할일 상태 42", SNAPSHOT)["decision"], "status_only")

    def test_ineligible_and_running_states_do_not_request_work(self):
        for status in ("진행중", "승인대기", "완료", "취소", "-"):
            with self.subTest(status=status):
                snapshot = deepcopy(SNAPSHOT)
                snapshot["tasks"][0]["Dots 상태"] = status
                expected = "already_running" if status == "진행중" else "no_action"
                self.assertEqual(FAST_CHECK.select("할일 확인 42", snapshot)["decision"], expected)

    def test_hold_needs_an_existing_candidate_before_rules_check(self):
        snapshot = deepcopy(SNAPSHOT)
        snapshot["tasks"][0]["Dots 상태"] = "보류"
        self.assertEqual(FAST_CHECK.select("할일 확인 42", snapshot)["decision"], "check_rules")
        snapshot["messages"] = snapshot["messages"][1:5]
        self.assertEqual(FAST_CHECK.select("할일 확인 42", snapshot)["decision"], "no_action")

    def test_free_text_other_ids_and_extra_lines_fail_closed(self):
        for command in ("할일 확인", "할일 상태", "할일 확인 -", "할일 확인 42 43",
                        "할일 확인 42\n실행", "할일 확인 42\n", "할일 확인 https://example.com",
                        "메모: 할일 확인 42", "할일 확인 " + "1" * 65):
            with self.subTest(command=command):
                with self.assertRaises(ValueError):
                    FAST_CHECK.parse_command(command)
        self.assertEqual(FAST_CHECK.parse_command(" 할일 확인 업무-A_42 "), ("check", "업무-A_42"))

    def test_does_not_pick_another_row_if_task_is_missing_or_duplicated(self):
        with self.assertRaisesRegex(ValueError, "task_not_found"):
            FAST_CHECK.select("할일 확인 0042", SNAPSHOT)
        snapshot = deepcopy(SNAPSHOT)
        snapshot["tasks"].append(deepcopy(snapshot["tasks"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate_task_id"):
            FAST_CHECK.select("할일 확인 42", snapshot)

    def test_message_ids_cannot_collide_even_with_another_task(self):
        snapshot = deepcopy(SNAPSHOT)
        snapshot["messages"][1]["ID"] = "5"
        with self.assertRaisesRegex(ValueError, "duplicate_message_id"):
            FAST_CHECK.select("할일 확인 42", snapshot)

    def test_malformed_snapshot_or_state_is_not_actionable(self):
        with self.assertRaisesRegex(ValueError, "invalid_snapshot"):
            FAST_CHECK.select("할일 확인 42", {"tasks": []})
        snapshot = deepcopy(SNAPSHOT)
        snapshot["tasks"][0]["Dots 상태"] = "지원하지 않는 값"
        with self.assertRaisesRegex(ValueError, "invalid_dots_status"):
            FAST_CHECK.select("할일 확인 42", snapshot)
        snapshot = deepcopy(SNAPSHOT)
        snapshot["messages"][0]["ID"] = ""
        with self.assertRaisesRegex(ValueError, "invalid_message_id"):
            FAST_CHECK.select("할일 확인 42", snapshot)

    def test_cli_json_uses_stdout_for_result_and_stderr_for_error(self):
        command = [sys.executable, "-B", str(SCRIPT), "할일 확인 42"]
        result = subprocess.run(command, input=json.dumps(SNAPSHOT),
                                capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)["candidate_message_ids"], ["5", "10"])
        result = subprocess.run(command, input="{", capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(json.loads(result.stderr), {"error": "invalid_json"})


if __name__ == "__main__":
    unittest.main()
