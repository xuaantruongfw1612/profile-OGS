
import json
import time
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from ogs_dna import build_go_dna_assets

# ==========================================
# OGS V5.6 - GITHUB STYLE CALENDAR
# ==========================================

PLAYER = 2013582
BASE = 'https://online-go.com'
SITE = 'https://xuaantruongfw1612.github.io/profile-OGS'
CALENDAR = SITE + '/public-stats/calendar.html'

VN = timezone(timedelta(hours=7))
OUT = Path('public-stats')

WEEKS = 54
SLOTS = 16

ROOT = '.ogs-ghcal-2013582'

LABELS = [
    'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'
]


# ==========================================
# 01. API OGS
# ==========================================

def fetch(url):

    for attempt in range(4):

        try:

            req = Request(url, headers={
                'User-Agent': 'OGS-Activity-Calendar/5.6',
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
# 02. TOAN BO LICH SU DAU
# ==========================================

def collect(now):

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
    counts = Counter()
    games = []

    for _ in range(500):

        if url in visited:
            raise RuntimeError('Repeated pagination URL')

        visited.add(url)

        data = fetch(url)

        if not isinstance(data.get('results'), list) or 'next' not in data:
            raise RuntimeError('Unexpected API response')

        for game in data['results']:

            if not game.get('ended'):
                continue

            ended = datetime.fromisoformat(
                game['ended'].replace('Z', '+00:00')
            ).astimezone(VN)

            gid = game['id']

            if ended > now or gid in seen:
                continue

            seen.add(gid)

            outcome = str(
                game.get('outcome') or ''
            ).lower().strip()

            if game.get('annulled') or outcome.startswith(
                ('cancel', 'annul', 'abort')
            ):
                continue

            counts[ended.date()] += 1
            games.append({**game, 'my_id': PLAYER})

        if not data['next']:
            from ogs_dna import build_go_dna_assets
            build_go_dna_assets(games, out_dir=OUT)
            return counts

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

        time.sleep(.5)

    raise RuntimeError(
        'Pagination limit reached; refusing incomplete data'
    )


def quote(value):

    return json.dumps(
        str(value),
        ensure_ascii=False
    )


def level(n):

    return (
        0 if n == 0 else
        1 if n == 1 else
        2 if n <= 3 else
        3 if n <= 6 else
        4
    )


# ==========================================
# 03. CSS GITHUB STYLE
# ==========================================

CSS = '''

@R@ {

  --cal-bg: var(--pd-surface, var(--bg, #fff));
  --cal-fg: var(--pd-fg, var(--fg, #1f2328));

  --cal-line: color-mix(
    in srgb, var(--cal-fg) 18%, var(--cal-bg)
  );

  --cal-muted: color-mix(
    in srgb, var(--cal-fg) 75%, var(--cal-bg)
  );

  /* Mau lich - Light theme */

  --cal-0: color-mix(
    in srgb, var(--cal-fg) 9%, var(--cal-bg)
  );

  --cal-1: color-mix(
    in srgb, #40c463 32%, var(--cal-bg)
  );

  --cal-2: color-mix(
    in srgb, #30b452 65%, var(--cal-bg)
  );

  --cal-3: #30a14e;
  --cal-4: #216e39;

  /* Mau nam dang chon */

  --cal-blue: #0969da;

  display: grid !important;

  grid-template-columns:
    minmax(0, 1fr) 106px;

  align-items: start;
  gap: 16px;

  width: 100%;
  min-width: 0;

  color: var(--cal-fg);

  font: 13px/1.4 system-ui, sans-serif;
}


/* Dark theme */

body.dark @R@,
html.dark @R@,
[data-theme="dark"] @R@ {

  --cal-1: #0e4429;
  --cal-2: #006d32;
  --cal-3: #26a641;
  --cal-4: #39d353;

  --cal-blue: #1f6feb;
}


/* Lich ben trai */

@R@ .gh-main {
  min-width: 0;
}


@R@ .gh-main::before {

  content: var(
    --cal-readout,
    var(--cal-title, 'Chưa có ván đấu')
  );

  display: block;

  margin: 0 0 8px;

  font-size: 13px;
  min-height: 20px;

  color: var(--cal-fg);
}


/* Khung lich */

@R@ .gh-scroll {

  overflow-x: auto;

  min-width: 0;

  border: 1px solid var(--cal-line);
  border-radius: 7px;

  padding: 13px 12px 10px !important;

  scrollbar-width: thin;
}


/* Grid */

@R@ table {

  display: grid !important;

  grid-template-columns:
    28px repeat(
      var(--cal-weeks,53),
      minmax(8px,1fr)
    );

  grid-template-rows:
    17px repeat(7,auto);

  gap: 3px;

  box-sizing: border-box;

  width: 100% !important;

  min-width: calc(
    28px + var(--cal-weeks,53) * 11px
  );

  margin: 0 !important;
  padding: 0 !important;

  border: 0 !important;
  background: transparent !important;
}


@R@ table :is(thead,tbody,tr) {
  display: contents !important;
}


@R@ table :is(th,td) {

  box-sizing: border-box;

  width: auto !important;
  min-width: 0;

  margin: 0 !important;
  padding: 0 !important;

  border: 0 !important;
  box-shadow: none !important;

  background: transparent !important;

  font: 11px/1.2 system-ui,sans-serif;

  text-align: left;
}


/* Tu dong 53 hoac 54 tuan */

@R@ table :is(th,td):last-child {
  display: var(--cal-extra,none);
}


/* Nhan thang */

@R@ thead th {

  position: relative;

  font-size: 0 !important;
}


@R@ thead th:not(:first-child)::after {

  content: var(--month,'');

  position: absolute;

  left: 0;
  top: 0;

  white-space: nowrap;

  font: 10px/1.2 system-ui,sans-serif;

  color: var(--cal-muted);
}


/* Thu trong tuan */

@R@ tbody td:first-child {

  align-self: center;

  color: var(--cal-muted);
}


@R@ tbody tr:nth-child(even) td:first-child {
  visibility: hidden;
}


/* O ngay */

@R@ tbody td:not(:first-child) {

  position: relative;

  aspect-ratio: 1;

  border-radius: 2px;

  visibility: var(--day-vis,hidden);

  background:
    var(--day-color,var(--cal-0)) !important;

  box-shadow:
    inset 0 0 0 1px rgb(128 128 128 / .10)
    !important;

  font-size: 0 !important;

  cursor: default;
}


/* Hover */

@R@ tbody td:not(:first-child):hover {

  outline: 1.5px solid var(--cal-fg);

  outline-offset: 1px;

  z-index: 2;
}


/* Tooltip */

@R@ tbody td:not(:first-child):hover::after {

  content: var(--day-label,'');

  position: absolute;

  bottom: calc(100% + 5px);

  left: 50%;

  transform: translateX(-50%);

  white-space: nowrap;

  padding: 5px 8px;

  border-radius: 5px;

  font: 12px/1.3 system-ui,sans-serif;

  background: var(--cal-fg);

  color: var(--cal-bg);

  pointer-events: none;
}


/* Tooltip canh trai */

@R@ tbody td:nth-child(-n+8):hover::after {

  left: 0;

  transform: none;
}


/* Tooltip canh phai */

@R@ tbody td:nth-last-child(-n+8):hover::after {

  left: auto;

  right: 0;

  transform: none;
}


/* Chu thich mau */

@R@ .gh-legend {

  display: flex;

  justify-content: flex-end;
  align-items: center;

  gap: 3px;

  margin: 10px 0 0;

  font: 10px/1.4 system-ui,sans-serif;

  color: var(--cal-muted);

  white-space: nowrap;
}


@R@ .gh-legend i {

  display: block;

  width: 10px;
  height: 10px;

  border-radius: 2px;

  flex: none;
}


@R@ .gh-legend i:nth-of-type(1) {
  background: var(--cal-0);
}

@R@ .gh-legend i:nth-of-type(2) {
  background: var(--cal-1);
}

@R@ .gh-legend i:nth-of-type(3) {
  background: var(--cal-2);
}

@R@ .gh-legend i:nth-of-type(4) {
  background: var(--cal-3);
}

@R@ .gh-legend i:nth-of-type(5) {
  background: var(--cal-4);
}


/* ==========================================
   DANH SACH NAM BEN PHAI
   ========================================== */

@R@ .gh-years {

  display: flex;

  flex-direction: column;

  gap: 5px;

  min-width: 0;
}


/* An nam khong co du lieu */

@R@ .gh-years details {

  display: none;

  margin: 0 !important;

  padding: 0 !important;
}


/* Nut nam */

@R@ .gh-years summary {

  display: block;

  list-style: none;

  box-sizing: border-box;

  cursor: pointer;

  border-radius: 6px;

  padding: 8px 12px !important;

  font-size: 12px !important;

  line-height: 1.4;

  color:
    var(--year-fg,var(--cal-muted));

  background:
    var(--year-bg,transparent);

  outline-offset: 2px;
}


@R@ .gh-years summary::-webkit-details-marker {
  display: none;
}


@R@ .gh-years summary:hover {

  box-shadow:
    inset 0 0 0 1px var(--cal-line);
}


@R@ .gh-years summary:focus-visible {

  outline: 2px solid var(--cal-blue);
}


@R@ .gh-years summary::before {

  content: var(--year-label,'');
}


@R@ .gh-years a {

  font-size: 11px;

  padding: 4px 8px;
}


/* Mobile */

@media (max-width:700px) {

  @R@ {

    grid-template-columns:
      minmax(0,1fr) 72px;

    gap: 8px;
  }

  @R@ .gh-scroll {

    padding: 8px !important;
  }

  @R@ tbody td:not(:first-child):hover::after {

    display: none;
  }

  @R@ .gh-years summary {

    padding: 7px 8px !important;
  }
}

'''


# ==========================================
# 04. GIU TIEU DE TRONG KHUNG V5.5
# ==========================================

CARD_CSS = '''

.User:has(
  .profile-card .avatar-container > .username a:is(
    [href="/player/2013582"],
    [href^="/player/2013582/"],
    [href="/user/view/2013582"],
    [href^="/user/view/2013582/"]
  )
) {

  /* Lich su dau va nhan xet */

  & > .row:has(> .col-sm-8):has(> .col-sm-4)
  > .col-sm-8 > .row > .col-sm-12:has(
    :is(
      .GameHistoryTable,
      .review-history-table,
      .ReviewsAndDemosTable
    )
  ) {

    box-sizing: border-box;

    min-width: 0;

    padding:
      var(--pd-padding,24px) !important;

    background:
      var(--pd-surface,var(--bg,#fff)) !important;

    border:
      1px solid var(--pd-line,#8883) !important;

    border-radius:
      var(--pd-radius,12px) !important;

    box-shadow:
      var(--pd-shadow,none) !important;
  }


  /* Bo khung long ben trong */

  & > .row:has(> .col-sm-8):has(> .col-sm-4)
  > .col-sm-8 > .row > .col-sm-12:has(
    :is(
      .GameHistoryTable,
      .review-history-table,
      .ReviewsAndDemosTable
    )
  ) > .Card {

    padding: 0 !important;

    margin: 0 !important;

    background: transparent !important;

    border: 0 !important;

    border-radius: 0 !important;

    box-shadow: none !important;

    overflow-x: auto;
  }


  /* Tieu de */

  & > .row > .col-sm-8 > .row > .col-sm-12:has(
    :is(
      .GameHistoryTable,
      .review-history-table,
      .ReviewsAndDemosTable
    )
  ) > h2 {

    margin: 0 0 16px !important;

    padding: 0 !important;
  }


  /* Tieu de Hoat dong */

  & > .row:has(> .col-sm-8):has(> .col-sm-4)
  > .col-sm-4 > h2:has(+ .activity-card) {

    background:
      var(--pd-surface,var(--bg,#fff)) !important;

    border:
      1px solid var(--pd-line,#8883) !important;

    border-bottom: 0 !important;

    border-radius:
      var(--pd-radius,12px)
      var(--pd-radius,12px)
      0 0 !important;

    padding:
      var(--pd-padding,24px)
      var(--pd-padding,24px)
      16px !important;

    margin: 0 !important;

    box-shadow: none !important;
  }


  /* Noi tieu de voi khung */

  & > .row:has(> .col-sm-8):has(> .col-sm-4)
  > .col-sm-4 > h2 + .activity-card {

    border-top: 0 !important;

    border-radius:
      0 0
      var(--pd-radius,12px)
      var(--pd-radius,12px) !important;

    padding-top: 0 !important;

    margin: 0 !important;

    box-shadow:
      0 6px 8px -6px rgb(0 0 0 / .12)
      !important;
  }
}

'''


# ==========================================
# 05. TAO LICH VA BO CHON NAM
# ==========================================

def render(counts, now, output=OUT):

    output.mkdir(
        parents=True,
        exist_ok=True
    )

    years = sorted(
        {
            d.year
            for d,n in counts.items()
            if n > 0
        },
        reverse=True
    )

    slots = max(
        SLOTS,
        len(years)
    )

    rules = [
        CSS.replace('@R@', ROOT),
        CARD_CSS
    ]

    def add(selector, declarations):

        rules.append(
            selector + '{' + declarations + '}'
        )

    # Tao mot grid duy nhat cho tat ca cac nam

    for c in range(WEEKS):

        add(
            f'{ROOT} thead th:nth-child({c+2})',
            f'--month:var(--m{c},"");'
        )

        for r in range(7):

            k = c*7+r

            cell = (
                f'tbody tr:nth-child({r+1}) '
                f'td:nth-child({c+2})'
            )

            add(
                f'{ROOT} {cell}',

                f'--day-vis:var(--v{k},hidden);'
                f'--day-color:var(--c{k},var(--cal-0));'
                f'--day-label:var(--d{k},"");'
            )

            add(
                f'{ROOT}:has({cell}:hover)',

                f'--cal-readout:var(--d{k});'
            )

    # Chi hien nam co tran dau

    for i, year in enumerate(years):

        tab = (
            f'> .gh-years '
            f'> details:nth-of-type({i+1})'
        )

        add(
            f'{ROOT} {tab}',

            'display:block;'
            f'--year-label:{quote(year)};'
            f'--year-bg:var(--b{i},transparent);'
            f'--year-fg:var(--f{i},var(--cal-muted));'
        )

    datasets = []

    for i, year in enumerate(years):

        jan = date(year,1,1)
        dec = date(year,12,31)

        first = jan - timedelta(
            days=jan.weekday()
        )

        weeks = (dec-first).days//7+1

        total = sum(
            n
            for d,n in counts.items()
            if d.year == year
        )

        title = f'{total} ván đấu trong năm {year}'

        decl = [
            f'--cal-title:{quote(title)};',

            f'--cal-weeks:{weeks};',

            f'--cal-extra:{"block" if weeks == 54 else "none"};'
        ]

        # Mau nut nam dang chon

        for j in range(len(years)):

            decl.extend([

                f'--b{j}:'
                f'{"var(--cal-blue)" if i == j else "transparent"};',

                f'--f{j}:'
                f'{"#fff" if i == j else "var(--cal-muted)"};'
            ])

        # Thang

        months = {
            (date(year,m,1)-first).days//7: f'T{m}'
            for m in range(1,13)
        }

        for c in range(WEEKS):

            decl.append(
                f'--m{c}:{quote(months.get(c,""))};'
            )

            for r in range(7):

                k = c*7+r

                day = first + timedelta(days=k)

                valid = (
                    day.year == year
                    and day <= now.date()
                )

                n = counts[day] if valid else 0

                label = (
                    f'{day:%d/%m/%Y} · {n} ván đấu'
                    if valid else ''
                )

                decl.extend([

                    f'--v{k}:'
                    f'{"visible" if valid else "hidden"};',

                    f'--c{k}:var(--cal-{level(n)});',

                    f'--d{k}:{quote(label)};'
                ])

        datasets.append(
            ''.join(decl)
        )

    # Mac dinh hien nam moi nhat

    if datasets:

        add(
            ROOT,
            datasets[0]
        )

        # Uu tien nam dang duoc chon

        for i in reversed(range(len(years))):

            tab = (
                f'> .gh-years '
                f'> details:nth-of-type({i+1})'
            )

            add(

                f'{ROOT}:has({tab}[open])'
                f':not(:has(> .gh-years > details > summary:focus)),\n'

                f'{ROOT}:has({tab} > summary:focus)',

                datasets[i]
            )

    else:

        add(
            ROOT+' .gh-scroll',
            'display:none;'
        )

    # Bo chon nam

    def nav(n, standalone=False):

        items = []

        for i in range(n):

            attrs = (
                ' name="ogs-year"'
                if standalone else ''
            )

            if standalone and i == 0:
                attrs += ' open'

            items.append(
                f'<details{attrs}>'
                '<summary><span> </span></summary>'
                '</details>'
            )

        if not standalone:

            items.append(
                f'<a href="{CALENDAR}">Mở lịch</a>'
            )

        return (
            '<div class="gh-years">'
            + ''.join(items)
            + '</div>'
        )

    # Chu thich mau

    legend = (
        '<div class="gh-legend">'
        '<span>Ít</span>'
        + '<i></i>'*5
        + '<span>Nhiều</span>'
        '</div>'
    )

    # Markdown table

    table_md = '\n'.join([

        '|Tháng|' + '|'*WEEKS,

        '|' + '---|'*(WEEKS+1),

        *[
            f'|{name}|'
            for name in LABELS
        ]
    ])

    # Noi dung About OGS

    about = '\n'.join([

        f'<link rel="stylesheet" href="{SITE}/style.css">',

        f'<link rel="stylesheet" href="{SITE}/public-stats/activity.css">',

        '',

        '## Lịch hoạt động',

        '',

        '<div class="ogs-ghcal-2013582">'
        '<div class="gh-main">'
        '<div class="gh-scroll">',

        '',

        table_md,

        '',

        legend + '</div></div>'
        + nav(slots)
        + '</div>',

        ''
    ])

    # HTML cho trang lich doc lap

    head = (
        '<thead><tr><th>Tháng</th>'
        + '<th></th>'*WEEKS
        + '</tr></thead>'
    )

    body = (
        '<tbody>'
        + ''.join(
            '<tr><td>'
            + name
            + '</td>'
            + '<td></td>'*WEEKS
            + '</tr>'
            for name in LABELS
        )
        + '</tbody>'
    )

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

  --fg: #1f2328;
  --bg: #fff;
}

body {

  margin: 24px auto;

  max-width: 1200px;

  padding: 0 16px;

  background: var(--bg);
  color: var(--fg);

  font: 14px system-ui,sans-serif;
}

@media (prefers-color-scheme:dark) {

  :root {

    --fg: #e6edf3;
    --bg: #0d1117;
  }

  .ogs-ghcal-2013582 {

    --cal-1: #0e4429;
    --cal-2: #006d32;
    --cal-3: #26a641;
    --cal-4: #39d353;

    --cal-blue: #1f6feb;
  }
}

</style>

</head>

<body>

<h2>Lịch hoạt động</h2>

'''

    html += (

        '<div class="ogs-ghcal-2013582">'
        '<div class="gh-main">'
        '<div class="gh-scroll">'
        '<table>'

        + head
        + body

        + '</table>'

        + legend

        + '</div></div>'

        + nav(len(years),True)

        + '</div>'
    )

    html += (
        f'<p>Cập nhật: '
        f'{now:%d/%m/%Y %H:%M} UTC+7</p>'
        '</body></html>'
    )

    # Xuat du lieu

    (output/'activity.css').write_text(
        '\n'.join(rules)+'\n',
        encoding='utf-8'
    )

    (output/'about.txt').write_text(
        about,
        encoding='utf-8'
    )

    (output/'calendar.html').write_text(
        html,
        encoding='utf-8'
    )

    print(
        f'Generated {len(years)} active years, '
        f'{sum(counts.values())} completed games.'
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
