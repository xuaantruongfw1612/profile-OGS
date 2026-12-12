
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

from PIL import Image

# ==========================================
# OGS V5.8 - DAILY WALLPAPER
# ==========================================

VN = timezone(timedelta(hours=7))

SITE = Path('_site')

EXTENSIONS = {
    '.jpg',
    '.jpeg',
    '.png',
    '.gif',
    '.webp',
    '.avif',
    '.apng'
}


# ==========================================
# 01. IMAGE URL
# ==========================================

def css_url(site, path):

    relative = path.relative_to(site).as_posix()

    encoded = quote(relative, safe='/')

    return f'url("./{encoded}")'


# ==========================================
# 02. SELECT DAILY WALLPAPER
# ==========================================

def apply_daily_cover(site, today=None):

    today = today or datetime.now(VN).date()

    folder = site / 'wallpapers'

    # Optional dedicated wallpaper collection

    if (folder / 'daily').is_dir():

        folder = folder / 'daily'

    if not folder.is_dir():

        print('Wallpaper folder not found.')
        print('Keeping original cover.')

        return None

    images = sorted(

        (
            p for p in folder.iterdir()

            if p.is_file()
            and p.suffix.lower() in EXTENSIONS
        ),

        key=lambda p: (
            p.name.casefold(),
            p.name
        )
    )

    if not images:

        print('No wallpapers found.')
        print('Keeping original cover.')

        return None

    # Same date = same wallpaper
    # Next date = next wallpaper

    index = today.toordinal() % len(images)

    selected = images[index]

    static = css_url(site, selected)

    animated = 'none'


    # ======================================
    # 03. ANIMATED IMAGE SUPPORT
    # ======================================

    with Image.open(selected) as image:

        if getattr(image, 'is_animated', False):

            animated = css_url(
                site,
                selected
            )

            # Generate a static first frame
            # for reduced-motion users

            image.seek(0)

            frame = image.convert('RGBA')

            frame.thumbnail(
                (1920, 1080),
                Image.Resampling.LANCZOS
            )

            preview = (
                site
                / 'public-stats'
                / 'daily-cover-preview.webp'
            )

            preview.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            frame.save(
                preview,
                'WEBP',
                quality=85
            )

            static = css_url(
                site,
                preview
            )

        else:

            image.load()


    # ======================================
    # 04. UPDATE DEPLOYED CSS ONLY
    # ======================================

    css_path = site / 'style.css'

    css = css_path.read_text(
        encoding='utf-8'
    )

    variables = {

        '--cover-image': static,

        '--cover-animated': animated
    }

    for name, value in variables.items():

        pattern = (
            r'(?m)^([ \t]*'
            + re.escape(name)
            + r':[ \t]*)[^;\r\n]*;'
        )

        css, count = re.subn(

            pattern,

            lambda match:
                match.group(1)
                + value
                + ';',

            css,

            count=1
        )

        if count != 1:

            raise RuntimeError(
                f'CSS variable not found: {name}'
            )

    css_path.write_text(
        css,
        encoding='utf-8'
    )


    # ======================================
    # 05. LOG
    # ======================================

    print('================================')

    print('OGS Daily Wallpaper V5.8')

    print(f'Date: {today}')

    print(f'Available wallpapers: {len(images)}')

    print(f'Selected wallpaper: {selected.name}')

    print(f'Animated: {animated != "none"}')

    print('Updated deployed style.css')

    print('================================')

    return selected


# ==========================================
# 06. MAIN
# ==========================================

if __name__ == '__main__':

    apply_daily_cover(SITE)
