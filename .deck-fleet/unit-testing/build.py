#!/usr/bin/env python3
# Rebuilds packages/decks/unit-testing/how-it-works.{es,en}.html from the approved test-automation pilot (player) plus
# data.py (narrative) and the production decks (Detail topics). Usage: build.py <kit-dir> <repo-dir> <production-snapshot-dir>
import json, re, sys, html
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

sys.path.insert(0, str(Path(__file__).parent))
import data

KIT, REPO, PROD = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
PILOT = KIT / 'packages/decks/test-automation'
OUT = REPO / 'packages/decks/unit-testing'

TOPICS = [
    # id, phase, label es, label en, source
    (1, 0, 'Mapa', 'Map', 'mapa'),
    (2, 0, 'Portada', 'Cover', 'hero'),
    (3, 0, 'Cuándo usarla', 'When to use it', 'cuando'),
    (4, 0, 'Cómo invocarla', 'How to invoke it', 'invocar'),
    (5, 0, 'Qué lee', 'What it reads', 'entradas'),
    (6, 0, 'Puerta 1 · sola', 'Door 1 · standalone', 'sola'),
    (7, 0, 'Puerta 2 · Stage 2', 'Door 2 · Stage 2', 'stage2'),
    (8, 0, 'TDD · cuándo', 'TDD · when', 'tdd-cuando'),
    (9, 1, 'Nombres', 'Naming', 'nombres'),
    (10, 1, 'Mocks', 'Mocking', 'mocks'),
    (11, 2, 'TDD · el ciclo', 'TDD · the cycle', 'tdd-ciclo'),
    (12, 3, 'Cobertura', 'Coverage', 'cobertura'),
    (13, 3, 'Rieles', 'Guardrails', 'rieles'),
    (14, 3, 'A quién pasa la posta', 'Who gets the baton', 'handoffs'),
    (15, 3, 'Cierre', 'Wrap-up', 'cierre'),
]

HOSTS_FIX = {
    'es': {
        'OpenCode': ('/unit-testing qué mockear aquí', 'Misma barra que en Claude Code.'),
        'Codex': ('$unit-testing write unit tests for this function', 'Con $ en lugar de la barra, en CLI o Desktop.'),
    },
    'en': {
        'OpenCode': ('/unit-testing what to mock here', 'Same slash as in Claude Code.'),
        'Codex': ('$unit-testing write unit tests for this function', 'Uses $ instead of the slash, in CLI or Desktop.'),
    },
}
IMPLICIT_NOTE = {
    'es': 'También puedes pedirlo sin nombrar la skill ("escribe los unit tests de esta función con TDD"): el agente la elige por su descripción, igual en todos los terminales.',
    'en': 'You can also ask without naming the skill ("write the unit tests for this function with TDD"): the agent picks it from its description, the same in every terminal.',
}


def esc(s):
    return html.escape(s, quote=False)


def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            out.append(esc(str(c)))
        elif isinstance(c, Tag):
            cls = c.get('class') or []
            inner = inline(c)
            if c.name == 'span' and 'mono' in cls:
                out.append(f'<span class="ref-mono">{inner}</span>')
            elif c.name == 'a':
                href = c.get('href', '')
                if href.startswith('#') or not href:
                    out.append(inner)
                else:
                    out.append(f'<a href="{href}">{inner}</a>')
            elif c.name in ('b', 'i', 'em', 'code'):
                out.append(f'<{c.name}>{inner}</{c.name}>')
            elif c.name == 'br':
                out.append('<br>')
            elif c.name == 'span' and ('num' in cls):
                continue
            else:
                out.append(inner)
    return ''.join(out)


def clean(s):
    return re.sub(r'\s+', ' ', s).strip()


def ptxt(node):
    return clean(inline(node))


def table(el):
    t = el.find('table')
    head = [clean(inline(th)) for th in t.find('thead').find_all('th')]
    rows = []
    for tr in t.find('tbody').find_all('tr'):
        cells = []
        for i, c in enumerate(tr.find_all(['th', 'td'])):
            v = clean(inline(c))
            cells.append(f'<td><b>{v}</b></td>' if c.name == 'th' else f'<td>{v}</td>')
        rows.append('<tr>' + ''.join(cells) + '</tr>')
    return '<table class="ref-tt"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table>'


