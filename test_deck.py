"""Structure tests (stdlib); optional JS state tests when quickjs is installed."""
import importlib.util
import json
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from slide_source import load_deck, parse_slide

ROOT = Path(__file__).resolve().parent
DATA = load_deck(ROOT)


class Elements(HTMLParser):
    def __init__(self, markup):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class DeckStructure(unittest.TestCase):
    def setUp(self):
        self.markup = (ROOT / 'index.html').read_text()
        self.elements = Elements(self.markup).elements

    def test_slide_count_and_unique_ids(self):
        sections = [a for tag, a in self.elements if tag == 'section']
        self.assertEqual(len(sections), len(DATA['slides']))
        self.assertGreater(len(sections), 0)
        ids = [a['id'] for _, a in self.elements if 'id' in a]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual([a['id'] for a in sections], [s['id'] for s in DATA['slides']])

    def test_offline_dependencies_and_no_internal_links(self):
        resources = [a.get('src') or a.get('href') for tag, a in self.elements if tag in {'script', 'link', 'img'}]
        self.assertEqual(resources, ['deck.css', 'deck.js', 'pictures/it-tage-2026-cover.svg',
                                      'portraits/lofi.png', 'portraits/patrick.jpeg',
                                      'pictures/devrel-dreieck.svg',
                                     'pictures/agent_devk.png', 'pictures/sandbox-isolation.svg',
                                     'pictures/kisssdd-de.jpg', 'pictures/Bildschirmfoto 2026-12-01 um 17.27.55.png',
                                     'portraits/lofi.png', 'portraits/patrick.jpeg'])
        for path in resources:
            self.assertTrue((ROOT / path).is_file())
        for internal in ['confluence.hv.devk.de', 'git.hv.devk.de', 'jira.devk.me', 'nexus.hv.devk.de']:
            self.assertNotIn(internal, self.markup)
        self.assertNotIn('fetch(', (ROOT / 'deck.js').read_text())
        self.assertNotIn('localStorage', (ROOT / 'deck.js').read_text())

    def test_accessibility_and_toc_targets(self):
        ids = {a['id'] for _, a in self.elements if 'id' in a}
        sections = [a for tag, a in self.elements if tag == 'section']
        for attrs in sections:
            self.assertIn(attrs['aria-labelledby'], ids)
        targets = [a['data-slide'] for _, a in self.elements if 'data-slide' in a]
        self.assertEqual(targets, [s['id'] for s in DATA['slides']])
        for tag, a in self.elements:
            if tag == 'button':
                self.assertEqual(a.get('type'), 'button')
            if tag == 'a' and a.get('target') == '_blank':
                self.assertIn('noopener', a['rel'])

    def test_notes_sources_and_timing(self):
        source_ids = set(re.findall(r'^\| (\w\d\d) \|', (ROOT / 'SOURCES.md').read_text(), re.M))
        for slide in DATA['slides']:
            self.assertGreater(len(slide['notes']), 60)
            self.assertTrue(set(slide['sources']).issubset(source_ids), slide['id'])
        self.assertEqual(sum(s['minutes'] for s in DATA['slides']), 40)
        self.assertEqual(sum(s['minutes'] for s in DATA['slides'] if s['chapter'] == 'Enablement'), 10)

    def test_speaker_handoffs_match_the_next_slide(self):
        slides = DATA['slides']
        names = []
        for slide in slides:
            speaker, sep, body = slide['notes'].partition('\n\n')
            self.assertIn(speaker, ('Sprecher: Patrick', 'Sprecher: Lofi'), slide['id'])
            self.assertTrue(sep and body.strip(), slide['id'])
            names.append(speaker.split(': ')[1])
        for i, slide in enumerate(slides):
            with self.subTest(slide=slide['id']):
                targets = re.findall(r'^Übergabe an (\w+): .+', slide['notes'], re.M)
                switching = i + 1 < len(slides) and names[i] != names[i + 1]
                self.assertEqual(targets, [names[i + 1]] if switching else [])
                if switching:
                    self.assertTrue(slide['notes'].split('\n\n')[-1].startswith('Übergabe an '))

    def test_note_paragraphs_and_handoff_are_rendered_and_escaped(self):
        from build import render_note_text
        self.assertEqual(
            render_note_text('Sprecher: Patrick\n\nAuf <Code> zeigen.\n\nÜbergabe an Lofi: Machst du weiter?'),
            '<p class="note-speaker"><strong>Sprecher: Patrick</strong></p>'
            '<p>Auf &lt;Code&gt; zeigen.</p>'
            '<p class="note-handoff"><strong>Übergabe an Lofi:</strong> Machst du weiter?</p>',
        )

    def test_enablement_replaces_live_demo(self):
        slides = DATA['slides']
        ids = [s['id'] for s in slides]
        start = ids.index('enablement')
        self.assertEqual(ids[start - 1:start + 3], ['leitplanken', 'enablement', 'sdd', 'kisssdd-prozess'])
        self.assertTrue(all(s['chapter'] == 'Enablement' for s in slides[start:start + 3]))
        self.assertNotIn('live-demo', ids)
        self.assertNotIn('demo-fallback', ids)

    def test_html_is_generated_from_current_data(self):
        import build
        for i, slide in enumerate(DATA['slides']):
            self.assertIn(build.render_slide(slide, i + 1, len(DATA['slides']), DATA['speakers']), self.markup)

    def test_footer_uses_speakers_and_overview_retains_version(self):
        self.assertIn(DATA['version'], self.markup)
        footers = re.findall(r'<footer class="slide-footer">(.*?)</footer>', self.markup)
        self.assertEqual(len(footers), sum(s['layout'] != 'hero' for s in DATA['slides']))
        for footer in footers:
            self.assertIn(DATA['speakers'], footer)
            self.assertNotIn('Draft', footer)
        import build
        rendered = build.render_slide(DATA['slides'][1], 2, len(DATA['slides']), 'Namen <hier>')
        self.assertIn('Namen &lt;hier&gt;', rendered)

    def test_title_slide_uses_event_cover_without_regular_branding(self):
        import build
        title = DATA['slides'][0]
        self.assertEqual((title['id'], title['layout']), ('shift-happens', 'hero'))
        rendered = build.render_slide(title, 1, len(DATA['slides']), DATA['speakers'])
        self.assertIn('alt="IT-Tage 2026"', rendered)
        self.assertIn('<p class="cover-speakers">Dr. Lofi Dewanto und Patrick van Issem</p>', rendered)
        self.assertIn(f'<h1 id="title-1">{build.lines(title["title"])}</h1>', rendered)
        self.assertIn(build.lines(title['lead']), rendered)
        self.assertIn(build.render_note_text(title['notes']), rendered)
        for regular in ('slide-brand', 'slide-footer', 'class="card'):
            self.assertNotIn(regular, rendered)

    def test_speaker_slides_follow_the_title_and_use_local_portraits(self):
        title, lofi, patrick, *_ = DATA['slides']
        self.assertEqual([title['id'], lofi['id'], patrick['id']],
                         ['shift-happens', 'speaker-lofi', 'speaker-patrick'])
        self.assertEqual([(s['layout'], s['minutes']) for s in (lofi, patrick)], [('speaker', 1)] * 2)
        self.assertIn('<img class="speaker-portrait" src="portraits/lofi.png" alt="Porträt von Dr. Lofi Dewanto">', self.markup)
        self.assertIn('alt="Porträt von Patrick van Issem"', self.markup)
        self.assertNotIn('397120563', self.markup)
        self.assertTrue((ROOT / patrick['portrait']).read_bytes().startswith(b'\xff\xd8\xff'))

    def test_researched_timeline_and_historical_boundaries(self):
        slides = {slide['id']: slide for slide in DATA['slides']}
        ids = list(slides)
        self.assertLess(ids.index('ki-als-turbo'), ids.index('warum-devkcode'))
        self.assertLess(ids.index('warum-devkcode'), ids.index('leitplanken'))
        team = slides['team-im-aufbau']
        self.assertEqual(len(team['items']), 4)
        # Wording is editable content, not a technical contract.
        for item in team['items']:
            self.assertTrue(item['title'].strip())
            self.assertTrue(item['text'].strip())
        self.assertTrue({'U01', 'S20', 'S21'}.issubset(team['sources']))
        self.assertIn('S20', slides['ki-als-turbo']['sources'])
        self.assertIn('S21', slides['ki-als-turbo']['sources'])
        self.assertIn('S20', slides['warum-devkcode']['sources'])

    def test_outlook_covers_toe_and_closes_with_the_ide_screenshot(self):
        slides = {slide['id']: slide for slide in DATA['slides']}
        main_ids = [s['id'] for s in DATA['slides'] if not s.get('backup')]
        self.assertEqual(main_ids[-6:], ['kisssdd-prozess', 'zusammenfassung', 'toe-technology',
                                         'toe-organization', 'toe-environment', 'vielen-dank'])
        self.assertEqual(slides['zusammenfassung']['title'], 'Zusammenfassung und Ausblick')
        self.assertEqual([slides[f'toe-{k}']['chapter'] for k in ('technology', 'organization', 'environment')],
                         ['Ausblick · Technology', 'Ausblick · Organization', 'Ausblick · Environment'])
        self.assertEqual(slides['toe-technology']['picture'], 'pictures/Bildschirmfoto 2026-12-01 um 17.27.55.png')
        for slide_id in ('team-im-aufbau', 'developer-journey', 'sdd', 'toe-organization'):
            self.assertIn('S24', slides[slide_id]['sources'])
        self.assertNotIn('478449336', self.markup)
        self.assertNotRegex(self.markup, r'\bDMS\b')
        self.assertNotIn('Pilot ab Januar', ' '.join(item['text'] for item in slides['toe-organization']['items']))

    def test_sandbox_comparison_table_highlights_nono(self):
        slide = next(s for s in DATA['slides'] if s['id'] == 'warum-devkcode')
        self.assertEqual(slide['layout'], 'comparison')
        self.assertEqual(slide['table']['header'][1:], ['nono.sh', 'Docker Sandboxes (sbx)', 'NVIDIA OpenShell'])
        self.assertEqual(slide['table']['chosen'], 'nono.sh')
        import build
        rendered = build.render_slide(slide, 1, 1, 'X')
        self.assertIn('<th scope="col" class="is-chosen"><span class="choice-badge">Unsere Wahl</span>nono.sh</th>', rendered)
        self.assertEqual(rendered.count('<td class="is-chosen">'), len(slide['table']['rows']))
        self.assertNotIn('devkcode', slide['title'] + ' '.join(c for row in slide['table']['rows'] for c in row))

    def test_comparison_table_validation(self):
        base = SAMPLE_SLIDE.replace('layout: statement', 'layout: comparison').replace(
            '## Kernaussage', '## Tabelle\n\n> auswahl: A\n\n| | A | B |\n|---|---|---|\n| x | 1 | 2 |\n\n## Kernaussage')
        self.assertEqual(parse_slide(base)['table'], {'header': ['', 'A', 'B'], 'rows': [['x', '1', '2']], 'chosen': 'A'})
        for broken, message in [(base.replace('> auswahl: A', '> auswahl: C'), 'auswahl'),
                                (base.replace('| x | 1 | 2 |', '| x | 1 |'), 'Tabelle braucht'),
                                (base.replace('layout: comparison', 'layout: statement'), 'comparison')]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                parse_slide(broken)

    def test_thank_you_is_last_and_replaces_all_backups(self):
        self.assertFalse(any(s.get('backup') for s in DATA['slides']))
        slide = DATA['slides'][-1]
        self.assertEqual(slide['id'], 'vielen-dank')
        self.assertEqual(slide['title'], 'Vielen Dank! Jetzt seid ihr dran.')
        self.assertEqual(slide['minutes'], 5)  # Q&A (4) + thank-you (1)
        self.assertEqual([(i['portrait'], i['url']) for i in slide['items']],
                         [('portraits/lofi.png', 'mailto:blasiuslofi.dewanto@devk.de'),
                          ('portraits/patrick.jpeg', 'mailto:patrick.vanissem@devk.de')])
        contact_links = [a['href'] for tag, a in self.elements if tag == 'a' and a['href'].startswith('mailto:')]
        self.assertEqual(contact_links, [i['url'] for i in slide['items']])
        profiles = ['https://www.linkedin.com/in/dr-lofi-dewanto/', 'https://www.linkedin.com/in/patrick-van-issem-86925925b/']
        self.assertEqual([i['linkedin'] for i in slide['items']], profiles)
        self.assertEqual([a['href'] for tag, a in self.elements if tag == 'a' and 'linkedin.com' in a['href']], profiles)
        self.assertEqual(self.markup.count('class="card-qr"'), 2)

    def test_qr_encoder_produces_valid_symbol_structure(self):
        from qr import qr_matrix, qr_svg
        m = qr_matrix('https://www.linkedin.com/in/patrick-van-issem-86925925b/')
        self.assertEqual(len(m), 33)  # 56 bytes at level M -> version 4
        finder = [[max(abs(x - 3), abs(y - 3)) != 2 for x in range(7)] for y in range(7)]
        n = len(m)
        for oy, ox in ((0, 0), (0, n - 7), (n - 7, 0)):
            self.assertEqual([row[ox:ox + 7] for row in m[oy:oy + 7]], finder)
        self.assertEqual([m[6][x] for x in range(8, n - 8)], [x % 2 == 0 for x in range(8, n - 8)])
        self.assertTrue(m[n - 8][8])  # dark module
        self.assertIn('viewBox="0 0 41 41"', qr_svg('https://www.linkedin.com/in/patrick-van-issem-86925925b/'))
        with self.assertRaises(ValueError):
            qr_matrix('x' * 300)

    def test_devrel_intro_precedes_the_devk_specific_context(self):
        slides = DATA['slides']
        ids = [slide['id'] for slide in slides]
        intro = ids.index('was-ist-devrel')
        self.assertEqual(ids[intro - 2:intro + 4],
                         ['gesamtkontext', 'die-eigentliche-frage', 'was-ist-devrel',
                          'plattform-kontext', 'team-im-aufbau', 'was-wir-gehoert-haben'])
        self.assertEqual(slides[intro]['chapter'], 'Auftakt')
        self.assertEqual(slides[intro]['minutes'], 1)
        self.assertIn('S25', slides[intro]['sources'])
        self.assertNotIn('275058113', self.markup)

    def test_alarm_slide_position_and_layout(self):
        ids = [slide['id'] for slide in DATA['slides']]
        position = ids.index('roter-alarm')
        self.assertEqual(ids[position - 1:position + 4],
                         ['developer-journey', 'roter-alarm', 'agent-ueberblick',
                          'ki-als-turbo', 'von-needs-zu-hilfen'])
        alarm = next(a for tag, a in self.elements if tag == 'section' and a['id'] == 'roter-alarm')
        self.assertIn('alarm', alarm['class'].split())
        self.assertEqual(alarm['data-minutes'], '1')

    def test_developer_journey_connects_needs_analysis_to_cloud_hurdles(self):
        slides = DATA['slides']
        ids = [slide['id'] for slide in slides]
        position = ids.index('developer-journey')
        self.assertEqual(ids[position - 1:position + 2],
                         ['was-wir-gehoert-haben', 'developer-journey', 'roter-alarm'])
        self.assertEqual(slides[position]['chapter'], 'Cloud & Needs')

    def test_agent_intro_renders_a_picture_with_alt_text(self):
        slide = next(s for s in DATA['slides'] if s['id'] == 'agent-ueberblick')
        self.assertEqual(slide['title'], 'Was ist ein Agent?')
        self.assertTrue(any(tag == 'img' and a.get('src') == slide['picture'] and a.get('alt') == slide['picture-alt']
                            for tag, a in self.elements))

    def test_shift_happens_chapter_covers_the_turn_to_ai(self):
        sections = [a for tag, a in self.elements if tag == 'section']
        self.assertEqual([a['id'] for a in sections if a['data-chapter'] == 'Shift Happens'],
                         ['roter-alarm', 'agent-ueberblick', 'ki-als-turbo',
                          'von-needs-zu-hilfen'])
        self.assertNotIn('Der Shift', {a['data-chapter'] for a in sections})

    def test_one_markdown_source_per_slide(self):
        files = list((ROOT / 'slides').glob('*.md'))
        self.assertEqual(len(files), len(DATA['slides']))
        self.assertFalse((ROOT / 'slides.json').exists(), 'Keine konkurrierende JSON-Inhaltsquelle behalten')

    def test_pages_pipeline_builds_tests_and_publishes_only_runtime_files(self):
        config = (ROOT / '.gitlab-ci.yml').read_text(encoding='utf-8')
        script = config.split('  script:\n', 1)[1].split('  pages:\n', 1)[0]
        commands = [row.strip()[2:] for row in script.splitlines() if row.strip()]
        self.assertEqual(commands, ['python3 -B build.py', 'python3 -B test_deck.py',
                                    'mkdir public', 'cp index.html deck.css deck.js public/',
                                     'mkdir public/portraits', 'cp portraits/patrick.jpeg portraits/lofi.png public/portraits/',
                                     'mkdir public/pictures',
                                       'cp pictures/it-tage-2026-cover.svg pictures/devrel-dreieck.svg pictures/agent_devk.png pictures/sandbox-isolation.svg pictures/kisssdd-de.jpg pictures/weihnachtsmarkt-koeln.jpg public/pictures/',
                                      'cp "pictures/Bildschirmfoto 2026-12-01 um 17.27.55.png" public/pictures/'])
        self.assertIn('    publish: public\n', config)
        self.assertIn('    access: developer\n', config)
        self.assertIn("    - if: '$CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH'", config)
        reference = (ROOT / 'gitlab-pages.example.yml').read_text(encoding='utf-8')
        significant = lambda text: [row for row in text.splitlines() if row.strip() and not row.startswith('#')]
        self.assertEqual(significant(config), significant(reference))

    def test_print_rules_and_terminal_scope(self):
        css = (ROOT / 'deck.css').read_text()
        self.assertIn('@media print', css)
        self.assertIn('break-after:page', css)
        self.assertIn('pre.terminal{', css)
        self.assertNotRegex(css, r'(?<![\w.])\.terminal\{')

    def test_fullscreen_control_and_stage(self):
        elements = {a['id']: a for _, a in self.elements if 'id' in a}
        self.assertEqual(elements['fullscreen']['aria-pressed'], 'false')
        self.assertEqual(elements['deck']['tabindex'], '-1')
        self.assertEqual(elements['notes']['aria-controls'], 'notes-panel')
        self.assertIn('html.enhanced:fullscreen #deck{bottom:0}', (ROOT / 'deck.css').read_text())

    def test_presenter_controls_are_progressively_enhanced(self):
        elements = {a['id']: a for _, a in self.elements if 'id' in a}
        self.assertIn('present', elements)
        self.assertIn('hidden', elements['stop-presenting'])
        self.assertIn('hidden', elements['presenter-help'])
        self.assertIn('hidden', elements['next-preview'])
        self.assertIn('inert', elements['next-preview-frame'])
        for slide in DATA['slides']:
            self.assertEqual(elements[slide['id']]['data-slide-id'], slide['id'])

    def test_platform_context(self):
        slide = next(s for s in DATA['slides'] if s['id'] == 'plattform-kontext')
        self.assertIn('U02', slide['sources'])
        self.assertEqual(len(slide['diagram']['products']), 5)
        self.assertEqual(len(slide['diagram']['capabilities']), 10)
        self.assertEqual(slide['diagram']['capabilities'].count(slide['diagram']['highlight']), 1)
        import build
        rendered = build.render_platform(slide['diagram'])
        elements = Elements(rendered).elements
        self.assertEqual(sum(a.get('class') == 'platform-capability is-devrel' for _, a in elements), 1)
        self.assertEqual(slide['diagram']['onPremise'], 'On-Premise Produktteams')
        self.assertEqual(sum(a.get('class') == 'on-premise-teams' for _, a in elements), 1)
        for label in [*slide['diagram']['products'], *slide['diagram']['capabilities'], *slide['diagram']['crossCutting'], slide['diagram']['salesPlatform'], slide['diagram']['foundation'], slide['diagram']['onPremise']]:
            self.assertIn(build.esc(label), rendered)
        self.assertIn(rendered, self.markup)


