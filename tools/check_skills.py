"""校验 Defrag 仓库中的技能包和文档。"""

import json
import os
import re
import string
import sys
from pathlib import Path
from urllib.parse import unquote

PACKAGE = Path("skills/defrag")
ENTRY = PACKAGE / "SKILL.md"
PROFILE = PACKAGE / "references/profile.md"
GUIDES = tuple(Path("references", f"{name}.md") for name in ("discovery", "import", "profile", "icon"))
REQUIRED_LINKS = {Path("README.md"): (ENTRY,), ENTRY: GUIDES}
PROFILE_FIELDS = (
    "DEFRAG_HOME", "current-soul.txt", "schema_version: 1", "soul_id", "display_name",
    "meta.md", "profile.md",
    "sources.md", "claims.md", "findings/<source-id>-r<rev>.md", "pasted/<source-id>.md",
    "agent-sessions", "chat-logs", "personal-notes", "public-writing", "other-readable",
    "pending", "mbti.type", "mbti.dimensions", "basis_revisions", "portrait_cues", "mbti/icons/",
)
IGNORED_DIRS = {".git", ".defrag", "souls", "__pycache__", ".pytest_cache"}
LOCAL_PATH = re.compile(
    r"(?<![A-Za-z0-9_])(?:[A-Za-z]:[\\/]|\\\\[\w.-]+\\[\w.-]+)"
    # 斜线可连接中文词语，也可能在中文说明后引出西文根目录。
    r"|(?<![A-Za-z0-9_./\\~}$>%])"
    r"(?:(?<!\w)|(?=/[A-Za-z0-9_.-]))/(?:[\w.-]+/)+[\w.-]+"
)
FIELD = re.compile(r"( *)([A-Za-z][A-Za-z0-9_-]*):(?:[ \t]+(.*)|$)")
QUOTED = re.compile(r'''("(?:\\.|[^"\\])*"|'(?:''|[^'])*')(?:\s+#.*)?''')
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
NON_PROSE = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)|<!--.*?(?:-->|\Z)", re.DOTALL)
LINK_START = re.compile(
    r"(?<!\\)\[(?:\\.|[^\[\]\\]|\[(?:\\.|[^\[\]\\])*\])*\]\(\s*"
    r"|^ {0,3}\[(?:\\.|[^\]\\\n])+\]:[ \t]*(?:\n[ \t]*)?",
    re.MULTILINE,
)


def scalar(raw: str) -> str:
    """读取本仓库页首使用的 YAML 字符串子集。"""
    raw = raw.strip()
    if raw.startswith(('"', "'")):
        match = QUOTED.fullmatch(raw)
        if not match:
            raise ValueError
        quoted = match[1]
        if quoted.startswith('"'):
            return json.loads(quoted)
        return quoted[1:-1].replace("''", "'")

    value = re.split(r"(?:^|\s+)#", raw, maxsplit=1)[0].rstrip()
    if (not value or value[0] in "[]{},&*!|>@%`"
            or re.search(r":(?:\s|$)|^[-?:](?:\s|$)|[\x00-\x1f]", value)):
        raise ValueError
    if value.lower() in {"null", "~", "true", "false"} or re.fullmatch(r"[+-]?\d+(\.\d+)?", value):
        raise ValueError
    return value


def check_frontmatter(lines: list, name: str) -> list:
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return [(1, "请用两行 --- 包住技能页首。")]
    end = lines.index("---", 1)
    values = {}
    locations = {}
    in_metadata = False
    child_indent = None
    i = 1
    while i < end:
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = FIELD.fullmatch(line)
        if not match:
            return [(i, "请检查页首键值、冒号与缩进。")]
        spaces, key, raw = match.groups()
        raw = (raw or "").strip()
        if spaces:
            if not in_metadata or (child_indent is not None and spaces != child_indent):
                return [(i, "请将子字段对齐在 metadata 下。")]
            child_indent = spaces
            key = "metadata." + key
        else:
            in_metadata = key == "metadata"
            child_indent = None
        if key in locations:
            return [(i, f"请移除重复的页首字段 {key}。")]
        locations[key] = i
        if key == "metadata":
            if raw and not raw.startswith("#"):
                return [(i, "请将 metadata 写成缩进的键值映射。")]
            continue
        if re.fullmatch(r"[>|][+-]?(?:\s+#.*)?", raw):
            # 这里只检查字符串是否有内容，折叠方式不影响所需字段。
            block = []
            while i < end and (not lines[i].strip() or lines[i].startswith(spaces + " ")):
                block.append(lines[i])
                i += 1
            nonempty = [s for s in block if s.strip()]
            if nonempty:
                indent = len(nonempty[0]) - len(nonempty[0].lstrip(" "))
                if any(not s.startswith(" " * indent) for s in nonempty):
                    return [(locations[key], f"请对齐 {key} 的多行文本。")]
            values[key] = "\n".join(s.strip() for s in block).strip()
        else:
            try:
                values[key] = scalar(raw)
            except ValueError:
                return [(i, f"请为页首字段 {key} 填写有效的文本值。")]

    issues = []
    for key, expected in (("name", name), ("description", None), ("license", "MIT"),
                          ("metadata.version", None)):
        value = values.get(key, "")
        if expected is not None and value != expected:
            issues.append((locations.get(key, 1), f"请将 {key} 设为 {expected}。"))
        elif not value.strip():
            issues.append((locations.get(key, 1), f"请填写 {key}。"))
    if len(values.get("description", "")) > 1024:
        issues.append((locations["description"], "请将 description 缩短到 1024 字符以内。"))
    return issues


