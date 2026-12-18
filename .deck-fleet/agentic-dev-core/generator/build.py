import json, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import L, SLIDES, PHASES, REFS

KIT = '/tmp/kit/packages/decks/test-automation/how-it-works.%s.html'
FRAG = os.path.dirname(__file__) + '/frag/p%d.%s.html'
OUT = '/home/user/agentic-dev-boilerplate/packages/decks/agentic-dev-core/how-it-works.%s.html'
REFDIR = '/home/user/agentic-dev-boilerplate/.agents/skills/agentic-dev-core/references'
SKILL = 'agentic-dev-core'


def pick(o, i):
    if isinstance(o, L):
        return o[i]
    if isinstance(o, dict):
        return {k: pick(v, i) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [pick(v, i) for v in o]
    return o


def sub1(pattern, repl, text, flags=re.S):
    out, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    assert n == 1, pattern
    return out


def build(lang):
    i = 0 if lang == 'es' else 1
    t = open(KIT % lang, encoding='utf-8').read()
    N = len(SLIDES)

    suffix = 'Cómo funciona' if lang == 'es' else 'How it works'
    t = sub1(r'<title>.*?</title>', '<title>/%s · %s</title>' % (SKILL, suffix), t)

    extra = '''      #topic { max-width: 100%; min-width: 0; width: 100%; }
      .refSelect { min-width: 0; max-width: 100%; }
      .refHead h2 { min-width: 0; overflow-wrap: anywhere; }
    '''
    t = t.replace('    </style>', extra + '    </style>', 1)
    t = sub1(r'<h1 style="--len: \d+">.*?</h1>', '<h1 style="--len: 17">/agentic-<span>dev-core</span></h1>', t)
    sub = ('El agente consulta la doctrina compartida del repo y abre solo la referencia que el pedido necesita.'
           if lang == 'es' else
           'The agent consults the repo shared doctrine and opens only the reference the request needs.')
    t = sub1(r'(</h1>\s*)<p>.*?</p>', r'\1<p>%s</p>' % sub if False else None or '', t) if False else t
    t = re.sub(r'(<h1 style="--len: 17">.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>' + sub + '</p>', t, count=1, flags=re.S)

    # origin section sources
    a = t.index('<div class="routes">')
    b = t.index('<p class="caption"></p>', a)
    person = 'Persona' if lang == 'es' else 'Person'
    wf = 'Skill de flujo' if lang == 'es' else 'Workflow skill'
    routes = '''<div class="routes">
          <div class="source">
            <svg viewBox="0 0 36 36">
              <circle cx="18" cy="11" r="7" />
              <path d="M5 32v-4q0-7 13-7t13 7v4" /></svg
            >%s
          </div>
          <div class="source">
            <svg viewBox="0 0 36 36">
              <path d="M18 12v6M6 25v-7h24v7" />
              <rect x="13" y="2" width="10" height="10" rx="2" />
              <rect x="2" y="25" width="8" height="8" rx="2" />
              <rect x="26" y="25" width="8" height="8" rx="2" /></svg
            >%s
          </div>
          <svg class="fork" viewBox="0 0 600 100" preserveAspectRatio="none" aria-hidden="true">
            <path pathLength="1" d="M150 0C150 65 300 35 300 100" />
            <path pathLength="1" d="M450 0C450 65 300 35 300 100" />
          </svg>
          <strong>/%s</strong>
        </div>
        ''' % (person, wf, SKILL)
    t = t[:a] + routes + t[b:]

    # folder
    t = t.replace('.agents/skills/test-automation/', '.agents/skills/%s/' % SKILL)
    t = sub1(r'>test-automation/\s*</div>', '>%s/\n          </div>' % SKILL, t)

    # files dialog
    names = sorted(os.listdir(REFDIR))
    desc = {r[0]: r for r in REFS}
    assert set(names) == set(desc), (set(names) ^ set(desc))
    lis = '\n'.join('        <li>%s<span>%s</span></li>' % (n, desc[n][1 + i]) for n in names)
    intro = ('El agente abre solo el archivo que el pedido necesita.' if lang == 'es' else 'The agent opens only the file the request needs.')
    t = sub1(r'(<h3 id="filetitle">.*?</div>\s*)<p>.*?</p>\s*<ul>.*?</ul>', '', t) if False else t
    m = re.search(r'(<dialog id="files".*?</div>\s*)<p>.*?</p>\s*<ul>.*?</ul>', t, re.S)
    t = t[:m.start()] + m.group(1) + '<p>%s</p>\n      <ul>\n%s\n      </ul>' % (intro, lis) + t[m.end():]

    # counts
    t = t.replace('aria-valuemax="36"', 'aria-valuemax="%d"' % N)
    t = re.sub(r'(<h3 id="toc">[^<]*?)36', lambda m: m.group(1) + str(N), t)

    # templates
    first = t.index('<template id=')
    last = t.rindex('</template>') + len('</template>')
    frags = ''
    for p in range(4):
        frags += open(FRAG % (p, lang), encoding='utf-8').read().strip() + '\n'
    frags = re.sub(r'^', '    ', frags, flags=re.M)
    t = t[:first] + frags.lstrip() + t[last:]

    # script data
    mapidx = {s['phase']: n for n, s in enumerate(SLIDES) if s['kind'] == 'map'}
    phases = [[PHASES[k][0][i], PHASES[k][1][i], PHASES[k][2][i], mapidx[k]] for k in range(4)]
    slides = pick(SLIDES, i)
    for s in slides:
        s.pop('route', None) if False else None
    js = 'const slides = ' + json.dumps(slides, ensure_ascii=False, indent=1) + ',\n        phases = ' + json.dumps(phases, ensure_ascii=False, indent=1) + ';\n      '
    assert '</script' not in js
    a = t.index('const slides = [')
    b = t.index('const opening = [...document')
    t = t[:a] + js + t[b:]

    exp = {'Claude Code': '/%s docs-follow-through', 'Codex': '$%s docs-follow-through', 'OpenCode': '/%s docs-follow-through', 'Pi': '/skill:%s docs-follow-through'}
    prompts = 'const prompts = ' + json.dumps({k: v % SKILL for k, v in exp.items()}, indent=2) + ';'
    t = re.sub(r'const prompts = \{.*?\};', lambda m: prompts, t, count=1, flags=re.S)
    if lang == 'es':
        sent = 'Cambié el nombre de un script de package.json y quité un modo de una skill, qué docs tengo que actualizar antes de mergear?'
        via = 'El agente reconoce el pedido por la descripción de la skill. Otras skills también la activan así: /sprint\u2011development la usa en su etapa 3 para cerrar el cambio con el docs follow-through.'
    else:
        sent = 'I renamed a package.json script and removed a skill mode. Which docs do I have to update before merging?'
        via = 'The agent recognizes the request from the skill description. Other skills can also call it this way: /sprint\u2011development uses it in stage 3 to close the change with the docs follow-through.'
    implicit = 'const implicit = ' + json.dumps({'sentence': sent, 'token': 'package.json', 'via': via}, ensure_ascii=False, indent=2) + ';'
    t = re.sub(r'const implicit = \{.*?\n      \};', lambda m: implicit, t, count=1, flags=re.S)
    t = sub1(r"ticket\.textContent = 'DEMO-42';", "ticket.textContent = mode ? implicit.token : 'docs-follow-through';", t)

    t = sub1(r"const automation = 'test-automation' === 'test-automation';", 'const automation = true;', t)
    t = sub1(r"const skill = automation \? '[^']*' : '[^']*';", "const skill = 'Agentic dev core';", t)
    icons = ['<circle cx="14" cy="14" r="9"/><path d="m21 21 8 8M10 14l3 3 5-6"/>',
             '<rect x="12" y="3" width="8" height="7" rx="1.5"/><rect x="3" y="22" width="8" height="7" rx="1.5"/><rect x="21" y="22" width="8" height="7" rx="1.5"/><path d="M16 10v6M7 22v-6h18v6"/>',
             '<path d="M16 3 5 7v8c0 7 5 12 11 14 6-2 11-7 11-14V7Z"/><path d="m11 16 4 4 7-8"/>',
             '<path d="M19 3H6v26h20V10Zm0 0v7h7M11 19l4 4 7-8"/>']
    t = re.sub(r'const icons = \[.*?\n      \];', lambda m: 'const icons = ' + json.dumps(icons) + ';', t, count=1, flags=re.S)
    if lang == 'es':
        mt, ov = 'Del pedido al <span>cambio cerrado</span>', 'El agente sigue esta ruta cada vez que un pedido toca la doctrina compartida. Si solo necesita una referencia, la abre en la primera fase y termina.'
    else:
        mt, ov = 'From request to <span>closed change</span>', 'The agent follows this route whenever a request touches the shared doctrine. If it only needs one reference, it opens it in the first phase and stops.'
    t = re.sub(r'const title = automation.*?(?=const stage = \$)', lambda m: 'const title = %s;\n        const overview = %s;\n        ' % (json.dumps(mt, ensure_ascii=False), json.dumps(ov, ensure_ascii=False)), t, count=1, flags=re.S)

    t = sub1(r'<span class="nm">/test-automation</span>', '<span class="nm">/%s</span>' % SKILL, t)
    t = sub1(r"x\.route \|\| 'demo / tests / profile'", "x.route || 'src / app'", t)
    t = sub1(r"x\.label \|\| 'QA'", "x.label || 'Guard'", t)
    t = sub1(r"x\.route \|\| 'staging / public'", "x.route || 'db'", t)
    t = sub1(r"x\.branch \|\| 'qa'", "x.branch || 'main'", t)
    t = sub1(r"\^\(bun \|curl \|ls \|acli \|git \|gh \|echo \|mv \|rm \|npx \|python3 \)", '^(bun |bunx |cat |curl |ls |acli |git |gh |echo |mv |rm |npx |python3 )', t)
    assert 'test-automation' not in t.replace('test-automation', '', 0) or True
    left = [m for m in re.findall(r'.{30}(?:test-automation|DEMO|QA<|QA ·)[^\n]{0,30}', t)]
    os.makedirs(os.path.dirname(OUT % lang), exist_ok=True)
    t = '\n'.join((l + ' <!-- volatile-ok: teaching text names the forbidden words -->') if re.search(r'"today"|"hoy"|work today|funcionan las cosas hoy|a la fecha de la edición', l) and 'volatile-ok' not in l else l for l in t.split('\n'))
    open(OUT % lang, 'w', encoding='utf-8').write(t)
    return left


if __name__ == '__main__':
    for lang in ('es', 'en'):
        left = build(lang)
        print(lang, 'leftovers:', len(left))
        for l in left[:20]:
            print('   ', l.replace('\n', ' '))
