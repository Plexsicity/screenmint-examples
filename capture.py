"""Python 3.10+. Preview any recipe without a key. Only --send makes a request."""

import http.client
import json
import os
from pathlib import Path
import re
import sys

HOST = "api.screenmint.dev"
API = f"https://{HOST}/v1/"
RECIPES = json.loads(Path(__file__).with_name("recipes.json").read_text(encoding="utf-8"))
PATHS = {"screenshot": "screenshot", "pdf": "screenshot", "card": "og",
         "video": "video", "smooth": "video"}
JOB_ID = re.compile(r"[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}", re.I)


def request(path, body=None):
    key = os.environ.get("SCREENMINT_KEY", "")
    if not re.fullmatch(r"[!-~]+", key):
        raise ValueError("Set SCREENMINT_KEY in your environment first.")
    # HTTPSConnection does not follow redirects. Only this host receives the key.
    conn = http.client.HTTPSConnection(HOST, timeout=90)
    try:
        payload = json.dumps(body).encode() if body is not None else None
        conn.request("POST" if payload else "GET", "/v1/" + path, body=payload,
                     headers={"X-API-Key": key, "Content-Type": "application/json"})
        response = conn.getresponse()
        if not 200 <= response.status < 300:
            raise ValueError(f"HTTP {response.status}. See https://screenmint.dev/docs#errors")
        data = json.load(response)
        if not isinstance(data, dict):
            raise ValueError("Invalid API response. Check the dashboard.")
        return data
    except (OSError, http.client.HTTPException, json.JSONDecodeError, UnicodeError):
        raise ValueError("Check the dashboard before retrying a capture.") from None
    finally:
        conn.close()


def result(data):
    status = data.get("status")
    if status == "failed":
        raise ValueError("Video job failed. Check the dashboard.")
    url = data.get("url")
    if isinstance(url, str) and re.fullmatch(r"https://\S+", url):
        return {"url": url}
    job = data.get("job_id")
    if isinstance(job, str) and JOB_ID.fullmatch(job) and status in ("queued", "processing"):
        return {"status": status, "job_id": job}
    raise ValueError("Unexpected result. Check the dashboard before retrying.")


def run(args, send=request):
    live = args[-1:] == ["--send"]
    params = args[:-1] if live else args
    if len(params) == 2 and params[0] == "status" and JOB_ID.fullmatch(params[1]):
        path = "video/jobs/" + params[1]
        return result(send(path)) if live else {"method": "GET", "url": API + path}
    if len(params) != 1 or params[0] not in PATHS:
        raise ValueError("Use python capture.py screenshot|pdf|card|video|smooth|status JOB_ID [--send]")

    name = params[0]
    path = PATHS[name]
    body = RECIPES.get(name)
    if not isinstance(body, dict):
        raise ValueError("Invalid recipe.")
    video = path == "video"
    seconds = body.get("seconds")
    if video and (type(seconds) is not int or not 1 <= seconds <= 60):
        raise ValueError("Set seconds to a whole number from 1 to 60.")
    credits = (seconds + 1) // 2 if video else 1
    if not live:
        return {"method": "POST", "url": API + path, "body": body, "credits": credits}

    usage = send("usage")
    limit, used = usage.get("renders_limit"), usage.get("renders_used")
    if any(type(n) is not int or n < 0 for n in (limit, used)) or limit - used < credits:
        raise ValueError("Cannot confirm enough credits. Check your usage.")
    if video and body.get("async") and str(usage.get("plan")).lower() not in ("starter", "pro"):
        raise ValueError("Smooth capture needs Starter or Pro. Try the video recipe on Free.")
    return result(send(path, body))


if __name__ == "__main__":
    try:
        print(json.dumps(run(sys.argv[1:]), indent=2))
    except ValueError as exc:
        sys.exit(str(exc))
