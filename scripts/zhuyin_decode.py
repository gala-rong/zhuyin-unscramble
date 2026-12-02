import re, sys
KEY = dict(zip("1qaz2wsxedcrfv5tgbyhnujm8ik,9ol.0p;/-",
  "ㄅㄆㄇㄈㄉㄊㄋㄌㄍㄎㄏㄐㄑㄒㄓㄔㄕㄖㄗㄘㄙㄧㄨㄩㄚㄛㄜㄝㄞㄟㄠㄡㄢㄣㄤㄥㄦ"))
TONE = {" ":"ˉ","6":"ˊ","3":"ˇ","4":"ˋ","7":"˙"}
PUNCT = {"<":"，",">":"。"}
SYL = re.compile("[ㄅ-ㄙ]?[ㄧㄨㄩ]?[ㄚ-ㄦ]?")
def split(chunk):
    parts = [m for m in SYL.findall(chunk) if m]
    return parts or [chunk]
def decode(s):
    s = s.lower(); out = []; cur = ""
    def flush(tone):
        nonlocal cur
        parts = split(cur)
        out.extend(p + "ˉ?" for p in parts[:-1])  # 黏音：前段多半是漏按空白的一聲
        out.append(parts[-1] + tone); cur = ""
    for ch in s:
        if ch in TONE:
            if cur: flush(TONE[ch])
            elif ch == " ": out.append("/")
        elif ch in KEY: cur += KEY[ch]
        else:
            if cur: flush("?")
            out.append(PUNCT.get(ch, ch))
    if cur: flush("?")
    return " ".join(out)
if __name__ == "__main__":
    for line in sys.argv[1:] or [sys.stdin.read().rstrip("\n")]:
        print(decode(line))
