
import json
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

# ==========================================
# OGS V5.4 - INTERACTIVE ACTIVITY CALENDAR
# ==========================================

PLAYER = 2013582
BASE = 'https://online-go.com'
SITE = 'https://xuaantruongfw1612.github.io/profile-OGS'
CALENDAR = SITE + '/public-stats/calendar.html'

VN = timezone(timedelta(hours=7))
DAYS, WEEKS = 365, 53
OUT = Path('public-stats')

LABELS = ['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN']


# ==========================================
# 01. API OGS
# ==========================================

def fetch(url):
    for attempt in range(4):
        try:
            req = Request(url, headers={
                'User-Agent': 'OGS-Activity-Calendar/5.4',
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

            delay = 5 * 2**attempt

            if isinstance(exc, HTTPError):
                retry = exc.headers.get('Retry-After', '')

                if retry.isdigit():
                    delay = max(delay, int(retry))

            if delay > 60:
                raise

            time.sleep(delay)


# ==========================================
# 02. LICH SU THI DAU
# ==========================================

def collect(now):
    start = now.date() - timedelta(days=DAYS - 1)

    query = urlencode({
        'source': 'play',
        'ended__isnull': 'false',
        'annulled': 'false',
        'ordering': '-ended',
        'page_size': 100,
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

            if not game.get('ended'):
                continue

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

            if ended > now or game['id'] in seen:
                continue

            seen.add(game['id'])

            outcome = str(
                game.get('outcome') or ''
            ).lower().strip()

            if game.get('annulled') or outcome.startswith(
                ('cancel', 'annul', 'abort')
            ):
                continue

            rows.append(ended)

        if older or not data['next']:
            return rows

        nxt = urlsplit(urljoin(url, data['next']))

        if nxt.hostname != 'online-go.com' or nxt.scheme not in (
            'http', 'https'
        ):
            raise RuntimeError('Unexpected pagination host')

        url = urlunsplit((
            'https',
            'online-go.com',
            nxt.path,
            nxt.query,
            ''
        ))

        time.sleep(1)

    raise RuntimeError('Pagination limit reached')


# ==========================================
# 03. MUC DO HOAT DONG
# ==========================================

def level(n):
    return (
        0 if n == 0 else
        1 if n == 1 else
        2 if n <= 3 else
        3 if n <= 6 else
        4
    )


# ==========================================
# 04. CSS LICH HOAT DONG
# ==========================================

SCOPE = f'table:has(> thead a[href="{CALENDAR}"])'

BASE_CSS = '''

@S@ {
  --cal-fg: var(--pd-fg, var(--fg, #233244));
  --cal-bg: var(--pd-surface, var(--bg, #fff));

  --cal-muted: color-mix(
    in srgb, var(--cal-fg) 72%, var(--cal-bg)
  );

  /* Mau lich hoat dong */

  --cal-0: color-mix(
    in srgb, var(--cal-fg) 12%, var(--cal-bg)
  );

  --cal-1: color-mix(
    in srgb, #22995d 32%, var(--cal-bg)
  );

  --cal-2: color-mix(
    in srgb, #22995d 55%, var(--cal-bg)
  );

  --cal-3: color-mix(
    in srgb, #22995d 78%, var(--cal-bg)
  );

  --cal-4: #22995d;

  display: grid !important;

  grid-template-columns:
    3.5rem repeat(53, minmax(12px, 1fr));

  grid-template-rows:
    28px 18px repeat(7, auto) 25px;

  gap: 3px;

  box-sizing: border-box;
  width: 100% !important;
  max-width: 100%;
  min-width: 0;

  overflow-x: auto;

  padding: 5px 3px 8px !important;
  margin: 0 !important;

  border: 0 !important;
  background: transparent !important;

  color: var(--cal-fg);

  scrollbar-width: thin;
}


/* Cau truc bang */

@S@ :is(thead, tbody, tr) {
  display: contents !important;
}

@S@ :is(th, td) {
  box-sizing: border-box;

  padding: 0 !important;
  margin: 0 !important;

  border: 0 !important;

  min-width: 0;
  width: auto !important;

  background: transparent !important;
  box-shadow: none !important;
}


/* Thu trong tuan */

@S@ :is(th, td):first-child {
  font-size: 11px !important;
  align-self: center;
  white-space: nowrap;
  color: var(--cal-muted);
}


/* Thang */

@S@ thead th:not(:first-child) {
  position: relative;
  font-size: 0 !important;
}

@S@ thead th:not(:first-child)::after {
  content: var(--cal-month, '');

  position: absolute;
  left: 0;
  top: 0;

  color: var(--cal-muted);

  font-size: 11px;
  white-space: nowrap;
}

@S@ thead th:nth-last-child(-n+3)::after {
  left: auto;
  right: 0;
}


/* O lich */

@S@ tbody td:not(:first-child) {
  position: relative;

  aspect-ratio: 1;

  background: var(--cal-cell, var(--cal-0)) !important;

  border-radius: 3px;

  font-size: 0 !important;
  color: transparent !important;

  cursor: default;
}


/* Hover */

@S@ tbody td:not(:first-child):is(:hover, :focus-visible) {
  outline: 2px solid var(--cal-fg);
  outline-offset: 1px;
  z-index: 3;
}


/* Tooltip ngay va so tran */

@S@ tbody td:not(:first-child):is(:hover, :focus-visible)::after {
  content: var(--cal-label, '');

  position: absolute;

  bottom: calc(100% + 6px);
  left: 50%;

  transform: translateX(-50%);

  padding: 6px 9px;
  border-radius: 6px;

  font: 12px/1.3 system-ui, sans-serif;
  white-space: nowrap;

  background: var(--cal-fg);
  color: var(--cal-bg);

  box-shadow: 0 2px 8px #0003;

  pointer-events: none;
}


/* Tooltip canh trai */

@S@ tbody td:nth-child(-n+7):not(:first-child):is(:hover, :focus-visible)::after {
  left: 0;
  transform: none;
}


/* Tooltip canh phai */

@S@ tbody td:nth-last-child(-n+6):not(:first-child):is(:hover, :focus-visible)::after {
  left: auto;
  right: 0;
  transform: none;
}


/* Dong thong tin phia tren */

@S@::before {
  content: var(
    --cal-readout,
    'Di chuột vào một ô để xem ngày và số ván.'
  );

  grid-area: 1 / 1 / 2 / -1;

  position: sticky;
  left: 3px;

  justify-self: start;
  align-self: center;

  width: max-content;
  max-width: 270px;

  font: 12px/1.3 system-ui, sans-serif;

  color: var(--cal-muted);
}


/* Chu thich mau */

@S@::after {
  content: '0 / 1 / 2–3 / 4–6 / 7+ ván/ngày';

  grid-area: 10 / 1 / 11 / -1;

  position: sticky;
  left: 3px;

  justify-self: start;
  align-self: center;

  padding-left: 83px;

  font: 11px/1.4 system-ui, sans-serif;

  color: var(--cal-muted);

  background:
    linear-gradient(
      var(--cal-0),var(--cal-0)
    ) 0 50%/13px 13px no-repeat,

    linear-gradient(
      var(--cal-1),var(--cal-1)
    ) 16px 50%/13px 13px no-repeat,

    linear-gradient(
      var(--cal-2),var(--cal-2)
    ) 32px 50%/13px 13px no-repeat,

    linear-gradient(
      var(--cal-3),var(--cal-3)
    ) 48px 50%/13px 13px no-repeat,

    linear-gradient(
      var(--cal-4),var(--cal-4)
    ) 64px 50%/13px 13px no-repeat;
}


/* Mobile */

@media (max-width: 950px) {

  @S@ tbody td:not(:first-child):is(:hover, :focus-visible)::after {
    display: none;
  }

  @S@ :is(th, td):first-child {
    position: sticky;
    left: 0;
    z-index: 4;

    background: var(--cal-bg) !important;

    align-self: stretch;

    display: flex;
    align-items: center;
  }

  @S@::before {
    max-width: 200px;
  }

  @S@::after {
    content: '0 / 1 / 2–3 / 4–6 / 7+';
  }
}

'''


# ==========================================
# 05. TAO LICH TUONG TAC
# ==========================================

def render(rows, now, output=OUT):

    output.mkdir(parents=True, exist_ok=True)

    counts = Counter(t.date() for t in rows)

    start = now.date() - timedelta(days=DAYS - 1)

    first = start - timedelta(days=start.weekday())

    rules = [
        BASE_CSS.replace('@S@', SCOPE)
    ]

    headers = [
        '<th><a href="' + CALENDAR + '">Mở lịch</a></th>'
    ] + ['<th></th>'] * WEEKS

    body = []

    for r in range(7):

        cells = [
            f'<td>{LABELS[r]}</td>'
        ]

        for c in range(WEEKS):

            day = first + timedelta(days=c * 7 + r)

            sel = (
                f'> tbody > tr:nth-child({r+1}) '
                f'> td:nth-child({c+2})'
            )

            # An nhung ngay nam ngoai 365 ngay

            if not start <= day <= now.date():

                rules.append(
                    f'{SCOPE} {sel} '
                    '{ visibility: hidden; }'
                )

                cells.append('<td></td>')

                continue

            n = counts[day]

            label = f'{day:%d/%m/%Y} · {n} ván đấu'

            value = json.dumps(
                label,
                ensure_ascii=False
            )

            # Mau sac va tooltip cua moi o

            rules.append(
                f'{SCOPE} {sel} '
                '{ '
                f'--cal-cell: var(--cal-{level(n)}); '
                f'--cal-label: {value}; '
                '}'
            )

            # Hien thi ngay va so van o dong tren

            rules.append(
                f'{SCOPE}:has({sel}:is(:hover,:focus-visible)) '
                '{ '
                f'--cal-readout: {value}; '
                '}'
            )

            escaped_label = escape(
                label,
                quote=True
            )

            cells.append(
                f'<td tabindex="0" '
                f'title="{escaped_label}" '
                f'aria-label="{escaped_label}">'
                '</td>'
            )

        body.append(
            '<tr>' + ''.join(cells) + '</tr>'
        )

    # Hien thi nhan thang

    last = -99

    for i in range(DAYS):

        day = start + timedelta(days=i)

        col = (day-first).days // 7

        if (i == 0 or day.day == 1) and col-last >= 3:

            rules.append(
                f'{SCOPE} > thead th:nth-child({col+2}) '
                '{ '
                f'--cal-month: "T{day.month}"; '
                '}'
            )

            last = col

    # Luu CSS tu dong

    (output / 'activity.css').write_text(
        '\n'.join(rules) + '\n',
        encoding='utf-8'
    )

    # Tao noi dung About cho OGS

    about = '\n'.join([

        f'<link rel="stylesheet" href="{SITE}/style.css">',

        f'<link rel="stylesheet" href="{SITE}/public-stats/activity.css">',

        '',

        '## Lịch hoạt động',

        '',

        f'|[Mở lịch]({CALENDAR})|' + '|' * WEEKS,

        '|' + '-|' * (WEEKS + 1),

        *[
            '|' + name + '|' + '|' * WEEKS
            for name in LABELS
        ],

        '',
    ])

    (output / 'about.txt').write_text(
        about,
        encoding='utf-8'
    )

    # Trang lich doc lap

    html = '''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">

<meta name="viewport"
content="width=device-width,initial-scale=1">

<title>Lịch hoạt động OGS</title>

<link rel="stylesheet" href="activity.css">

<style>

:root {
  color-scheme: light dark;
  --fg: #233244;
  --bg: #fff;
}

@media (prefers-color-scheme: dark) {
  :root {
    --fg: #e7edf5;
    --bg: #171e29;
  }
}

body {
  font: 15px system-ui,sans-serif;
  color: var(--fg);
  background: var(--bg);
  margin: 20px auto;
  padding: 0 14px;
  max-width: 1200px;
}

a {
  color: #2785c5;
}

h2 {
  font-size: 1.3rem;
}

p {
  font-size: 12px;
}

</style>
</head>

<body>

<h2>Lịch hoạt động</h2>

'''

    html += (
        '<table><thead><tr>'
        + ''.join(headers)
        + '</tr></thead><tbody>'
        + ''.join(body)
        + '</tbody></table>'
    )

    html += (
        f'<p>365 ngày gần nhất · UTC+7 · '
        f'Cập nhật: {now:%d/%m/%Y %H:%M}</p>'
        '</body></html>'
    )

    (output / 'calendar.html').write_text(
        html,
        encoding='utf-8'
    )

    print(
        f'Generated calendar: {len(rows)} '
        f'completed games in the last {DAYS} days'
    )


# ==========================================
# 06. MAIN
# ==========================================

if __name__ == '__main__':

    now = datetime.now(VN)

    render(
        collect(now),
        now
    )
