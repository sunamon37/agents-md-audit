#!/usr/bin/env python3
"""AGENTS.mdの欠落を診断する単機能CLI。確認コマンド・変更禁止範囲・完了証跡を見る。"""
import re, sys, pathlib
CHECKS = [
 ("確認コマンド", r"(test|lint|typecheck|build|check|テスト|確認)"),
 ("変更禁止・要承認の範囲", r"(do not|never|禁止|触らない|承認|generated|生成物)"),
 ("完了の証跡", r"(before.*finish|完了|証跡|evidence|読み戻|verify)"),
 ("使ってよい範囲・担当", r"(scope|範囲|担当|responsib|directory|ディレクトリ)"),
]
def audit(text):
    return [(name, bool(re.search(pat, text, re.I))) for name, pat in CHECKS]
def main():
    path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("AGENTS.md")
    if not path.is_file():
        print(f"見つかりません: {path}"); return 2
    results = audit(path.read_text(encoding="utf-8", errors="ignore"))
    for name, ok in results:
        print(f"{'OK ' if ok else '欠落'} {name}")
    missing = [n for n, ok in results if not ok]
    print("判定:", "不足なし" if not missing else f"不足 {len(missing)}件: " + "、".join(missing))
    return 0 if not missing else 1
if __name__ == "__main__":
    raise SystemExit(main())
