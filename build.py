"""Generate the offline-ready deck. Python 3 standard library only."""
import html
import re
from pathlib import Path

from qr import qr_svg
from slide_source import load_deck

ROOT = Path(__file__).resolve().parent


def esc(value):
    return html.escape(str(value), quote=True)


def lines(value):
    return esc(value).replace('\n', '<br>')


LOGO = '''<svg viewBox="0 0 170.08 85.04" role="img" aria-label="DEVK"><path fill="#008746" d="M0 0h170.08v85.04H0z"/><g fill="#fff"><path d="M28.35 56.69V28.35H41c3 0 7.84 0 10.6 3s2.93 8.15 2.93 11c0 12.12-6.3 14.29-14.53 14.25zm8.28-5.13h2.75a12.25 12.25 0 0 0 2.88-.29c3.14-.73 3.89-2.83 4.23-5a27.32 27.32 0 0 0 .26-3.91 24.59 24.59 0 0 0-.3-4.36 6.33 6.33 0 0 0-1.4-3.3c-1.47-1.6-3.77-1.56-5.4-1.56h-3v18.42z"/><path d="M79.93 56.69H60.16V28.35h18.79v4.81H68.08v6.04H78.6v4.71H68.07v7.19h11.86v5.59z"/><path d="M103.29 56.69H91.44l-8-28.34H92l4.41 17.9c.52 2 .64 2.61 1.08 5.1.54-2.64.72-3.1 1.2-4.89l4.85-18.11h7.75l-7.95 28.34z"/><path d="M132.01 38.71l9.72 17.98h-8.2l-6.42-12.04-3.45 4.23v7.81h-8.17V28.35h8.17v11.76l8.84-11.76h8.02l-8.51 10.36z"/></g></svg>'''


def render_platform(diagram):
    products = ''.join(f'<div class="product-cluster">{esc(label)}</div>' for label in diagram['products'])
    cross_cutting = ''.join(f'<div class="cross-cutting-topic">{esc(label)}</div>' for label in diagram['crossCutting'])
    capabilities = []
    for label in diagram['capabilities']:
        highlighted = label == diagram['highlight']
        badge = '<span class="devrel-badge">DevRel</span>' if highlighted else ''
        capabilities.append(f'<div class="platform-capability{" is-devrel" if highlighted else ""}">{badge}<span>{esc(label)}</span></div>')
    main = f'''<div class="platform-main">
      <div class="platform-landscape"><div class="product-and-sales"><div class="product-clusters">{products}</div><div class="sales-platform">{esc(diagram['salesPlatform'])}</div></div><div class="cross-cutting">{cross_cutting}</div></div>
      <div class="platform-foundation"><h2>{esc(diagram['foundation'])}</h2><div class="platform-capabilities">{''.join(capabilities)}</div></div>
    </div>'''
    on_premise = f'<div class="on-premise-teams">{esc(diagram["onPremise"])}</div>' if 'onPremise' in diagram else ''
    label = 'Produkt-Cluster, Vertriebs-/Verkaufsplattform und Bausteine der Internal Developer Platform' + (f', daneben {diagram["onPremise"]}' if on_premise else '')
    return f'''<div class="platform-diagram{" has-on-premise" if on_premise else ""}" role="group" aria-label="{esc(label)}">
      {main}{on_premise}
    </div>'''


def _xmas_tree(x, y, scale=1):
    return f'<use href="#xm-tree" transform="translate({x} {y}) scale({scale})"/>'


def _xmas_deer(x, y, mirrored=False):
    flip = ' scale(-1 1)' if mirrored else ''
    return f'<g class="xm-gallop"><use href="#xm-deer" transform="translate({x} {y}){flip}"/></g>'


