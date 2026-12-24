# RedNote creator discovery and rate comparison

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

### [How do I compare two RedNote video quotes?](https://onefeedapi.com/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

Sample 03 quotes CNY 950 for video. At 4,000 median reads that is CNY 237.50 per thousand, versus 300 for sample 01. Compare usage rights before treating the 62.50 gap as savings.

## [Screen RedNote Pugongying creators by video fee and median reads](examples/workflow/README.md)

For a coffee video campaign, use `query`, `rate_max` in CNY and `median_reads_min`. The request selects video placements. Creator 02 quotes only 300 for an image post but 2600 for video, above the 2000 video ceiling.

```sh
python3 examples/workflow/runner.py
```

Compare image and video rates for the same creator. The example quotes 400 and 600, a spread of 200 in the supplied units. Leave the spread blank if either rate is missing. Historical rates and negotiated prices require other evidence.

## Try the example and check the result

Run from the repository root.
```sh
python3 report.py
```
First record from the [input fixture](sample.json).
```json
{
  "id": "01",
  "ext": {
    "image_rate": 400,
    "video_rate": 600
  }
}
```
Computed report excerpt
```json
{
  "creator": "01",
  "image": 400,
  "video": 600,
  "video_minus_image": "200"
}
```

## Endpoint reference

- [Xiaohongshu PGY creator search](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=guide_en&capability=xiaohongshu.pgy.creators.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=guide_en)
