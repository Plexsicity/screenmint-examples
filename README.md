# Screenmint API examples for Python and Node.js

Take a **website screenshot**, turn a catalogue into a **PDF**, design an **Open Graph image** or record a **scrolling MP4**. Both scripts use the standard library. You can preview every request offline without an account.

[Get a free API key](https://screenmint.dev/register/api?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [API reference](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#quickstart) · [Estimate credits](https://screenmint.dev/pricing?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#credit-planner)

[![1280 × 720 screenshot of the Fold Press print catalogue](samples/catalog.jpg)](https://screenmint.dev/examples/fold-press/catalog.html)

The image above is a real capture of [Fold Press](https://screenmint.dev/examples/fold-press/catalog.html), a fictional print shop. Compare the [two-page A4 PDF](https://screenmint.dev/examples/fold-press/catalog.pdf) with the [12-second video](samples/smooth.mp4) of the same page.

## Preview a request

Clone or download this repository, then open its directory. Choose Python 3.10+ or Node.js 22+.

```sh
git clone https://github.com/Plexsicity/screenmint-examples.git
cd screenmint-examples
```

| Output | Python | Node.js | Credits for a fresh render |
| --- | --- | --- | ---: |
| [1280 × 720 JPEG](samples/catalog.jpg) | `python capture.py screenshot` | `node capture.mjs screenshot` | 1 |
| [HTML to PDF](https://screenmint.dev/examples/fold-press/catalog.pdf) | `python capture.py pdf` | `node capture.mjs pdf` | 1 |
| [1200 × 630 social card](samples/print-card.jpg) | `python capture.py card` | `node capture.mjs card` | 1 |
| [5-second MP4](samples/scroll.mp4) | `python capture.py video` | `node capture.mjs video` | 3 |
| [12-second smooth MP4](samples/smooth.mp4) | `python capture.py smooth` | `node capture.mjs smooth` | 6 |

Each command prints the method, endpoint, request body and credit estimate. The first four examples work on Free. Smooth video requires Starter or Pro. The scripts never change your plan.

## Make a live capture

1. [Sign in and create an API key](https://screenmint.dev/register/api?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples).
2. Set `SCREENMINT_KEY` in your local shell. The scripts read it from the environment. Keep it out of source files, URLs and browser code.
3. Choose one command below. **Adding `--send` makes a real API request.** Each script checks your remaining credits first.

<details>
<summary>Enter a key without saving it in your shell history</summary>

Bash

```bash
read -rs -p "Screenmint key " SCREENMINT_KEY
echo
export SCREENMINT_KEY
```

PowerShell 7.1+

```powershell
$env:SCREENMINT_KEY = Read-Host "Screenmint key" -MaskInput
```

Close the terminal when you're finished, or clear the variable with `unset SCREENMINT_KEY` in Bash or `Remove-Item Env:SCREENMINT_KEY` in PowerShell.

</details>

**Python**

```sh
python capture.py screenshot --send
```

**Node.js**

```sh
node capture.mjs screenshot --send
```

Open the returned `url` and save the output you want to keep. Anyone with the output URL can view it. Use only pages you have permission to capture and share. Keep private documents, account data and access tokens out of your requests.

To capture your own page, change the relevant `url` in [recipes.json](recipes.json). For a social card, edit its title, colours and description. Preview the request again before sending.

## Record a smooth video

The `smooth` example requests a 1920 × 1080 MP4 at 12 seconds. Start it **once**. The response contains a `job_id`. Replace `JOB_ID` below with that value and run the status command when you want an update.

| Step | Python | Node.js |
| --- | --- | --- |
| Submit | `python capture.py smooth --send` | `node capture.mjs smooth --send` |
| Check | `python capture.py status JOB_ID --send` | `node capture.mjs status JOB_ID --send` |

A status check reads the existing job without requesting another render. Wait if the job is queued or processing. When it finishes, the check returns the video URL. If a request times out, check your dashboard before submitting again.

## Plan a recurring job

- **Directory thumbnails** — [Batch up to 50 pages per request](https://screenmint.dev/tools/batch-screenshots?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Updating 300 listings once takes six batches and up to 300 credits.
- **Studio reels** — [Watch a portfolio example](https://screenmint.dev/website-video/?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Producing 25 smooth 12-second clips takes up to 150 credits.
- **Monthly plans** — [Free includes 100 credits](https://screenmint.dev/pricing?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Starter includes 2,000 credits for US$10 per month. Cache hits use zero credits. The examples check for the full fresh-render cost before sending.

[Errors and rate limits](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#errors) · [API status](https://screenmint.dev/status) · [OpenAPI](https://screenmint.dev/openapi.json) · [Postman](https://screenmint.dev/website-video/screenmint.postman_collection.json) · [MCP planner](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#capture-planner)
