
import json
import re
from pathlib import Path

from babel.dates import get_day_names, get_month_names

# ==========================================
# OGS V5.7 - MULTILINGUAL CALENDAR
# ==========================================

OUT = Path('public-stats')
ROOT = '.ogs-ghcal-2013582'

SITE = 'https://xuaantruongfw1612.github.io/profile-OGS'
CALENDAR = SITE + '/public-stats/calendar.html'

# Title | Games | Less | More | Open | Empty | Updated

TRANSLATIONS = {
    'en': 'Activity Calendar|Games|Less|More|View calendar|No completed games|Updated',

    'be': 'Каляндар актыўнасці|Партыі|Менш|Больш|Адкрыць каляндар|Няма завершаных партый|Абноўлена',

    'ca': 'Calendari d’activitat|Partides|Menys|Més|Obre el calendari|No hi ha partides acabades|Actualitzat',

    'cs': 'Kalendář aktivity|Partie|Méně|Více|Otevřít kalendář|Žádné dokončené partie|Aktualizováno',

    'da': 'Aktivitetskalender|Partier|Færre|Flere|Åbn kalender|Ingen afsluttede partier|Opdateret',

    'de': 'Aktivitätskalender|Partien|Weniger|Mehr|Kalender öffnen|Keine abgeschlossenen Partien|Aktualisiert',

    'eo': 'Kalendaro de aktiveco|Partioj|Malpli|Pli|Malfermi kalendaron|Neniuj finitaj partioj|Ĝisdatigita',

    'es': 'Calendario de actividad|Partidas|Menos|Más|Ver calendario|No hay partidas terminadas|Actualizado',

    'eu': 'Jarduera-egutegia|Partidak|Gutxiago|Gehiago|Ireki egutegia|Ez dago amaitutako partidarik|Eguneratuta',

    'et': 'Tegevuskalender|Partiid|Vähem|Rohkem|Ava kalender|Lõpetatud partiisid pole|Uuendatud',

    'el': 'Ημερολόγιο δραστηριότητας|Παρτίδες|Λιγότερες|Περισσότερες|Άνοιγμα ημερολογίου|Δεν υπάρχουν ολοκληρωμένες παρτίδες|Ενημερώθηκε',

    'fi': 'Aktiivisuuskalenteri|Pelit|Vähemmän|Enemmän|Avaa kalenteri|Ei päättyneitä pelejä|Päivitetty',

    'fr': 'Calendrier d’activité|Parties|Moins|Plus|Voir le calendrier|Aucune partie terminée|Mis à jour',

    'he': 'לוח פעילות|משחקים|פחות|יותר|פתיחת הלוח|אין משחקים שהסתיימו|עודכן',

    'hu': 'Aktivitási naptár|Játszmák|Kevesebb|Több|Naptár megnyitása|Nincs befejezett játszma|Frissítve',

    'hr': 'Kalendar aktivnosti|Partije|Manje|Više|Otvori kalendar|Nema završenih partija|Ažurirano',

    'it': 'Calendario attività|Partite|Meno|Più|Apri calendario|Nessuna partita conclusa|Aggiornato',

    'ja': '対局カレンダー|対局数|少|多|カレンダーを開く|終了した対局はありません|更新',

    'ko': '활동 달력|대국 수|적음|많음|달력 열기|완료된 대국 없음|업데이트',

    'nl': 'Activiteitenkalender|Partijen|Minder|Meer|Kalender openen|Geen voltooide partijen|Bijgewerkt',

    'pl': 'Kalendarz aktywności|Partie|Mniej|Więcej|Otwórz kalendarz|Brak zakończonych partii|Zaktualizowano',

    'pt': 'Calendário de atividade|Partidas|Menos|Mais|Ver calendário|Não há partidas concluídas|Atualizado',

    'ro': 'Calendarul activității|Partide|Mai puține|Mai multe|Deschide calendarul|Nicio partidă finalizată|Actualizat',

    'ru': 'Календарь активности|Партии|Меньше|Больше|Открыть календарь|Нет завершённых партий|Обновлено',

    'sr': 'Календар активности|Партије|Мање|Више|Отвори календар|Нема завршених партија|Ажурирано',

    'sv': 'Aktivitetskalender|Partier|Färre|Fler|Öppna kalendern|Inga avslutade partier|Uppdaterad',

    'tr': 'Etkinlik takvimi|Oyunlar|Az|Çok|Takvimi aç|Tamamlanan oyun yok|Güncellendi',

    'uk': 'Календар активності|Партії|Менше|Більше|Відкрити календар|Немає завершених партій|Оновлено',

    'th': 'ปฏิทินกิจกรรม|จำนวนเกม|น้อย|มาก|เปิดปฏิทิน|ไม่มีเกมที่จบแล้ว|อัปเดต',

    'vi': 'Lịch hoạt động|Ván đấu|Ít|Nhiều|Mở lịch|Chưa có ván đấu hoàn thành|Cập nhật',

    'zh-cn': '活动日历|对局数|少|多|查看日历|暂无已结束的对局|更新于',

    'zh-tw': '活動日曆|對局數|少|多|查看日曆|尚無已結束的對局|更新於',
}

