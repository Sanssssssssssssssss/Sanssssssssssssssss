"""Draw the profile's two handhelds from the existing GitHub stats action output.

Run python3 scripts/render_save.py from a checkout with both source cards.
The only data copied from the cards are validated counts, shares and escaped
language names. All artwork is self-contained for GitHub's image renderer.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from card_data import read_cards

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
COLORS = ('#59ddd0', '#ffb947', '#ff7663', '#a7a1ff', '#c0e474', '#ed91bc')
METRICS = (
    ('stars', 'Stars', 'Total stars'),
    ('commits', 'Commits · 1y', 'Commits in the last year'),
    ('prs', 'Pull requests', 'Total pull requests'),
    ('contribs', 'Repos · 1y', 'Repositories contributed to in the last year'),
)

# The controls and the game world are shared between both orientations.
ART = """<defs>
  <linearGradient id="gold" x2=".17" y2="1">
    <stop stop-color="#ffe18a"/><stop offset=".18" stop-color="#ffcc50"/>
    <stop offset=".72" stop-color="#ffb628"/><stop offset="1" stop-color="#f3981a"/>
  </linearGradient>
  <linearGradient id="rim" x2="0" y2="1">
    <stop stop-color="#314059"/><stop offset="1" stop-color="#111c32"/>
  </linearGradient>
  <linearGradient id="glass" x2="0" y2="1">
    <stop stop-color="#0e293f"/><stop offset="1" stop-color="#092233"/>
  </linearGradient>
  <linearGradient id="night" x2="0" y2="1">
    <stop stop-color="#162843"/><stop offset=".76" stop-color="#225577"/>
    <stop offset="1" stop-color="#477a92"/>
  </linearGradient>
  <linearGradient id="glow">
    <stop stop-color="#ffe19a" stop-opacity="0"/><stop offset="1" stop-color="#ffeca3" stop-opacity=".94"/>
  </linearGradient>
  <linearGradient id="ruby" x2=".3" y2="1">
    <stop stop-color="#ff9166"/><stop offset=".48" stop-color="#fc5335"/><stop offset="1" stop-color="#db3022"/>
  </linearGradient>
  <g id="screw">
    <circle cy="1" r="5" fill="#ffe28d"/><circle r="5" fill="#d78121"/>
    <circle r="3.4" fill="#aa5517"/><path d="M-2 0h4M0-2v4" stroke="#713918" stroke-width="1.5"/>
  </g>
  <g id="pad">
    <circle cy="2" r="48" fill="#ffe08b"/>
    <circle r="48" fill="#ce741d"/><circle cy="2" r="45" fill="#f29b23"/>
    <path id="cross" d="M-13-37Q-13-40-10-40H10Q13-40 13-37V-13H37Q40-13 40-10V10Q40 13 37 13H13V37Q13 40 10 40H-10Q-13 40-13 37V13H-37Q-40 13-40 10V-10Q-40-13-37-13H-13Z" stroke="#11192a" stroke-width="4" fill="#111b2e" transform="translate(0 3)"/>
    <path d="M-13-16V-40H13V-16H39V9H13V34H-13V9H-39V-16Z" fill="url(#rim)" stroke="#11192a" stroke-width="2" stroke-linejoin="round"/>
    <path d="M-11-37H11M-36-13h22m28 0h22" stroke="#54617a" stroke-width="2"/>
    <circle cy="-3" r="9" fill="#121c30" stroke="#384662" stroke-width="1.5"/>
    <g fill="#788398">
      <path d="M0-33l6 7h-12zM0 27l6-7h-12zM-31-3l7 6V-9zM31-3l-7 6V-9z"/>
    </g>
  </g>
  <g id="button">
    <circle r="24.5" cy="2" fill="#ffe58a"/>
    <circle r="24.5" fill="#af501d"/><circle r="22" cy="1" fill="#75251d"/>
    <circle r="20" cy="-2" fill="url(#ruby)" stroke="#75251d" stroke-width="2"/>
    <path d="M-15-8q3-9 13-10" stroke-linecap="round" stroke-width="3" stroke="#ffba86" fill="none"/>
  </g>
  <g id="select">
    <rect x="-14" y="-4" width="28" height="11" rx="6" fill="#ffdf83"/>
    <rect x="-14" y="-6" width="28" height="11" rx="6" fill="#7d451e"/>
    <rect x="-12" y="-5" width="24" height="8" rx="4" fill="#142037"/>
    <rect x="-11" y="-5" width="22" height="5" rx="3" fill="#425064"/>
  </g>
  <g id="power">
    <rect width="28" height="10" x="-14" y="-5" rx="5" fill="#ffdf87"/>
    <rect width="28" height="9" x="-14" y="-6" rx="5" fill="#904a1d"/>
    <rect width="20" height="5" x="-10" y="-4" rx="2.5" fill="#183439"/>
    <rect width="14" height="5" x="-4" y="-4" rx="2.5" fill="#46eed2"/>
    <path d="M1-3h6" stroke="#c8fff7" stroke-width="1.5"/>
  </g>
  <g id="speaker">
    <path d="M-20 0v8M-10-7v22M0-12v32M10-7v22M20 0v8" stroke="#ffdc81" stroke-width="6" stroke-linecap="round"/>
    <path d="M-20-2v8M-10-9v22M0-14v32M10-9v22M20-2v8" stroke="#723821" stroke-width="6" stroke-linecap="round"/>
    <path d="M-20-2v6M-10-9v20M0-14v30M10-9v20M20-2v6" stroke="#472630" stroke-width="3" stroke-linecap="round"/>
  </g>
  <g id="robot" shape-rendering="crispEdges">
    <path fill="#081624" d="M13 0h7v7h-2v3h10v4h4v14h-5v4h-5v4H9v-4H5v-4H0V14h4v-4h11V7h-2z"/>
    <path fill="#ffc13f" d="M15 2h3v3h-3zM16 5h1v6h-1zM5 11h22v2h2v14h-2v3H5v-2H3V13h2z"/>
    <path fill="#fff5ad" d="M5 12h20v2H5zM4 14h2v11H4z"/>
    <path fill="#e17920" d="M2 17h2v9H2zM28 17h3v9h-3zM6 28h21v2H6z"/>
    <path fill="#072437" d="M7 16h18v10H7z"/>
    <path fill="#7cead6" d="M10 19h4v4h-4zM18 19h4v4h-4z"/>
    <path fill="#f2543d" d="M8 31h15v4H8zM23 33h5v-2h8v3h-5v2h-8z"/>
  </g>
  <g id="heart" shape-rendering="crispEdges">
    <path fill="#922d38" d="M0 2h2V0h5v2h2V0h5v2h2v6h-2v2h-2v2h-2v2H9v2H7v-2H5v-2H3v-2H1V8H0Z"/>
    <path fill="#ff634a" d="M0 2h2V0h4v2h4V0h4v2h2v5h-2v2h-2v2h-2v2H6v-2H4V9H2V7H0Z"/>
    <path fill="#ffe1b7" d="M2 2h3v2H2z"/>
  </g>
  <g id="coast" shape-rendering="crispEdges">
    <path fill="#91c8df" d="M2 17h2v2H2zM33 30h2v2h-2zM51 8h2v2h-2zM86 19h2v2h-2zM126 9h2v2h-2zM192 17h2v2h-2zM228 12h2v2h-2zM252 20h2v2h-2z"/>
    <path fill="#ffdf81" d="M19 8h2v3h3v2h-3v3h-2v-3h-3v-2h3zM211 22h2v3h3v2h-3v3h-2v-3h-3v-2h3z"/>
    <path fill="#ffe0a1" d="M102 5h5v3h-3v7h3v3h7v-2h2v5h-3v3h-11v-2h-3v-3h-2v-9h2V7h3z"/>
    <path fill="#15384d" d="M20 50v-6h12v-4h15v-4h20v4h13v-5h12v-3h14v4h19v-3h8v-6h11v3h16v6h18v-6h15v5h16v8h50v7z"/>
    <path fill="#11283a" d="M0 50v-3h45v-3h14v-3h30v4h14v-3h33v-3h14V30h6v-3h3v4h4v4h12V17h-2v-2h2V9h3V6h3V3h2v3h4v3h2v6h2v2h-2v18h9v4h11v4h35v4h16v3z"/>
    <path fill="url(#glow)" d="M125 6l53 5v3l-53 9z"/>
    <path fill="#ffe08a" d="M177 10h10v5h-10zM177 18h7v17h-7zM152 33h4v3h-4zM159 33h4v3h-4z"/>
    <path fill="#fd5835" d="M178 7h7v2h-7zM177 23h7v6h-7zM151 29h10v2h-10z"/>
    <path fill="#20828e" d="M0 48h93v2H0zM60 45h56v2H60zM118 48h60v2h-60zM88 43h29v1H88zM222 46h43v4h-43z"/>
    <path fill="#f8c970" d="M84 46h14v1H84zM101 48h9v1h-9zM112 45h5v1h-5zM181 43h5v1h-5z"/>
  </g>
