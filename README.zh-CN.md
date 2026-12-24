# 小红书蒲公英达人筛选与报价对比

[English](README.en.md) · [OneFeedAPI](README.md)

### [两位小红书达人的报价怎么比较？](https://onefeedapi.com/zh/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

样例 03 报价 950 元，阅读中位数 4000，折合每千次阅读 237.5 元。样例 01 同口径为 300 元。先核对是否都是视频授权，再比较这 62.5 元的差额。

<!-- task-install -->

## 一篇爆款把均值拉高了多少？

[查看技能说明](https://github.com/onefeedapi/skills/tree/main/pgy-case-median)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

仅用同类笔记阅读量 100、120、980。算均值、中位数和去掉最高值后的均值，标注样本量。

<details>
<summary>其他任务，按需选择一条命令</summary>

[小红书蒲公英成本趋势](https://github.com/onefeedapi/skills/tree/main/pgy-cost-trend)

`npx skills add onefeedapi/skills --skill pgy-cost-trend`

[蒲公英相似达人候选清单](https://github.com/onefeedapi/skills/tree/main/pgy-creator-alternatives)

`npx skills add onefeedapi/skills --skill pgy-creator-alternatives`

[小红书蒲公英搜索趋势与笔记供给](https://github.com/onefeedapi/skills/tree/main/pgy-demand-trend)

`npx skills add onefeedapi/skills --skill pgy-demand-trend`

[小红书蒲公英涨粉趋势复盘](https://github.com/onefeedapi/skills/tree/main/pgy-follower-growth)

`npx skills add onefeedapi/skills --skill pgy-follower-growth`

[蒲公英前后序搜索词分析](https://github.com/onefeedapi/skills/tree/main/pgy-search-journey)

`npx skills add onefeedapi/skills --skill pgy-search-journey`

</details>

<!-- /task-install -->

## [按视频报价和阅读中位数筛选小红书蒲公英博主](examples/workflow/README.zh-CN.md)

咖啡品牌需要视频笔记时，图文报价容易让预算看起来偏低。程序固定使用视频类型。填写关键词 `query`、视频报价上限 `rate_max`（元）和阅读中位数下限 `median_reads_min`。博主 02 的图文报价只有 300 元，但视频报价为 2600 元，超过示例的 2000 元上限。

```sh
python3 examples/workflow/runner.py
```

同一位博主的图文和视频报价要在相同口径下比较。样例 01 的两项报价为 400 和 600，差额 200。任一项缺失就留空。该查询不能证明历史价格或实际成交价。

## 示例与结果核对

在仓库根目录运行。
```sh
python3 report.py
```
以下是 [样例输入](sample.json) 中的第一条记录。
```json
{
  "id": "01",
  "ext": {
    "image_rate": 400,
    "video_rate": 600
  }
}
```
脚本计算结果节选
```json
{
  "creator": "01",
  "image": 400,
  "video": 600,
  "video_minus_image": "200"
}
```

## 相关接口与参数

- [小红书蒲公英博主搜索](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=guide_zh&capability=xiaohongshu.pgy.creators.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=guide_zh)