def markdown_links(text: str):
    """识别正文中的行内链接、图片及引用定义，忽略代码示例。"""
    visible = []
    fence = ""
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = ""
            visible.append("")
        elif match:
            fence = match[1]
            visible.append("")
        else:
            visible.append(line)
    prose = "\n".join(visible)
    prose = NON_PROSE.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), prose)
    for match in LINK_START.finditer(prose):
        pos = match.end()
        angled = prose.startswith("<", pos)
        pos += int(angled)
        depth = 0
        target = []
        while pos < len(prose):
            char = prose[pos]
            if char == "\\" and pos + 1 < len(prose) and prose[pos + 1] in string.punctuation:
                pos += 1
                char = prose[pos]
            elif angled:
                if char in ">\n":
                    break
            elif char.isspace() or (char == ")" and not depth):
                break
            elif char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
            target.append(char)
            pos += 1
        yield prose.count("\n", 0, match.start()) + 1, "".join(target)


def link_error(document: Path, target: str, boundary: Path) -> str:
    if re.match(r"(?i)^(?:file:|[a-z]:[\\/])", target):
        return "请用包内或仓库内的相对文件链接。"
    if target.startswith("//") or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
        return ""
    path = unquote(re.split(r"[?#]", target, maxsplit=1)[0]).replace("\\", "/")
    if not path:
        return ""
    if path.startswith("/") or re.match(r"^[A-Za-z]:", path):
        return "请用包内或仓库内的相对文件链接。"
    try:
        resolved = (document.parent / path).resolve()
        if not resolved.is_relative_to(boundary):
            return "链接越界，请改用随当前技能包或仓库提供的文件。"
        if resolved.is_file():
            return ""
    except (OSError, RuntimeError, ValueError):
        pass
    return f"请修正链接或补齐目标文件 {target}。"


def check_repository(root: Path) -> list:
    root = root.resolve()
    errors = []
    contents = {}
    for directory, folders, filenames in os.walk(root):
        base = Path(directory)
        # 私人档案与临时测试副本不属于发布内容。
        folders[:] = sorted(folder for folder in folders if folder not in IGNORED_DIRS
                            and base / folder != root / PACKAGE / "assets/mbti"
                            and not folder.startswith(".defrag-check-")
                            and not (base / folder).is_symlink()
                            and (base / folder).resolve() == base / folder)
        for filename in sorted(filenames):
            path = base / filename
            rel = path.relative_to(root)
            if filename.casefold() == "skill.md" and rel.as_posix() != ENTRY.as_posix():
                errors.append(f"{rel.as_posix()}:1: 请只保留 {ENTRY.as_posix()} 作为技能入口。")
            if path.is_symlink():
                if rel.parts[0] == "skills":
                    errors.append(f"{rel.as_posix()}:1: 请随技能提交实际文件。")
                continue
            try:
                data = path.read_bytes()
            except OSError:
                errors.append(f"{rel.as_posix()}:1: 请检查文件读取权限。")
                continue
            is_doc = rel == Path("README.md") or (rel.parts[0] == "skills" and rel.suffix.lower() == ".md")
            utf16 = data.startswith((b"\xff\xfe", b"\xfe\xff"))
            if b"\x00" in data and not utf16:
                if is_doc:
                    errors.append(f"{rel.as_posix()}:1: 请将文档保存为 UTF-8 文本。")
                continue
            encoding = "utf-16" if utf16 and not is_doc else "utf-8-sig"
            try:
                text = data.decode(encoding, errors="strict" if is_doc else "replace")
            except UnicodeError:
                errors.append(f"{rel.as_posix()}:1: 请将文档保存为 UTF-8。")
                continue
            if is_doc or filename == "LICENSE":
                contents[rel] = data
            for number, line in enumerate(text.splitlines(), 1):
                if LOCAL_PATH.search(line):
                    errors.append(f"{rel.as_posix()}:{number}: 请将本机绝对路径改为相对路径或用户目录占位符。")
            if is_doc:
                boundary = root.joinpath(*rel.parts[:2]) if len(rel.parts) >= 3 else root
                needed = set(REQUIRED_LINKS.get(rel, ()))
                for number, target in markdown_links(text):
                    problem = link_error(path, target, boundary)
                    if problem:
                        errors.append(f"{rel.as_posix()}:{number}: {problem}")
                    elif needed:
                        destination = unquote(re.split(r"[?#]", target, maxsplit=1)[0])
                        needed.discard(Path(destination))
                for ref in sorted(needed):
                    errors.append(f"{rel.as_posix()}:1: 请添加指向 {ref.as_posix()} 的相对链接。")

    def require(rel: Path):
        if rel not in contents:
            errors.append(f"{rel.as_posix()}:1: 请补齐此文件。")
        elif not contents[rel].strip():
            errors.append(f"{rel.as_posix()}:1: 请补充文件内容。")
        return contents.get(rel)

    require(Path("README.md"))
    license_data = require(Path("LICENSE"))
    bundled = require(PACKAGE / "LICENSE")
    if bundled is not None and license_data is not None and bundled != license_data:
        errors.append(f"{PACKAGE.as_posix()}/LICENSE:1: 请同步根目录 LICENSE 的完整字节。")

    entry = require(ENTRY)
    if entry is not None:
        lines = entry.decode("utf-8-sig").splitlines()
        for number, problem in check_frontmatter(lines, PACKAGE.name):
            errors.append(f"{ENTRY.as_posix()}:{number}: {problem}")
    for guide in GUIDES:
        require(PACKAGE / guide)

    if PROFILE in contents:
        profile = contents[PROFILE].decode("utf-8-sig")
        for field in PROFILE_FIELDS:
            if field not in profile:
                errors.append(f"{PROFILE.as_posix()}:1: 请补齐档案字段或路径 {field}。")
    return errors


if __name__ == "__main__":
    problems = check_repository(Path(__file__).resolve().parents[1])
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("静态校验通过（1 个技能）。")
