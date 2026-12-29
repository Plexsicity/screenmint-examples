"""Preview Screenmint REST requests and count fresh renders. No network or API key."""
import argparse
import json
import re

# Monthly public limits for the example dimensions. Check /pricing before ordering.
PLANS = (("Free", 0, 100, 5, False),
         ("Starter", 10, 2000, 30, True),
         ("Pro", 50, 20000, 60, True))
PAGE = "https://screenmint.dev/examples/fold-press/catalog.html"
API = "https://api.screenmint.dev/v1/"
CARD = {
    "title": "The print catalogue", "description": "A selection of limited edition prints",
    "site_name": "Fold Press", "bg_color": "#172521", "text_color": "#ffffff",
    "accent_color": "#cfed87",
}


def quantity(text):
    if not re.fullmatch(r"[0-9]{1,7}", text) or int(text) > 1_000_000:
        raise argparse.ArgumentTypeError("Use a whole number from 0 to 1000000.")
    return int(text)


def group(text):
    match = re.fullmatch(r"([0-9]{1,7})x([0-9]{1,2})", text)
    if match:
        count, seconds = quantity(match[1]), int(match[2])
        if count and 1 <= seconds <= 60:
            return count, seconds
    raise argparse.ArgumentTypeError("Use COUNTxSECONDS, e.g. 25x12, with 1 to 60 seconds per clip.")


def plan(args=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--demo", action="store_true", help="one of each format, with a 5s MP4")
    for flag in ("screenshots", "pdfs", "cards"):
        parser.add_argument("--" + flag, type=quantity, metavar="N", default=0,
                            help="number of fresh " + flag + " per month")
    for flag, note in [("video", "standard up to 30s, smooth above 30s"), ("smooth", "always smooth")]:
        parser.add_argument("--" + flag, type=group, action="append", default=[],
                            metavar="COUNTxSECONDS", help=note + " (repeatable)")
    a = parser.parse_args(args)
    if a.demo:
        if any((a.screenshots, a.pdfs, a.cards, a.video, a.smooth)):
            parser.error("Use --demo alone, or specify your own quantities.")
        a.screenshots = a.pdfs = a.cards = 1
        a.video = [(1, 5)]

    items = []

    def add(kind, amount, unit, path, body):
        if amount:
            items.append({"format": kind, "count": amount, "creditsEach": unit,
                          "credits": amount * unit, "method": "POST", "url": API + path,
                          "exampleBody": body})

    add("screenshot", a.screenshots, 1, "screenshot",
        {"url": PAGE, "width": 1280, "height": 720, "format": "jpeg"})
    add("pdf", a.pdfs, 1, "screenshot", {"url": PAGE, "format": "pdf"})
    add("card", a.cards, 1, "og", CARD.copy())

    longest = 0
    needs_smooth = False
    for clips, requested in ((a.video, False), (a.smooth, True)):
        for count, seconds in clips:
            smooth = requested or seconds > 30
            longest = max(longest, seconds)
            needs_smooth |= smooth
            width, height = (1920, 1080) if smooth else (1280, 720)
            body = {"url": PAGE, "width": width, "height": height, "format": "mp4",
                    "seconds": seconds, "scroll": True}
            if smooth:
                body["async"] = True
            add("smooth" if smooth else "video", count, (seconds + 1) // 2, "video", body)

    if not items:
        parser.error("Use --demo or include at least one output.")
    total = sum(row["credits"] for row in items)
    fit = None
    for name, price, limit, duration, supports_smooth in PLANS:
        if total <= limit and longest <= duration and (not needs_smooth or supports_smooth):
            fit = {"name": name, "monthlyUsd": price, "creditsLeft": limit - total}
            break
    return {
        "executed": False, "freshCredits": total, "lowestMonthlyPlan": fit,
        "limitsAsOf": "2026-12-29", "checkLimits": "https://screenmint.dev/pricing",
        "assumption": "One month of fresh renders at the example sizes. Cache hits cost zero.",
        "requests": items,
    }


if __name__ == "__main__":
    print(json.dumps(plan(), indent=2))
