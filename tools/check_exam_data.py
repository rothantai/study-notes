"""檢查段考資料檔（例如 data/exam3-g7a.json）。

用法：python -I tools/check_exam_data.py data/exam3-g7a.json
有錯誤時結束代碼為 1，並列出所有問題；沒有錯誤時列出各科的單元、字卡、題目數量。
"""
import json
import re
import sys
from pathlib import Path

MIN_QUIZ = 3
MIN_CARDS = 1
MIN_POINTS = 3


def main(path):
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows 主控台預設不是 UTF-8
    except AttributeError:
        pass
    data =json.loads(Path(path).read_text(encoding="utf-8"))
    errors, warns = [], []
    ids = set()

    def need(cond, msg):
        if not cond:
            errors.append(msg)

    def uniq(i, where):
        need(isinstance(i, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]*", i or ""), f"{where}: id 只能用小寫英數與 -：{i!r}")
        need(i not in ids, f"{where}: id 重複：{i!r}")
        ids.add(i)

    def masks_ok(text, where):
        if text.count("{{") != text.count("}}"):
            errors.append(f"{where}: 遮罩 {{{{ }}}} 沒有成對：{text}")
        if text.count("[[") != text.count("]]"):
            errors.append(f"{where}: 分數 [[ ]] 沒有成對：{text}")

    for k in ("id", "title", "notice", "subjects"):
        need(k in data, f"缺少最上層欄位 {k}")
    total = {"units": 0, "cards": 0, "quiz": 0}
    rows = []
    for s in data.get("subjects", []):
        uniq(s.get("id"), "科目")
        for k in ("name", "publisher", "color", "chapters"):
            need(k in s, f"科目 {s.get('id')}: 缺少 {k}")
        su = sc = sq = 0
        for c in s.get("chapters", []):
            uniq(c.get("id"), f"章節（{s.get('id')}）")
            need(c.get("units"), f"章節 {c.get('id')}: 沒有單元")
            for u in c.get("units", []):
                w = f"單元 {u.get('id')}"
                uniq(u.get("id"), w)
                need(u.get("id", "").startswith(s.get("id", "") + "-"), f"{w}: id 要以「{s.get('id')}-」開頭（錯題本靠它分科）")
                for k in ("code", "title", "points", "quiz"):
                    need(k in u, f"{w}: 缺少 {k}")
                pts = u.get("points", [])
                need(len(pts) >= MIN_POINTS, f"{w}: 重點少於 {MIN_POINTS} 條")
                if not any("{{" in p for p in pts):
                    warns.append(f"{w}: 重點沒有任何 {{{{遮罩}}}} 關鍵字")
                for p in pts + u.get("traps", []):
                    masks_ok(p, w)
                cards = u.get("cards", [])
                need(len(cards) >= MIN_CARDS, f"{w}: 字卡少於 {MIN_CARDS} 張")
                cids = set()
                for cd in cards:
                    need(cd.get("id") and cd["id"] not in cids, f"{w}: 字卡 id 缺少或重複：{cd.get('id')!r}")
                    cids.add(cd.get("id"))
                    need(cd.get("front") and cd.get("back"), f"{w}: 字卡 {cd.get('id')} 缺少 front 或 back")
                quiz = u.get("quiz", [])
                need(len(quiz) >= MIN_QUIZ, f"{w}: 題目少於 {MIN_QUIZ} 題")
                qids = set()
                for q in quiz:
                    qw = f"{w} 題目 {q.get('id')}"
                    need(q.get("id") and q["id"] not in qids, f"{qw}: id 缺少或重複")
                    qids.add(q.get("id"))
                    need(q.get("q"), f"{qw}: 缺少題目文字 q")
                    masks_ok(q.get("q", ""), qw)
                    opts, ans = q.get("opts"), q.get("ans")
                    if opts is not None:
                        need(isinstance(opts, list) and len(opts) >= 2, f"{qw}: 選項至少 2 個")
                        need(isinstance(ans, int) and 0 <= ans < len(opts or []), f"{qw}: ans 必須是 0～{len(opts or []) - 1} 的整數")
                        need(len(set(opts)) == len(opts), f"{qw}: 選項有重複")
                        for k in (q.get("why") or {}):
                            need(k.isdigit() and int(k) < len(opts), f"{qw}: why 的鍵 {k!r} 不是有效的選項索引")
                            need(k != str(ans), f"{qw}: why 不應該寫在正確答案（{k}）上")
                    else:
                        need(isinstance(ans, list) and ans and all(isinstance(a, str) and a for a in ans), f"{qw}: 填充題的 ans 必須是文字陣列")
                    if not q.get("explain"):
                        warns.append(f"{qw}: 沒有 explain 解析")
                su += 1
                sc += len(cards)
                sq += len(quiz)
        rows.append((s.get("name"), su, sc, sq))
        total["units"] += su
        total["cards"] += sc
        total["quiz"] += sq

    print(f"{data.get('title')}（{path}）")
    for name, su, sc, sq in rows:
        print(f"  {name}: {su} 個單元、{sc} 張字卡、{sq} 題")
    print(f"  合計: {total['units']} 個單元、{total['cards']} 張字卡、{total['quiz']} 題")
    for m in warns:
        print("  提醒:", m)
    if errors:
        print(f"\n發現 {len(errors)} 個錯誤：")
        for m in errors:
            print("  ✗", m)
        return 1
    print("  ✓ 沒有發現錯誤")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "data/exam3-g7a.json"))