def render_xmas_frame():
    """Decorative, motion-only frame for the title slide: Cologne Cathedral, snowfall, trees and reindeer."""
    lights = ('<circle class="xl xl-a" cx="22" cy="24" r="2.4" fill="#fdc75f"/><circle class="xl xl-b" cx="37" cy="30" r="2.4" fill="#ff6b5e"/>'
              '<circle class="xl xl-c" cx="17" cy="42" r="2.4" fill="#fff"/><circle class="xl xl-a" cx="42" cy="46" r="2.4" fill="#4ebaaf"/>'
              '<circle class="xl xl-b" cx="28" cy="40" r="2.4" fill="#fdc75f"/><circle class="xl xl-c" cx="12" cy="57" r="2.4" fill="#ff6b5e"/>'
              '<circle class="xl xl-a" cx="30" cy="56" r="2.4" fill="#fff"/><circle class="xl xl-b" cx="48" cy="58" r="2.4" fill="#fdc75f"/>')
    defs = f'''<svg class="xm-defs" width="0" height="0" focusable="false"><defs>
      <symbol id="xm-tree" viewBox="0 0 60 72" width="60" height="72" overflow="visible"><rect x="26" y="61" width="8" height="10" fill="#6b4226"/>
        <path d="M30 6 13 28h8L7 46h10L2 63h56L43 46h10L39 28h8z" fill="#00a656" stroke="#005437" stroke-width="1.5" stroke-linejoin="round"/>
        <path d="M30 6 22 16c3 2 6-1 8 1 2-2 5 1 8-1zM13 28c4 2 8-1 11 1 3-2 8 1 12-1 4 2 8-1 11 1M7 46c5 2 9-1 13 1 4-2 8 1 12-1 4 2 9-1 13 1 3-1 5 0 8-1M2 63c6 2 11-1 16 1 5-2 10 1 15-1 6 2 11-1 16 1 3-1 6 0 9-1" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity=".9"/>
        {lights}<path class="xm-star" d="m30-3 2.6 5.4 5.9.8-4.3 4.1 1 5.9L30 10.4l-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z" fill="#fdc75f"/></symbol>
      <symbol id="xm-deer" viewBox="0 0 90 60" width="90" height="60" overflow="visible">
        <g fill="none" stroke="#7a4b24" stroke-width="2.4" stroke-linecap="round"><path d="M63 11 60 1M61 5l-5-4M61 7l-6 1M65 10l4-9M67 4l5-2M66 7l6 1"/></g>
        <g fill="none" stroke="#b07a45" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"><path d="m54 40 8 9 7 2M49 42l4 10 5 5M23 40l-10 7-8 1M27 42l-4 10-5 4M17 30l-7-4"/></g>
        <ellipse cx="37" cy="34" rx="22" ry="10" fill="#c48a52"/><ellipse cx="38" cy="39" rx="14" ry="3.5" fill="#f1dcb8"/>
        <path d="m50 29 9-15 9 3-7 20z" fill="#c48a52"/><ellipse cx="69" cy="17" rx="9" ry="5.5" fill="#c48a52" transform="rotate(12 69 17)"/>
        <path d="m60 13-5-6 8 3z" fill="#a36d3c"/><circle cx="66" cy="15" r="1.3" fill="#273b32"/>
        <circle class="xm-nose" cx="77.5" cy="19" r="3" fill="#e8473f"/><path d="M51 31c3 3 7 4 10 2" fill="none" stroke="#e8473f" stroke-width="3" stroke-linecap="round"/><circle cx="56" cy="34.5" r="1.8" fill="#fdc75f"/></symbol>
    </defs></svg>'''
    # Cologne Cathedral: twin west towers with openwork spires, nave, crossing turret and choir buttresses.
    def tower(x):
        return (f'<rect x="{x}" y="330" width="92" height="390"/><rect x="{x + 9}" y="255" width="74" height="80"/>'
                f'<path d="M{x + 14} 258 {x + 46} 18l32 240z"/><path d="M{x + 46} 18v-16M{x + 40} 8h12" stroke="currentColor" stroke-width="3"/>'
                f'<path d="M{x - 3} 334 {x + 6} 262l9 72zM{x + 77} 334l9-72 9 72zM{x + 7} 258l6-58 6 58zM{x + 73} 258l6-58 6 58z"/>'
                + ''.join(f'<path d="M{x + 46 - 32 * (y - 18) / 240:.1f} {y}l-7-3 4-7zM{x + 46 + 32 * (y - 18) / 240:.1f} {y}l7-3-4-7z"/>' for y in range(70, 250, 30))
                + f'<g fill="#1b5998"><path d="M{x + 18} 470v-60q12-22 24 0v60zM{x + 50} 470v-60q12-22 24 0v60zM{x + 30} 610v-80q16-26 32 0v80zM{x + 25} 320v-40q8-14 16 0v40zM{x + 51} 320v-40q8-14 16 0v40z"/>'
                + ''.join(f'<path d="M{x + 46} {y}l-5 -18 5 -8 5 8z"/>' for y in (240, 190, 145, 100))
                + '</g>')
    nave_spikes = ''.join(f'<path d="M{x} 470l6-46 6 46z"/>' for x in range(400, 640, 32))
    dom = f'''<svg class="xm-dom" viewBox="0 0 700 720" focusable="false"><g fill="currentColor">
      {tower(100)}{tower(282)}<path d="M192 720V400l45-70 45 70v320z"/><path d="M192 400h90" stroke="currentColor" stroke-width="2"/>
      <rect x="374" y="470" width="300" height="250"/><path d="M374 470l12-48h276l12 48z"/>{nave_spikes}
      <path d="M512 425 524 300l12 125z"/><path d="M524 300v-14" stroke="currentColor" stroke-width="3"/>
      <g fill="#1b5998"><circle cx="237" cy="470" r="24"/><path d="M220 720v-120q17-36 34 0v120z"/>{''.join(f'<path d="M{x} 640v-90q10-22 20 0v90z"/>' for x in range(394, 660, 46))}</g>
    </g></svg>'''
    # Santa in his sleigh, pulled by three reindeer, flying across the sky and waving.
    team = ''.join(_xmas_deer(x, y) for x, y in ((250, 22), (345, 10), (440, 0)))
    santa = f'''<svg viewBox="0 -10 540 110" width="540" height="110" focusable="false">
      <path class="xm-trail" d="M0 70q30-18 60-6t60-4" fill="none" stroke="#fdc75f" stroke-width="2.5" stroke-dasharray="2 9" stroke-linecap="round"/>
      <path d="M150 52 270 50M150 52l100-14 100-8 92-10" fill="none" stroke="#7a4b24" stroke-width="1.6"/>
      <g class="xm-sleigh">
        <path d="M18 90h108q16 0 18-14" fill="none" stroke="#fdc75f" stroke-width="4" stroke-linecap="round"/>
        <path d="M44 90v-12M100 90v-12" stroke="#fdc75f" stroke-width="3"/>
        <ellipse cx="48" cy="40" rx="20" ry="18" fill="#8a5a2b"/><rect x="34" y="20" width="16" height="14" fill="#4ebaaf"/><path d="M42 20v14M34 27h16" stroke="#fdc75f" stroke-width="2.5"/>
        <rect x="52" y="16" width="14" height="16" fill="#fdc75f" transform="rotate(10 59 24)"/>
        <ellipse cx="96" cy="44" rx="17" ry="18" fill="#d62828"/><path d="M80 52h32" stroke="#fff" stroke-width="5"/><path d="M80 52h32" stroke="#273b32" stroke-width="2"/>
        <circle cx="100" cy="22" r="10" fill="#f3c9a5"/>
        <path d="M89 24q2 18 12 20 10-2 11-20-6 5-11 4-6 1-12-4z" fill="#fff"/><circle cx="105" cy="21" r="1.3" fill="#273b32"/><circle cx="109" cy="25" r="2" fill="#e9967a"/>
        <path d="M89 17q6-16 22-10l6 12q-14-6-28-2z" fill="#d62828"/><path d="M88 18q12-6 26-1" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/><circle cx="118" cy="20" r="4" fill="#fff"/>
        <g class="xm-wave"><path d="M86 38q-10-8-12-22" fill="none" stroke="#d62828" stroke-width="7" stroke-linecap="round"/><circle cx="74" cy="14" r="4.5" fill="#273b32"/></g>
        <path d="M108 46q12 2 40 6" fill="none" stroke="#d62828" stroke-width="6" stroke-linecap="round"/><circle cx="148" cy="52" r="4" fill="#273b32"/>
        <path d="M10 58q-4 20 16 28h96q24 0 28-34l10-4-4-6-18 6q-6 26-24 28H40q-14-2-14-18z" fill="#c8102e" stroke="#8c0a1f" stroke-width="2" stroke-linejoin="round"/>
        <path d="M24 60q0 14 14 16h60" fill="none" stroke="#fdc75f" stroke-width="2.5" stroke-linecap="round"/>
      </g>{team}</svg>'''
    top = ''.join(_xmas_tree(t * 200 + 20, 4, .78) + _xmas_deer(t * 200 + 95, 6) for t in range(16))
    bottom = ''.join(_xmas_tree(t * 200 + 120, 8, .8) + _xmas_deer(t * 200 + 100, 12, mirrored=True) for t in range(16))
    side = ''.join(_xmas_tree(4, 18 + n * 98, .7) for n in range(8))
    return f'''<div class="xmas" aria-hidden="true">{defs}{dom}
      <div class="xm-santa"><div class="xm-santa-bob">{santa}</div></div>
      <div class="xm-snow xm-snow-far"></div><div class="xm-snow xm-snow-mid"></div><div class="xm-snow xm-snow-near"></div>
      <div class="xm-band xm-band-top"><svg viewBox="0 0 3200 66" width="3200" height="66" focusable="false">{top}</svg></div>
      <div class="xm-side xm-side-left"><svg viewBox="0 0 52 790" width="52" height="790" focusable="false">{side}</svg></div>
      <div class="xm-side xm-side-right"><svg viewBox="0 0 52 790" width="52" height="790" focusable="false">{side}</svg></div>
      <div class="xm-drift"></div>
      <div class="xm-band xm-band-bottom"><svg viewBox="0 0 3200 76" width="3200" height="76" focusable="false">{bottom}</svg></div>
    </div>'''