def pre(el):
    out = []
    for c in el.children:
        if isinstance(c, NavigableString):
            out.append(esc(str(c)))
        else:
            cls = (c.get('class') or [''])[0]
            m = {'k': 'ref-kw', 's': 'ref-str', 'c': 'ref-cmt'}.get(cls)
            out.append(f'<span class="{m}">{esc(c.get_text())}</span>' if m else esc(c.get_text()))
    return '<pre>' + ''.join(out) + '</pre>'


def card_list(items):
    return ''.join(items)


def block(el):
    cls = el.get('class') or []
    if 'sec-head' in cls:
        return ''
    if 'planes' in cls:
        out = []
        for pl in el.select(':scope > .plane'):
            tag = pl.find(class_='tag')
            h3 = pl.find('h3')
            lis = ''.join(f'<li>{ptxt(li)}</li>' for li in pl.find('ul').find_all('li', recursive=False))
            out.append(f'<div class="ref-card"><p class="ref-small ref-dim2">{ptxt(tag)}</p><h4>{ptxt(h3)}</h4><ul>{lis}</ul></div>')
        return '<div class="ref-cols ref-c2 ref-mt-m">' + ''.join(out) + '</div>'
    if 'trio' in cls:
        out = []
        for d in el.find_all('div', recursive=False):
            k = d.find(class_='k')
            ps = ''.join(f'<p>{ptxt(p)}</p>' for p in d.find_all('p', recursive=False))
            out.append(f'<div class="ref-card"><h4>{ptxt(k)}</h4>{ps}</div>')
        return '<div class="ref-cols ref-c3 ref-mt-m">' + ''.join(out) + '</div>'
    if 'steps' in cls:
        out = []
        for i, st in enumerate(el.select(':scope > .step'), 1):
            out.append(f'<div class="ref-step"><div class="ref-num">{i}</div><h4>{ptxt(st.find("h3"))}</h4><p>{ptxt(st.find("p"))}</p></div>')
        return '<div class="ref-steps ref-mt-m">' + ''.join(out) + '</div>'
    if 'tablewrap' in cls:
        return '<div class="ref-mt-m">' + table(el) + '</div>'
    if 'figcap' in cls:
        return f'<p class="ref-small ref-dim2 ref-mt-s">{ptxt(el)}</p>'
    if 'gotchas' in cls:
        out = []
        for g in el.select(':scope > .g'):
            b = g.find('b')
            sp = g.find('span', recursive=False)
            out.append(f'<div class="ref-card"><h4>{ptxt(b)}</h4><p>{ptxt(sp)}</p></div>')
        return '<div class="ref-cols ref-c3 ref-mt-m">' + ''.join(out) + '</div>'
    if 'callout' in cls:
        return f'<div class="ref-callout ref-mt-m">{ptxt(el)}</div>'
    if 'gate' in cls:
        return f'<div class="ref-callout ref-good ref-mt-m">{ptxt(el)}</div>'
    if 'code' in cls and el.name == 'pre':
        return '<div class="ref-term ref-mt-m">' + pre(el) + '</div>'
    if 'check' in cls:
        lis = []
        for it in el.select(':scope > .it'):
            sp = [s for s in it.find_all('span', recursive=False) if 'bx' not in (s.get('class') or [])][0]
            lis.append(f'<li>{ptxt(sp)}</li>')
        return '<ul>' + ''.join(lis) + '</ul>'
    if 'hosts' in cls:
        out = []
        for h in el.select(':scope > .host'):
            name = ptxt(h.find('h3'))
            say = ptxt(h.find(class_='say'))
            note = ptxt(h.find('p'))
            out.append((name, say, note))
        return out
    if 'alts' in cls:
        out = []
        for a in el.select(':scope > .alt'):
            out.append(f'<div class="ref-card"><p class="ref-small ref-dim2">{ptxt(a.find(class_="kk"))}</p><h4>{ptxt(a.find("h3"))}</h4><p>{ptxt(a.find("p"))}</p></div>')
        return '<div class="ref-cols ref-c2 ref-mt-m">' + ''.join(out) + '</div>'
    if 'lanes' in cls:
        out = []
        for ln in el.select(':scope > .lane'):
            wfs = []
            for wf in ln.select(':scope > .wf'):
                lt = wf.find(class_='lt')
                inner = [s for s in wf.find_all('span', recursive=False) if 'lt' not in (s.get('class') or [])][0]
                title = ptxt(inner.find('b'))
                desc = ptxt(inner.find('span'))
                wfs.append(f'<p><b>{ptxt(lt)} · {title}</b> {desc}</p>')
            out.append(f'<div class="ref-card"><h4>{ptxt(ln.find(class_="lane-head"))}</h4>{"".join(wfs)}</div>')
        return '<div class="ref-cols ref-c3 ref-mt-m">' + ''.join(out) + '</div>'
    if el.name == 'p':
        return f'<p class="ref-mt-m">{ptxt(el)}</p>'
    raise SystemExit('unhandled block: ' + str(el)[:120])


