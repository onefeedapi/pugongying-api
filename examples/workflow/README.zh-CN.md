# 按视频报价和阅读中位数筛选小红书蒲公英博主

咖啡品牌需要视频笔记时，图文报价容易让预算看起来偏低。程序固定使用视频类型。填写关键词 `query`、视频报价上限 `rate_max`（元）和阅读中位数下限 `median_reads_min`。博主 02 的图文报价只有 300 元，但视频报价为 2600 元，超过示例的 2000 元上限。

两页去重后看 01 与 03。03 的视频报价 950 元，阅读中位数 4000，折算每千次阅读 237.5 元。这个比值用于初筛，不能代表真实投放成本。任一必需指标缺失就跳过。每页上限 $0.04，最多 250 页。

[xiaohongshu/pgy/creators/search](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=pgy-video-rate)

## 先离线跑一次

在仓库根目录执行，Python 3.9 以上，无第三方依赖。首条命令只跑一步，第二条接着跑。

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

对照 [模拟响应](responses.json) 和 [预期 CSV](expected.csv)。全部为虚构样例，不含客户数据。离线模式即使设置了密钥也不联网。

`~/.onefeedapi-examples/pgy-video-rate/demo/results.csv`

## 需要真实数据时

以下操作会产生费用。把 [输入样例](input.json) 复制到个人目录的 `my-input.json`，替换成自己的参数。在环境变量 `ONEFEED_API_KEY` 中设置密钥。

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.08 --run review01
```

同名运行累计按上限分配美元预算，不代表实扣。失败请求不扣费，成功返回空列表可能计费。预算用完后，沿用运行名、输入文件和密钥，提高总预算即可继续。结果和私有进度保存在上面的目录中，子目录名换成运行名。不要分享 state.json。网络中断后用原命令恢复，未确认的请求沿用幂等键，超过 23 小时停止，请先核对账单。 翻页游标通常一小时有效，过期后不会自动从首页重查。
