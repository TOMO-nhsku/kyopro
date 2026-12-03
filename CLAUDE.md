# kyopro

AtCoder 用の自作ライブラリと解答置き場。提出は Python / PyPy。

## ディレクトリ

- `lib/` — ライブラリ本体（1ファイル1機能。トップレベルで `input()` を呼ばない）
- `notes/` — パターン集・Tips（Markdown）
- `tests/` — pytest のテスト
- `tools/` — 補助スクリプト（スニペット生成など）
- `algo/`, `heuli/` — 問題ごとの解答
- `memo/` — 分割前の元ファイル（`0-memo.py`, `segment_tree.py`）。中身は `lib/` と `notes/` に移行済み
- `template.py` — 提出用テンプレート

## ルール（Claude 向け）

- `lib/` のアルゴリズム本体はユーザーが自分で書く。
  - Claude はロジックを書き換えない。バグや改善点は**指摘だけ**にする。
  - 例外として、ファイルの移動・分割と、入力処理（`input()` を使うコード）の削除は行ってよい。
- `tests/` と `tools/` のコード、設定ファイル（`.vscode/`, `.gitignore`, `pytest.ini` など）は自由に書いてよい。
- テストが落ちても `lib/` を直さない。落ちたテストと原因を報告する。

## コマンド

```sh
python3 -m venv .venv && .venv/bin/pip install pytest   # 初回のみ
.venv/bin/python -m pytest                              # テスト
.venv/bin/python tools/make_snippets.py                 # lib/ → .vscode/kyopro.code-snippets
```