def head(sec_head, kicker_override=None, h_override=None):
    ey = sec_head.find(class_='eyebrow')
    for n in ey.find_all(class_='num'):
        n.decompose()
    k = clean(ey.get_text()).lstrip('· ').strip()
    h2 = ptxt(sec_head.find('h2'))
    sub = sec_head.find(class_='sub')
    out = f'<p class="ref-kicker">{esc(kicker_override or k)}</p><h3 class="ref-h2">{h_override or h2}</h3>'
    return out, ('<p>' + ptxt(sub) + '</p>' if sub else '')


def section_topic(soup, sid, lang):
    sec = soup.find('section', id=sid)
    wrap = sec.find(class_='wrap')
    h, sub = head(wrap.find(class_='sec-head'))
    parts = [h, sub]
    hosts = None
    for ch in wrap.find_all(recursive=False):
        if 'sec-head' in (ch.get('class') or []):
            continue
        r = block(ch)
        if isinstance(r, list):
            hosts = r
            parts.append('@@HOSTS@@')
        else:
            parts.append(r)
    s = ''.join(parts)
    if sid == 'invocar':
        cards = []
        for name, say, note in hosts:
            if name in HOSTS_FIX[lang]:
                say, note = HOSTS_FIX[lang][name]
            cards.append(f'<div class="ref-card"><h4>{name}</h4><p><span class="ref-mono">{esc(say)}</span></p><p>{note}</p></div>')
        s = s.replace('@@HOSTS@@', '<div class="ref-cols ref-c2 ref-mt-m">' + ''.join(cards) + '</div>' + f'<p class="ref-small ref-dim2 ref-mt-s">{IMPLICIT_NOTE[lang]}</p>')
    return s


def tdd_topics(soup, lang):
    sec = soup.find('section', id='tdd')
    wrap = sec.find(class_='wrap')
    sh = wrap.find(class_='sec-head')
    kids = [c for c in wrap.find_all(recursive=False) if c is not sh]
    steps = [c for c in kids if 'steps' in (c.get('class') or [])][0]
    seams = [c for c in kids if c.name == 'p'][0]
    tablew = [c for c in kids if 'tablewrap' in (c.get('class') or [])][0]
    figcap = [c for c in kids if 'figcap' in (c.get('class') or [])][0]
    gotchas = [c for c in kids if 'gotchas' in (c.get('class') or [])][0]
    h, sub = head(sh)
    cycle = h + sub + block(steps) + block(gotchas)
    kick = clean(sh.find(class_='eyebrow').get_text()).lstrip('· ').strip()
    cuando_h = {'es': 'Test-first o después, según el código', 'en': 'Test-first or after, by kind of code'}[lang]
    when = f'<p class="ref-kicker">{esc(kick)}</p><h3 class="ref-h2">{cuando_h}</h3>' + block(seams) + block(tablew) + block(figcap)
    return when, cycle


