from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone, date
from pathlib import Path
from statistics import pstdev
from typing import Any

VN = timezone(timedelta(hours=7))


# ==========================================
# Helpers
# ==========================================

def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def norm(value: float, low: float, high: float) -> float:
    if high <= low:
        return 0.0
    return clamp((value - low) / (high - low), 0.0, 1.0)


def score_0_100(value: float) -> int:
    return int(round(clamp(value, 0, 100)))


def to_dt(value: Any) -> datetime | None:
    if value is None:
        return None

    if isinstance(value, datetime):
        return value.astimezone(VN) if value.tzinfo else value.replace(tzinfo=VN)

    if isinstance(value, (int, float)):
        try:
            return datetime.fromtimestamp(value, tz=timezone.utc).astimezone(VN)
        except Exception:
            return None

    if isinstance(value, str):
        text = value.strip()
        if not text:
            return None

        if text.isdigit():
            try:
                return datetime.fromtimestamp(int(text), tz=timezone.utc).astimezone(VN)
            except Exception:
                pass

        text = text.replace("Z", "+00:00")
        try:
            dt = datetime.fromisoformat(text)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=VN)
            return dt.astimezone(VN)
        except Exception:
            return None

    return None


def extract_game_datetime(game: dict[str, Any]) -> datetime | None:
    for key in (
        "ended",
        "ended_at",
        "end_time",
        "ended_on",
        "ended_ts",
        "ended_timestamp",
        "date",
        "datetime",
    ):
        dt = to_dt(game.get(key))
        if dt:
            return dt
    return None


def extract_size(game: dict[str, Any]) -> str:
    for key in ("size", "board_size"):
        value = game.get(key)
        if value:
            if isinstance(value, int):
                return f"{value}x{value}"
            return str(value)

    width = game.get("width")
    height = game.get("height")
    if width and height:
        return f"{width}x{height}"

    return "unknown"


def extract_time_system(game: dict[str, Any]) -> str:
    tc = game.get("time_control") or game.get("clock") or game.get("time")
    if isinstance(tc, dict):
        for key in ("system", "name", "speed"):
            value = tc.get(key)
            if value:
                return str(value).lower()
    if isinstance(tc, str):
        return tc.lower()
    return "unknown"


def extract_opponent_id(game: dict[str, Any]) -> str:
    for key in ("opponent_id", "other_player_id", "opponent", "vs"):
        value = game.get(key)
        if value is None:
            continue

        if isinstance(value, dict):
            for sub in ("id", "player_id", "username"):
                if value.get(sub) is not None:
                    return str(value[sub])
        return str(value)

    black = game.get("black")
    white = game.get("white")
    my_id = game.get("my_id") or game.get("player_id")

    if isinstance(black, dict) and isinstance(white, dict) and my_id is not None:
        if str(black.get("id")) == str(my_id):
            return str(white.get("id", "unknown"))
        if str(white.get("id")) == str(my_id):
            return str(black.get("id", "unknown"))

    return "unknown"


def extract_my_rating(game: dict[str, Any]) -> float | None:
    for key in (
        "my_rating",
        "player_rating",
        "rating",
        "your_rating",
        "my_display_rating",
        "display_rating",
    ):
        value = game.get(key)
        if isinstance(value, (int, float)):
            return float(value)

    for container_key in ("me", "player", "self"):
        container = game.get(container_key)
        if isinstance(container, dict):
            for sub in ("rating", "display_rating"):
                value = container.get(sub)
                if isinstance(value, (int, float)):
                    return float(value)

    return None


