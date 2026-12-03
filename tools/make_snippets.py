"""lib/*.py から VS Code 用スニペット .vscode/kyopro.code-snippets を生成する。

- prefix はファイル名（拡張子なし）。例: lib/union_find.py → "union_find"
- description はモジュール docstring の1行目
- body はモジュール docstring を除いたファイル全体

使い方: python tools/make_snippets.py
"""
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "lib"
OUT = ROOT / ".vscode" / "kyopro.code-snippets"


def escape(line):
    # スニペット構文で特別な意味を持つ \ と $ をエスケープ
    return line.replace("\\", "\\\\").replace("$", "\\$")


def build_snippet(path):
    src = path.read_text(encoding="utf-8")
    lines = src.splitlines()
    tree = ast.parse(src)
    doc = ast.get_docstring(tree)
    if doc is not None:
        # 先頭の docstring 文を取り除く
        lines = lines[tree.body[0].end_lineno:]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return {
        "scope": "python",
        "prefix": path.stem,
        "body": [escape(line) for line in lines],
        "description": doc.splitlines()[0] if doc else path.name,
    }


def main():
    snippets = {}
    for path in sorted(LIB.glob("*.py")):
        if path.name.startswith("_"):
            continue
        snippets[path.stem] = build_snippet(path)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(snippets, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(snippets)} snippets -> {OUT.relative_to(ROOT)}: {', '.join(snippets)}")


if __name__ == "__main__":
    main()
