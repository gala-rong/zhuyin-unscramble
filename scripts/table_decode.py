"""用字碼表把英文模式打出的形碼亂碼轉回候選字。
用法：
  python3 table_decode.py cangjie "hqi amyo onf"      # 倉頡
  python3 table_decode.py quick   "hi ao of"          # 速成（由倉頡碼取首尾碼推得）
  python3 table_decode.py /path/to/liu.cin "..."      # 任何 .cin 碼表（例如使用者自備的嘸蝦米）
每個以空白分開的碼列出候選字（最多 8 個）；查不到標 ∅。
"""
import os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
CJ = os.path.join(HERE, "..", "references", "cangjie5.tsv")
RANK_F = os.path.join(HERE, "..", "references", "char_rank.txt")

def load_rank():
    try:
        txt = "".join(l for l in open(RANK_F, encoding="utf-8") if not l.startswith("#")).strip()
        return {ch: i for i, ch in enumerate(txt)}
    except OSError:
        return {}

def load_tsv(path):
    t = defaultdict(list)
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or "\t" not in line: continue
        ch, code = line.rstrip("\n").split("\t")[:2]
        t[code].append(ch)
    return t

def load_quick(path):
    t = defaultdict(list)
    for code, chars in load_tsv(path).items():
        q = code if len(code) <= 1 else code[0] + code[-1]
        for ch in chars:
            if ch not in t[q]: t[q].append(ch)
    return t

def load_cin(path):
    t = defaultdict(list); on = False
    for line in open(path, encoding="utf-8", errors="ignore"):
        s = line.strip()
        if s.startswith("%chardef"): on = s.endswith("begin"); continue
        if on and s and not s.startswith("#"):
            p = s.split(None, 1)
            if len(p) == 2: t[p[0].lower()].append(p[1])
    return t

def main():
    which, text = sys.argv[1], " ".join(sys.argv[2:]) or sys.stdin.read()
    table = load_tsv(CJ) if which == "cangjie" else load_quick(CJ) if which == "quick" else load_cin(which)
    rank = load_rank()
    for k in table: table[k].sort(key=lambda ch: rank.get(ch, 10**6))
    tokens = text.lower().split()
    hit = 0
    for tok in tokens:
        c = table.get(tok, [])
        hit += bool(c)
        print(f"{tok}\t{''.join(c[:8]) if c else '∅'}")
    print(f"# 命中 {hit}/{len(tokens)}", file=sys.stderr)

if __name__ == "__main__":
    main()
