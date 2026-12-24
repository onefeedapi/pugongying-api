# RedNote creator discovery and rate comparison

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

### [How do I compare two RedNote video quotes?](https://onefeedapi.com/guides/xiaohongshu-pgy-creator-rates/?utm_source=github&utm_medium=readme&utm_campaign=pugongying-api)

Sample 03 quotes CNY 950 for video. At 4,000 median reads that is CNY 237.50 per thousand, versus 300 for sample 01. Compare usage rights before treating the 62.50 gap as savings.

<!-- task-install -->

## Quantify the effect of a viral post

[Review instructions](https://github.com/onefeedapi/skills/tree/main/pgy-case-median)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

For three comparable notes with 100, 120 and 980 reads, the mean is 400 and the median is 120. Removing the top note leaves a mean of 110. Keep the sample size visible.

<details>
<summary>Other tasks — choose one command</summary>

[pgy-cost-trend](https://github.com/onefeedapi/skills/tree/main/pgy-cost-trend)

`npx skills add onefeedapi/skills --skill pgy-cost-trend`

[pgy-creator-alternatives](https://github.com/onefeedapi/skills/tree/main/pgy-creator-alternatives)

`npx skills add onefeedapi/skills --skill pgy-creator-alternatives`

[pgy-demand-trend](https://github.com/onefeedapi/skills/tree/main/pgy-demand-trend)

`npx skills add onefeedapi/skills --skill pgy-demand-trend`

[pgy-follower-growth](https://github.com/onefeedapi/skills/tree/main/pgy-follower-growth)

`npx skills add onefeedapi/skills --skill pgy-follower-growth`

[pgy-search-journey](https://github.com/onefeedapi/skills/tree/main/pgy-search-journey)

`npx skills add onefeedapi/skills --skill pgy-search-journey`

</details>

<!-- /task-install -->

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