KEYS = [
    'title',
    'games',
    'less',
    'more',
    'open',
    'empty',
    'updated'
]


def q(s):
    return json.dumps(str(s), ensure_ascii=False)


# ==========================================
# 01. LANGUAGE DETECTION
# ==========================================

def language_css():

    rules = []

    for code, line in TRANSLATIONS.items():

        locale = {
            'zh-cn': 'zh_Hans',
            'zh-tw': 'zh_Hant'
        }.get(code, code)

        vals = dict(
            zip(KEYS, line.split('|'), strict=True)
        )

        months = get_month_names(
            'abbreviated',
            context='format',
            locale=locale
        )

        if code == 'ca':

            months = dict(enumerate(
                'gen. febr. març abr. maig juny jul. ag. set. oct. nov. des.'.split(),
                1
            ))

        if code == 'vi':

            months = {
                i: f'T{i}'
                for i in range(1,13)
            }

        days = get_day_names(
            'abbreviated' if code == 'en' else 'short',
            context='format',
            locale=locale
        )

        vals.update({
            f'month-{i}': months[i]
            for i in range(1,13)
        })

        vals.update({
            f'day-{i+1}': days[i]
            for i in range(7)
        })

        # English fallback

        selector = ':root' if code == 'en' else (

            f'html:has(script[src*="/locale/{code}."]), '

            f'html[data-ogs57-language="{code}"]'
        )

        rules.append(

            selector + '{'

            + ''.join(
                f'--ogs57-{key}:{q(value)};'
                for key, value in vals.items()
            )

            + '}'
        )

    return '\n'.join(rules)


# ==========================================
# 02. LOCALIZE GENERATED CSS
# ==========================================

def localize_css(css):

    if ROOT not in css:
        raise RuntimeError(
            'V5.6 calendar CSS required'
        )

    original = css

    # Annual game count

    css, titles = re.subn(

        r'--cal-title:\s*"(\d+) ván đấu trong năm (\d{4})";',

        lambda m:
            f'--cal-title:{q(m[2]+" · ")} '
            f'var(--ogs57-games) '
            f'{q(": "+m[1])};',

        css
    )

    # Daily tooltip

    css, days = re.subn(

        r'(--d\d+:)\s*"(\d{2})/(\d{2})/(\d{4}) · (\d+) ván đấu";',

        lambda m:
            f'{m[1]}'
            f'{q(m[4]+"-"+m[3]+"-"+m[2]+" · ")} '
            f'var(--ogs57-games) '
            f'{q(": "+m[5])};',

        css
    )

    # Month names

    css, months = re.subn(

        r'(--m\d+:)\s*"T(1[0-2]|[1-9])";',

        lambda m:
            f'{m[1]}var(--ogs57-month-{m[2]});',

        css
    )

    # Stop if the calendar format changes

    if '--cal-title:' in original and not (
        titles and days and months
    ):

        raise RuntimeError(
            'Calendar data format changed; '
            'refusing unsafe update'
        )

    heading = (
        f'.User .about-markdown h2 > '
        f'a[href="{CALENDAR}#activity-calendar"]'
    )

    extra = f'''

/* OGS V5.7 - TRANSLATED INTERFACE */

{ROOT} .gh-main::before {{

  content: var(
    --cal-readout,
    var(--cal-title, var(--ogs57-empty))
  );
}}


/* Weekdays */

{ROOT} tbody td:first-child {{

  font-size: 0 !important;
}}

{ROOT} tbody td:first-child::after {{

  font: 11px/1.2 system-ui,sans-serif;
}}


/* Legend and calendar link */

{ROOT} .gh-legend span,

{ROOT} .gh-years a[href^="{CALENDAR}"] {{

  font-size: 0 !important;
}}


{ROOT} .gh-legend span:first-of-type::after {{

  content: var(--ogs57-less);

  font-size: 10px;
}}


{ROOT} .gh-legend span:last-of-type::after {{

  content: var(--ogs57-more);

  font-size: 10px;
}}


{ROOT} .gh-years a[href^="{CALENDAR}"]::after {{

  content: var(--ogs57-open);

  font-size: 11px;
}}


/* Calendar heading */

{heading},

html[data-ogs57-page] body > h2 {{

  font-size: 0 !important;

  color: inherit !important;

  text-decoration: none !important;
}}


{heading}::after,

html[data-ogs57-page] body > h2::after {{

  content: var(--ogs57-title);

  font-size: 1.3rem;

  font-weight: 700;
}}


/* Update time */

html[data-ogs57-page] .ogs57-updated::before {{

  content: var(--ogs57-updated) ": ";
}}

'''

    for i in range(1,8):

        extra += (

            f'{ROOT} tbody tr:nth-child({i}) '
            'td:first-child::after'

            '{'

            f'content:var(--ogs57-day-{i});'

            '}\n'
        )

    return (

        css

        + '\n'

        + language_css()

        + '\n'

        + extra
    )


