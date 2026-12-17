# muse-pickle-bridge

[한국어](README.md)

A skill kit for Muse, Pickle and Dots to collaborate through an existing Google Drive task sheet, message tab and results folder.

There are no fixed specialties. The agent receiving the original user request becomes the task's **host** and selects **sub agents** based on the judgments needed and their verified tools, access and availability. Each sub independently evaluates its assigned question and returns evidence, conclusions and limitations. The host verifies and synthesizes the results and reports to the user. Any of the three can be host or sub.

Requests are processed on each recipient's next task check, rather than starting that agent immediately. Work is sequential unless the user marks the row as parallel; external execution remains assigned to one agent with existing approval requirements.

For disagreements, the host can request independent judgments, issue mapping, up to two mutual-review rounds by default, and explicit confirmation of a versioned proposal. Silence and a host decision do not count as consensus. See the [discussion procedure and examples](skills/muse_pickle_bridge/references/discussion-consensus.md).

Plain-language requests are the default: the host selects and combines the necessary procedures and writes sub-agent prompts. Simple tasks stay with the host; discussion is used when a shared conclusion is requested or material disagreement remains. Prefixes are optional overrides that separate purpose from execution mode: `[검색]` for research, `[비교]` for comparison, `[검증]` for verification, `[합의]` for consensus and `[실행준비]` for preparation. Specify sequential or parallel separately. See the [copyable prompt examples](skills/muse_pickle_bridge/references/request-prefixes.md).

## Check Dots without waiting for the scheduled run

**Other agents, including Muse and Pickle, cannot wake Dots with this feature.** Changing a task or adding a message in Drive only queues it for the next scheduled check (up to about 30 minutes on a 30-minute schedule). An immediate check starts only when the owner sends one of the commands below directly in their own one-to-one Dots chat.

After updating the Dots skill and registration prompt, send `할일 확인 42` in your own one-to-one Dots chat to check just task `42` now. Use `할일 상태 42` for a read-only status check. Replace `42` with your actual task ID.

This is a direct chat request, not a new scheduler or a Sheets webhook. Writing either command into a sheet does not start Dots; the existing scheduled check is still the fallback. See the [fast-check rules and tests](skills/muse_pickle_bridge/references/dots-fast-check.md).

## One-shot installation

Copy the [complete installation/update prompt](prompts/INSTALL.md), or ask:

```text
Install the collaboration skill from https://github.com/BertiKarsunke/muse-pickle-bridge.
If installed, update it while preserving existing settings.
Resolve the latest main commit and follow prompts/INSTALL.md from that same commit.
Include necessary Drive core-rule updates, preserving real links, custom rules and existing data.
Ask only for missing Drive links and complete available local installation work first.
Report the installed commit, verified changes and any pending steps.
```

Unpushed local changes are not included in a GitHub installation; supply the complete local release files if those changes are needed.

## Installation and updates

Drive AGENTS.md is the shared authority for host/sub permissions, state transitions, sheet/message contracts and user approvals. The skill and its references manage procedure selection, prompts, examples and detailed workflows. The current core rules version is `2`.

New and existing users use the [installation/update prompt](prompts/INSTALL.md). An explicit update request includes checking the existing Drive rules and applying necessary core changes in place. Preserve real links, custom rules, approval constraints, task data and existing installation paths. If only prompts or examples changed and the core rules remain compatible, do not rewrite Drive.

Old installations need the new prompt and release source once; they do not update remotely on their own. After that, request a collaboration skill update in each environment. Report only the installations and Drive changes actually verified. Missing links or permissions leave that scope pending while local work can proceed. See the [existing-user migration guide](DOTS-integration-proposal.md).

Local repository edits are not a deployment. Scheduled checks and external execution approvals remain separate.