</defs>"""

def use(part, x, y, transform=''):
    return f'<use xlink:href="#{part}" transform="translate({x} {y}) {transform}"/>'


def rect(x, y, w, h, color, r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'


def text(x, y, label, size, color, anchor="start", weight=500, fit=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="{anchor}"{fit}>{escape(label)}</text>')


def hardware(mobile):
    w, h = (396, 470) if mobile else (960, 304)
    x, y, sw, sh = (24, 28, 348, 304) if mobile else (140, 33, 680, 230)
    radius = 32 if mobile else 48
    body = [
        rect(3, 8, w-6, h-10, '#121b27', radius+3),
        rect(6, 9, w-12, h-11, '#753715', radius),
        rect(6, 7, w-12, h-17, '#c06517', radius),
        rect(5, 3, w-10, h-20, '#272632', radius),
        rect(8, 6, w-16, h-26, '#e48820', radius-3),
        rect(8, 6, w-16, h-31, '#ffeaa4', radius-3),
        rect(9, 11, w-18, h-37, 'url(#gold)', radius-5),
        rect(x-13, y-12, sw+26, sh+28, '#ffdd77', 23),
        rect(x-13, y-14, sw+26, sh+28, '#72391c', 23),
        rect(x-11, y-12, sw+22, sh+24, '#101928', 21),
        rect(x-10, y-10, sw+20, sh+18, 'url(#rim)', 20),
        rect(x-3, y-3, sw+6, sh+6, '#061322', 13),
    ]
    if mobile:
        body += [
            use('pad', 72, 397, 'scale(.89)'),
            use('button', 300, 412), use('button', 348, 380),
            use('select', 178, 411, 'rotate(-12)'), use('select', 218, 411, 'rotate(-12)'),
            use('power', 198, 370), use('speaker', 243, 374, 'scale(.55) rotate(-18)'),
            use('screw', 138, 392), use('screw', 269, 392)
        ]
    else:
        body += [
            use('screw', 37, 37), use('screw', 923, 37),
            use('screw', 37, 251), use('screw', 923, 251),
            use('power', 68, 54), use('pad', 68, 137),
            use('select', 50, 215, 'rotate(-19)'), use('select', 87, 215, 'rotate(-19)'),
            use('button', 868, 146), use('button', 916, 114),
            use('speaker', 891, 211, 'rotate(24)'),
        ]
    return w, h, (x, y, sw, sh), body


# Pixel lettering used for the save slot and counters. One hex digit per row.
GLYPHS = {
    'S':'f88f11f', 'A':'699f999', 'V':'9999966', 'E':'f88e88f',
    '0':'6999996', '1':'2622227', '2':'e11688f', '3':'e11611e',
    '4':'99af111', '5':'f88e11e', '6':'688e996', '7':'f112244',
    '8':'6996996', '9':'6997116', ',':'00000624', ' ':'0000000',
}


def pixel_text(x, y, label, unit, color, centered=False):
    cursor = -(5*len(label)-1)/2 if centered else 0
    pixels = []
    for char in label:
        for row, mask in enumerate(GLYPHS[char]):
            for column in range(4):
                if int(mask, 16) & (8 >> column):
                    pixels.append(f'M{cursor+column:g} {row}h1v1h-1z')
        cursor += 5
    return (f'<path transform="translate({x} {y}) scale({unit:g})" '
            f'fill="{color}" d="{"".join(pixels)}"/>')


def header(width, mobile):
    # The lighthouse is at x=182 in the 260 pixel coastline sprite.
    return [
        rect(0, 0, width, 50, 'url(#night)'),
        f'<clipPath id="horizon">{rect(215, 0, width-215, 50, "#fff")}</clipPath>',
        '<g clip-path="url(#horizon)">',
        use('coast', width-220 if mobile else width-248, 0),
        '</g>',
        use('robot', 15, 6),
        pixel_text(60, 16, 'SAVE 01', 2.65, '#fff1cd'),
        *(use('heart', (158+19*i) if mobile else (165+21*i), 17) for i in range(3)),
        rect(0, 50, width, 2, '#27526a'),
    ]


def activity(counts, width, mobile):
    columns = 2 if mobile else 4
    step = (width-14)/columns
    for i, (key, caption, _) in enumerate(METRICS):
        row, col = divmod(i, columns)
        cx = 7 + (col+.5)*step
        top = 65+row*62 if mobile else 69
        digits = f'{counts[key]:,}'
        size = min(3.4 if mobile else 4.15, (step-12)/(5*len(digits)-1))
        yield pixel_text(cx, top+round((29-7*size)/2), digits, size, '#ffda7c', True)
        yield text(cx, top+47 if mobile else top+53, caption,
                   15.5 if mobile else 17, '#e3f4f4', 'middle', 600)
        if col:
            yield rect(cx-step/2, top+4, 1.5, 40, '#315365')


def legend(languages, width, mobile):
    padding = 14 if mobile else 21
    bar = 190 if mobile else 140
    span = width-2*padding
    total = sum(share for _, share in languages)
    # Rounded percentages can add up to 100.01. Keep the labels, normalize only the strip.
    start = padding
    for (_, share), color in zip(languages, COLORS):
        length = span*share/total
        if length:
            yield rect(round(start, 2), bar, round(max(length-1, .25), 2), 10, color, 1)
        start += length
    columns = 2 if mobile else 3
    gap = 14 if mobile else 26
    cell = (span+gap)/columns
    size = 14.5 if mobile else 16.5
    for i, ((name, share), color) in enumerate(zip(languages, COLORS)):
        row, col = divmod(i, columns)
        left, right = round(padding+col*cell), round(padding+(col+1)*cell-gap)
        baseline = bar+(36 if mobile else 40)+row*29
        yield rect(left, baseline-10, 9, 9, color, 1)
        label = 'Jupyter' if mobile and name == 'Jupyter Notebook' else name
        room = right-left-14-size*(3.8 if share>=10 else 3.35)
        fit = ''
        if len(label)*size*.53 > room:
            fit = f' textLength="{room:.1f}" lengthAdjust="spacingAndGlyphs"'
        yield text(left+14, baseline, label, size, '#eff6ef', weight=600, fit=fit)
        yield text(right, baseline, f'{share:.2f}%', size, '#c4dbe3', 'end')


def render(counts, languages, mobile):
    w, h, (x, y, sw, sh), case = hardware(mobile)
    details = [f'{title} {counts[key]:,}' for key, _, title in METRICS]
    shares = [f'{name} {share:.2f}%' for name, share in languages]
    description = '. '.join(details) + '. Shares among displayed languages. ' + ', '.join(shares)
    return '\n'.join([
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',
        '<title id="title">Sans · GitHub save 01</title>', f'<desc id="desc">{escape(description)}</desc>',
        ART, *case,
        f'<clipPath id="screen">{rect(0, 0, sw, sh, "#fff", 10)}</clipPath>',
        f'<g transform="translate({x} {y})" clip-path="url(#screen)" font-family="Arial, Helvetica, sans-serif">',
        rect(0, 0, sw, sh, 'url(#glass)'),
        *header(sw, mobile), *activity(counts, sw, mobile), *legend(languages, sw, mobile),
        '</g></svg>', ''
    ])


if __name__ == '__main__':
    counts, languages = read_cards(ASSETS)
    for mobile, path in [(False, 'save.svg'), (True, 'save-mobile.svg')]:
        (ASSETS / path).write_text(render(counts, languages, mobile), encoding='utf-8', newline='\n')
