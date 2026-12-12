
# Profile OGS

A modern, personalized profile theme for Online Go Server (OGS), inspired by Facebook's profile layout and GitHub's contribution calendar.

**English** | [Tiếng Việt](./README-VI.md)

![Version](https://img.shields.io/badge/Version-5.8-0969da?style=flat-square)
![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat-square&logo=css3&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-32-blue?style=flat-square)
![Theme](https://img.shields.io/badge/Theme-Light_%26_Dark-8b5cf6?style=flat-square)
![Daily Wallpaper](https://img.shields.io/badge/Wallpaper-Daily-22c55e?style=flat-square)

[Live Profile](https://online-go.com/user/view/2013582) · [Activity Calendar](https://xuaantruongfw1612.github.io/profile-OGS/public-stats/calendar.html)

## Overview

Profile OGS enhances the appearance and organization of an Online Go Server profile while preserving its original functionality.

The project combines modern CSS, Python, GitHub Actions and GitHub Pages to provide a personalized interface, daily wallpaper rotation and an automatically updated activity calendar.

No browser extension is required for visitors who enable custom profile styling.

## Features

### Profile Design

- Facebook-inspired profile layout.
- Animated cover images.
- Continuous rainbow RGB border.
- Animated ambient background.
- Customizable circular avatar.
- Compact username, rank and country information.
- Custom Facebook link button.
- Responsive desktop, tablet and mobile layouts.
- Light and dark theme support.
- Reduced-motion accessibility support.

### Daily Wallpaper

- Automatically changes the cover image every day.
- Scheduled at midnight, Vietnam time (UTC+7).
- Supports static and animated images.
- Supports JPG, JPEG, PNG, GIF, WebP, AVIF and APNG.
- Automatically discovers images in the wallpaper directory.
- Rotates through wallpapers in filename order.
- Selects the same wallpaper when rerun on the same day, provided the collection remains unchanged.
- Generates a static preview for animated wallpapers.
- Preserves RGB borders and ambient background effects.
- Preserves the original stylesheet in the repository.

### Ratings & Game History

- Custom rating chart colors.
- Color-coded game results:
  - Wins against stronger opponents.
  - Wins against weaker opponents.
  - Losses against stronger opponents.
  - Losses against weaker opponents.
- Customizable result background intensity.
- Integrated section headings and cards.
- Original OGS functionality preserved.

### Activity Calendar

- GitHub-inspired contribution heatmap.
- Daily completed-game counts.
- Multi-year activity tracking.
- Year selector on the right side.
- Automatically hides inactive years.
- Hover tooltips with dates and game counts.
- Five activity intensity levels.
- Ranked and unranked completed games.
- Cancelled and annulled games excluded.
- Leap-year support.
- Standalone calendar hosted on GitHub Pages.

### Localization

The localization module provides translations for 32 OGS languages, with English as the fallback for unsupported languages.

Translations include:

- Calendar titles.
- Month and weekday names.
- Game counts.
- Daily tooltips.
- Activity legends.
- Calendar links.

The `ogs_i18n.py` step and Babel dependency must be enabled in the workflow to activate localization.

## Automatic Updates

The activity calendar retrieves public game history from the OGS API.

Both the activity calendar and daily wallpaper are updated through the same GitHub Actions workflow.

| Setting | Value |
| --- | --- |
| Update frequency | Daily |
| Scheduled time (UTC) | 17:00 |
| Vietnam time (UTC+7) | 00:00 |
| Activity calendar update | Automatic |
| Wallpaper rotation | Automatic |
| Manual updates | Supported |
| Update on push | Supported |
| VPS required | No |
| Private API token | Not required |
| Hosting | GitHub Pages |

The workflow uses the following cron expression:

    0 17 * * *

GitHub Actions may start later than the scheduled time due to runner availability.

Standard GitHub-hosted runners and GitHub Pages are available without additional charges for eligible public repositories.

## Project Structure

    profile-OGS/
    ├── .github/
    │   └── workflows/
    │       └── go-journey.yml
    ├── scripts/
    │   ├── ogs_activity.py
    │   ├── ogs_i18n.py
    │   └── ogs_wallpaper.py
    ├── wallpapers/
    │   └── daily/
    ├── style.css
    ├── README.md
    └── README-VI.md

Automatically generated files:

    public-stats/
    ├── activity.css
    ├── calendar.html
    ├── about.txt
    └── daily-cover-preview.webp

The static wallpaper preview is generated only when an animated wallpaper is selected.

## Installation

1. Fork this repository.
2. Replace the OGS player ID `2013582` with your own ID in the relevant files.
3. Update the GitHub Pages URLs and profile selectors.
4. Customize the social media links.
5. Add your own wallpapers.
6. Open **Settings → Pages**.
7. Select **GitHub Actions** as the deployment source.
8. Enable and run the daily update workflow.
9. Open the generated `public-stats/about.txt` on GitHub Pages.
10. Copy its contents into your OGS profile's About section.
11. Save and refresh your profile.

Make sure custom profile styling is enabled in OGS.

## Wallpaper Management

Add wallpapers to the following directory:

    wallpapers/daily/
    ├── 01.webp
    ├── 02.jpg
    ├── 03.gif
    └── 04.png

If the `daily` directory does not exist, the script uses images directly inside `wallpapers/`.

Only files in the selected directory are included. Nested directories are not scanned.

| Format | Supported |
| --- | --- |
| JPG / JPEG | Yes |
| PNG | Yes |
| GIF | Yes |
| WebP | Yes |
| AVIF | Yes |
| APNG | Yes |

### Rotation Behavior

- Wallpapers are sorted by filename.
- One wallpaper is selected per day.
- All wallpapers are reused in a repeating cycle.
- With 30 wallpapers, the rotation repeats every 30 days.
- With at least two wallpapers and an unchanged collection, consecutive days use different files.
- Adding or removing wallpapers may change the rotation order.
- If the selected directory contains no supported images, the original cover is preserved.

For consistent results, use landscape images with a resolution of at least 1920 × 1080.

Only upload artwork that you have permission to use.

## Customization

Edit the configuration section in `style.css`.

| Variable | Description |
| --- | --- |
| `--cover-image` | Default static cover |
| `--cover-animated` | Default animated cover |
| `--cover-height` | Cover height |
| `--cover-position` | Cover alignment |
| `--cover-glow-speed` | RGB animation duration |
| `--cover-border-width` | RGB border thickness |
| `--avatar-size` | Avatar diameter |
| `--avatar-ring` | Avatar border thickness |
| `--avatar-overlap` | Avatar overlap |
| `--ambient-speed` | Background animation duration |
| `--ambient-blue` | Blue ambient light |
| `--ambient-purple` | Purple ambient light |
| `--ambient-teal` | Teal ambient light |
| `--pd-gap` | Section spacing |
| `--pd-padding` | Card padding |
| `--pd-radius` | Card corner radius |
| `--result-win-stronger` | Win against stronger opponent |
| `--result-win-weaker` | Win against weaker opponent |
| `--result-loss-stronger` | Loss against stronger opponent |
| `--result-loss-weaker` | Loss against weaker opponent |
| `--rating-line` | Rating chart color |

Other configuration files:

| File | Purpose |
| --- | --- |
| `ogs_activity.py` | Calendar generation and appearance |
| `ogs_i18n.py` | Language translations |
| `ogs_wallpaper.py` | Daily wallpaper rotation |
| `go-journey.yml` | Automatic updates and deployment |

The wallpaper script modifies only the deployed copy of `style.css`.

## Technologies

- CSS3
- HTML & Markdown
- Python 3
- Pillow
- Babel (localization)
- OGS Public API
- GitHub Actions
- GitHub Pages

## Limitations

- A modern browser is recommended.
- Custom profile styling must be enabled.
- Embedded calendar interactions depend on OGS HTML and CSS restrictions.
- Embedded language detection depends on the OGS implementation.
- Calendar dates and wallpaper selection use UTC+7.
- Scheduled workflows may be delayed or disabled after prolonged repository inactivity.
- Browser caching may delay wallpaper changes.
- Visitors may need to refresh the profile to see the new wallpaper.
- Invalid or corrupted image files may cause wallpaper generation to fail.
- Future OGS interface changes may require compatibility updates.

## Changelog

### V5.8 — Daily Wallpaper

- Added automatic daily wallpaper rotation.
- Added support for static and animated wallpapers.
- Added static preview generation for animated images.
- Changed the daily update schedule to 00:00 UTC+7.

### V5.7 — Multilingual Calendar

- Added translations for 32 OGS languages.
- Added English fallback.
- Added localized calendar labels and tooltips.

### V5.6 — GitHub Style Calendar

- Redesigned the activity calendar.
- Added a year selector on the right.
- Added single-year calendar display.

### V5.5 — Multi-Year Activity

- Added multi-year activity tracking.
- Automatically hides inactive years.
- Integrated section headings into their cards.

## Author

**Xuân Trường**

- [GitHub](https://github.com/xuaantruongfw1612)
- [OGS](https://online-go.com/user/view/2013582)
- [Facebook](https://www.facebook.com/xuantruongfw1612/)

## Disclaimer

This is an unofficial personal project and is not affiliated with Online Go Server, Facebook or GitHub.

Third-party artwork, characters and media belong to their respective copyright holders.

This project does not modify OGS game rules, matchmaking, ratings or original game data.

---

<div align="center">

**Every game is a step forward.**

Made with passion for Go.

</div>