# ==========================================
# 03. STANDALONE CALENDAR LANGUAGE
# ==========================================

def localize_html(html):

    html = html.replace(

        '<html lang="vi">',

        '<html lang="en" data-ogs57-page="standalone">',

        1
    )

    if 'data-ogs57-page' not in html:

        raise RuntimeError(
            'V5.6 standalone HTML required'
        )

    html = html.replace(

        '<title>Lịch hoạt động OGS</title>',

        '<title>Activity Calendar · OGS</title>',

        1
    )

    html = html.replace(

        '<h2>Lịch hoạt động</h2>',

        '<h2 id="activity-calendar">'
        'Activity Calendar</h2>',

        1
    )

    html = re.sub(

        r'<p>Cập nhật:\s*(.*?)</p>',

        r'<p class="ogs57-updated">\1</p>',

        html,

        count=1,

        flags=re.S
    )

    titles = json.dumps(

        {
            k: v.split('|')[0]
            for k,v in TRANSLATIONS.items()
        },

        ensure_ascii=False
    )

    js = '''<script>

const titles = __TITLES__;

const raw = (
    new URLSearchParams(location.search).get('lang')
    || navigator.language
    || 'en'
).toLowerCase().replace(/_/g,'-');

const base = raw.split('-')[0];

let lang = raw;

if (base === 'zh') {

    lang = /(?:^|-)(hant|tw|hk|mo)(?:-|$)/.test(raw)
        ? 'zh-tw'
        : 'zh-cn';

}

else if (base === 'iw') {

    lang = 'he';

}

else if (!Object.hasOwn(titles,lang)) {

    lang = base;

}

// Unsupported language: English

if (!Object.hasOwn(titles,lang)) {

    lang = 'en';

}

document.documentElement.lang = lang;

document.documentElement.dataset.ogs57Language = lang;

document.title = titles[lang] + ' · OGS';

</script>'''.replace(
        '__TITLES__',
        titles
    )

    return html.replace(

        '</head>',

        js + '\n</head>',

        1
    )


# ==========================================
# 04. MAIN
# ==========================================

def main():

    css_path = OUT / 'activity.css'
    about_path = OUT / 'about.txt'
    html_path = OUT / 'calendar.html'

    css = localize_css(
        css_path.read_text(encoding='utf-8')
    )

    html = localize_html(
        html_path.read_text(encoding='utf-8')
    )

    about = about_path.read_text(
        encoding='utf-8'
    ).replace(

        '## Lịch hoạt động',

        f'## [Activity Calendar]'
        f'({CALENDAR}#activity-calendar)',

        1
    )

    css_path.write_text(
        css,
        encoding='utf-8'
    )

    html_path.write_text(
        html,
        encoding='utf-8'
    )

    about_path.write_text(
        about,
        encoding='utf-8'
    )

    print(
        f'Localized calendar: '
        f'{len(TRANSLATIONS)} languages'
    )


if __name__ == '__main__':
    main()
