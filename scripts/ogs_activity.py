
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
# OGS GO JOURNEY V5.3
# ==========================================

PLAYER = 2013582
VN = timezone(timedelta(hours=7))
DAYS = 365
BASE = 'https://online-go.com'
OUT = Path('public-stats/activity.png')

COLORS = [
    '#25364a',
    '#0e6548',
    '#168c61',
    '#36c78c',
    '#9af4bd'
]


# 01. API OGS

def fetch(url):
    for attempt in range(4):
        try:
            req = Request(url, headers={
                'User-Agent': 'OGS-Go-Journey/1.0 (daily public profile statistics)',
                'Accept': 'application/json',
            })

            with urlopen(req, timeout=30) as response:
                return json.load(response)

        except (HTTPError, URLError, TimeoutError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (
                429, 500, 502, 503, 504
            ):
                raise

            if attempt == 3:
                raise

            delay = 5 * 2 ** attempt

            if isinstance(exc, HTTPError):
                retry = exc.headers.get('Retry-After', '')

                if retry.isdigit():
                    delay = max(delay, int(retry))

            if delay > 60:
                raise

            time.sleep(delay)


# 02. XAC DINH THANG THUA

def player_id(value):
    if isinstance(value, dict):
        value = value.get('id')

    return str(value)


def result(game):
    players = game.get('players') or {}

    black = player_id(players.get('black'))

    if black == 'None':
        black = player_id(game.get('black'))

    white = player_id(players.get('white'))

    if white == 'None':
        white = player_id(game.get('white'))

    if (black == str(PLAYER)) == (white == str(PLAYER)):
        return '?'

    b = game.get('black_lost')
    w = game.get('white_lost')

    if b is True and w is False:
        return 'W' if white == str(PLAYER) else 'L'

    if w is True and b is False:
        return 'W' if black == str(PLAYER) else 'L'

    outcome = str(game.get('outcome', '')).strip().lower()

    if outcome in (
        '0', '0.0', 'draw', 'tie', 'jigo'
    ) and b is not True and w is not True:
        return 'D'

    if b is not True and w is not True:
        if outcome.startswith('b+'):
            return 'W' if black == str(PLAYER) else 'L'

        if outcome.startswith('w+'):
            return 'W' if white == str(PLAYER) else 'L'

    return '?'


# 03. LAY LICH SU THI DAU

def collect(now):
    start = now.date() - timedelta(days=DAYS - 1)

    query = urlencode({
        'source': 'play',
        'ended__isnull': 'false',
        'annulled': 'false',
        'ordering': '-ended',
        'page_size': 100
    })

    url = f'{BASE}/api/v1/players/{PLAYER}/games/?{query}'

    seen = set()
    visited = set()
    rows = []
    previous = None

    for _ in range(200):

        if url in visited:
            raise RuntimeError('Repeated pagination URL')

        visited.add(url)

        data = fetch(url)

        if not isinstance(data.get('results'), list) or 'next' not in data:
            raise RuntimeError('Unexpected API response')

        older = False

        for game in data['results']:

            ended = datetime.fromisoformat(
                game['ended'].replace('Z', '+00:00')
            ).astimezone(VN)

            if previous is not None and ended > previous:
                raise RuntimeError(
                    'API games are not sorted by end time'
                )

            previous = ended

            if ended.date() < start:
                older = True
                continue

            if ended > now:
                continue

            gid = game['id']

            if gid in seen:
                continue

            seen.add(gid)

            outcome = str(
                game.get('outcome') or ''
            ).lower().strip()

            if game.get('annulled') or outcome.startswith((
                'cancel', 'annul', 'abort'
            )):
                continue

            rows.append((ended, result(game)))

        if older or not data['next']:
            return rows

        nxt = urlsplit(urljoin(url, data['next']))

        if nxt.hostname != 'online-go.com' or nxt.scheme not in (
            'http', 'https'
        ):
            raise RuntimeError('Unexpected API pagination host')

        url = urlunsplit((
            'https', 'online-go.com',
            nxt.path, nxt.query, ''
        ))

        time.sleep(1)

    raise RuntimeError(
        'Pagination limit reached; refusing incomplete statistics'
    )


# 04. FONT

def font(size, bold=False):
    try:
        return ImageFont.truetype(
            'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf',
            size
        )
    except OSError:
        return ImageFont.load_default(size=size)


# 05. TAO ANH THONG KE

def render(rows, now, output=OUT):

    counts = Counter(t.date() for t, _ in rows)
    results = Counter(r for _, r in rows)

    wins = results['W']
    losses = results['L']

    rate = (
        f'{100*wins/(wins+losses):.1f}%'
        if wins+losses else 'N/A'
    )

    streak = 0

    for _, r in sorted(
        rows,
        key=lambda item: item[0],
        reverse=True
    ):
        if r != 'W':
            break

        streak += 1

    # Image background

    image = Image.new(
        'RGB',
        (1100, 360),
        '#101a29'
    )

    d = ImageDraw.Draw(image)

    fg = '#e7eff9'
    muted = '#a9bbd0'

    def text(x, y, s, size=16, color=fg, bold=False):
        d.text(
            (x, y),
            str(s),
            font=font(size, bold),
            fill=color
        )

    # Header

    text(28, 18, 'GO JOURNEY', 24, bold=True)

    text(
        795, 24,
        'LAST 365 DAYS  |  UTC+7',
        15, muted
    )

    # Statistics cards

    metrics = [
        ('Finished games', len(rows)),
        ('Win rate (decided games)', rate),
        ('Current win streak', streak),
    ]

    for i, (label, value) in enumerate(metrics):

        x = 28 + i * 350

        d.rounded_rectangle(
            (x, 60, x+344, 132),
            10,
            fill='#1a2a3c'
        )

        text(x+13, 68, label, 15, muted)

        text(
            x+13, 87,
            value,
            30,
            '#8ee8b9' if i == 1 else fg,
            True
        )

    # Activity calendar

    start = now.date() - timedelta(days=DAYS - 1)
    first = start - timedelta(days=start.weekday())

    x0 = 65
    y0 = 170
    step = 19
    cell = 15

    last_label = -99

    for i in range(DAYS):

        day = start + timedelta(days=i)

        col, row = divmod(
            (day - first).days, 7
        )

        x = x0 + col * step
        y = y0 + row * step

        if (
            day.day == 1 or i == 0
        ) and col-last_label >= 3:

            text(
                x, 145,
                day.strftime('%b'),
                13, muted
            )

            last_label = col

        n = counts[day]

        level = (
            0 if n == 0 else
            1 if n == 1 else
            2 if n <= 3 else
            3 if n <= 6 else 4
        )

        d.rounded_rectangle(
            (x, y, x+cell, y+cell),
            3,
            fill=COLORS[level]
        )

    # Weekday labels

    for row, label in [
        (0, 'Mon'),
        (2, 'Wed'),
        (4, 'Fri'),
        (6, 'Sun')
    ]:
        text(
            23,
            y0 + row*step,
            label,
            12,
            muted
        )

    # Win / loss summary

    text(
        28, 311,
        f'W {wins}  |  L {losses}  |  D {results["D"]}  |  Other {results["?"]}',
        15
    )

    # Color legend

    for i, (label, color) in enumerate(zip(
        ['0', '1', '2-3', '4-6', '7+'],
        COLORS
    )):

        x = 738 + i*68

        d.rounded_rectangle(
            (x, 309, x+14, 323),
            3,
            fill=color
        )

        text(
            x+20, 307,
            label,
            13,
            muted
        )

    # Last update

    text(
        28, 336,
        f'Updated {now:%Y-%m-%d %H:%M} UTC+7  |  Games counted on completion date',
        13,
        muted
    )

    # Save image

    output.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    image.save(output, optimize=True)

    print(
        f'Generated {output}: {len(rows)} games; '
        f'W={wins}, L={losses}, '
        f'D={results["D"]}, other={results["?"]}'
    )


# 06. MAIN

if __name__ == '__main__':
    now = datetime.now(VN)
    render(collect(now), now)