def render_table(table):
    """Comparison table; the chosen column is highlighted and badged."""
    chosen = [cell == table['chosen'] for cell in table['header']]
    badge = '<span class="choice-badge">Unsere Wahl</span>'

    def mark(i):
        return ' class="is-chosen"' if chosen[i] else ''

    head = ''.join(f'<th scope="col"{mark(i)}>{badge if chosen[i] else ""}{esc(cell)}</th>'
                   for i, cell in enumerate(table['header']))
    body = ''.join('<tr>' + ''.join(f'<th scope="row">{esc(cell)}</th>' if i == 0 else f'<td{mark(i)}>{esc(cell)}</td>'
                                    for i, cell in enumerate(row)) + '</tr>' for row in table['rows'])
    return f'<table class="comparison-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def render_note_text(text):
    paragraphs = []
    for paragraph in re.split(r'\n[ \t]*\n+', text):
        label, separator, content = paragraph.partition(': ')
        if label == 'Sprecher' and separator:
            paragraphs.append(f'<p class="note-speaker"><strong>{lines(paragraph)}</strong></p>')
        elif label.startswith('Übergabe an ') and separator:
            paragraphs.append(f'<p class="note-handoff"><strong>{esc(label)}:</strong> {lines(content)}</p>')
        else:
            paragraphs.append(f'<p>{lines(paragraph)}</p>')
    return ''.join(paragraphs)


