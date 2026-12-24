# 小红书蒲公英达人筛选与报价对比 · RedNote creator discovery and rate comparison

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

### [两位小红书达人的报价怎么比较？](https://onefeedapi.com/zh/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

样例 03 报价 950 元，阅读中位数 4000，折合每千次阅读 237.5 元。样例 01 同口径为 300 元。先核对是否都是视频授权，再比较这 62.5 元的差额。

### [How do I compare two RedNote video quotes?](https://onefeedapi.com/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

Sample 03 quotes CNY 950 for video. At 4,000 median reads that is CNY 237.50 per thousand, versus 300 for sample 01. Compare usage rights before treating the 62.50 gap as savings.

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_zh&capability=xiaohongshu.pgy.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_en&capability=xiaohongshu.pgy.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=readme_en)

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
