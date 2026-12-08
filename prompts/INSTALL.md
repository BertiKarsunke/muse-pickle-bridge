# 한 번에 설치하기 (One-shot install)

아래 프롬프트를 Muse에게 그대로 붙여넣으면 스킬 설치부터 Drive 연동까지 한 번에 진행됩니다.
Paste the prompt below to Muse as-is, and the skill install plus the Drive link happen in one go.

## 전제 조건 (Prerequisites)

- 이 repo에 접근할 수 있어야 합니다. 공개 repo이거나, Muse의 GitHub App에 이 repo 접근 권한이 있는 경우입니다.
- Google Drive가 Muse에 연결되어 있어야 합니다.

## 한국어 프롬프트

```
이 repo의 스킬을 설치하고 Drive 연동까지 한 번에 해줘.
Repo: BertiKarsunke/muse-pickle-bridge (branch: main)

1. GitHub에서 skills/muse_pickle_bridge/SKILL.md와 skills/muse_pickle_bridge/skill.yaml을 가져와 ~/workspace/custom-skills/muse_pickle_bridge/에 설치해줘.
2. 설치한 스킬을 읽고, 스킬의 "Link the Drive folder first" 절차대로 연결된 Google Drive에서 'ai어시스턴트' 폴더를 이름으로 검색해줘.
3. 폴더 안에 AGENTS.md, 할일 시트(시트1·메시지 탭), 결과 폴더가 있는지 확인하고, 찾은 링크를 알려줘.
4. 이름이 같은 폴더가 여러 개면 추측하지 말고 나에게 물어봐. 폴더가 없으면 repo 템플릿(AGENTS.md, sheets/todo.csv, sheets/messages.csv)으로 새로 만들어줘.
5. 끝나면 설치된 스킬 위치와 연동된 Drive 링크를 정리해서 알려줘.
```

## English prompt

```
Install this repo's skill and link Google Drive in one go.
Repo: BertiKarsunke/muse-pickle-bridge (branch: main)

1. Fetch skills/muse_pickle_bridge/SKILL.md and skills/muse_pickle_bridge/skill.yaml from GitHub and install them to ~/workspace/custom-skills/muse_pickle_bridge/.
2. Read the installed skill and follow its "Link the Drive folder first" section: search the connected Google Drive for the folder named 'ai어시스턴트'.
3. Check the folder holds AGENTS.md, the 할일 sheet (시트1 and 메시지 tabs) and the 결과 folder, and show me the links you found.
4. If several folders share the name, ask me instead of guessing. If the folder does not exist, build it from the repo templates (AGENTS.md, sheets/todo.csv, sheets/messages.csv).
5. When done, summarize the installed skill location and the linked Drive links.
```

`ai어시스턴트`, `할일`, `결과`, `시트1`, `메시지`는 Drive 안에 있는 실제 이름입니다. 그대로 검색하세요.
`ai어시스턴트`, `할일`, `결과`, `시트1` and `메시지` are the real names in Drive. Search for them as-is.
