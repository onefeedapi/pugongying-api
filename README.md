# 小红书蒲公英达人筛选与报价对比 · RedNote creator discovery and rate comparison

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

### [两位小红书达人的报价怎么比较？](https://onefeedapi.com/zh/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

样例 03 报价 950 元，阅读中位数 4000，折合每千次阅读 237.5 元。样例 01 同口径为 300 元。先核对是否都是视频授权，再比较这 62.5 元的差额。

### [How do I compare two RedNote video quotes?](https://onefeedapi.com/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

Sample 03 quotes CNY 950 for video. At 4,000 median reads that is CNY 237.50 per thousand, versus 300 for sample 01. Compare usage rights before treating the 62.50 gap as savings.

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_zh&capability=xiaohongshu.pgy.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_en&capability=xiaohongshu.pgy.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_en)

<!-- task-install -->

## 一篇爆款把均值拉高了多少？ · Quantify the effect of a viral post

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/pgy-case-median)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

仅用同类笔记阅读量 100、120、980。算均值、中位数和去掉最高值后的均值，标注样本量。

For three comparable notes with 100, 120 and 980 reads, the mean is 400 and the median is 120. Removing the top note leaves a mean of 110. Keep the sample size visible.

<details>
<summary>其他任务 · Choose one command</summary>

[小红书蒲公英成本趋势 · pgy-cost-trend](https://github.com/onefeedapi/skills/tree/main/pgy-cost-trend)

`npx skills add onefeedapi/skills --skill pgy-cost-trend`

[蒲公英相似达人候选清单 · pgy-creator-alternatives](https://github.com/onefeedapi/skills/tree/main/pgy-creator-alternatives)

`npx skills add onefeedapi/skills --skill pgy-creator-alternatives`

[小红书蒲公英搜索趋势与笔记供给 · pgy-demand-trend](https://github.com/onefeedapi/skills/tree/main/pgy-demand-trend)

`npx skills add onefeedapi/skills --skill pgy-demand-trend`

[小红书蒲公英涨粉趋势复盘 · pgy-follower-growth](https://github.com/onefeedapi/skills/tree/main/pgy-follower-growth)

`npx skills add onefeedapi/skills --skill pgy-follower-growth`

[蒲公英前后序搜索词分析 · pgy-search-journey](https://github.com/onefeedapi/skills/tree/main/pgy-search-journey)

`npx skills add onefeedapi/skills --skill pgy-search-journey`

</details>

<!-- /task-install -->

## [按视频报价和阅读中位数筛选小红书蒲公英博主](examples/workflow/README.zh-CN.md)

[Screen RedNote Pugongying creators by video fee and median reads](examples/workflow/README.md) · [CSV](examples/workflow/expected.csv)

离线示例，无需密钥。Run offline with Python 3.9+.

```sh
python3 examples/workflow/runner.py
```

Compare image and video rates. 分别列出图文和视频报价，仅在两者都有数值时计算差额。报价单位沿用接口，不能当作实际成交金额。

[中文接口说明](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api) · [API reference](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api)

## 本地运行 · Offline demo

Python 3.9+ · No key or installation required. All demo records are synthetic.

```sh
git clone https://github.com/onefeedapi/pugongying-api.git
cd pugongying-api
python3 report.py
python3 -m unittest
```

<details><summary>示例输出 · Sample output</summary>

```json
{
  "source": "demo",
  "items_received": 2,
  "report": [
    {
      "creator": "01",
      "image": 400,
      "video": 600,
      "video_minus_image": "200"
    },
    {
      "creator": "02",
      "image": null,
      "video": 900,
      "video_minus_image": null
    }
  ],
  "has_more": false,
  "billing": null
}
```
</details>

Use `python3 report.py --input private/page.json` to analyze a saved OneFeedAPI page locally. Keep customer data outside version control. Missing values remain unknown.

## 实时查询 · One paid page

`GET /v1/xiaohongshu/pgy/creators/search` · `xiaohongshu.pgy.creators.search`

```json
{
  "query": "家居",
  "sort": "lowest_rate"
}
```

Install the [Python SDK](https://github.com/onefeedapi/onefeedapi-python) and set ONEFEED_API_KEY in your local secret manager. Check [current pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api) first. Replace the example input with a public search term.

```sh
python3 -m pip install onefeedapi
python3 report.py --live "家居" --max-price 0.04
```

仅显式使用 `--live` 才发起查询。每次运行只取一页，不会自动翻页或重试。上限单位为美元。失败请求不扣费，成功返回空列表可能计费，请核对回执。单页样本不能代表全平台。

Each live run creates a new request. Successful empty pages may use credits. Failed requests are free. Check the receipt before running again. Never share credentials or raw customer records in issues.

**[蒲公英图文与视频报价](https://onefeedapi.com/zh/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=field_note)**

若图文有报价、视频为空，表格里把差额留空。缺一项时无法判断视频合作贵多少。

Compare like formats across creators before computing a video premium.

## [蒲公英成本趋势](https://onefeedapi.com/zh/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=pgy-cost-trend) · [Pugongying cost trend](https://onefeedapi.com/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=pgy-cost-trend)

示例 · 同一达人同类合作，两个完整周的单次成本从 800 元涨到 920 元，涨幅 15%。若上期为零，标记无可比基数。

Example · For comparable weekly unit costs of 800 and 920, report a 15% increase. Leave the percentage undefined when the baseline is zero.

[查看技能 · Review skill](https://github.com/onefeedapi/skills/tree/main/pgy-cost-trend/SKILL.md)

`npx skills add onefeedapi/skills --skill pgy-cost-trend`
