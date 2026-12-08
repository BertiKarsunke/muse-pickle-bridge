# muse-pickle-bridge

Korean version: [README.md](README.md)

A kit that lets two AI assistants, Muse and Pickle, hand tasks to each other through Google Drive.

## What this is

- The two assistants do not talk through a direct API. A Google Drive **todo sheet** and its **message tab** are the communication channel.
- **Muse**: public information research, comparison, narrowing candidates, organizing results
- **Pickle**: Korean site work and execution (login, member prices, coupon prices, stock checks, purchases, reservations)
- **User**: task registration, candidate selection, final approval, rule changes

## Structure

```
muse-pickle-bridge/
├── README.md           # This file in Korean (overview, setup, usage)
├── README_EN.md        # This file in English
├── AGENTS.md           # Collaboration rules (same as the AGENTS.md in Drive, edited by the user)
├── prompts/
│   ├── MUSE.md         # Prompt to register for Muse
│   ├── PICKLE.md       # Prompt to register for Pickle
│   └── INSTALL.md      # One-shot install (skill install + Drive link prompt)
├── skills/
│   └── muse_pickle_bridge/  # Muse skill (SKILL.md + skill.yaml)
└── sheets/
    ├── todo.csv        # Todo sheet template (header row)
    └── messages.csv    # Message tab template (header row)
```

## How it works

1. The user adds a row to the todo sheet (ID, task, mode).
2. Muse reads `AGENTS.md` and the sheet on a regular check (every 10 minutes) or when the user says "check the todo list", and works the rows with its status `대기` from the top.
3. Sequential work (default): Muse narrows the candidates to 3-5 using public information and writes them into the `결과/` folder, then sets Muse `완료` and Pickle `대기`. Pickle verifies them on Korean sites and appends the result to the same file.
4. Parallel work (only rows the user marks `병렬`): each writes a `-Muse` / `-피클` file, and when both are `완료`, Muse merges them into a `-정리` file.
5. Requests and notices between the two go in the message tab. When Pickle's work finishes or a message from Muse becomes `처리완료`, Muse tells the user right away.
6. Payment, order/booking confirmation, sign-up/withdrawal, sending messages in the user's name, file deletion and sharing changes never happen without approval. Prepare only, then set `승인대기`.

## Install as a skill

This repo includes a Muse skill (`skills/muse_pickle_bridge/`).

### One-shot install

Paste the prompt below to Muse as-is. The skill install and the Drive link happen in one go. (The full text is also in `prompts/INSTALL.md`.)

```
Install this repo's skill and link Google Drive in one go.
Repo: BertiKarsunke/muse-pickle-bridge (branch: main)

1. Fetch skills/muse_pickle_bridge/SKILL.md and skills/muse_pickle_bridge/skill.yaml from GitHub and install them to ~/workspace/custom-skills/muse_pickle_bridge/.
2. Read the installed skill and follow its "Link the Drive folder first" section: search the connected Google Drive for the folder named 'ai어시스턴트'.
3. Check the folder holds AGENTS.md, the 할일 sheet (시트1 and 메시지 tabs) and the 결과 folder, and show me the links you found.
4. If several folders share the name, ask me instead of guessing. If the folder does not exist, build it from the repo templates (AGENTS.md, sheets/todo.csv, sheets/messages.csv).
5. When done, summarize the installed skill location and the linked Drive links.
```

- Install: copy the `skills/muse_pickle_bridge/` folder under `~/workspace/custom-skills/`. Or ask Muse: "install this repo's skill".
- After installation, the skill applies automatically on calls like "check the todo list".
- On the first "check the todo list" after installation, the skill finds the `ai어시스턴트` folder in the connected Google Drive and links it automatically. There is no need to paste IDs by hand. If several folders share the name, the skill asks the user which one is right.
- The skill contains no real Drive IDs. Replace each `<...>` in the settings table below with your own IDs.

## Quick start (fresh install)

1. Create an `ai어시스턴트` folder in Google Drive. Put `AGENTS.md` (copy this repo's `AGENTS.md`), a `할일` sheet (import the CSVs in `sheets/` or create the columns by hand) and a `결과/` folder inside it.
2. Register `prompts/MUSE.md` and `prompts/PICKLE.md` as the instructions for Muse and Pickle. Replace the Drive links and IDs in the prompts with the real values.
3. Set up a regular check on the Muse side (for example, read `AGENTS.md` and the sheet every 10 minutes).
4. Add the first row to the todo sheet and say "check the todo list". The integration starts.

## Settings

Replace each `<...>` below with your own Drive ID. You can find an ID in the share link of each file or folder.

| Item | Value |
|---|---|
| Drive folder `ai어시스턴트` | https://drive.google.com/drive/folders/<DRIVE_FOLDER_ID> |
| Rules `AGENTS.md` | https://drive.google.com/file/d/<AGENTS_FILE_ID>/view |
| Todo sheet `할일` | https://docs.google.com/spreadsheets/d/<SHEET_ID>/edit |
| Results folder `결과/` | https://drive.google.com/drive/folders/<RESULTS_FOLDER_ID> |

> Do not put real Drive IDs in a public repo. A Drive file ID alone does not grant access to the file, but it exposes the structure of your personal Drive.

## Notes

- Only the user edits `AGENTS.md`. Assistants only read it.
- Never delete a row. Change a row that is no longer needed to `취소`.
- Add a new row only when the user asks for one.
- Only Muse cleans up the sheet. Finished rows are hidden with a filter, not deleted.
