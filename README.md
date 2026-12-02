# zhuyin-unscramble：輸入法亂碼還原 Claude Skill

忘了切換輸入法，打出 `su3cl3` 這種亂碼時，讓 Claude（或其他讀得懂 SKILL.md 的 agent）自己把它還原成中文，不用再回頭問「你打的是什麼？」。

| 你打的 | 還原 |
|---|---|
| `su3cl3` | 你好 |
| `rupwu0 cl3bk4` | 今天好熱（「今」後面漏了空白也解得開） |
| `hello claude, fu/3ru2k7<` | hello claude, 請記得， |

## 怎麼運作

分三層，平常只讀第一層：

1. **SKILL.md：注音（大千鍵位）**。台灣大多數人用注音，所以先判斷是不是注音，解得通就到此為止。
2. **references/detect-other.md**：注音解不通時，才判斷是倉頡、速成、嘸蝦米還是拼音。
3. **對照表**：確定是哪種輸入法之後，才去讀那種輸入法的檔案和碼表。

| 輸入法 | 支援方式 |
|---|---|
| 注音（大千） | 內建鍵位表與腳本，自動拆開黏在一起的音節 |
| 倉頡、速成 | 內建倉頡五代碼表，候選字依字頻排序 |
| 嘸蝦米 | 不附碼表（官方碼表為商業授權），請使用者提供自己的 `.cin` 檔 |
| 漢語拼音 | 不需要碼表，直接讀 |

## 安裝

- **claude.ai**：下載 [`dist/zhuyin-unscramble.skill`](dist/zhuyin-unscramble.skill)，在 Settings → Capabilities → Skills 上傳。
- **Claude Code**：把整個 repo 放到 `~/.claude/skills/zhuyin-unscramble/`。

裝好後開新對話，故意不切換輸入法打一句話試試。

## 檔案

```
SKILL.md                     注音辨認、轉換、組字、回覆方式
references/detect-other.md   注音解不通時判斷是哪種輸入法
references/cangjie.md        倉頡／速成
references/boshiamy.md       嘸蝦米（需自備碼表）
references/cangjie5.tsv      倉頡五代單字碼表（第三方資料）
references/char_rank.txt     字頻排序（第三方資料）
scripts/zhuyin_decode.py     注音鍵位 → 注音
scripts/table_decode.py      形碼 → 候選字（倉頡、速成、任何 .cin）
```

## 建構過程

這支 skill 是在一次對話裡從「我很容易忘記切換輸入法」這句話開始，邊做、邊測、邊修出來的。完整過程整理在 [`docs/skill-building-demo.pdf`](docs/skill-building-demo.pdf)。

## 授權

本 repo 的程式碼與文件採 [Apache-2.0](LICENSE)。`references/cangjie5.tsv` 與 `references/char_rank.txt` 是第三方資料，各自保留原授權，見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