def render_slide(slide, index, total, speakers):
    layout = slide['layout']
    backup = ' · Backup' if slide.get('backup') else ''
    minute = f'{slide["minutes"]} Min.' if slide['minutes'] else 'Optional'
    notes = f'''<aside class="speaker-notes" aria-label="Sprechernotizen"><p class="note-meta">{esc(slide['chapter'])} · {minute}{backup}</p>{render_note_text(slide['notes'])}<p class="note-sources">Quellen: {esc(', '.join(slide['sources']))} · Zuordnung in SOURCES.md (nicht im Hosting-Paket).</p></aside>'''
    slide_id = esc(slide['id'])
    start = f'''<section class="slide {esc(layout)}" id="{slide_id}" data-slide-id="{slide_id}" aria-labelledby="title-{index}" data-chapter="{esc(slide['chapter'])}" data-minutes="{slide['minutes']}" data-backup="{str(bool(slide.get('backup'))).lower()}">'''
    lead = f'<p class="lead">{lines(slide["lead"])}</p>' if slide.get('lead') else ''
    if layout == 'hero':
        names = ' und '.join(item['title'] for item in slide.get('items', [])) or speakers
        return f'''{start}
      {render_xmas_frame()}
      <img class="cover-art" src="pictures/it-tage-2026-cover.svg" alt="IT-Tage 2026">
      <div class="cover-copy"><p class="cover-speakers">{esc(names)}</p><h1 id="title-{index}">{lines(slide['title'])}</h1>{lead}</div>
      {notes}
    </section>'''
    cards = []
    for n, item in enumerate(slide.get('items', [])):
        number = f'<span class="number">{esc(item["number"])}</span>' if 'number' in item else ''
        portrait = f'<img class="card-portrait" src="{esc(item["portrait"])}" alt="Porträt von {esc(item["title"])}">' if 'portrait' in item else ''
        heading = f'<h2>{lines(item["title"])}</h2>'
        text = f'<p>{lines(item["text"])}</p>'
        if 'url' in item:
            target = '' if item['url'].startswith('mailto:') else ' target="_blank" rel="noopener noreferrer"'
            text = f'<p><a href="{esc(item["url"])}"{target}>{esc(item["text"])}</a></p>'
        linkedin = ''
        if 'linkedin' in item:
            handle = item['linkedin'].rstrip('/').rsplit('/', 1)[1]
            code = qr_svg(item['linkedin'], 'card-qr', f'QR-Code zum LinkedIn-Profil von {esc(item["title"])}')
            portrait = f'<div class="card-visuals">{portrait}{code}</div>' if portrait else code
            linkedin = (f'<p class="card-linkedin"><span>LinkedIn</span>'
                        f'<a href="{esc(item["linkedin"])}" target="_blank" rel="noopener noreferrer">in/{esc(handle)}</a></p>')
        cards.append(f'<div class="card card-{n + 1}">{portrait}{number}{heading}{text}{linkedin}</div>')
    items = render_platform(slide['diagram']) if layout == 'platform' else (f'<div class="items">{"".join(cards)}</div>' if cards else '')
    if 'table' in slide:
        items = render_table(slide['table'])
    code = f'<pre class="terminal"><code>{esc(slide["code"])}</code></pre>' if slide.get('code') else ''
    takeaway = f'<p class="takeaway">{lines(slide["takeaway"])}</p>' if slide.get('takeaway') else ''
    art = ''
    if layout == 'speaker':
        if 'portrait' in slide:
            art = f'<img class="speaker-portrait" src="{esc(slide["portrait"])}" alt="Porträt von {esc(slide["title"])}">'
        else:
            art = '<div class="speaker-portrait portrait-placeholder">Foto folgt</div>'
    if layout == 'picture':
        art = f'<img class="slide-picture" src="{esc(slide["picture"])}" alt="{esc(slide["picture-alt"])}">'
    return f'''{start}
      <header class="slide-brand">{LOGO}<span>DevRel <b> / </b> DEVK Versicherungen</span><span class="event">IT-Tage 2026 · Frankfurt</span></header>
      <div class="slide-content"><p class="eyebrow">{esc(slide['chapter'])}{backup}</p><h1 id="title-{index}">{lines(slide['title'])}</h1>{lead}{items}{code}{takeaway}</div>{art}
      <footer class="slide-footer"><span>Shift Happens</span><span>{esc(speakers)}</span><span>{index:02d} / {total:02d}</span></footer>
      {notes}
    </section>'''


