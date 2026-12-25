# 重新生成数据

需要 Python 3.10+（`pandas`、`pyarrow`、`numpy`、`pyreadr`、`fonttools`、`brotli`）。网页本身没有任何外部依赖。

外部数据先克隆到别处：

```
git clone --depth 1 https://github.com/prashgarg/CausalClaimsInEconomics <甲>
git clone --depth 1 https://github.com/corybrunson/econpanel <乙>
```

| 要改什么 | 按次序跑 |
|---|---|
| 思想、连线、诺奖、论战、时代（`data/cities/` 等文本） | `parse.py`、`pack.py` |
| 城墙（`data/qiang.txt`、`data/dingli.txt`） | `parse.py`、`qiang.py` |
| 行情的股票和词（`data/gupiao.txt`） | 推到 main，GitHub Actions 会自动取 NBER 元数据并写回 `data/nber.json`；再跑 `pack.py` |
| 因果的变量（`data/bianliang.txt`） | `corpus.py <甲>`、`yinguo.py`、`pack.py` |
| 共识的题目（`data/gongshi.txt`、`data/gongshi-ming.txt`） | `gongshi.py <乙>`、`pack.py` |
| 读图 | `dutu.py <甲>`、`pack.py`；正文写在 `dutu.html` 里，数变了要手工改 |
| 用了新的汉字 | `fonts.py <放字体的目录>` |
| 最后 | `zip.py` |

## 思想的格式（data/cities/*.txt）

`代号|名称|年份|人物或出处|流派|种类|承|驳|贸易|说明|词`

- 流派：古、典、马、新、凯、芝、制、论、证，见 `data/schools.txt`
- 种类：理 理论，模 模型与定理，律 经验事实，法 方法，策 政策与制度，争 难题与争论
- 承、驳：别的思想的代号，逗号隔开，只能指向年份不晚于自己的，`parse.py` 会检查
- 贸易：和哪些学科有来往，如 `数,心` 是进口，前面加 `>` 是出口
- 词：在论文题目和摘要里找的英文词，用 `/` 隔开

`nber.py` 只在 Actions 里跑，只留下统计数和少量题目，不保存摘要。