SAMPLE_SLIDE = '''---
id: beispiel
chapter: Test
layout: statement
minutes: 1
sources: [S01, U02]
---

# Erste Zeile
Zweite Zeile

Einleitung mit Umlauten: äöü und einem Doppelpunkt: hier.

## Kernaussage

Eine klare Aussage.

## Sprechernotizen

Notizen für die Vortragenden.
'''


class MarkdownSource(unittest.TestCase):
    def test_slide_template_is_valid_and_not_included_in_deck(self):
        template = parse_slide((ROOT / 'SLIDE_TEMPLATE.md').read_text(encoding='utf-8'), 'SLIDE_TEMPLATE.md')
        self.assertEqual(len(template['items']), 3)
        self.assertNotIn(template['id'], [s['id'] for s in DATA['slides']])

    def test_multiline_title_lead_and_metadata(self):
        slide = parse_slide(SAMPLE_SLIDE)
        self.assertEqual(slide['title'], 'Erste Zeile\nZweite Zeile')
        self.assertIn('äöü', slide['lead'])
        self.assertEqual(slide['sources'], ['S01', 'U02'])
        self.assertEqual(slide['minutes'], 1)
        self.assertNotIn('backup', slide)

    def test_missing_or_empty_takeaway_is_not_rendered(self):
        import build
        for replacement in ('', '## Kernaussage\n\n'):
            with self.subTest(replacement=replacement):
                slide = parse_slide(SAMPLE_SLIDE.replace('## Kernaussage\n\nEine klare Aussage.\n\n', replacement))
                self.assertNotIn('takeaway', slide)
                rendered = build.render_slide(slide, 1, 1, DATA['speakers'])
                self.assertNotIn('class="takeaway"', rendered)
                self.assertIn('Notizen für die Vortragenden.', rendered)

    def test_cards_numbers_links_and_line_breaks(self):
        cards = '''## Karten

### Ein Titel
> number: 01
> url: https://example.com/

Erste Textzeile
Zweite Textzeile

'''
        text = SAMPLE_SLIDE.replace('layout: statement', 'layout: cards').replace('## Kernaussage', cards + '## Kernaussage')
        item = parse_slide(text)['items'][0]
        self.assertEqual(item, {'title': 'Ein Titel', 'text': 'Erste Textzeile\nZweite Textzeile',
                                'number': '01', 'url': 'https://example.com/'})

    def test_backup_and_quoted_values(self):
        text = SAMPLE_SLIDE.replace('chapter: Test', 'chapter: "Cloud & Needs"').replace('sources: [S01, U02]', "sources: ['S01', \"U02\"]\nbackup: true")
        slide = parse_slide(text)
        self.assertTrue(slide['backup'])
        self.assertEqual(slide['chapter'], 'Cloud & Needs')
        self.assertEqual(slide['sources'], ['S01', 'U02'])
        self.assertFalse(parse_slide(text.replace('backup: true', 'backup: false'))['backup'])

    def test_code_preserves_indentation_and_structural_heading_text(self):
        code = '  eingerückt\n\n## Kernaussage\n### Kein Kartentitel\n<script>'
        text = SAMPLE_SLIDE.replace('## Kernaussage', '## Code\n\n```text\n' + code + '\n```\n\n## Kernaussage')
        slide = parse_slide(text)
        self.assertEqual(slide['code'], code)
        import build
        rendered = build.render_slide(slide, 1, 1, DATA['speakers'])
        self.assertIn('&lt;script&gt;', rendered)
        self.assertNotIn('<script>', rendered)

    def test_invalid_metadata_reports_filename(self):
        for before, after in [('id: beispiel', 'id: Ungültig'), ('minutes: 1', 'minutes: -1'),
                              ('layout: statement', 'layout: unbekannt'),
                              ('chapter: Test', 'chapter: Test\nchapter: Doppelung'),
                              ('chapter: Test', 'chapter: Test\nunknown: value'),
                              ('sources: [S01, U02]', 'sources: S01'),
                              ('sources: [S01, U02]', 'sources: []'),
                              ('sources: [S01, U02]', 'sources: [S01]\nbackup: yes'),
                              ('minutes: 1\n', '')]:
            with self.subTest(after=after), self.assertRaisesRegex(ValueError, 'kaputt.md:'):
                parse_slide(SAMPLE_SLIDE.replace(before, after), 'kaputt.md')

    def test_invalid_or_missing_sections(self):
        cases = [SAMPLE_SLIDE.replace('## Sprechernotizen', '## Unbekannt'),
                 SAMPLE_SLIDE + '\n## Kernaussage\nDoppelt',
                 SAMPLE_SLIDE.split('## Sprechernotizen')[0],
                 SAMPLE_SLIDE.replace('# Erste Zeile', 'Erste Zeile'),
                 SAMPLE_SLIDE.replace('## Kernaussage', '## Code\n```text\nOffen\n## Kernaussage')]
        for text in cases:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_slide(text)

    def test_rejects_malformed_cards_and_unsafe_urls(self):
        for content in ['Kein Kartentitel', '### Titel', '### Titel\n> number: 1\n> number: 2\nText',
                        '### Titel\n> url: javascript:alert(1)\nText',
                        '### Titel\n> url: mailto:kontakt@example.org?bcc=other@example.org\nText',
                        '### Titel\n> portrait: portraits/person.png\nText']:
            with self.subTest(content=content), self.assertRaises(ValueError):
                parse_slide(SAMPLE_SLIDE.replace('## Kernaussage', '## Karten\n' + content + '\n\n## Kernaussage'))

    def test_rejects_invalid_diagram(self):
        diagram = next(s['diagram'] for s in DATA['slides'] if s['layout'] == 'platform')
        for broken in [{}, dict(diagram, highlight='Fehlt'), dict(diagram, products='Keine Liste'), dict(diagram, onPremise=''), dict(diagram, extra='x')]:
            text = SAMPLE_SLIDE.replace('layout: statement', 'layout: platform').replace('## Kernaussage', '## Diagramm\n\n```json\n' + json.dumps(broken) + '\n```\n\n## Kernaussage')
            with self.subTest(diagram=broken), self.assertRaises(ValueError):
                parse_slide(text)

    def test_numeric_file_order_independent_of_ids(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            root = Path(folder)
            (root / 'deck.json').write_text(json.dumps({k: DATA[k] for k in ('title', 'subtitle', 'event', 'version', 'speakers')}), encoding='utf-8')
            (root / 'slides').mkdir()
            for name, slide_id in [('100-spaet.md', 'a-spaet'), ('20-frueh.md', 'z-frueh')]:
                (root / 'slides' / name).write_text(SAMPLE_SLIDE.replace('id: beispiel', 'id: ' + slide_id), encoding='utf-8')
            self.assertEqual([s['id'] for s in load_deck(root)['slides']], ['z-frueh', 'a-spaet'])

    def test_rejects_empty_deck_duplicate_ids_and_invalid_filenames(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            root = Path(folder)
            (root / 'deck.json').write_text(json.dumps({k: DATA[k] for k in ('title', 'subtitle', 'event', 'version', 'speakers')}), encoding='utf-8')
            (root / 'slides').mkdir()
            with self.assertRaisesRegex(ValueError, 'Keine Markdown-Folien'):
                load_deck(root)
            (root / 'slides' / '01-test.md').write_text(SAMPLE_SLIDE, encoding='utf-8')
            (root / 'slides' / '02-test.md').write_text(SAMPLE_SLIDE, encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Doppelte Folien-ID'):
                load_deck(root)
            (root / 'slides' / 'falsch.md').write_text(SAMPLE_SLIDE, encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Dateiname'):
                load_deck(root)

    def test_portrait_is_only_allowed_for_speakers_and_must_be_local(self):
        key = 'portrait: portraits/person.png\n'
        template = SAMPLE_SLIDE.replace('minutes: 1\n', key + 'minutes: 1\n')
        with self.assertRaisesRegex(ValueError, 'portrait benötigt'):
            parse_slide(template)
        speaker = template.replace('layout: statement', 'layout: speaker')
        self.assertEqual(parse_slide(speaker)['portrait'], 'portraits/person.png')
        for path in ('https://example.org/person.png', 'portraits/../person.png'):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'portrait benötigt'):
                parse_slide(speaker.replace('portraits/person.png', path))


MOCK_DOM = r'''
class Element {
  constructor(id='') { this.id=id; this.hidden=false; this.attrs={}; this.style={setProperty(k,v){this[k]=v;}}; this.handlers={}; this.dataset={}; this.innerHTML=''; this.textContent=''; this.children=[]; }
  setAttribute(k,v) { this.attrs[k]=v; }
  removeAttribute(k) { if(k==='id') this.id=''; else delete this.attrs[k]; }
  replaceChildren(...children) { this.children=children; }
  addEventListener(k,fn) { this.handlers[k]=fn; }
  focus() { globalThis.focused=this.id; }
  closest() { return null; }
}
const elements={};
for (const id of ['deck','prev','next','counter','progress','note-content','notes','close-notes','fullscreen','print','overview','close-overview','notice','notes-panel','overview-dialog','present','stop-presenting','presenter-help','next-preview','next-preview-title','next-preview-frame']) elements[id]=new Element(id);
elements.deck.clientWidth=1600; elements.deck.clientHeight=900;
elements['notes-panel'].hidden=true;
elements['next-preview'].hidden=true;
elements['next-preview-frame'].hidden=true;
elements['next-preview-frame'].clientWidth=320;
const slides=slideData.map(s=> {
  const e=new Element(s.id);
  e.querySelector=selector=> selector==='h1' ? {innerText:s.title} : {innerHTML:s.notes};
  e.cloneNode=()=>{
    const clone=new Element(e.id);
    clone.hidden=e.hidden;
    clone.dataset.slideId=e.id;
    const heading=Object.assign(new Element('title'), {innerText:s.title});
    clone.setAttribute('aria-labelledby',heading.id);
    clone.querySelectorAll=()=>[heading];
    clone.querySelector=selector=> selector==='h1' ? heading : {remove(){clone.notesRemoved=true;}};
    return clone;
  };
  return e;
});
const buttons=slides.map(s=> {const e=new Element(); e.dataset.slide=s.id; return e;});
elements['overview-dialog'].querySelectorAll=()=>buttons;
elements['overview-dialog'].showModal=function(){this.open=true};
elements['overview-dialog'].close=function(){this.open=false};
const controls=new Element(); const docHandlers={}; const winHandlers={}; const classes=new Set();
controls.offsetHeight=80;
globalThis.document={
  querySelectorAll:()=>slides, querySelector:()=>controls, getElementById:id=>elements[id],
  documentElement:{classList:{add:c=>classes.add(c),remove:c=>classes.delete(c)}, style:{setProperty(k,v){if(k==='--scale')globalThis.lastScale=v;}}},
  addEventListener:(k,fn)=>{docHandlers[k]=fn;}
};
const origin = offlineTest ? 'null' : 'https://example.test';
globalThis.location={hash:initialHash,search:asPresenter?'?presenter=':'',origin,protocol:offlineTest?'file:':'https:',href:offlineTest?'file:///index.html':'https://example.test/index.html'};
globalThis.history={replaceState:(a,b,url)=>{if(failHistory)throw Error('file'); location.hash=url;}};
// QuickJS exposes ECMAScript but not the browser URL or Window APIs.
globalThis.URLSearchParams=class { constructor(search){this.search=search;} has(k){return this.search===`?${k}=`;} };
globalThis.URL=class {
  constructor(base){this.base=base;this.hash='';this.searchParams={set:(k,v)=>{this.query=`?${k}=${v}`;}};}
  get href(){return `${this.base}${this.query}#${this.hash}`;}
};
const sent=[];
const peer={closed:false,postMessage:(data,target)=>sent.push({...data,target}),close(){this.closed=true;},focus(){this.focused=true;}};
let popupUrl, popupBlocked=false, watch;
globalThis.window={addEventListener:(k,fn)=>{winHandlers[k]=fn;},print:()=>{globalThis.printed=true;},
  opener:asPresenter?peer:null,open:url=>{popupUrl=url;return popupBlocked?null:peer;}};
globalThis.setTimeout=()=>1; globalThis.clearTimeout=()=>{};
globalThis.setInterval=fn=>{watch=fn; return 1;}; globalThis.clearInterval=()=>{watch=null;};
globalThis.focused=''; globalThis.printed=false;
function receive(type,value,source=peer,messageOrigin=origin) {
  winHandlers.message({data:{slideDeck:type,value},source,origin:messageOrigin});
}
function lastMessage(){return sent[sent.length-1];}
function key(k, opts={}) {
  docHandlers.keydown({key:k,target:{closest:()=>null},preventDefault(){},...opts});
}
function check(ok,msg){if(!ok) throw Error(msg);}
'''


@unittest.skipUnless(importlib.util.find_spec('quickjs'), 'Optional quickjs not installed; structure tests still run')
class JavaScriptState(unittest.TestCase):
    def context(self, initial_hash='', fail_history=False, presenter=False, offline=False):
        import quickjs
        ctx = quickjs.Context()
        ctx.eval('const slideData=' + json.dumps(DATA['slides']) + '; const initialHash=' + json.dumps(initial_hash) + '; const failHistory=' + str(fail_history).lower() + ';')
        ctx.eval(f'const asPresenter={json.dumps(presenter)}; const offlineTest={json.dumps(offline)};')
        ctx.eval(MOCK_DOM)
        ctx.eval((ROOT / 'deck.js').read_text())
        return ctx

    def test_navigation_and_boundaries(self):
        self.context().eval('''
          check(elements.counter.textContent===`1 / ${slides.length}`,'initial counter');
          check(elements.prev.disabled,'first slide boundary');
          key('ArrowRight'); check(!slides[1].hidden && slides[0].hidden,'next');
          check(!document.title.includes(String.fromCharCode(10)),'multiline title flattened in browser tab');
          key('constructor',{preventDefault(){throw Error('not a shortcut');}});
          key('End'); check(elements.next.disabled && !slides[slides.length-1].hidden,'last');
          key('ArrowRight'); check(!slides[slides.length-1].hidden,'clamp last');
          key('Home'); key('ArrowLeft'); check(!slides[0].hidden,'clamp first');
          check(slides.filter(s=>!s.hidden).length===1,'one visible');
        ''')

    def test_fullscreen_change_updates_button_and_refits_stage(self):
        self.context().eval('''
          document.fullscreenElement=document.documentElement;
          document.activeElement=elements.fullscreen;
          elements.deck.clientWidth=1280; elements.deck.clientHeight=720;
          docHandlers.fullscreenchange();
          check(elements.fullscreen.attrs['aria-pressed']==='true','fullscreen active');
          check(focused==='deck','focus leaves toolbar');
          check(lastScale==='0.8','fullscreen fits 1280x720');
          document.fullscreenElement=null;
          elements.deck.clientHeight=640;
          docHandlers.fullscreenchange();
          check(elements.fullscreen.attrs['aria-pressed']==='false','fullscreen exited');
          check(Number(lastScale)===640/900,'stage refits with toolbar');
        ''')

    def test_hash_and_file_history_fallback(self):
        ctx = self.context('#sdd', True)
        ctx.eval("check(!slides.find(s=>s.id==='sdd').hidden,'deep link'); key('ArrowRight'); check(location.hash==='kisssdd-prozess','history fallback');")
        self.context('#%invalid').eval("check(!slides[0].hidden,'malformed hash');")
        self.context('#unknown').eval("check(!slides[0].hidden,'unknown hash');")

    def test_notes_overview_print(self):
        self.context().eval('''
          key('n'); check(!elements['notes-panel'].hidden,'notes open');
          check(focused==='close-notes','notes focus');
          key('Escape'); check(elements['notes-panel'].hidden,'notes close');
          check(focused==='notes','focus return');
          key('o'); check(elements['overview-dialog'].open,'overview');
          key('ArrowRight'); check(!slides[0].hidden,'modal blocks navigation');
          buttons[5].handlers.click(); check(!slides[5].hidden,'overview jump');
          check(!elements['overview-dialog'].open,'overview close');
          elements.print.handlers.click(); check(printed,'print invoked');
        ''')

    def test_audience_waits_for_speaker_and_owns_slide_state(self):
        self.context('#agent-ueberblick').eval('''
          key('n');
          elements.present.handlers.click();
          check(popupUrl===`${location.origin}/index.html?presenter=#agent-ueberblick`,'popup opens on current slide');
          check(!classes.has('audience'),'keep interface until popup is ready');
          key('ArrowRight');
          const current=slides.findIndex(s=>!s.hidden);
          receive('ready',null,{});
          receive('ready',null,peer,'https://different.test');
          check(!classes.has('audience'),'reject unrelated source and origin');
          receive('ready');
          check(classes.has('audience') && elements['notes-panel'].hidden,'audience only shows slides');
          check(sent[0].value===slides[current].id && sent[0].target===location.origin,'sync latest slide after load');
          key('n'); key('o');
          check(elements['notes-panel'].hidden && !elements['overview-dialog'].open,'no overlays in audience');
          receive('step',1); receive('step',1);
          check(lastMessage().value===slides[current+2].id,'rapid speaker advances are relative');
          receive('jump','unknown'); check(!slides[current+2].hidden,'reject invalid slide');
          key('Home'); check(lastMessage().value===slides[0].id,'sync audience keys');
          location.hash='#sdd'; winHandlers.hashchange();
          check(lastMessage().value==='sdd','sync audience deep links');
          receive('stop');
          check(peer.closed && !classes.has('audience') && focused==='present','speaker can end presentation');
        ''')

    def test_presenter_shows_notes_and_sends_navigation_requests_offline(self):
        self.context('#sdd', presenter=True, offline=True).eval('''
          check(classes.has('presenter') && !elements['notes-panel'].hidden,'speaker sees notes');
          check(!elements['stop-presenting'].hidden,'speaker has explicit exit');
          check(sent[0].slideDeck==='ready' && sent[0].target==='*','file origin handshake');
          key('n'); key('Escape'); check(!elements['notes-panel'].hidden,'notes stay visible');
          key('ArrowRight'); key('ArrowRight');
          check(sent.length===3 && sent.slice(1).every(m=>m.slideDeck==='step' && m.value===1),'send relative steps');
          receive('slide','kisssdd-prozess',{});
          check(location.hash==='#sdd','reject unrelated file window');
          receive('slide','kisssdd-prozess');
          check(location.hash==='#kisssdd-prozess','speaker follows audience');
          check(elements['note-content'].innerHTML===slideData.find(s=>s.id==='kisssdd-prozess').notes,'new notes match slide');
          check(sent.length===3,'no echo loop');
          key('o'); buttons[0].handlers.click();
          check(lastMessage().slideDeck==='jump' && lastMessage().value===slides[0].id,'overview can drive audience');
          elements['stop-presenting'].handlers.click(); check(lastMessage().slideDeck==='stop','send stop request');
        ''')

    def test_next_slide_preview_tracks_navigation_and_ends_on_last_slide(self):
        self.context('#leitplanken', presenter=True).eval('''
          const frame=elements['next-preview-frame'];
          check(!elements['next-preview'].hidden && !frame.hidden,'speaker preview shows');
          check(frame.children[0].dataset.slideId==='enablement','preview uses next slide and keeps layout');
          check(!frame.children[0].id && !frame.children[0].querySelector('h1').id,'clones omit document IDs');
          check(frame.children[0].notesRemoved && !frame.children[0].hidden,'only folio graphic cloned');
          check(frame.style['--preview-scale']==='0.2','thumbnail fits frame');
          receive('slide','sdd');
          check(frame.children[0].dataset.slideId==='kisssdd-prozess','preview follows sync jump');
          frame.clientWidth=160; winHandlers.resize();
          check(frame.style['--preview-scale']==='0.1','thumbnail fits after resize');
          receive('slide','vielen-dank');
          check(frame.hidden && frame.children.length===0,'no clone after final slide');
          check(elements['next-preview-title'].textContent==='Keine weitere Folie.','explicit final state');
          receive('slide','fragen');
          check(!frame.hidden && frame.children[0].dataset.slideId==='vielen-dank','preview returns when going back');
        ''')
        self.context().eval('''
          key('n');
          check(elements['next-preview'].hidden,'ordinary notes do not show preview');
          elements.present.handlers.click(); receive('ready');
          check(elements['next-preview-frame'].children.length===0,'audience does not create preview');
        ''')

    def test_blocked_or_manually_closed_popup_leaves_navigation_available(self):
        self.context().eval('''
          popupBlocked=true; elements.present.handlers.click();
          check(!elements.notice.hidden && !classes.has('audience'),'blocked popup is reported without changing view');
          popupBlocked=false; elements.present.handlers.click(); receive('ready');
          peer.closed=true; watch();
          check(!classes.has('audience') && !watch,'window close restores normal view');
          key('ArrowRight'); check(!slides[1].hidden,'normal navigation still works');
        ''')

    def test_escape_exits_audience_outside_fullscreen(self):
        self.context().eval('''
          elements.present.handlers.click(); receive('ready');
          key('Escape'); check(peer.closed && !classes.has('audience'),'escape ends presentation');
        ''')

    def test_modifiers_resize_and_touch(self):
        self.context().eval('''
          key('ArrowRight',{ctrlKey:true}); check(!slides[0].hidden,'modified ignored');
          elements.deck.clientWidth=800; elements.deck.clientHeight=450;
          winHandlers.resize(); check(lastScale==='0.5','fit');
          elements.deck.handlers.touchstart({touches:[{clientX:200,clientY:100}],target:{closest:()=>null}});
          elements.deck.handlers.touchend({changedTouches:[{clientX:100,clientY:110}]});
          check(!slides[1].hidden,'swipe next');
          elements.deck.handlers.touchstart({touches:[{clientX:100,clientY:100}],target:{closest:()=>null}});
          elements.deck.handlers.touchcancel();
          elements.deck.handlers.touchend({changedTouches:[{clientX:200,clientY:100}]});
          check(!slides[1].hidden,'cancelled touch');
        ''')


if __name__ == '__main__':
    unittest.main(verbosity=2)
