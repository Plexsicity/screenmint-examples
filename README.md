# Capture a website with Screenmint

**One print shop, four formats.** Record a five-second website video, capture the first screen, print an A4 catalogue and generate a social preview from the shop’s title and colours. This demo uses Fold Press, a fictional print shop.

[![Screenmint tour showing the Fold Press video, screenshot, two-page PDF and social preview](samples/screenmint.gif)](https://screenmint.dev/demo?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#tour)

[**Open the interactive demo**](https://screenmint.dev/demo?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [Explore the notebook](showcase.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/Plexsicity/screenmint-examples/blob/main/showcase.ipynb)

The tour is edited from real samples. Click a filename below to see the original. Each row shows a separate API call. The notebook reads saved files and previews the requests without an API key.

| What you need | See the result | Use it for |
| --- | --- | --- |
| A quick tour | [Scrolling MP4](samples/scroll.mp4) | A five-second portfolio clip |
| An image for a listing | [1280 × 720 JPEG](samples/catalog.jpg) | A consistent thumbnail |
| A printable version | [Two-page PDF](samples/catalog.pdf) | A client handout using the site’s print styles |
| A link preview | [1200 × 630 social card](samples/print-card.jpg) | An Open Graph image made from your text and colours |

**Share a specific example** · [Video](https://screenmint.dev/demo/video?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [Screenshot](https://screenmint.dev/demo/screenshot?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [PDF](https://screenmint.dev/demo/pdf?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [Social card](https://screenmint.dev/demo/card?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples)

[**Download the media kit**](https://github.com/Plexsicity/screenmint-examples/releases/download/demo-2026-12/Screenmint-media-kit.zip) (25.8 MB). It includes both videos in landscape and portrait, branded covers, original results and suggested alt text. Unzip it and open `index.html` to preview the files offline.

[Visit the original shop](https://screenmint.dev/examples/fold-press/catalog.html) · [Get a free API key](https://screenmint.dev/register/api?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples) · [Read the API reference](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#quickstart)

## Turn one screenshot into a portfolio GIF

[Watch the 40-second tutorial](https://screenmint.dev/guides/scrolling-gif?utm_source=github&utm_medium=examples&utm_campaign=gif_guide) or [open the free editor](https://screenmint.dev/website-video/scrolling-gif/?utm_source=github&utm_medium=examples&utm_campaign=gif_guide). The editor runs in your browser. It needs no account, API key or credits.

1. Use the Fold Press sample or drop in your own full-page screenshot.
2. Choose **1:1**, leave **Start** at **0%** and move **End** to **60%**. Covering less of the page slows the scroll while keeping the loop at five seconds.
3. Press **Play**, then **Download GIF**.

[Get the finished GIF](https://github.com/Plexsicity/screenmint-examples/releases/download/demo-2026-12/Screenmint-Fold-Press.gif) · Download the captioned tutorial in [landscape](https://github.com/Plexsicity/screenmint-examples/releases/download/demo-2026-12/Screenmint-GIF-guide.mp4) or [portrait](https://github.com/Plexsicity/screenmint-examples/releases/download/demo-2026-12/Screenmint-GIF-guide-vertical.mp4). Both use AI narration over the real editor.

## Preview a request

Clone or download this repository, then open its directory. Choose Python 3.10+ or Node.js 22+. Both scripts use the standard library. Preview commands run offline without an account.

```sh
git clone https://github.com/Plexsicity/screenmint-examples.git
cd screenmint-examples
```

| Output | Python | Node.js | Credits for a fresh render |
| --- | --- | --- | ---: |
| [1280 × 720 JPEG](samples/catalog.jpg) | `python capture.py screenshot` | `node capture.mjs screenshot` | 1 |
| [HTML to PDF](samples/catalog.pdf) | `python capture.py pdf` | `node capture.mjs pdf` | 1 |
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

## Plan a month of captures offline

The [Screenmint Capture skill](skills/screenmint-capture/SKILL.md) previews the request bodies and estimates the smallest monthly plan for the example sizes. The planner uses Python 3.10+ with no dependencies, network calls or API key.

```sh
python skills/screenmint-capture/scripts/plan.py --demo
python skills/screenmint-capture/scripts/plan.py --screenshots 300 --pdfs 12 --cards 6 --video 8x5 --smooth 2x12
```

The first command previews the four gallery outputs. The second budgets **354 fresh credits** for 300 screenshots, 12 PDFs, six cards, eight five-second MP4s and two smooth 12-second MP4s. Video credits round up separately for each clip. [Check the current limits](https://screenmint.dev/pricing?utm_source=github&utm_medium=skill&utm_campaign=screenmint_capture) before ordering.

To use it with a compatible coding assistant, [review the script](skills/screenmint-capture/scripts/plan.py) and install the skill in a project with the [Skills CLI](https://skills.sh/docs/cli).

```sh
npx skills add Plexsicity/screenmint-examples --skill screenmint-capture --project
```

Try asking “What does it cost to capture 30 pages as screenshots and five-second videos every month? Show the requests without sending them.” For an online estimate, [connect the read-only MCP planner](https://screenmint.dev/docs?utm_source=github&utm_medium=skill&utm_campaign=screenmint_capture#capture-planner).

## Plan a recurring job

- **Directory thumbnails** — [Batch up to 50 pages per request](https://screenmint.dev/tools/batch-screenshots?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Updating 300 listings once takes six batches and up to 300 credits.
- **Studio reels** — [Watch a portfolio example](https://screenmint.dev/website-video/?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Producing 25 smooth 12-second clips takes up to 150 credits.
- **Monthly plans** — [Free includes 100 credits](https://screenmint.dev/pricing?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples). Starter includes 2,000 credits for US$10 per month. Cache hits use zero credits. The examples check for the full fresh-render cost before sending.

[Errors and rate limits](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#errors) · [API status](https://screenmint.dev/status) · [OpenAPI](https://screenmint.dev/openapi.json) · [Postman](https://screenmint.dev/website-video/screenmint.postman_collection.json) · [MCP planner](https://screenmint.dev/docs?utm_source=github&utm_medium=examples&utm_campaign=screenmint_examples#capture-planner)
