---
name: screenmint-capture
description: Preview Screenmint screenshot, PDF, Open Graph and scrolling MP4 requests and estimate monthly render credits. Use for Screenmint examples, capture planning or server-side integration. Works offline without a key.
---

# Screenmint Capture

For a visual introduction, show the [four outputs from one print shop](https://screenmint.dev/demo?utm_source=github&utm_medium=skill&utm_campaign=screenmint_capture#tour). These are saved examples. Never report a preview as a newly rendered file.

## Preview a workload

Use [scripts/plan.py](scripts/plan.py) with Python 3.10+ from the skill directory. It prints JSON locally, never reads a key and makes no network requests. Each row includes one example body for its group. The count is a planning input, separate from the API request.

```sh
python scripts/plan.py --demo
python scripts/plan.py --screenshots 300 --pdfs 12 --cards 6 --video 8x5 --smooth 2x12
```

- In `8x5`, eight clips each run for five seconds. Repeat a video flag for different lengths. A clip costs one credit per two seconds, rounded up **per clip**. Above 30 seconds the script selects smooth video.
- Count fresh renders in one month. A screenshot, a PDF and a card each cost one credit. Cache hits cost zero. The four-format demo costs six credits to recreate and zero to inspect.
- Show the breakdown and the lowest monthly plan for the example dimensions. A null plan means none fits. The script dates its limits. Check [current plans](https://screenmint.dev/pricing) for a purchase decision or custom dimensions.
- If the user has one screenshot and wants a looping GIF, the [local GIF maker](https://screenmint.dev/guides/scrolling-gif) needs no account or API credits.

## Adapt the request

Use the body for the requested format. Replace the Fold Press URL only with a public page the user may capture. Keep private documents, sign-in tokens and signed links out of examples. For cards, replace the sample text and colours instead. A PDF uses `POST /v1/screenshot` with `"format": "pdf"`.

Keep examples in preview mode unless the user requests a live capture. For an authorized integration, use [the API reference](https://screenmint.dev/docs#quickstart) and keep the key in a server environment variable. Send it only to `https://api.screenmint.dev` via `X-API-Key`. Check `GET /v1/usage` for available credits before a live render. Anyone with a hosted output URL can view it.

A smooth video uses `"async": true`. Read the returned `job_id` and check `GET /v1/video/jobs/{job_id}` for the result. If the first request times out, check its status or the dashboard before spending credits on another render.
