# Screen RedNote Pugongying creators by video fee and median reads

For a coffee video campaign, use `query`, `rate_max` in CNY and `median_reads_min`. The request selects video placements. Creator 02 quotes only 300 for an image post but 2600 for video, above the 2000 video ceiling.

Creator 03 quotes 950 with 4000 median reads. Dividing the quote by reads and multiplying by 1000 gives 237.5 CNY. Use this as a screening ratio, not a measured campaign cost. Missing quotes or reads are excluded. Each page is capped at $0.04. Search is limited to 250 pages.

[xiaohongshu/pgy/creators/search](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=pugongying-api&utm_content=pgy-video-rate)

## Reproduce a stop and restart

Run from the repository root with Python 3.9+ and the standard library. The first command stops after one step. The second resumes it.

```sh
cd examples/workflow
python3 runner.py --steps 1
python3 runner.py
python3 -m unittest -q
```

Compare the [synthetic responses](responses.json) and [expected CSV](expected.csv). No customer data is included. Local mode never sends requests, even if a key is set.

`~/.onefeedapi-examples/pgy-video-rate/demo/results.csv`

## Optional paid use

Copy [input.json](input.json) to `my-input.json` in your home folder. Replace the sample values and supply the key through the environment variable `ONEFEED_API_KEY`.

```sh
python3 runner.py --live --input "$HOME/my-input.json" --budget 0.08 --run review01
```

The budget is a cumulative USD ceiling for this run, not the invoice. Successful empty pages may use credits. Failed requests are free. Increase the total with the same run name, input and key to continue. Replace demo in the output path with your run name. Keep state.json private. Resume after interruption with the identical command. Unconfirmed requests reuse the same idempotency key for up to 23 hours. Reconcile older requests before proceeding. Page cursors typically last one hour. Expiration does not restart a paid scan.
