# 经济学疆域图

学科是国，思想是城。从《管子》到 2026 年，521 个经济思想画成一张会涨会落的地图，线条全部像钞票一样由程序刻出来。

**在线看：<https://wanglu2016.github.io/jingjixue-jiangyu/>**　　[从图上读出的九件事](https://wanglu2016.github.io/jingjixue-jiangyu/dutu.html)

![疆域：二十三国，521 座城](assets/preview.jpg)

## 六个页面

| 页面 | 看什么 |
|---|---|
| [疆域](https://wanglu2016.github.io/jingjixue-jiangyu/) | 二十三国、521 座城、1,109 条承与驳。拖动时间轴，看它从几座孤城长成大陆。可以切换“流量”（现在还有多少人接着做）和“存量”（一共有多少人做过），看三十年来的涨落、和别的学科的进出口、诺贝尔奖。十二场论战可以一步一步走。 |
| [行情](https://wanglu2016.github.io/jingjixue-jiangyu/hangqing.html) | 把 140 个题目当股票看。“股价”是每千篇工作论文里有几篇提到它，1980 年到 2026 年 12 月，红涨绿跌，有新股，也有退市边缘。 |
| [城墙](https://wanglu2016.github.io/jingjixue-jiangyu/chengqiang.html) | 经济学最漂亮的二十条定理住在一座城里，城墙是十二条假设。推倒一堵，城里塌几条，城外长出一片新地。每堵墙配一个能动手的小模型，在浏览器里现算。 |
| [因果](https://wanglu2016.github.io/jingjixue-jiangyu/yinguo.html) | 四万篇论文说了什么导致什么：96 个变量，2,477 对因果。点一个看它的前因后果，也可以找一条路，从“气温”走到“选举”。 |
| [共识](https://wanglu2016.github.io/jingjixue-jiangyu/gongshi.html) | 98 道题，几十位顶尖经济学家的投票。也可以自己答十题，看你和他们差多远。 |
| [读图](https://wanglu2016.github.io/jingjixue-jiangyu/dutu.html) | 从数据里算出来的九件事。 |

![行情](assets/preview-hangqing.jpg)

![城墙：推倒七堵以后](assets/preview-chengqiang.jpg)

![因果：教育](assets/preview-yinguo.jpg)

![共识](assets/preview-gongshi.jpg)

## 图上读出的几件事

- 2022 年，每千篇 NBER 工作论文里有 25 篇提到人工智能或机器学习；**2026 年是 100 篇，每十篇就有一篇**。“货币供应量”从 1982 年的 95 篇跌到 1 篇。
- 2007 年，每千篇只有 9 篇提到金融危机，比前两年还少；两年后是 49 篇。
- 靠理论推导的论文，从 1990 年前后的六成降到 2022、2023 年的 28%。
- **越大的问题，证据越软。** 说“医疗保险让人多看病”的论文，65% 用了因果识别方法；说“利率影响通货膨胀”的，只有 4%。
- 1980 到 2023 年，题目里写到丹麦的论文有 46 篇，写到尼日利亚的只有 8 篇。
- 235 道政策题里，去掉说不准的，有 137 题九成以上的经济学家站在同一边。

## 离线使用

下载 [jingjixue-jiangyu-site.zip](https://github.com/wanglu2016/jingjixue-jiangyu/raw/main/download/jingjixue-jiangyu-site.zip)，解压后双击 `index.html`，不用联网。

链接会记住你看到的地方，可以直接发给别人：`index.html#c=lemons`（一座城）、`index.html#y=1936`（一年）、`index.html#w=3`（一场论战）、`hangqing.html#q=关税`（一只股票）、`chengqiang.html#q=xin`（一堵墙）、`yinguo.html#v=教育`（一个变量）、`gongshi.html#q=170`（一道题）。

数据表：[521 个思想（CSV）](https://github.com/wanglu2016/jingjixue-jiangyu/raw/main/data/cities.csv)。

## 用的时候请当心

- **“疆域”和“城墙”是挑出来的，不是普查。** 思想、说明、连线、归类由 AI（Claude）编写，没有逐条请专家核对，会有错，也一定有偏心。古代年份是约数。面积只能当大势看。
- **“行情”照字面数词。** 词是 AI 配的，会认错；NBER 的作者多在美国，摘要也越写越长。论文提得多，不等于重要，更不等于对。
- **“因果”里三分之二的说法没有归进来**，也没有分正负。论文多不等于是真的。方法由语言模型判断，会有错。
- **“共识”是一小群人的看法**，都在美国最有名的大学，时间是 2011 到 2017 年。
- 小模型是示意，不是预测，也不是投资建议。

发现错误请开 [issue](https://github.com/wanglu2016/jingjixue-jiangyu/issues)，或直接改 `data/cities/` 里的文本。

## 数据来源与许可

| 内容 | 来源 | 许可 |
|---|---|---|
| 思想、连线、说明、译文、小模型 | 本项目 | 文本 CC BY 4.0，代码 MIT |
| 行情 | [NBER 工作论文元数据](https://www.nber.org/research/data/nber-working-papers-and-chapters-metadata)，2026-12-25 取 | 公开元数据；只留下统计数和少量题目 |
| 因果 | [Causal Claims in Economics](https://github.com/prashgarg/CausalClaimsInEconomics)（Garg、Fetzer，[2026](https://arxiv.org/abs/2501.06873)） | 仓库没有写明许可；只收汇总数、题目和短语，注明出处 |
| 检验值 | Brodeur、Cook、Heyes《Methods Matter》，2020，经上一仓库 | 只引用分布 |
| 专家投票 | 芝加哥大学 [IGM / Kent Clark Center](https://kentclarkcenter.org/)，经 [corybrunson/econpanel](https://github.com/corybrunson/econpanel) 整理 | 整理包为 GPL-2；只引用题目和票数，注明出处 |
| 字体 | [站酷小薇体](https://github.com/googlefonts/zcool-xiaowei)、[Bodoni Moda](https://github.com/indestructible-type/Bodoni)、[思源黑体](https://github.com/notofonts/noto-cjk)，按用字裁剪 | SIL OFL 1.1 |

2026 年的诺贝尔奖、关税判决和人工智能就业研究，写入时查过诺贝尔奖官网、新闻和作者公布的更新。

## 面积为什么是准的

地图用加权沃罗诺伊图划分，权重由阻尼牛顿法求解，动画的每一帧都解到收敛。边界的弯曲用一串剪切变换得到，剪切不改变面积。抽查六个年份，画出的份额与数据的差都在百万分之一以内。

## 目录

```
index.html  hangqing.html  chengqiang.html  yinguo.html  gongshi.html  dutu.html
assets/     脚本、样式、数据、字体；engrave.js 是雕版，atlas.js 是排版引擎，moxing.js 是十二个小模型
data/       底本与统计结果；data/cities/ 是 521 个思想，一国一个文件
tools/      生成数据的全部脚本，见 tools/README.md
download/   离线版
```

本地运行：双击 `index.html`，或 `python3 -m http.server` 后打开 <http://localhost:8000>。

同一系列：[人类知识](https://github.com/wanglu2016/zhishi-jiangyu)、[数学](https://github.com/wanglu2016/shuxue-jiangyu)、[哲学](https://github.com/wanglu2016/zhexue-jiangyu)、[历史学](https://github.com/wanglu2016/lishixue-jiangyu)、[医学](https://github.com/wanglu2016/yixue-jiangyu)、[文学](https://github.com/wanglu2016/wenxue-jiangyu)、[佛教](https://github.com/wanglu2016/fojiao-jiangyu)、[A股](https://github.com/wanglu2016/agu-jiangyu)。