def hero_topic(soup, lang):
    hero = soup.find('header', class_='hero')
    kick = hero.find(class_='kicker')
    for n in kick.find_all(class_='num'):
        n.decompose()
    h1 = ptxt(hero.find('h1'))
    lede = ptxt(hero.find(class_='lede'))
    chips = ''.join(f'<span class="ref-chip">{ptxt(c)}</span>' for c in hero.select('.hero-meta .chip'))
    nodes = []
    for i, nd in enumerate(hero.select('.pipe .node'), 1):
        nodes.append(f'<div class="ref-step"><div class="ref-num">{i}</div><h4>{ptxt(nd.find(class_="n"))} · {ptxt(nd.find("h3"))}</h4><p>{ptxt(nd.find("p"))}</p></div>')
    return (f'<p class="ref-kicker">{esc(clean(kick.get_text()).lstrip("· ").strip())}</p><h3 class="ref-h2">{h1}</h3><p>{lede}</p>'
            f'<p class="ref-mt-m">{chips}</p><div class="ref-steps ref-mt-m">{"".join(nodes)}</div>')


def footer_topic(soup):
    f = soup.find('footer')
    p = f.find(class_='prose').find('p')
    for b in p.find_all('b'):
        b.attrs.pop('style', None)
    src = f.find(class_='sig')
    spans = src.find_all('span', recursive=False)
    link = src.find('a')
    return f'<p>{ptxt(p)}</p><p class="ref-small ref-dim2 ref-mt-m">{ptxt(spans[0])} · <a href="{link["href"]}">{ptxt(link)}</a></p>'


def templates(lang):
    soup = BeautifulSoup((PROD / f'how-it-works.{lang}.html').read_text(), 'lxml')
    when, cycle = tdd_topics(soup, lang)
    body = {}
    for _, _, _, _, src in TOPICS:
        if src == 'hero':
            body[src] = hero_topic(soup, lang)
        elif src == 'cierre':
            body[src] = footer_topic(soup)
        elif src == 'tdd-cuando':
            body[src] = when
        elif src == 'tdd-ciclo':
            body[src] = cycle
        else:
            body[src] = section_topic(soup, src, lang)
    soup2 = BeautifulSoup((PROD / f'how-it-works.{lang}.html').read_text(), 'lxml')
    out = []
    for n, phase, es, en, src in TOPICS:
        label = es if lang == 'es' else en
        out.append(f'<template id="doc{n}" data-phase="{phase}" data-doc="{n}" data-label="{esc(label)}">{body[src]}</template>')
    return '\n'.join(out)


def sub1(pattern, repl, s, flags=re.S, count=1):
    new, n = re.subn(pattern, lambda m: repl, s, count=count, flags=flags)
    if n != count:
        raise SystemExit(f'pattern not found ({n}): {pattern[:60]}')
    return new


def rep1(s, old, new):
    if s.count(old) != 1:
        raise SystemExit(f'expected exactly one {old!r}, found {s.count(old)}')
    return s.replace(old, new)


CSS_PATCH = """
      .diffbox .line > span {
        flex: none;
        white-space: nowrap;
      }
      @media (max-width: 720px) {
        .line > span {
          min-width: 2.7rem;
        }
      }
      .titlebar strong {
        white-space: nowrap;
      }
      .titlebar span {
        min-width: 0;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .wire span {
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        max-width: 46%;
      }
      @media (max-width: 960px) {
        .wire span {
          max-width: 56%;
        }
      }
      @media (max-width: 720px) {
        .wire span {
          max-width: 64%;
        }
        #sample {
          min-width: 0;
          overflow: hidden;
          text-overflow: ellipsis;
          white-space: nowrap;
        }
      }
"""


