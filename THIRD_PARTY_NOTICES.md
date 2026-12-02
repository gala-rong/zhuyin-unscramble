# 第三方資料

以下檔案不適用本 repo 的 Apache-2.0 授權，各自保留原授權。

| 檔案 | 來源 | 原授權 | 處理方式 |
|---|---|---|---|
| `references/cangjie5.tsv` | [rime/rime-cangjie](https://github.com/rime/rime-cangjie) `cangjie5.base.dict.yaml`（單字碼表《五倉世紀》來自 chinesecj.com，惜緣製作、佛振修訂） | repo 為 LGPL-3.0，檔頭標示 GPL | 只保留單字與一般字根碼，去除 z 開頭碼與 x 單碼 |
| `references/char_rank.txt` | [rime/rime-essay](https://github.com/rime/rime-essay) `essay.txt` | LGPL-3.0 | 將詞頻累加成單字頻率，取前 8000 字排序 |