def extract_completed_games(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    clean = []

    for g in games:
        if not isinstance(g, dict):
            continue

        if g.get("annulled") or g.get("is_annulled"):
            continue
        if g.get("cancelled") or g.get("is_cancelled"):
            continue

        dt = extract_game_datetime(g)
        if not dt:
            continue

        item = dict(g)
        item["_dt"] = dt
        item["_day"] = dt.date()
        clean.append(item)

    clean.sort(key=lambda x: x["_dt"])
    return clean


def longest_streak(days: set[date]) -> int:
    if not days:
        return 0

    ordered = sorted(days)
    best = 1
    cur = 1

    for i in range(1, len(ordered)):
        if (ordered[i] - ordered[i - 1]).days == 1:
            cur += 1
            best = max(best, cur)
        else:
            cur = 1

    return best


def active_weeks(days: set[date], today: date, week_count: int = 12) -> int:
    if not days:
        return 0

    start = today - timedelta(days=7 * week_count - 1)
    weeks = set()

    for d in days:
        if d < start or d > today:
            continue
        iso = d.isocalendar()
        weeks.add((iso.year, iso.week))

    return len(weeks)


# ==========================================
# Go DNA scoring
# ==========================================

def compute_go_dna(games: list[dict[str, Any]]) -> dict[str, Any]:
    games = extract_completed_games(games)
    today = datetime.now(VN).date()

    if not games:
        return {
            "scores": {
                "Persistence": 0,
                "Activity": 0,
                "Versatility": 0,
                "Experience": 0,
                "Consistency": 0,
                "Improvement": 0,
            },
            "meta": {
                "total_games": 0,
                "last_30_games": 0,
                "active_days_30": 0,
                "longest_streak": 0,
            },
        }

    all_days = {g["_day"] for g in games}

    last_30_cut = today - timedelta(days=29)
    last_90_cut = today - timedelta(days=89)
    last_180_cut = today - timedelta(days=179)

    games_30 = [g for g in games if g["_day"] >= last_30_cut]
    games_90 = [g for g in games if g["_day"] >= last_90_cut]
    games_180 = [g for g in games if g["_day"] >= last_180_cut]

    days_30 = {g["_day"] for g in games_30}

    total_games = len(games)
    last_30_games = len(games_30)
    active_days_30 = len(days_30)
    full_longest_streak = longest_streak(all_days)
    recent_active_weeks = active_weeks(all_days, today, week_count=12)

    # 1) Persistence
    persistence = score_0_100(
        55 * norm(recent_active_weeks, 0, 12)
        + 45 * norm(full_longest_streak, 1, 30)
    )

    # 2) Activity
    activity = score_0_100(
        65 * norm(last_30_games, 0, 60)
        + 35 * norm(active_days_30, 0, 30)
    )

    # 3) Versatility
    sizes = {extract_size(g) for g in games_180 if extract_size(g) != "unknown"}
    time_systems = {extract_time_system(g) for g in games_180 if extract_time_system(g) != "unknown"}
    opponents = {extract_opponent_id(g) for g in games_180 if extract_opponent_id(g) != "unknown"}

    versatility = score_0_100(
        35 * norm(len(sizes), 1, 3)
        + 25 * norm(len(time_systems), 1, 4)
        + 40 * norm(len(opponents), 1, 30)
    )

    # 4) Experience
    experience = score_0_100((total_games / 1000) ** 0.5 * 100)

    # 5) Consistency + 6) Improvement
    rating_points = []
    for g in games:
        rating = extract_my_rating(g)
        if rating is not None:
            rating_points.append((g["_dt"], rating))

    consistency = 0
    improvement = 0

    if len(rating_points) >= 8:
        values = [x[1] for x in rating_points]
        deltas = [abs(values[i] - values[i - 1]) for i in range(1, len(values))]

        if deltas:
            vol = pstdev(deltas) if len(deltas) > 1 else deltas[0]
            consistency = score_0_100(100 - norm(vol, 0, 2.5) * 100)

        latest_rating = rating_points[-1][1]
        rating_90_candidates = [r for dt, r in rating_points if dt.date() <= last_90_cut]

        if rating_90_candidates:
            base_rating = rating_90_candidates[-1]
        else:
            base_rating = rating_points[0][1]

        delta_90 = latest_rating - base_rating
        improvement = score_0_100(50 + clamp((delta_90 / 3.0) * 50, -50, 50))

    return {
        "scores": {
            "Persistence": persistence,
            "Activity": activity,
            "Versatility": versatility,
            "Experience": experience,
            "Consistency": consistency,
            "Improvement": improvement,
        },
        "meta": {
            "total_games": total_games,
            "last_30_games": last_30_games,
            "active_days_30": active_days_30,
            "longest_streak": full_longest_streak,
        },
    }


# ==========================================
# SVG theme
# ==========================================

THEMES = {
    "light": {
        "bg": "#ffffff",
        "card": "#f8fafc",
        "line": "#dbe7f3",
        "grid": "#d8e4ef",
        "text": "#0f172a",
        "muted": "#5b6b80",
        "accent": "#0284c7",
        "accent_fill": "rgba(2,132,199,.18)",
        "dot": "#0284c7",
        "soft": "#eff6ff",
    },
    "dark": {
        "bg": "#0f172a",
        "card": "#111827",
        "line": "#243244",
        "grid": "#2b3b4f",
        "text": "#f8fafc",
        "muted": "#9fb0c3",
        "accent": "#38bdf8",
        "accent_fill": "rgba(56,189,248,.18)",
        "dot": "#38bdf8",
        "soft": "#0b1220",
    },
}


# ==========================================
# Radar chart helpers
# ==========================================

def polygon_points(cx: float, cy: float, radius: float, n: int = 6, start_deg: float = -90) -> list[tuple[float, float]]:
    points = []
    for i in range(n):
        angle = math.radians(start_deg + i * 360 / n)
        x = cx + math.cos(angle) * radius
        y = cy + math.sin(angle) * radius
        points.append((x, y))
    return points


def points_to_svg(points: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in points)


def scale_point(cx: float, cy: float, px: float, py: float, scale: float) -> tuple[float, float]:
    return (cx + (px - cx) * scale, cy + (py - cy) * scale)


# ==========================================
# SVG render
# ==========================================

def render_go_dna_svg(data: dict[str, Any], theme_name: str = "light") -> str:
    theme = THEMES[theme_name]
    scores = data["scores"]
    meta = data["meta"]

    labels = [
        ("Persistence", scores["Persistence"]),
        ("Activity", scores["Activity"]),
        ("Versatility", scores["Versatility"]),
        ("Experience", scores["Experience"]),
        ("Consistency", scores["Consistency"]),
        ("Improvement", scores["Improvement"]),
    ]

    width = 760
    height = 720

    cx = 380
    cy = 300
    max_r = 150

    outer = polygon_points(cx, cy, max_r)
    ring_75 = [scale_point(cx, cy, x, y, 0.75) for x, y in outer]
    ring_50 = [scale_point(cx, cy, x, y, 0.50) for x, y in outer]
    ring_25 = [scale_point(cx, cy, x, y, 0.25) for x, y in outer]

    data_points = []
    label_svg = []
    legend_svg = []

    for i, (label, score) in enumerate(labels):
        ox, oy = outer[i]
        px, py = scale_point(cx, cy, ox, oy, score / 100)
        data_points.append((px, py))

        lx, ly = scale_point(cx, cy, ox, oy, 1.23)
        anchor = "middle"
        if lx < cx - 20:
            anchor = "end"
        elif lx > cx + 20:
            anchor = "start"

        label_svg.append(
            f'''
            <text x="{lx:.2f}" y="{ly:.2f}" text-anchor="{anchor}" font-size="18" font-weight="700" fill="{theme["text"]}">{label}</text>
            <text x="{lx:.2f}" y="{ly + 22:.2f}" text-anchor="{anchor}" font-size="16" font-weight="800" fill="{theme["accent"]}">{score}</text>
            '''
        )

    data_polygon = points_to_svg(data_points)

    # legend / meta
    legend_y = 520
    legend_items = [
        ("Total games", str(meta["total_games"])),
        ("Last 30 days", str(meta["last_30_games"])),
        ("Active days", str(meta["active_days_30"])),
        ("Best streak", f'{meta["longest_streak"]} days'),
    ]

    for idx, (name, value) in enumerate(legend_items):
        row = idx // 2
        col = idx % 2
        x = 70 + col * 310
        y = legend_y + row * 56
        legend_svg.append(
            f'''
            <rect x="{x}" y="{y}" rx="14" ry="14" width="270" height="42" fill="{theme["soft"]}" stroke="{theme["line"]}" />
            <text x="{x + 16}" y="{y + 18}" font-size="14" fill="{theme["muted"]}">{name}</text>
            <text x="{x + 16}" y="{y + 34}" font-size="18" font-weight="800" fill="{theme["text"]}">{value}</text>
            '''
        )

    axis_lines = []
    for x, y in outer:
        axis_lines.append(
            f'<line x1="{cx}" y1="{cy}" x2="{x:.2f}" y2="{y:.2f}" stroke="{theme["grid"]}" stroke-width="1.2" />'
        )

    score_marks = []
    for level, ring in [(25, ring_25), (50, ring_50), (75, ring_75), (100, outer)]:
        rx, ry = ring[0]
        score_marks.append(
            f'<text x="{rx - 10:.2f}" y="{ry - 8:.2f}" font-size="12" fill="{theme["muted"]}">{level}</text>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Go DNA">
  <rect width="100%" height="100%" fill="{theme["bg"]}" />
  <rect x="12" y="12" width="{width - 24}" height="{height - 24}" rx="18" ry="18" fill="{theme["card"]}" stroke="{theme["line"]}" />

  <text x="40" y="48" font-size="30" font-weight="800" fill="{theme["text"]}">Go DNA</text>
  <text x="40" y="76" font-size="16" fill="{theme["muted"]}">Playing habits, consistency, versatility and growth</text>

  <polygon points="{points_to_svg(outer)}" fill="none" stroke="{theme["grid"]}" stroke-width="1.5" />
  <polygon points="{points_to_svg(ring_75)}" fill="none" stroke="{theme["grid"]}" stroke-width="1.2" />
  <polygon points="{points_to_svg(ring_50)}" fill="none" stroke="{theme["grid"]}" stroke-width="1.2" />
  <polygon points="{points_to_svg(ring_25)}" fill="none" stroke="{theme["grid"]}" stroke-width="1.2" />

  {"".join(axis_lines)}
  {"".join(score_marks)}

  <polygon points="{data_polygon}" fill="{theme["accent_fill"]}" stroke="{theme["accent"]}" stroke-width="3" />

  {"".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{theme["dot"]}" />' for x, y in data_points)}

  {"".join(label_svg)}

  {"".join(legend_svg)}
</svg>'''
    return svg


# ==========================================
# Main build
# ==========================================

def build_go_dna_assets(games: list[dict[str, Any]], out_dir: str | Path = "public-stats") -> dict[str, Any]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    data = compute_go_dna(games)

    (out_dir / "go-dna-light.svg").write_text(
        render_go_dna_svg(data, "light"),
        encoding="utf-8",
    )
    (out_dir / "go-dna-dark.svg").write_text(
        render_go_dna_svg(data, "dark"),
        encoding="utf-8",
    )

    return data