def build(lang):
    s = (PILOT / f'how-it-works.{lang}.html').read_text()
    C = data.COVER[lang]
    slides = data.build_slides(lang)
    ph = data.phases(lang)
    n = len(slides)
    a = s.index('<template id="doc')
    b = s.index('<script>')
    s = s[:a] + templates(lang) + '\n    ' + s[b:]
    s = sub1(r'<title>.*?</title>', f'<title>{C["title"]}</title>', s)
    s = rep1(s, '<h1>/test-<span>automation</span></h1>', '<h1>/unit-<span>testing</span></h1>')
    m = re.search(r'</h1>(\s*)<p>(.*?)</p>', s, re.S)
    s = s[:m.start(2)] + C['lede'] + s[m.end(2):]
    s = rep1(s, '>Coordinador\n' if lang == 'es' else '>Coordinator\n', f'>{C["second_source"]}\n')
    s = rep1(s, '<strong>/test-automation</strong>', '<strong>/unit-testing</strong>')
    s = rep1(s, '.agents/skills/test-automation/', '.agents/skills/unit-testing/')
    s = rep1(s, '>test-automation/\n', '>unit-testing/\n')
    s = sub1(r'aria-valuemax="\d+"', f'aria-valuemax="{n}"', s)
    s = sub1(r'\d+ (diapositivas|slides)', f'{n} ' + ('diapositivas' if lang == 'es' else 'slides'), s)
    li = ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in data.FILES[lang])
    m = re.search(r'(<dialog id="files".*?<ul>)(.*?)(</ul>)', s, re.S)
    s = s[:m.start(2)] + li + s[m.end(2):]
    a = s.index('      const slides = [')
    b = s.index('      const opening =')
    js = '      const slides = ' + json.dumps(slides, ensure_ascii=False, indent=2) + ',\n        phases = ' + json.dumps(ph, ensure_ascii=False, indent=2) + ';\n'
    s = s[:a] + js + s[b:]
    prompts = {
        'Claude Code': '/unit-testing TDD applyDiscount',
        'Codex': '$unit-testing TDD applyDiscount',
        'OpenCode': '/unit-testing TDD applyDiscount',
        'Pi': '/skill:unit-testing TDD applyDiscount',
    }
    block_js = ('const prompts = ' + json.dumps(prompts, ensure_ascii=False, indent=2) + ';\n      const implicit = ' +
                json.dumps({'sentence': C['implicit'], 'via': C['via']}, ensure_ascii=False, indent=2) + ';')
    m = re.search(r"const prompts = \{.*?\n      \};\n      const implicit = \{.*?\n      \};", s, re.S)
    if not m:
        raise SystemExit('prompts block')
    s = s[:m.start()] + block_js + s[m.end():]
    s = rep1(s, "ticket.textContent = 'DEMO-42';", "ticket.textContent = 'applyDiscount';")
    icons = [
        '<circle cx="14" cy="14" r="10"/><path d="m22 22 7 7M9 14h10m-5-5v10"/>',
        '<circle cx="16" cy="16" r="12"/><path d="m11 11 10 10M21 11 11 21"/>',
        '<circle cx="16" cy="16" r="12"/><path d="m10 16 4 4 8-9"/>',
        '<path d="M19 3H6v26h20V10Zm0 0v7h7M11 19l4 4 7-8"/>',
    ]
    skill_block = ("const skill = 'Unit testing';\n      const icons = " + json.dumps(icons) + ';\n      ')
    m = re.search(r'const automation = .*?(?=function emblem)', s, re.S)
    s = s[:m.start()] + skill_block + s[m.end():]
    m = re.search(r"const title = automation.*?(?=\n        const stage = \$\('stage'\);)", s, re.S)
    s = s[:m.start()] + f"const title = {json.dumps(C['map_title'], ensure_ascii=False)};\n        const overview = {json.dumps(C['map_overview'], ensure_ascii=False)};" + s[m.end():]
    s = sub1(r"\$\('sample'\)\.textContent = '/test-automation", "$('sample').textContent = '/unit-testing", s)
    s = rep1(s, '/^(bun |curl |ls |acli )/', '/^(bun |grep |git |npx )/')
    s = rep1(s, '<b>QA</b>', '<b>Test</b>')
    s = rep1(s, "route = 'demo / tests / profile';", "route = 'demo / src / lib';")
    s = rep1(s, '⑂　qa　　', '⑂　main　　')
    s = rep1(s, '|test|expect|', '|test|it|describe|export|function|return|import|from|expect|')
    a = s.index('const jira = ')
    b = s.index('switch (kind) {', a)
    s = s[:a] + "let app = '',\n          route = '',\n          view = '';\n        " + s[b:]
    a = s.index("          case 'jira':")
    b = s.index("          case 'diff':")
    s = s[:a] + s[b:]
    a = s.index("          case 'db':")
    b = s.index('        }\n        return `<div class="pane app-')
    s = s[:a] + s[b:]
    assert 'automation' not in s.replace('test-automation', ''), 'leftover automation var'
    s = rep1(s, '</style>', CSS_PATCH + '    </style>')
    return s


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ('es', 'en'):
        (OUT / f'how-it-works.{lang}.html').write_text(build(lang))
        print('wrote', lang)
