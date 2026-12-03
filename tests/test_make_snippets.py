import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("make_snippets", ROOT / "tools" / "make_snippets.py")
make_snippets = importlib.util.module_from_spec(spec)
spec.loader.exec_module(make_snippets)


def test_build_snippet(tmp_path):
    p = tmp_path / "foo_bar.py"
    p.write_text('"""説明の1行目\n\n詳細"""\n\nimport math\n\ndef f(x):\n    return f"${x}\\n"\n\n')
    s = make_snippets.build_snippet(p)
    assert s["prefix"] == "foo_bar"
    assert s["description"] == "説明の1行目"
    assert s["body"] == ["import math", "", "def f(x):", '    return f"\\${x}\\\\n"']


def test_all_lib_files_parse():
    for path in (ROOT / "lib").glob("*.py"):
        s = make_snippets.build_snippet(path)
        assert s["body"], path
        # トップレベルで input() を呼んでいないこと（ルール）
        src = path.read_text(encoding="utf-8")
        assert "input(" not in src, path