def build():
    data = load_deck(ROOT)
    slides = data['slides']
    assert len({s['id'] for s in slides}) == len(slides), 'Duplicate slide ID'
    rendered = '\n'.join(render_slide(s, i + 1, len(slides), data['speakers']) for i, s in enumerate(slides))
    toc = '\n'.join(f'<button type="button" data-slide="{esc(s["id"])}"><span>{i + 1:02d}</span><strong>{esc(s["title"].replace(chr(10), " "))}</strong><small>{esc(s["chapter"])}{" · Backup" if s.get("backup") else ""}</small></button>' for i, s in enumerate(slides))
    document = f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Shift Happens – DevRel als Treiber der KI-Transformation in der Softwareentwicklung. Vortragsdraft für die IT-Tage 2026.">
<meta name="robots" content="noindex,nofollow"><meta name="color-scheme" content="light">
<title>{esc(data['title'])} · DEVK · IT-Tage 2026</title><link rel="stylesheet" href="deck.css"><script src="deck.js" defer></script></head>
<body><a class="skip-link" href="#deck">Zum Foliensatz</a>
<main id="deck" aria-label="Vortragsfolien" tabindex="-1"><div id="stage">{rendered}</div></main>
<nav class="controls" aria-label="Präsentationssteuerung" hidden>
<div class="controls-brand">{LOGO}<span>Shift Happens <small>IT-Tage 2026 · Draft</small></span></div>
<div class="navigation"><button id="prev" type="button" aria-label="Vorherige Folie" title="Vorherige Folie (←)">←</button><span id="counter" role="status" aria-live="polite"></span><button id="next" type="button" aria-label="Nächste Folie" title="Nächste Folie (→)">→</button></div>
<div class="actions"><button id="overview" type="button" title="Folienübersicht (O)">Übersicht</button><button id="notes" type="button" title="Sprechernotizen (N)" aria-expanded="false" aria-controls="notes-panel">Notizen</button><button id="fullscreen" type="button" title="Vollbild (F)" aria-pressed="false">Vollbild</button><button id="present" type="button" title="Sprecheransicht in einem neuen Fenster öffnen">Präsentieren</button><button id="stop-presenting" type="button" hidden>Präsentation beenden</button><button id="print" type="button" title="Alle Folien als PDF drucken">PDF / Druck</button></div>
<div class="progress" aria-hidden="true"><span id="progress"></span></div></nav>
<aside id="notes-panel" aria-label="Sprechernotizen" hidden><header><h2>Sprechernotizen</h2><button id="close-notes" type="button" aria-label="Notizen schließen">×</button></header><p id="presenter-help" class="help" hidden>Dieses Fenster auf den Sprechermonitor ziehen. Im anderen Fenster zeigt <kbd>F</kbd> die Folien im Vollbild.</p><div id="note-content"></div>
<div id="next-preview" role="group" aria-labelledby="next-preview-heading" hidden><h3 id="next-preview-heading">Nächste Folie</h3><p id="next-preview-title"></p><div id="next-preview-frame" aria-hidden="true" inert hidden></div></div>
<p class="privacy-note">Notizen sind Teil dieser HTML-Datei, kein geschützter Privatbereich.</p></aside>
<dialog id="overview-dialog" aria-labelledby="overview-title"><header><div><p class="eyebrow">Shift Happens · {esc(data['version'])}</p><h2 id="overview-title">Folienübersicht</h2></div><button id="close-overview" type="button" aria-label="Übersicht schließen">×</button></header><div class="toc">{toc}</div><p class="help">← / → Navigation · N Notizen · O Übersicht · F Vollbild · M Musik auf der Titelfolie · Pos1 / Ende erste / letzte Folie</p></dialog>
<div id="notice" role="status" aria-live="polite" hidden></div>
<noscript><p class="no-js">Ohne JavaScript werden alle Folien untereinander angezeigt. Der PDF-Druck ist weiterhin möglich.</p></noscript>
</body></html>'''
    (ROOT / 'index.html').write_text(document, encoding='utf-8')
    print(f'Generated {len(slides)} slides; {sum(s["minutes"] for s in slides)} minutes + slot buffer.')


if __name__ == '__main__':
    build()
