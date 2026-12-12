
# Profile OGS

A modern, personalized profile theme for Online Go Server (OGS), inspired by Facebook's profile layout and GitHub's contribution calendar.

**English** | [Tiếng Việt](./README-VI.md)

![CSS](https://img.shields.io/badge/CSS-1572B6?style=flat-square&logo=css3&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-32-blue?style=flat-square)
![Theme](https://img.shields.io/badge/Theme-Light_%26_Dark-8b5cf6?style=flat-square)

[Live Profile](https://online-go.com/user/view/2013582) · [Activity Calendar](https://xuaantruongfw1612.github.io/profile-OGS/public-stats/calendar.html)

## Overview

Profile OGS enhances the appearance and organization of an OGS profile while preserving its original functionality.

The project uses modern CSS, Python, GitHub Actions and GitHub Pages to provide a personalized interface and an automatically updated activity calendar.

No browser extension is required for visitors who enable custom profile styling.

## Features

### Profile Design

- Facebook-inspired profile layout.
- Animated GIF or WebP cover image.
- Continuous rainbow RGB border.
- Animated ambient background.
- Customizable circular avatar.
- Compact username, rank and country information.
- Custom Facebook link button.
- Responsive desktop, tablet and mobile layouts.
- Light and dark theme support.
- Reduced-motion accessibility support.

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

The localization module supports 32 OGS languages, with English as the fallback for unsupported languages.

Translations include calendar titles, month names, weekdays, game counts, tooltips and legends.

The `ogs_i18n.py` step must be enabled in the workflow to activate localization.

## Automatic Updates

The calendar retrieves public game history from the OGS API.

| Setting | Value |
| --- | --- |
| Update frequency | Daily |
| Scheduled time | 23:17 UTC |
| Vietnam time | 06:17 UTC+7 |
| Manual updates | Supported |
| Update on push | Supported |
| VPS required | No |
| Private API token | Not required |
| Hosting | GitHub Pages |

Standard GitHub-hosted runners and GitHub Pages are available without additional charges for eligible public repositories.

## Project Structure

    profile-OGS/
    ├── .github/
    │   └── workflows/
    │       └── go-journey.yml
    ├── scripts/
    │   ├── ogs_activity.py
    │   └── ogs_i18n.py
    ├── wallpapers/
    ├── style.css
    ├── README.md
    └── README-VI.md

Automatically generated files:

    public-stats/
    ├── activity.css
    ├── calendar.html
    └── about.txt

## Installation

1. Fork this repository.
2. Replace the OGS player ID `2013582` with your own ID in the relevant files.
3. Update the GitHub Pages URLs and profile selectors.
4. Open **Settings → Pages**.
5. Select **GitHub Actions** as the deployment source.
6. Enable and run the activity calendar workflow.
7. Open the generated `public-stats/about.txt` on GitHub Pages.
8. Copy its contents into your OGS profile's About section.
9. Save and refresh your profile.

Make sure custom profile styling is enabled in OGS.

## Customization

Edit the configuration section in `style.css`.

| Variable | Description |
| --- | --- |
| `--cover-image` | Static cover |
| `--cover-animated` | Animated cover |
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

- `ogs_activity.py`: Calendar design and activity colors.
- `ogs_i18n.py`: Language translations.
- `go-journey.yml`: Automatic update schedule.

## Technologies

- CSS3
- HTML & Markdown
- Python 3
- Babel
- OGS Public API
- GitHub Actions
- GitHub Pages

## Limitations

- A modern browser is recommended.
- Custom profile styling must be enabled.
- Calendar interactions depend on OGS HTML and CSS restrictions.
- Embedded language detection depends on the OGS implementation.
- Calendar dates use UTC+7.
- Scheduled workflows may be delayed or disabled after prolonged repository inactivity.
- Future OGS interface changes may require compatibility updates.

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
