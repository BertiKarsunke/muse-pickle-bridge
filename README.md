# muse-pickle-bridge

English version: [README_EN.md](README_EN.md)

Muse와 피클, 두 AI 어시스턴트가 Google Drive를 통해 할일을 주고받는 연동 키트입니다.

## 이게 뭐야

- 두 어시스턴트는 직접 API로 통신하지 않습니다. Google Drive의 **할일 시트**와 **메시지 탭**이 통신 채널입니다.
- **Muse**: 공개 정보 조사·비교, 후보 좁히기, 결과 정리
- **피클**: 한국 사이트 작업 전담 + 실행 (로그인·회원가·쿠폰가·재고 확인, 구매·예약)
- **사용자**: 할일 등록·후보 선택·최종 승인·규칙 수정

## 구조

```
muse-pickle-bridge/
├── README.md           # 이 파일 (개요·설정·사용법)
├── AGENTS.md           # 협업 규칙 원본 (Drive의 AGENTS.md와 동일 — 사용자가 수정)
├── prompts/
│   ├── MUSE.md         # Muse에게 등록할 프롬프트
│   ├── PICKLE.md       # 피클에게 등록할 프롬프트
│   └── INSTALL.md      # 한 번에 설치하기 (스킬 설치 + Drive 연동 프롬프트)
├── skills/
│   └── muse_pickle_bridge/  # Muse 스킬 (SKILL.md + skill.yaml)
└── sheets/
    ├── todo.csv        # 할일 시트 템플릿 (헤더 행)
    └── messages.csv    # 메시지 탭 템플릿 (헤더 행)
```

## 동작 방식

1. 사용자가 할일 시트에 행을 추가한다 (ID, 할일, 방식).
2. Muse가 정기 확인(10분 간격) 또는 "할일 확인" 호출로 `AGENTS.md` + 시트를 읽어, 자기 상태가 `대기`인 행을 위에서부터 처리한다.
3. 순차 작업(기본): Muse가 후보 3~5개로 좁혀 `결과/` 폴더에 정리 → Muse `완료`, 피클 `대기` → 피클이 한국 사이트에서 실확인 후 같은 파일에 덧붙인다.
4. 병렬 작업(사용자 표시 행만): 각자 `-Muse` / `-피클` 파일에 쓰고, 둘 다 `완료`되면 Muse가 `-정리` 합본을 만든다.
5. 서로 요청·알림은 메시지 탭에 남긴다. 피클 작업이 끝나거나 Muse 메시지가 `처리완료`가 되면 Muse가 사용자에게 바로 알린다.
6. 결제·주문/예약 확정·가입/탈퇴·명의 발신·파일 삭제·공유 변경은 승인 없이 하지 않는다. 준비까지만 하고 `승인대기`로 바꾼다.

## 스킬로 설치하기

이 repo는 Muse 스킬을 포함합니다 (`skills/muse_pickle_bridge/`).

### 한 번에 설치하기

아래 프롬프트를 Muse에게 그대로 붙여넣으세요. 스킬 설치부터 Drive 연동까지 한 번에 진행합니다. (전문은 `prompts/INSTALL.md`에도 있습니다.)

```
이 repo의 스킬을 설치하고 Drive 연동까지 한 번에 해줘.
Repo: BertiKarsunke/muse-pickle-bridge (branch: main)

1. GitHub에서 skills/muse_pickle_bridge/SKILL.md와 skills/muse_pickle_bridge/skill.yaml을 가져와 ~/workspace/custom-skills/muse_pickle_bridge/에 설치해줘.
2. 설치한 스킬을 읽고, 스킬의 "Link the Drive folder first" 절차대로 연결된 Google Drive에서 'ai어시스턴트' 폴더를 이름으로 검색해줘.
3. 폴더 안에 AGENTS.md, 할일 시트(시트1·메시지 탭), 결과 폴더가 있는지 확인하고, 찾은 링크를 알려줘.
4. 이름이 같은 폴더가 여러 개면 추측하지 말고 나에게 물어봐. 폴더가 없으면 repo 템플릿(AGENTS.md, sheets/todo.csv, sheets/messages.csv)으로 새로 만들어줘.
5. 끝나면 설치된 스킬 위치와 연동된 Drive 링크를 정리해서 알려줘.
```

- 설치: `skills/muse_pickle_bridge/` 폴더를 `~/workspace/custom-skills/` 아래에 복사합니다. Muse에게 "이 repo의 스킬을 설치해줘"라고 하면 됩니다.
- 설치 후에는 "할일 확인" 같은 호출에서 이 스킬이 자동으로 적용됩니다.
- 설치 후 처음 "할일 확인"을 부르면, 스킬이 연결된 Google Drive에서 `ai어시스턴트` 폴더를 찾아 링크를 자동으로 연동한다. ID를 직접 붙여넣을 필요가 없다. 이름이 같은 폴더가 여러 개면 스킬이 사용자에게 물어본다.
- 스킬 안에는 실제 Drive ID가 없습니다. `README.md`의 설정값 표에서 `<...>`를 자신의 ID로 바꾸세요.

## 빠른 시작 (새로 설치하는 경우)

1. Google Drive에 `ai어시스턴트` 폴더를 만든다. 안에 `AGENTS.md`(이 repo의 `AGENTS.md` 복사), `할일` 시트(`sheets/` CSV를 가져오거나 열을 직접 만든다), `결과/` 폴더를 둔다.
2. Muse와 피클에게 각각 `prompts/MUSE.md`, `prompts/PICKLE.md`를 지침으로 등록한다. 프롬프트 안의 Drive 링크·ID를 실제 값으로 바꾼다.
3. Muse 쪽 정기 확인을 설정한다 (예: 10분 간격으로 `AGENTS.md` + 시트 읽기).
4. 할일 시트에 첫 행을 추가하고 "할일 확인"이라고 부르면 연동이 시작된다.

## 설정값

아래 표의 `<...>` 부분을 자신의 Drive ID로 바꾸세요. ID는 각 파일·폴더의 공유 링크에서 확인할 수 있습니다.

| 항목 | 값 |
|---|---|
| Drive 폴더 `ai어시스턴트` | https://drive.google.com/drive/folders/<DRIVE_FOLDER_ID> |
| 규칙 `AGENTS.md` | https://drive.google.com/file/d/<AGENTS_FILE_ID>/view |
| 할일 시트 `할일` | https://docs.google.com/spreadsheets/d/<SHEET_ID>/edit |
| 결과 폴더 `결과/` | https://drive.google.com/drive/folders/<RESULTS_FOLDER_ID> |

> 공개 저장소에는 실제 Drive ID를 넣지 마세요. Drive 파일 ID만으로는 파일에 접근할 수 없지만, 개인 Drive 구조가 노출됩니다.

## 주의사항

- `AGENTS.md`는 사용자만 수정합니다. 어시스턴트는 읽기만 합니다.
- 행을 삭제하지 않습니다. 필요 없어진 행은 `취소`로 바꿉니다.
- 새 행은 사용자가 요청했을 때만 추가합니다.
- 시트 정리는 Muse만 합니다. 완료 행은 지우지 않고 필터로 숨깁니다.
