"""Offline selector for one Dots fast check. It never authorizes or performs work."""

import argparse
import json
import re
import sys
from collections import Counter

COMMAND = re.compile(r"(할일 확인|할일 상태)[ \t]+([^ \t]+)")
STATES = frozenset(("대기", "진행중", "승인대기", "완료", "보류", "취소", "-"))


def parse_command(value):
    """Return (mode, ID), without normalizing the ID or accepting a second line."""
    match = COMMAND.fullmatch(value.strip(" \t"))
    if not match:
        raise ValueError("invalid_command")
    action, task_id = match.groups()
    if not (
        1 <= len(task_id) <= 64
        and task_id[0].isalnum()
        and all(char.isalnum() or char in "-_" for char in task_id)
    ):
        raise ValueError("invalid_task_id")
    return "status" if action == "할일 상태" else "check", task_id


def select(command, snapshot):
    """Accept projected row metadata only; return a read-only routing decision."""
    mode, task_id = parse_command(command)
    if not isinstance(snapshot, dict):
        raise ValueError("invalid_snapshot")
    tasks = snapshot.get("tasks")
    messages = snapshot.get("messages")
    if any(not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows)
           for rows in (tasks, messages)):
        raise ValueError("invalid_snapshot")

    matching = [row for row in tasks if row.get("ID") == task_id]
    if len(matching) != 1:
        raise ValueError("duplicate_task_id" if matching else "task_not_found")
    status = matching[0].get("Dots 상태")
    if not isinstance(status, str) or status not in STATES:
        raise ValueError("invalid_dots_status")

    candidates = [
        row.get("ID")
        for row in messages
        if row.get("관련 할일") == task_id
        and row.get("받는이") == "Dots"
        and row.get("상태") in ("미확인", "확인함")
    ]
    if any(not isinstance(message_id, str) or not message_id.strip()
           for message_id in candidates):
        raise ValueError("invalid_message_id")
    counts = Counter(row["ID"] for row in messages if isinstance(row.get("ID"), str))
    if any(counts[message_id] > 1 for message_id in candidates):
        raise ValueError("duplicate_message_id")

    decision = "status_only"
    if mode == "check":
        if status == "진행중":
            decision = "already_running"
        elif status == "대기" or (status == "보류" and candidates):
            decision = "check_rules"
        else:
            decision = "no_action"

    return {
        "task_id": task_id,
        "dots_status": status,
        "decision": decision,
        "candidate_message_ids": candidates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", help="e.g. '할일 확인 42' or '할일 상태 42'")
    args = parser.parse_args()
    try:
        result = select(args.command, json.load(sys.stdin))
    except json.JSONDecodeError:
        print(json.dumps({"error": "invalid_json"}), file=sys.stderr)
        return 2
    except ValueError as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
