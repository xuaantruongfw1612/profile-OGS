import json
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont

# ==========================================
# OGS ACTIVITY CALENDAR ONLY
# Light + Dark
# Player: 2013582
# ==========================================

PLAYER = 2013582
VN = timezone(timedelta(hours=7))
DAYS = 365
BASE = "https://online-go.com"

OUT_DIR = Path("public-stats")
OUT_LIGHT = OUT_DIR / "activity-light.png"
OUT_DARK = OUT_DIR / "activity-dark.png"

# ---------- API ----------

def fetch(url):
    for attempt in range(4):
        try:
            req = Request(
                url,
                headers={
                    "User-Agent": "OGS-Activity-Calendar/1.0",
                    "Accept": "application/json",
                },
            )
            with urlopen(req, timeout=30) as response:
                return json.load(response)

        except (HTTPError, URLError, TimeoutError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (429, 500, 502, 503, 504):
                raise

            if attempt == 3:
                raise

            delay = 5 * (2 ** attempt)

            if isinstance(exc, HTTPError):
                retry_after = exc.headers.get("Retry-After", "")
                if retry_after.isdigit():
                    delay = max(delay, int(retry_after))

            if delay > 60:
                raise

            time.sleep(delay)

# ---------- Parse result / collect games ----------

def player_id(value):
    if isinstance(value, dict):
        value = value.get("id")
    return str(value)

def collect(now):
    start = now.date() - timedelta(days=DAYS - 1)

    query = urlencode({
        "source": "play",
        "ended__isnull": "false",
        "annulled": "false",
        "ordering": "-ended",
        "page_size": 100,
    })

    url = f"{BASE}/api/v1/players/{PLAYER}/games/?{query}"

    seen = set()
    visited = set()
    rows = []
    previous = None

    for _ in range(200):
        if url in visited:
            raise RuntimeError("Repeated pagination URL")
        visited.add(url)

        data = fetch(url)

        if not isinstance(data.get("results"), list) or "next" not in data:
            raise RuntimeError("Unexpected API response")

        older = False

        for game in data["results"]:
            ended_raw = game.get("ended")
            if not ended_raw:
                continue

            ended = datetime.fromisoformat(
                ended_raw.replace("Z", "+00:00")
            ).astimezone(VN)

            if previous is not None and ended > previous:
                raise RuntimeError("API games are not sorted by end time")
            previous = ended

            if ended.date() < start:
                older = True
                continue

            if ended > now:
                continue

            gid = game.get("id")
            if gid in seen:
                continue
            seen.add(gid)

            outcome = str(game.get("outcome") or "").lower().strip()

            if game.get("annulled") or outcome.startswith(("cancel", "annul", "abort")):
                continue

            rows.append(ended)

        if older or not data["next"]:
            return rows

        nxt = urlsplit(urljoin(url, data["next"]))
        if nxt.hostname != "online-go.com" or nxt.scheme not in ("http", "https"):
            raise RuntimeError("Unexpected API pagination host")

        url = urlunsplit(("https", "online-go.com", nxt.path, nxt.query, ""))
        time.sleep(1)

    raise RuntimeError("Pagination limit reached")

# ---------- Font ----------

def font(size, bold=False):
    try:
        return ImageFont.truetype(
            "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
            size
        )
    except OSError:
        return ImageFont.load_default()

# ---------- Draw ----------

def render_calendar(rows, now, out_path, mode="dark"):
    counts = Counter(dt.date() for dt in rows)

    if mode == "dark":
        bg = "#111827"
        panel = "#172131"
        panel_border = "#243143"
        text_main = "#e7eef7"
        text_muted = "#9fb0c4"
        legend_empty = "#223247"
        levels = ["#223247", "#0e6548", "#168c61", "#35b978", "#8ef0b1"]
    else:
        bg = "#f4f7fb"
        panel = "#ffffff"
        panel_border = "#dbe4ef"
        text_main = "#1f2f43"
        text_muted = "#66788f"
        legend_empty = "#e7eef6"
        levels = ["#e7eef6", "#bfe8d2", "#7bd5a5", "#38b979", "#15935d"]

    # layout
    image = Image.new("RGB", (1100, 250), bg)
    d = ImageDraw.Draw(image)

    # panel
    d.rounded_rectangle((18, 18, 1082, 232), radius=18, fill=panel, outline=panel_border, width=1)

    start = now.date() - timedelta(days=DAYS - 1)
    first = start - timedelta(days=start.weekday())

    x0 = 92
    y0 = 62
    step = 18
    cell = 14

    # weekday labels
    weekday_rows = [(0, "Mon"), (2, "Wed"), (4, "Fri"), (6, "Sun")]
    for row, label in weekday_rows:
        d.text((32, y0 + row * step - 1), label, font=font(12), fill=text_muted)

    # month labels
    last_label_col = -99
    for i in range(DAYS):
        day = start + timedelta(days=i)
        col, row = divmod((day - first).days, 7)
        x = x0 + col * step
        y = y0 + row * step

        if (day.day == 1 or i == 0) and (col - last_label_col >= 3):
            d.text((x, 36), day.strftime("%b"), font=font(12), fill=text_muted)
            last_label_col = col

        n = counts[day]
        level = 0 if n == 0 else 1 if n == 1 else 2 if n <= 3 else 3 if n <= 6 else 4

        d.rounded_rectangle(
            (x, y, x + cell, y + cell),
            radius=3,
            fill=levels[level]
        )

    # footer note
    d.text(
        (32, 206),
        f"Cập nhật: {now:%Y-%m-%d %H:%M} UTC+7",
        font=font(12),
        fill=text_muted
    )

    # legend
    legend_items = [
        ("0", levels[0]),
        ("1", levels[1]),
        ("2-3", levels[2]),
        ("4-6", levels[3]),
        ("7+", levels[4]),
    ]

    lx = 835
    ly = 203
    d.text((735, 206), "Ít", font=font(12), fill=text_muted)

    for label, color in legend_items:
        d.rounded_rectangle((lx, ly, lx + 14, ly + 14), radius=3, fill=color)
        d.text((lx + 20, ly - 1), label, font=font(12), fill=text_muted)
        lx += 54

    d.text((1050, 206), "Nhiều", font=font(12), fill=text_muted, anchor="ra")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, optimize=True)

def main():
    now = datetime.now(VN)
    rows = collect(now)

    render_calendar(rows, now, OUT_LIGHT, mode="light")
    render_calendar(rows, now, OUT_DARK, mode="dark")

    print(f"Generated {OUT_LIGHT}")
    print(f"Generated {OUT_DARK}")
    print(f"Counted finished games: {len(rows)}")

if __name__ == "__main__":
    main()