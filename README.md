# ttori-lite v2 · 내 일을 기억하는 또리

한 번 설정하고 다음 대화에서 하던 일을 이어가세요. 개인 작업 폴더에 설정과 기록이 Markdown 파일로 남습니다. 폴더를 읽고 쓸 수 있는 AI 도구 하나로 시작할 수 있습니다. Obsidian은 선택 사항입니다.

**[v2 ZIP 다운로드](https://github.com/HyaC1107/ttori-lite/archive/refs/heads/v2.zip)** · [v2 소스 보기](https://github.com/HyaC1107/ttori-lite/tree/v2) · [같이 쓰면 좋은 도구](#같이-쓰면-좋은-도구)

![Windows 설치 순서. ZIP을 풀고 start.cmd를 실행한 뒤 AI에서 my-ttori 폴더 열기](docs/images/quickstart.svg)

## 처음 시작하기

Python 3.10 이상 또는 uv를 준비하세요. 로컬 파일을 읽고 쓸 수 있는 AI 도구도 설치하고 로그인하세요.

1. **ZIP 압축 풀기** — 위 링크에서 내려받은 ZIP을 풀고 `ttori.py`가 있는 폴더를 엽니다.
2. **설정 시작** — Windows에서는 `start.cmd`를 더블클릭하세요. macOS와 Linux에서는 해당 폴더에서 `python3 ttori.py`를 실행하세요. uv를 쓴다면 `uv run --no-project ttori.py`를 실행하세요.
3. **질문에 답하기** — Enter를 누르면 대괄호 안의 기본값을 사용합니다. 업무와 AI는 쉼표로 여러 개를 고를 수 있어요.

![설정 예시. 호칭은 하늘님, 업무는 2,3으로 기획과 사무, AI는 1,2로 Codex와 Claude, 답변은 1로 간결하게, 일지는 2로 요청 시 선택](docs/images/setup.svg)

**설정 완료** 옆에 표시된 `my-ttori`를 AI 도구에서 여세요. Obsidian을 쓴다면 같은 폴더를 보관함으로 여세요.

<details>
<summary>내 설정과 작업 기록이 저장되는 위치</summary>

```text
작업 폴더/
├── ttori-lite-2/      설치와 업데이트에 쓰는 배포본
└── my-ttori/          매일 AI와 함께 열 개인 폴더
    ├── config/user.md       호칭, 답변 방식, 업무 가이드
    ├── memory/context.md    진행 상황과 다음 할 일
    ├── memory/MEMORY.md     장기 기억 목록
    ├── projects/            프로젝트별 목표와 결정
    ├── daily/               날짜별 일지
    └── skills/              반복해서 쓸 작업 절차
```

</details>

## 첫 작업을 저장하고 이어가기

첫 대화에서 아래처럼 요청해 보세요.

> AGENTS.md와 내 설정을 읽어 줘. 이번 주 목표는 금요일까지 발표 자료 완성이야. 오늘 할 일을 세 가지로 정리하고 다음 대화에서 이어갈 수 있게 저장해 줘.

새 대화에서 “어디까지 했지?”라고 물어보세요. 기록이 남았는지는 `memory/context.md`에서 확인할 수 있습니다. 기억과 일지 작성은 AI가 규칙을 읽고 파일을 저장할 때 이뤄집니다. 백그라운드에서 실행되는 프로그램은 없습니다.

다음부터는 설치 프로그램을 다시 실행할 필요가 없습니다. 같은 `my-ttori` 폴더에서 새 대화를 시작하세요. 기록이 보이지 않으면 AI가 이 폴더의 파일을 읽고 쓸 수 있는지 확인하고 “AGENTS.md와 memory/context.md를 읽고 다음 할 일을 알려 줘”라고 요청하세요.

## 내게 맞추기

일지 작성은 기본적으로 **요청 시**입니다. “오늘 한 일을 일지에 정리해 줘”라고 요청한 뒤 `daily/`에서 날짜별 파일을 확인하세요. 매번 실무 작업을 마칠 때 기록하려면 `config/user.md`에 `- 일지 작성은 작업 완료 시`로 적으세요. 기록을 끄려면 `- 일지 작성은 사용 안 함`으로 바꾸세요.

`config/user.md`를 열어 호칭과 답변 방식을 수정하세요. 업무를 추가하려면 해당 가이드 링크를 같은 파일에 추가하세요. 예를 들어 `- [연구](../modules/research.md)`를 한 줄 넣으면 됩니다.

| 업무 | 가이드 | 첫 요청 예시 |
|---|---|---|
| 개발 | dev.md | 이 오류의 재현 조건을 찾아 줘 |
| 기획 | plan.md | 아이디어를 한 장짜리 제안서로 만들어 줘 |
| 사무 | office.md | 회의 메모에서 담당자와 기한을 뽑아 줘 |
| 연구 | research.md | 두 실험을 같은 기준으로 비교해 줘 |
| 개인 | personal.md | 하루 30분씩 공부할 계획을 짜 줘 |
| AI 협업 | team.md | 다른 AI가 검토할 요청서를 써 줘 |

여섯 가이드는 모두 `modules/`에 들어갑니다. 설정에서 선택한 가이드만 요청에 맞춰 사용합니다. AI 선택은 선호 설정입니다. AI 설치, 로그인, Orca 연동이나 다른 AI에 대한 자동 요청은 포함하지 않습니다.

## 같이 쓰면 좋은 도구

세 도구 모두 선택 사항입니다. 기록을 직접 읽고 싶다면 Obsidian부터, 여러 AI와 함께 일하고 싶다면 Orca ADE부터 써 보세요.

![Orca ADE와 Obsidian에서는 같은 개인 폴더 my-ttori를 열고, Git으로 업데이트할 때는 복제한 ttori-lite 폴더를 사용합니다.](docs/images/companions.svg)

### [Orca ADE](https://orca.dev/)에서 AI와 작업하기

Orca는 여러 AI의 대화와 터미널을 한곳에서 관리하는 작업 환경입니다. 설치할 때 만든 **`my-ttori`를 [폴더 작업공간](https://orca.dev/docs/cli/reference)으로 추가**하고, 사용할 AI를 열어 보세요.

> AGENTS.md를 읽고 오늘 회의 메모를 결정 사항과 다음 할 일로 나눠서 일지에 저장해 줘.

다른 AI에게 검토를 맡길 때는 “오늘 일지에서 담당자와 기한이 빠진 항목만 찾아 줘. 파일은 수정하지 마.”라고 요청해 보세요. 한쪽이 작성을 마친 뒤 다른 쪽이 검토하면 같은 파일을 동시에 수정하는 일을 피할 수 있습니다.

### [Obsidian](https://obsidian.md/)에서 기록 읽기

볼트(Vault)는 Obsidian에서 노트를 모아 보는 폴더입니다. [Open folder as vault](https://obsidian.md/help/vault) 옆의 **Open**을 누르고 **`my-ttori`**를 선택하세요. AI와 같은 파일을 열기 때문에 따로 복사할 필요가 없습니다.

- 회의 직후에는 `daily/`에서 오늘 일지를 열어 결정 사항을 확인하세요.
- 다음 날에는 `memory/context.md`에서 이어서 할 일을 확인하세요.
- 관련 자료를 연결하려면 일지에 `[[`를 입력하고 목록에서 프로젝트 노트를 고르세요.

### [Git](https://git-scm.com/)으로 새 버전 받기

자주 업데이트한다면 [Git으로 설치하기](#git으로-설치하기)를 따라 v2를 한 번 복제하세요. 이후 **복제한 `ttori-lite` 폴더**에서 [`git pull --ff-only`](https://git-scm.com/docs/git-pull)로 새 버전을 받은 다음 설치 프로그램을 `--update`로 실행하세요.

**개인 기록은 별도로 백업하세요.** 이 과정은 배포본과 공통 파일만 갱신합니다. ZIP으로 설치했다면 아래 ZIP 업데이트 방법을 쓰면 됩니다.

## 업데이트와 백업

먼저 **my-ttori 전체를 백업**하세요. 최신 v2 ZIP을 새 폴더에 풀고 `ttori.py`가 있는 폴더와 기존 `my-ttori`가 나란히 있는지 확인하세요.

- **Windows**에서는 새 배포본의 **start.cmd**를 열고 `Update my-ttori` 질문에 Y를 입력하세요. 설정 질문이 처음부터 나오면 창을 닫고 기존 폴더 위치를 확인하세요.
- **터미널**에서는 새 배포본에서 `uv run --no-project ttori.py --update` 또는 `python3 ttori.py --update`를 실행하세요. 개인 폴더 위치가 다르면 아래 사용자 지정 경로 예시를 따르세요.

### 무엇이 바뀌나요?

- 공통 규칙 3개, 기본 업무 가이드 6개, 점검 스크립트 3개만 설치 기록과 비교해 갱신합니다. 누락된 기본 파일은 복원합니다.
- 공통 파일에 직접 수정한 내용이 있으면 변경 전 중단합니다. 원본을 백업하고 개인 규칙은 `config/user.md` 또는 `skills/`로 옮긴 뒤 충돌한 파일을 기존 배포 버전으로 되돌리세요.
- 개인 설정, 기억, 프로젝트, 일지, 직접 만든 스킬은 유지됩니다. 숨김 파일 `.ttori.json`은 업데이트용 설치 기록입니다.
- 개인 폴더는 기본적으로 Git에서 모든 파일을 무시합니다. 암호화나 백업 기능은 없습니다. 개인 폴더를 별도로 백업하고 공유할 때는 배포본만 전달하세요.

**v1 사용자**는 기존 폴더를 백업한 뒤 별도 위치에 v2를 설치하세요. 기존 memory, daily, projects, skills 안의 개인 자료를 새 폴더에 복사하고 기존 규칙 중 필요한 내용만 config/user.md에 옮기세요. 기존 Git 저장소 위에서 업데이트하지 마세요.

## Git으로 설치하기

ZIP 대신 Git을 쓰는 경우 v2 브랜치를 지정하세요. 아래 명령은 uv를 사용합니다.

```sh
git clone --branch v2 https://github.com/HyaC1107/ttori-lite.git
cd ttori-lite
uv run --no-project ttori.py
```

이후 업데이트할 때는 같은 `ttori-lite` 폴더에서 실행하세요.

```sh
git pull --ff-only
uv run --no-project ttori.py --update
```

## 사용자 지정 경로와 테스트

배포 폴더에서 다음 중 필요한 명령을 실행하세요. 기본 경로는 배포 폴더의 형제 폴더인 my-ttori입니다. 사용자 지정 경로는 배포 폴더 밖에 두세요.

```sh
# 질문을 건너뛰고 기본값으로 새 폴더 만들기
uv run --no-project ttori.py "../내 작업" --defaults
# 같은 폴더의 공통 파일 업데이트
uv run --no-project ttori.py "../내 작업" --update
# 소스 저장소에서 설치 프로그램 테스트
uv run --no-project python -m unittest discover -s tests -v
```

기존 Bash 점검 도구는 개인 폴더에서 `bash tools/gbrain-doctor.sh` 등으로 실행할 수 있습니다. 운영체제에 따라 필요한 명령이 다를 수 있습니다.

## 라이선스

MIT License © [HyaC1107](https://github.com/HyaC1107)
