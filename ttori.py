"""Create or update a private ttori workspace. Python 3.10+, standard library."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parent
MODULES = dict(dev="개발", plan="기획", office="사무", research="연구", personal="개인", team="AI 협업")
AGENTS = ("Codex", "Claude", "Gemini", "기타")
STAMP = ".ttori.json"


def choose(label, choices, default, multiple=False):
    print(label, "  ".join(f"{i}. {name}" for i, name in enumerate(choices, 1)))
    while True:
        raw = input(f"번호{' 여러 개는 쉼표로 구분' if multiple else ''} [{default}] > ").strip() or default
        parts = [item.strip() for item in raw.split(",")]
        if (multiple or len(parts) == 1) and all(x in map(str, range(1, len(choices)+1)) for x in parts):
            return list(dict.fromkeys(int(x)-1 for x in parts))
        print("목록에 있는 번호를 선택해 주세요.")


def profile(defaults):
    name, modules, agents, style, log = "사용자님", [], [], "상황에 맞게", "요청 시"
    if not defaults:
        name = input("어떻게 불러드릴까요? [사용자님] > ").strip() or name
        selected = choose("주요 업무", [*MODULES.values(), "기본만"], "7", True)
        modules = [list(MODULES)[i] for i in selected if i < len(MODULES)]
        agents = [AGENTS[i] for i in choose("사용할 AI", AGENTS, "1", True)]
        styles = ("간결하게", "자세하게", style)
        style = styles[choose("답변 방식", styles, "3")[0]]
        logs = ("작업 완료 시", log, "사용 안 함")
        log = logs[choose("일지 작성", logs, "2")[0]]
    links = [f"- [{MODULES[k]}](../modules/{k}.md)" for k in modules]
    return f"""# 내 설정

- 호칭은 {name}
- 사용하는 AI는 {', '.join(agents) or '지정 안 함'}
- 답변은 {style}
- 작업 깊이는 자동
- 일지 작성은 {log}

## 사용할 업무 가이드

{chr(10).join(links) or '기본 기능만 사용'}
"""


def managed():
    paths = ["AGENTS.md", "CLAUDE.md", "GEMINI.md", *(f"modules/{k}.md" for k in MODULES),
             "tools/gbrain-doctor.sh", "tools/memory-sync-check.sh", "tools/staleness-check.sh"]
    return {p: (ROOT / p).read_bytes().replace(b"\r\n", b"\n") for p in paths}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def replace(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def install(dest, update=False, defaults=False):
    dest = dest.expanduser().resolve()
    if dest == ROOT or ROOT.is_relative_to(dest) or dest.is_relative_to(ROOT):
        raise ValueError("배포 폴더와 분리된 위치를 지정해 주세요.")
    stamp = dest / STAMP
    files = managed()
    hashes = {k: digest(v) for k, v in files.items()}
    if update:
        if not stamp.is_file() or stamp.is_symlink():
            raise ValueError("v2 설치 기록이 없습니다. 기존 폴더는 그대로 두고 새 폴더에 설치하세요.")
        record = json.loads(stamp.read_text(encoding="utf-8"))
        if not isinstance(record, dict) or record.get("format") != 2 or not isinstance(record.get("files"), dict):
            raise ValueError("설치 기록을 확인해 주세요.")
        conflicts = []
        for key in files:
            path = dest / key
            if path.is_symlink() or path.resolve() != path:
                conflicts.append(key)
            elif path.exists() and (not path.is_file() or digest(path.read_bytes()) not in
                                    (record["files"].get(key), hashes[key])):
                conflicts.append(key)
        if conflicts:
            raise ValueError("직접 수정했거나 경로가 충돌해 업데이트를 중단했습니다. " + ", ".join(conflicts))
    else:
        if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
            raise ValueError("비어 있는 새 폴더를 지정하세요. v2 업데이트는 --update를 사용하세요.")
        settings = profile(defaults)
        for folder in ("projects", "daily", "memory", "skills", "config"):
            (dest / folder).mkdir(parents=True, exist_ok=True)
        seeds = {
            "config/user.md": settings,
            "memory/context.md": "# 지금 상태\n\n## 진행 중\n\n## 다음 할 일\n\n## 결정 대기\n",
            "memory/MEMORY.md": "# 기억 목록\n\n한 줄에 [제목](파일명.md)과 유형, 요약을 기록하세요.\n",
            "memory/g-brain-map.md": "# 프로젝트 목록\n\n| 프로젝트 | 관련 경로 | 상태 |\n|---|---|---|\n",
            ".gitignore": "# 개인 작업 폴더는 기본적으로 전체 제외\n*\n",
        }
        for key, value in seeds.items():
            with (dest / key).open("x", encoding="utf-8", newline="\n") as f:
                f.write(value)
    for key, data in files.items():
        path = dest / key
        if not path.exists() or path.read_bytes() != data:
            replace(path, data)
    replace(stamp, json.dumps({"format": 2, "files": hashes}, indent=2).encode())
    print("업데이트 완료" if update else "설정 완료", dest)
    print('이 폴더에서 AI를 열고 “AGENTS.md를 읽고 오늘 할 일을 정리해 줘”라고 입력하세요.')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="또리 개인 작업 폴더 설정")
    parser.add_argument("folder", nargs="?", type=Path, default=ROOT.parent / "my-ttori")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--defaults", action="store_true", help="기본값으로 설치")
    mode.add_argument("--update", action="store_true", help="공통 파일만 업데이트")
    args = parser.parse_args()
    try:
        install(args.folder, args.update, args.defaults)
    except (ValueError, OSError, EOFError) as error:
        parser.exit(1, f"설정 중단 — {error}\n")
