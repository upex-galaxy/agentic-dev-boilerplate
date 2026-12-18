class L(tuple):
    def __new__(cls, es, en):
        return tuple.__new__(cls, (es, en))


CHAT = L('Dev · Chat', 'Dev · Chat')
AG = '/agentic-dev-core'

PHASES = [
    (L('Elegir', 'Choose'), L('Referencia y alcance', 'Reference and scope'),
     L('El agente identifica qué referencia necesita el pedido y abre solo ese archivo.',
       'The agent identifies which reference the request needs and opens only that file.')),
    (L('Delegar', 'Delegate'), L('Briefing y despacho', 'Briefing and dispatch'),
     L('El agente elige el patrón, arma el briefing de siete componentes y hace que las reglas lleguen al ejecutor.',
       'The agent picks the pattern, writes the seven-component briefing and makes sure the rules reach the executor.')),
    (L('Decidir', 'Decide'), L('Preguntar, registrar, proteger', 'Ask, record, protect'),
     L('El agente decide si pregunta, registra o sigue, y protege secretos, esquema y capas.',
       'The agent decides whether to ask, record or proceed, and protects secrets, schema and layers.')),
    (L('Cerrar', 'Close'), L('Instrucciones, docs y cierre', 'Instructions, docs and close'),
     L('El agente coloca cada frase donde corresponde, deja los docs al día y cierra la etapa con evidencia leída en el destino.',
       'The agent places each sentence where it belongs, keeps the docs in step and closes the stage with evidence read at the destination.')),
]


def chat(title, meta1, frames, words, phase, doc, cargo):
    return dict(kind='chat', title=title, meta=[CHAT, meta1], frames=frames, words=words, phase=phase, doc=doc, cargo=cargo)


def edit(title, folder, frames, words, phase, doc, cargo, top='.agents'):
    return dict(kind='edit', title=title, meta=[top, folder], frames=frames, words=words, phase=phase, doc=doc, cargo=cargo, branch='main')


def term(title, where, frames, words, phase, doc, cargo):
    return dict(kind='term', title=title, meta=[where], frames=frames, words=words, phase=phase, doc=doc, cargo=cargo)


def quiz(title, name, phase, qs, summary):
    return dict(kind='quiz', title=title, name=name, phase=phase, questions=qs, summary=summary)


def mp(title, phase, words):
    return dict(kind='map', title=title, phase=phase, words=words)


SLIDES = [
    dict(kind='open', title=L('La skill', 'The skill'), words=['']),
    dict(kind='open', title=L('Invocación', 'Invocation'), words=[
        L('Directa. La persona pide editar AGENTS.md, añadir una skill, cerrar un cambio con el docs follow-through, armar el briefing de un subagente, decidir si debe preguntar o registrar un ADR. El agente abre la referencia que corresponde.',
          'Direct. The person asks to edit AGENTS.md, add a skill, close a change with the docs follow-through, write a subagent briefing, decide whether to ask or record an ADR. The agent opens the matching reference.'),
        L('Por cita. Una skill de flujo como /sprint-development, /unit-testing o /project-foundation declara en un bloque Dependencies qué referencias de agentic-dev-core carga. La cita no ejecuta nada: indica qué archivo leer.',
          'By citation. A workflow skill such as /sprint-development, /unit-testing or /project-foundation declares in a Dependencies block which agentic-dev-core references it loads. The citation runs nothing: it says which file to read.'),
    ]),
    dict(kind='open', title=L('Archivos', 'Files'), words=[
        L('El agente abre SKILL.md para ver la tabla de referencias: qué skills citan cada una y para qué sirve. El archivo no contiene un flujo que ejecutar.',
          'The agent opens SKILL.md to see the reference table: which skills cite each one and what it is for. The file holds no workflow to run.'),
        L('En references/ vive la doctrina, un archivo por tema. El agente abre solo el que necesita, por ejemplo briefing-template.md para delegar.',
          'references/ holds the doctrine, one file per topic. The agent opens only the one it needs, for example briefing-template.md to delegate.'),
        L('La carpeta evals/ comprueba cuándo debe activarse la skill. Son pedidos de ejemplo, independientes de las pruebas del producto.',
          'The evals/ folder checks when the skill should activate. It holds sample requests, independent from the product tests.'),
        L('evals.json lista pedidos con la conducta esperada. Editar AGENTS.md carga la doctrina de instrucciones. Pedir un arranque de proyecto no activa esta skill.',
          'evals.json lists requests with the expected behavior. Editing AGENTS.md loads the instructions doctrine. Asking for a project bootstrap does not activate this skill.'),
    ]),

    mp(L('Mapa · Elegir', 'Map · Choose'), 0, [
        '', L(PHASES[0][2][0], PHASES[0][2][1])]),
    chat(L('Pedido', 'Request'), AG, [
        [L('Instrucciones', 'Instructions'), L('Quiero agregar una regla de nombres de rama a AGENTS.md', 'I want to add a branch naming rule to AGENTS.md'),
         L('El agente lee instructions-doctrine.md y recorre el árbol de decisión antes de editar.', 'The agent reads instructions-doctrine.md and walks the decision tree before editing.')],
        [L('Subagente', 'Subagent'), L('Voy a mandar a un subagente a migrar tres módulos', 'I am about to send a subagent to migrate three modules'),
         L('El agente lee briefing-template.md y dispatch-patterns.md.', 'The agent reads briefing-template.md and dispatch-patterns.md.')],
        [L('Fuera de alcance', 'Out of scope'), L('Corre el bootstrap del proyecto', 'Run the project bootstrap'),
         L('La skill es pasiva: no crea archivos ni ejecuta comandos. El agente remite al instalador.', 'The skill is passive: it creates no files and runs no commands. The agent points to the installer.')],
    ], [
        L('Si el pedido es cambiar las instrucciones del repo, el agente abre instructions-doctrine.md. Una regla de ramas no va en AGENTS.md: el árbol de decisión la lleva a la sección de git.',
          'If the request changes the repo instructions, the agent opens instructions-doctrine.md. A branch rule does not go in AGENTS.md: the decision tree sends it to the git section.'),
        L('Si el pedido es delegar trabajo, abre briefing-template.md y dispatch-patterns.md. Tres módulos independientes piden el patrón paralelo.',
          'If the request is to delegate work, it opens briefing-template.md and dispatch-patterns.md. Three independent modules call for the parallel pattern.'),
        L('Si el pedido espera una acción de arranque, el agente aclara que la skill es pasiva. El camino es el instalador, no esta skill.',
          'If the request expects a bootstrap action, the agent explains the skill is passive. The path is the installer, not this skill.'),
    ], 0, 2, ''),
    edit(L('La tabla', 'The table'), '.agents/skills', [
        ['SKILL.md', '## References cited by other skills', '| File | Cited by | Purpose |', '| ---- | -------- | ------- |',
         '| references/briefing-template.md | sprint-development | 7-component briefing |', '| references/dispatch-patterns.md | all workflow skills | Single, Sequential, Parallel, Background |', '5'],
        ['unit-testing/SKILL.md', '## Dependencies', '', 'Requires `agentic-dev-core`. Loads on demand:', '- agentic-dev-core/references/briefing-template.md', '- agentic-dev-core/references/dispatch-patterns.md', '5'],
        ['REGISTRY.md', '## Skill: agentic-dev-core', '- passive library: creates no file', '- secrets: use a name, never a value', '- instructions: follow instructions-doctrine', '- docs: close with the follow-through', '3'],
    ], [
        L('El agente busca en la tabla de SKILL.md qué referencia responde al pedido. Cada fila dice qué skills la citan y para qué sirve.',
          'The agent looks in the SKILL.md table for the reference that answers the request. Each row says which skills cite it and what it is for.'),
        L('Una skill de flujo declara sus dependencias en un bloque Dependencies. El bloque es documentación: el agente lee la lista y abre esos archivos, nada se conecta solo.',
          'A workflow skill declares its dependencies in a Dependencies block. The block is documentation: the agent reads the list and opens those files, nothing wires itself.'),
        L('Un subagente no recorre references/. Recibe las reglas compactas de REGISTRY.md, generado desde el frontmatter de cada skill. Una regla que solo vive en una referencia no obliga a nadie.',
          'A subagent does not walk references/. It gets the compact rules from REGISTRY.md, generated from each skill frontmatter. A rule that lives only in a reference binds nobody.'),
    ], 0, 3, L('Dependencies', 'Dependencies'), top='.agents'),
    chat(L('Skills componibles', 'Composable skills'), AG, [
        [L('Escaneo', 'Scan'), L('Voy a escribir TypeScript dentro de una skill de flujo', 'I am about to write TypeScript inside a workflow skill'),
         L('El agente lee complementary_categories del frontmatter: la categoría es language.', 'The agent reads complementary_categories from the frontmatter: the category is language.')],
        [L('T1 y T3', 'T1 and T3'), L('Hay una skill T3 instalada, por ejemplo typescript-advanced-types', 'An installed T3 skill exists, for example typescript-advanced-types'),
         L('Una coincidencia T1 o T3 se carga en silencio y se recuerda durante la sesión.', 'A T1 or T3 match loads silently and is remembered for the session.')],
        [L('T4', 'T4'), L('Hay una skill de usuario (T4) que encaja', 'A user-level (T4) skill fits'),
         L('Detected &lt;skill&gt; (T4). Apply when consulting typescript-patterns.md? Y/N', 'Detected &lt;skill&gt; (T4). Apply when consulting typescript-patterns.md? Y/N')],
    ], [
        L('Cuando una referencia toca una categoría de skills de la comunidad, el agente lee la categoría declarada en el frontmatter. Aquí es language.',
          'When a reference touches a community skill category, the agent reads the category declared in the frontmatter. Here it is language.'),
        L('Escanea las skills realmente instaladas, no solo REGISTRY.md, que lista únicamente las del repo. T1 y T3 se cargan sin preguntar.',
          'It scans the skills actually installed, not just REGISTRY.md, which lists only the repo skills. T1 and T3 load without asking.'),
        L('Una coincidencia T4 se pregunta una sola vez y la respuesta se guarda. Sin nadie al teclado, el agente omite la T4 y lo dice en su informe.',
          'A T4 match is asked once and the answer is cached. With nobody at the keyboard, the agent skips the T4 skill and says so in its report.'),
    ], 0, 3, 'T4'),
    term(L('Instalación entera', 'Whole install'), 'dev / project', [
        ['bunx create-agentic-dev@latest my-app', L('capa instalada entera  ·  sigue /project-foundation', 'whole layer installed  ·  next /project-foundation')],
        ['bunx create-agentic-dev@latest --adopt', L('app existente  ·  sigue /project-adoption', 'existing app  ·  next /project-adoption')],
        ['/agentic-dev-core bootstrap', L('✕ sin acción de arranque  ·  biblioteca pasiva', '✕ no bootstrap action  ·  passive library')],
    ], [
        L('Un proyecto nuevo se instala entero con create-agentic-dev. Después el agente sigue con /project-foundation y /project-bootstrap.',
          'A new project installs whole with create-agentic-dev. Then the agent continues with /project-foundation and /project-bootstrap.'),
        L('Una app existente usa la opción --adopt desde la raíz de su repositorio. Después sigue /project-adoption.',
          'An existing app uses the --adopt option from its repository root. Then /project-adoption follows.'),
        L('La skill no ofrece instalación por partes ni acción de arranque. Quien la invoca esperando eso es enviado al camino de instalación que corresponde.',
          'The skill offers no per-skill install and no bootstrap action. Whoever invokes it expecting that is sent to the matching install path.'),
    ], 0, 4, L('instalar', 'install')),
    quiz(L('Repaso · Elegir', 'Checkpoint · Choose'), L('Elegir', 'Choose'), 0, [
        [L('Qué contiene agentic-dev-core?', 'What does agentic-dev-core hold?'),
         [L('Un flujo que ejecuta pasos', 'A workflow that runs steps'), L('Doctrina que otras skills citan y el agente abre a pedido', 'Doctrine other skills cite and the agent opens on demand'), L('Scripts de instalación', 'Install scripts')], 1,
         L('Es una biblioteca pasiva: no crea archivos ni ejecuta comandos.', 'It is a passive library: it creates no files and runs no commands.')],
        [L('Cómo llega una regla obligatoria a un subagente?', 'How does a mandatory rule reach a subagent?'),
         [L('Leyendo todo references/', 'By reading all of references/'), L('Por las reglas compactas del registro y el briefing', 'Through the registry compact rules and the briefing'), L('Se infiere sola', 'It is inferred')], 1,
         L('Un subagente ve su briefing, las reglas compactas y los archivos que el briefing nombra.', 'A subagent sees its briefing, the compact rules and the files the briefing names.')],
        [L('Qué hace el agente con una skill T4 que encaja?', 'What does the agent do with a T4 skill that fits?'),
         [L('La carga en silencio', 'Loads it silently'), L('Pregunta una vez y recuerda la respuesta', 'Asks once and remembers the answer'), L('La ignora siempre', 'Always ignores it')], 1,
         L('Sin nadie al teclado la omite y lo informa.', 'With nobody at the keyboard it skips it and reports that.')],
    ], L(PHASES[0][2][0], PHASES[0][2][1])),

    mp(L('Mapa · Delegar', 'Map · Delegate'), 1, [L(PHASES[1][2][0], PHASES[1][2][1])]),
    chat(L('Patrón', 'Pattern'), AG, [
        [L('Paralelo', 'Parallel'), L('Migra los módulos auth, billing y profile', 'Migrate the auth, billing and profile modules'),
         L('Tres tareas independientes: tres subagentes lanzados en un solo mensaje.', 'Three independent tasks: three subagents launched in one message.')],
        [L('Secuencial', 'Sequential'), L('Planifica, implementa y revisa la historia', 'Plan, implement and review the story'),
         L('Cada paso necesita el resultado del anterior: el agente los encadena.', 'Each step needs the previous result: the agent chains them.')],
        [L('Segundo plano', 'Background'), L('Vigila la corrida de CI mientras planificas la siguiente', 'Watch the CI run while you plan the next one'),
         L('Es una tarea larga: queda en segundo plano y el agente sigue.', 'It is a long task: it runs in the background and the agent continues.')],
    ], [
        L('Cuando las tareas son independientes, el agente las reparte en paralelo. Tres módulos sin dependencias entre sí son tres subagentes.',
          'When tasks are independent, the agent splits them in parallel. Three modules with no dependency on each other are three subagents.'),
        L('Si cada paso depende del anterior, el patrón es secuencial. Plan, código y revisión no se lanzan a la vez.',
          'If each step depends on the previous one, the pattern is sequential. Plan, code and review do not launch at once.'),
        L('Una tarea larga va en segundo plano. Una consulta rápida o menos de cinco llamadas se queda en la conversación principal: delegar no es un reflejo.',
          'A long task goes to the background. A quick lookup or fewer than five calls stays in the main conversation: delegating is not a reflex.'),
    ], 1, 7, L('patrón', 'pattern')),
    edit(L('Siete componentes', 'Seven components'), '.session', [
        ['briefing.md', '# Briefing', '1 Goal: one sentence', '2 Context docs: absolute paths', '3 Project Standards: from REGISTRY.md', '4 Skills to load: by trigger', '3'],
        ['briefing.md', '3 Project Standards (required)', '4 Skills to load, by trigger', '5 Exact instructions, numbered', '6 Report format: named fields', '7 Rules: the Critical Rules that bind', '1'],
        ['briefing.md', '6 Report format', '  secrets_materialized: none', '  cleaned: yes', '7 Rules: the only place a', '  prohibition reaches the executor', '4'],
    ], [
        L('Un briefing nombra un objetivo en una frase y los documentos de contexto con rutas absolutas. El subagente no hereda la conversación: solo ve lo que se le entrega.',
          'A briefing names one goal in a sentence and the context documents with absolute paths. The subagent does not inherit the conversation: it sees only what it is handed.'),
        L('Los componentes 3 a 5 llevan las reglas del proyecto resueltas desde el registro, las skills que debe invocar y los pasos exactos. La sintaxis de cada herramienta la aporta su skill, no el orquestador.',
          'Components 3 to 5 carry the project rules resolved from the registry, the skills to invoke and the exact steps. Each tool syntax comes from its skill, not from the orchestrator.'),
        L('El informe pide campos con nombre, incluidos secrets_materialized y cleaned. El componente 7 es el único lugar donde una prohibición llega al ejecutor.',
          'The report asks for named fields, including secrets_materialized and cleaned. Component 7 is the only place where a prohibition reaches the executor.'),
    ], 1, 6, L('briefing', 'briefing'), top='.session'),
    term(L('Registro de reglas', 'Rule registry'), 'dev / project', [
        ['bun run skills:registry', L('REGISTRY.md regenerado desde cada compact_rules', 'REGISTRY.md rebuilt from each compact_rules')],
        ['bun run skills:registry:check', L('✓ el registro coincide con el frontmatter', '✓ registry matches the frontmatter')],
        ['bun run skills:check', L('✓ frontmatter y secciones válidos', '✓ frontmatter and sections valid')],
    ], [
        L('El orquestador genera el registro una vez por sesión. Cada compact_rules del frontmatter se copia sin recortes, porque el briefing la recibe sin el texto que la rodea.',
          'The orchestrator builds the registry once per session. Each frontmatter compact_rules is copied without truncation, because the briefing receives it without the surrounding text.'),
        L('La verificación compara el registro con los frontmatter. Una regla editada en una skill y no regenerada deja el registro desfasado.',
          'The check compares the registry with the frontmatter. A rule edited in a skill and not regenerated leaves the registry stale.'),
        L('El resolutor elige las reglas relevantes para cada despacho. Las skills de contexto entran solo cuando el despacho toca su aspecto.',
          'The resolver picks the rules relevant to each dispatch. Context skills join only when the dispatch touches their aspect.'),
    ], 1, 9, 'REGISTRY.md'),
    chat(L('Informe y errores', 'Report and errors'), L('Subagente', 'Subagent'), [
        [L('Informe', 'Report'), L('Termina la migración del módulo profile', 'Finishes the profile module migration'),
         'secrets_materialized: none  ·  cleaned: yes  ·  tokens_used: unknown'],
        [L('Bloqueo', 'Blocker'), L('Dejó un archivo de sesión sin borrar', 'Left a session file undeleted'),
         L('cleaned: no. El orquestador lo trata como bloqueo y se lo muestra a la persona.', 'cleaned: no. The orchestrator treats it as a blocker and shows it to the person.')],
        [L('Error', 'Error'), L('Un comando falla a mitad de tarea', 'A command fails mid-task'),
         L('El orquestador se detiene, informa el contexto completo y ofrece reintentar, saltar o abortar.', 'The orchestrator stops, reports the full context and offers retry, skip or abort.')],
    ], [
        L('Todo informe lleva dos campos de higiene: qué material de sesión se escribió a disco y si se borró. Es el contrato del artefacto efímero.',
          'Every report carries two hygiene fields: what session material was written to disk and whether it was deleted. This is the ephemeral-artifact contract.'),
        L('Un cleaned: no es un bloqueo que el orquestador muestra a la persona. Ese material nunca se copia a un informe, commit o comentario.',
          'A cleaned: no is a blocker the orchestrator shows to the person. That material is never copied into a report, commit or comment.'),
        L('Si un subagente falla, el orquestador se detiene y no arregla nada sin aprobación. La persona decide entre reintentar, saltar o abortar.',
          'If a subagent fails, the orchestrator stops and fixes nothing without approval. The person chooses between retry, skip or abort.'),
    ], 1, 8, L('informe', 'report')),
    term(L('Flota', 'Fleet'), 'dev / fleet', [
        ['bun run worktree:provision ../wt-profile', L('entradas copiadas  ·  dependencias instaladas  ·  agents:compat', 'inputs copied  ·  deps installed  ·  agents:compat')],
        ['bun run worktree:provision ../wt-profile --dry-run', L('muestra lo que haría  ·  no toca nada', 'shows what it would do  ·  touches nothing')],
        ['bun run worktree:audit ../wt-profile', L('código 1 mientras quede estado solo en el worktree', 'exit 1 while state lives only in the worktree')],
    ], [
        L('Un worktree nuevo no trae lo que git ignora. worktree:provision copia esas entradas, instala dependencias y regenera las superficies de los agentes. Sin .env, la sesión arranca sin credenciales para sus servidores MCP.',
          'A new worktree lacks what git ignores. worktree:provision copies those inputs, installs dependencies and regenerates the agent surfaces. Without .env, the session starts without credentials for its MCP servers.'),
        L('Con --dry-run el script muestra qué haría y no toca nada. Se niega a correr sobre el checkout principal.',
          'With --dry-run the script prints what it would do and touches nothing. It refuses to run on the primary checkout.'),
        L('Antes de borrar un worktree, worktree:audit revisa lo que solo existe ahí. Termina con código 1 mientras quede estado sin respaldar.',
          'Before a worktree is removed, worktree:audit checks what exists only there. It exits 1 while unbacked state remains.'),
    ], 1, 12, 'worktree'),
    quiz(L('Repaso · Delegar', 'Checkpoint · Delegate'), L('Delegar', 'Delegate'), 1, [
        [L('Qué patrón corresponde a tres módulos independientes?', 'Which pattern fits three independent modules?'),
         [L('Secuencial', 'Sequential'), L('Paralelo', 'Parallel'), L('Una sola edición', 'A single edit')], 1,
         L('Las tareas independientes se lanzan juntas, en un solo mensaje.', 'Independent tasks launch together, in one message.')],
        [L('Dónde llega una prohibición obligatoria al subagente?', 'Where does a mandatory prohibition reach the subagent?'),
         [L('En un archivo de references/ que no abrirá', 'In a references/ file it will not open'), L('En el componente 7 del briefing', 'In briefing component 7'), L('En la conversación previa', 'In the earlier conversation')], 1,
         L('El subagente ve su briefing, las reglas compactas y los archivos que el briefing nombra.', 'The subagent sees its briefing, the compact rules and the files the briefing names.')],
        [L('Qué pasa con cleaned: no?', 'What happens with cleaned: no?'),
         [L('Se ignora si el informe es verde', 'It is ignored if the report is green'), L('Es un bloqueo que se muestra a la persona', 'It is a blocker shown to the person'), L('Se corrige en silencio', 'It is fixed silently')], 1,
         L('El material de sesión sin borrar es un riesgo de secretos, no un detalle.', 'Undeleted session material is a secrets risk, not a detail.')],
    ], L(PHASES[1][2][0], PHASES[1][2][1])),

    mp(L('Mapa · Decidir', 'Map · Decide'), 2, [L(PHASES[2][2][0], PHASES[2][2][1])]),
    chat(L('Quién pregunta', 'Who asks'), AG, [
        [L('Decisión chica', 'Small decision'), L('Mantengo el nombre actual o lo cambio?', 'Keep the current name or change it?'),
         L('Va al barrido: la herramienta de preguntas del arnés, en rondas, con una opción recomendada.', 'It goes to the sweep: the harness question tool, in rounds, with a recommended option.')],
        [L('Decisión pesada', 'Heavy decision'), L('Cambiamos el modelo de autenticación?', 'Do we change the authentication model?'),
         L('Va a un deck de decisión mkd con valor y costo escritos por opción.', 'It goes to an mkd decision deck with the value and cost of each option written out.')],
        [L('Sin persona', 'No human'), L('Una sesión lanzada por otra, o una rutina', 'A session launched by another, or a routine'),
         L('No pregunta: lo reservado sube al lanzador o queda aparcado en el informe.', 'It does not ask: what is reserved goes to the launcher or is parked in the report.')],
    ], [
        L('Las decisiones pequeñas, pocas o muchas, se barren al final del turno con la herramienta de preguntas del arnés. Cada una lleva una opción recomendada, una salida libre y Después.',
          'Small decisions, few or many, are swept at the turn end with the harness question tool. Each carries a recommended option, a free-text way out and Later.'),
        L('Una decisión con costos reales (arquitectura, un enfoque de implementación, un cambio grande) va a un deck mkd con opciones justificadas. Lo decide el peso, nunca el conteo.',
          'A decision with real tradeoffs (architecture, an implementation approach, a larger change) goes to an mkd deck with justified options. Weight decides, never the count.'),
        L('Solo la sesión donde escribe la persona puede preguntarle. Una sesión lanzada por otra manda sus dudas al lanzador, y un subagente las lista en su informe.',
          'Only the session the person types into may ask them. A session launched by another sends its doubts to its launcher, and a subagent lists them in its report.'),
    ], 2, 15, L('barrido', 'sweep')),
    term(L('Secretos', 'Secrets'), 'dev / project', [
        ['bun run setup:doctor --json', 'JIRA_API_TOKEN: set   ·   DB_URL: missing'],
        ['bun run env:set JIRA_PROJECT_KEY=DEMO', L('✓ valor no sensible escrito en .env', '✓ non-sensitive value written to .env')],
        ['cat .env', L('✕ nunca se abre  ·  los valores los escribe la persona', '✕ never opened  ·  the person writes the values')],
    ], [
        L('Para saber si una variable existe, el agente pregunta por nombre. setup:doctor responde set o missing y nunca muestra el valor.',
          'To learn whether a variable exists, the agent asks by name. setup:doctor answers set or missing and never shows the value.'),
        L('Un valor no sensible, como la clave de un proyecto, se escribe solo si la persona lo pide y solo con env:set. Los secretos los escribe la persona en .env.',
          'A non-sensitive value, such as a project key, is written only when asked and only with env:set. The person types the secrets into .env.'),
        L('El agente no abre archivos .env* (salvo .env.example y los esquemas versionados), ni .auth/**, ni la configuración local de Claude. Si un valor se filtra, aplica el protocolo de fuga.',
          'The agent never opens .env* files (except .env.example and the committed schemas), .auth/** or the local Claude settings. If a value leaks, the leak response applies.'),
    ], 2, 16, '.env'),
    edit(L('ADR de tres puertas', 'Three-gate ADR'), 'ADR', [
        ['gates.md', '# Three gates', '1 Hard to reverse?', '2 Surprising without context?', '3 A real trade-off?', 'All three yes: record an ADR', '5'],
        ['implementation-plan.md', '## Technical Decisions', 'useReducer for this form: stays here', 'All writes through one auth gateway:', '  an ADR', 'See ADR-NNNN', '5'],
        ['ADR-NNNN-slug.md', '# ADR-NNNN: title', 'Status: Accepted', 'Context and Decision', 'Consequences, positive and negative', 'Alternatives considered', '3'],
    ], [
        L('El agente primero separa el alcance. Una decisión de estructura o un invariante transversal solo merece un ADR si pasa las tres puertas: difícil de revertir, sorprendente sin contexto y con un intercambio real entre alternativas.',
          'The agent first screens the scope. A structural decision or cross-cutting invariant earns an ADR only if it passes all three gates: hard to reverse, surprising without context and a real trade-off between alternatives.'),
        L('Una decisión local de una historia se queda en el plan, bajo Technical Decisions. Si se promueve a ADR, el plan guarda un enlace de una línea con See ADR-NNNN.',
          'A story-local decision stays in the plan, under Technical Decisions. If promoted to an ADR, the plan keeps a one-line backlink with See ADR-NNNN.'),
        L('El número sale del índice de .context/ADR/README.md y nunca se reutiliza. Un ADR que registra lo que la persona ya decidió nace Accepted. Uno todavía abierto es Proposed.',
          'The number comes from the index in .context/ADR/README.md and is never reused. An ADR recording what the person already decided is born Accepted. One still open is Proposed.'),
    ], 2, 17, 'ADR', top='.context'),
    dict(kind='diff', title=L('Capas de GUARD', 'GUARD layers'), meta=['src/app/orders/page.tsx', L('Capas de GUARD', 'GUARD layers')], route='src / app / orders', label='Guard', frames=[
        ["import { orders } from '@adapters/orders'", L('R3 · src/app no importa adapters: el acceso a datos pasa por una feature.', 'R3 · src/app never imports adapters: data access goes through a feature.')],
        ["import { listOrders } from '@features/orders'", L('R2 · una feature se importa solo por su puerta, @features/orders.', 'R2 · a feature is imported only through its door, @features/orders.')],
        ["export { listOrders } from './actions'", L('R4 · en index.ts de la feature, y guard-manifest.json la registra.', 'R4 · in the feature index.ts, registered in guard-manifest.json.')],
    ], words=[
        L('Una capa solo importa de las que están debajo. Una página de src/app que importa un adaptador rompe la regla: guard/layer-imports lo marca y su mensaje nombra la corrección.',
          'A layer imports only from the ones below it. A src/app page importing an adapter breaks the rule: guard/layer-imports flags it and its message names the fix.'),
        L('La corrección mueve el acceso a datos a una feature y la página la importa por su puerta, @features/orders. Una ruta interna rompe la regla de la puerta única.',
          'The fix moves data access into a feature and the page imports it through its door, @features/orders. A deep path breaks the one-door rule.'),
        L('Antes de crear una feature o una acción, el agente lee guard-manifest.json. guard:manifest:check lo comprueba y pre-commit lo mantiene al día.',
          'Before creating a feature or an action, the agent reads guard-manifest.json. guard:manifest:check verifies it and pre-commit keeps it fresh.'),
    ], phase=2, doc=19, cargo='guard'),
    term(L('Cambio de base de datos', 'Database change'), 'dev / database', [
        ['list_migrations', L('última: add_items_state  ·  historial leído primero', 'last: add_items_state  ·  history read first')],
        ['apply_migration add_priority_to_items', L('✓ aplicada  ·  historial actualizado', '✓ applied  ·  history updated')],
        ['list_tables', L('✓ items.priority presente  ·  leído en el destino', '✓ items.priority present  ·  read at the destination')],
    ], [
        L('Antes de cambiar el esquema, el agente lee list_migrations. Según stack.database.migrations_tool decide cómo se aplica; sin esa respuesta no toca nada.',
          'Before changing the schema, the agent reads list_migrations. stack.database.migrations_tool decides how it is applied; without that answer it touches nothing.'),
        L('El DDL pasa solo por apply_migration, con un nombre en snake_case que dice qué cambia. execute_sql no deja historia. Un cambio destructivo pide el visto bueno de la persona sobre esa sentencia.',
          'DDL goes only through apply_migration, with a snake_case name that says what changes. execute_sql leaves no history. A destructive change needs the person explicit OK on that statement.'),
        L('Un success: true solo dice que la petición estaba bien formada. El agente relee el destino: list_migrations, el objeto cambiado y, tras un cambio de RLS, los avisos de seguridad.',
          'A success: true only says the request was well formed. The agent reads the destination back: list_migrations, the changed object and, after an RLS change, the security advisors.'),
    ], 2, 18, 'ledger'),
    quiz(L('Repaso · Decidir', 'Checkpoint · Decide'), L('Decidir', 'Decide'), 2, [
        [L('Qué decide si una pregunta va a un deck mkd?', 'What decides whether a question goes to an mkd deck?'),
         [L('La cantidad de preguntas', 'The number of questions'), L('El peso de la decisión', 'The weight of the decision'), L('El tamaño del archivo', 'The file size')], 1,
         L('Nueve decisiones pequeñas son un barrido; una decisión pesada es un deck.', 'Nine small decisions are one sweep; one heavy decision is a deck.')],
        [L('Cómo comprueba el agente que una variable existe?', 'How does the agent check that a variable exists?'),
         [L('Abre .env', 'Opens .env'), L('Corre setup:doctor y lee set o missing', 'Runs setup:doctor and reads set or missing'), L('Imprime todo el entorno', 'Prints the whole environment')], 1,
         L('Responde por nombre y nunca muestra el valor.', 'It answers by name and never shows the value.')],
        [L('Cuándo merece un ADR una decisión?', 'When does a decision earn an ADR?'),
         [L('Si cambia un archivo', 'If it changes one file'), L('Si pasa las tres puertas', 'If it passes the three gates'), L('Siempre que se decide algo', 'Whenever anything is decided')], 1,
         L('Difícil de revertir, sorprendente sin contexto y con un intercambio real.', 'Hard to reverse, surprising without context and a real trade-off.')],
    ], L(PHASES[2][2][0], PHASES[2][2][1])),

    mp(L('Mapa · Cerrar', 'Map · Close'), 3, [L(PHASES[3][2][0], PHASES[3][2][1])]),
    edit(L('Dónde va la frase', 'Where the sentence goes'), 'instructions', [
        ['AGENTS.md', '# L0: AGENTS.md', 'Q1 binds on every turn?', '  yes: the binding sentence only', '  no: next question', 'Section prose goes elsewhere', '2'],
        ['agent-project.md', '# agent-project.md', 'Q2 true only for this project?', '  a rule or key path for this app', '  one heading per topic', '  app knowledge: a context map', '2'],
        ['agent-git.md', '---', 'id: git', 'triggers: ["\\\\bgit\\\\b", "\\\\bbranch"]', '---', '# Git workflow and strategy', '3'],
    ], [
        L('El agente recorre el árbol de decisión en orden y se detiene en el primer sí. A AGENTS.md solo llega lo que obliga en cada turno, y solo su frase vinculante.',
          'The agent walks the decision tree in order and stops at the first yes. Only what binds on every turn reaches AGENTS.md, and only its binding sentence.'),
        L('Un hecho que vale solo para este proyecto va a agent-project.md, un tema por encabezado. El conocimiento de la app va a un mapa de contexto y el flujo de una herramienta a su skill.',
          'A fact true only for this project goes to agent-project.md, one heading per topic. App knowledge goes to a context map and a tool workflow to its skill.'),
        L('Si una sección existe pero los pedidos de ese tipo no llegan a ella, se amplía su triggers y se agregan al conjunto de evaluación los pedidos que fallaron. Una fila nueva del router necesita antes un ADR.',
          'If a section exists but requests of that kind do not reach it, its triggers widen and the missed requests join the eval set. A new router row needs an ADR first.'),
    ], 3, 23, 'AGENTS.md', top='.agents'),
    term(L('Cierre de instrucciones', 'Instructions close'), 'dev / project', [
        ['bun run instructions:check', L('✓ presupuesto · router · reglas · binding · eval', '✓ budget · router · rules · binding · eval')],
        ['bun run instructions:check --accept-router ADR-NNNN', L('✓ candado aceptado  ·  huella impresa', '✓ lock accepted  ·  fingerprint printed')],
        ['bun run docs:check', L('✓ enlaces · scripts · roster', '✓ links · scripts · roster')],
    ], [
        L('Cada cambio a las instrucciones termina con instructions:check. Revisa presupuesto, router, frontmatter, reglas, enlaces vinculantes, imports, el candado del router y la evaluación.',
          'Every instructions change ends with instructions:check. It checks budget, router, frontmatter, rules, binding links, imports, the router lock and the eval.'),
        L('Una fila nueva del router solo se acepta con el ADR que la decide: el comando imprime una huella y el ADR la cita. Sin ADR el candado sigue en rojo, y es lo esperado.',
          'A new router row is accepted only with the ADR that decides it: the command prints a fingerprint and the ADR cites it. Without the ADR the lock stays red, which is the lock working.'),
        L('Si se movió una skill, un script o una ruta de documento, el agente corre además docs:check. Un chequeo en rojo se informa con su salida y nunca se esquiva.',
          'If a skill, a script or a doc path moved, the agent also runs docs:check. A red gate is reported with its output and never worked around.'),
    ], 3, 23, 'router'),
    dict(kind='diff', title=L('Docs follow-through', 'Docs follow-through'), meta=['README.md', L('Docs follow-through', 'Docs follow-through')], route='README.md', label='Docs', frames=[
        ['Run the old-name script before you push', L('docs:check · script: package.json no declara ese script.', 'docs:check · script: package.json does not declare that script.')],
        ['Run the vars:check script before you push', L('Se cambia solo la frase vieja: el documento no se reescribe.', 'Only the stale sentence changes: the document is not rewritten.')],
        ['<td>vars:check</td>', L('Decks y home de Pages: se parchea el nodo de texto, nada más.', 'Decks and the Pages home: patch the text node, nothing else.')],
    ], words=[
        L('Un script se renombra en package.json y el README sigue citando el viejo. docs:check lo marca como referencia a un script que no existe.',
          'A script is renamed in package.json and the README still quotes the old one. docs:check flags it as a reference to a script that does not exist.'),
        L('El agente parte del archivo actual y cambia solo la frase que quedó vieja. Conserva estructura, tono y ejemplos, y no reescribe desde una plantilla.',
          'The agent starts from the current file and changes only the stale sentence. It keeps structure, voice and examples, and never rewrites from a template.'),
        L('Los decks y la home de Pages también describen comportamiento. Se parchean sus nodos de texto y nada más. Antes de cerrar, un grep del valor viejo en las superficies confirma que no queda ninguna copia.',
          'Decks and the Pages home also describe behavior. Their text nodes are patched and nothing else. Before closing, a grep of the old value across the surfaces confirms no copy is left.'),
    ], phase=3, doc=26, cargo='README.md'),
    chat(L('Barrido de deriva', 'Drift sweep'), L('Subagente', 'Subagent'), [
        [L('Alcance', 'Scope'), L('Cambié scripts/ y una sección de instrucciones', 'I changed scripts/ and an instructions section'),
         L('El barrido corre porque el cambio toca scripts/. Es solo informe.', 'The sweep runs because the change touches scripts/. It is report-only.')],
        [L('Hallazgos', 'Findings'), L('Busca los términos viejos en la superficie documental', 'Searches the old terms across the doc surface'),
         L('Cada frase obsoleta sale como archivo:línea, la frase y qué cambió. Una que el PR ya actualizó no cuenta.', 'Each stale sentence is reported as file:line, the sentence and what changed. One the PR already updated does not count.')],
        [L('Trailers', 'Trailers'), L('Cuenta los Docs-Checked del rango', 'Counts the Docs-Checked trailers in the range'),
         L('Docs-Checked: etiqueta y razón. Solo vale si el comportamiento documentado no cambió.', 'Docs-Checked: label and reason. It holds only if the documented behavior did not change.')],
    ], [
        L('Tras las verificaciones, si el cambio toca cli/, scripts/, .husky/, AGENTS.md o las instrucciones, el agente lanza el barrido de deriva. Nunca bloquea el cambio.',
          'After the gates, if the change touches cli/, scripts/, .husky/, AGENTS.md or the instructions, the agent launches the drift sweep. It never gates the change.'),
        L('Un subagente recibe el diff y busca los términos del comportamiento que cambió en README, INSTALLER, CONTEXT, instrucciones, skills, docs, decks y la home.',
          'A subagent gets the diff and searches the changed behavior terms across README, INSTALLER, CONTEXT, instructions, skills, docs, decks and the home.'),
        L('También cuenta los trailers Docs-Checked del rango. Quien hizo el cambio corrige cada hallazgo o lo descarta con su razón, en el mismo PR.',
          'It also counts the Docs-Checked trailers in the range. Whoever made the change fixes each finding or dismisses it with a reason, in the same PR.'),
    ], 3, 26, L('barrido', 'sweep')),
    chat(L('Cierre de sesión', 'Session close'), AG, [
        [L('Evidencia', 'Evidence'), L('Terminé la historia, cierra la etapa', 'The story is done, close the stage'),
         L('El agente cita rutas relativas de cada captura que existe.', 'The agent cites relative paths for each capture that exists.')],
        [L('Pie', 'Footer'), L('Qué se tocó durante la sesión?', 'What was touched during the session?'),
         L('Footer: skills, MCPs, CLIs y superficies de desarrollo, compilado una sola vez al final.', 'Footer: skills, MCPs, CLIs and dev surfaces, compiled once at the very end.')],
        [L('Verificador', 'Verifier'), L('Está de verdad cerrada la etapa?', 'Is the stage really closed?'),
         L('Cada línea es YES o N/A con motivo, leída en el destino.', 'Each line is YES or N/A with a reason, read at the destination.')],
    ], [
        L('Al cerrar una etapa, el agente cita las rutas relativas de la evidencia que existe. Sin captura, no hay ruta que citar.',
          'Closing a stage, the agent cites the relative paths of the evidence that exists. With no capture, there is no path to cite.'),
        L('El pie de sesión reúne skills, MCPs, CLIs y superficies tocadas. Se compila una sola vez, con los campos que traen los informes de los subagentes.',
          'The session footer gathers skills, MCPs, CLIs and surfaces touched. It is compiled once, from the fields the subagent reports carry.'),
        L('El verificador liviano lee el destino: el estado del tracker, el PR, la migración, el despliegue. Un NO bloquea la etapa. Sin nadie al teclado, el resultado va al informe de quien lanzó la corrida.',
          'The light verifier reads the destination: tracker status, the PR, the migration, the deploy. A NO blocks the stage. With nobody at the keyboard, the result goes to the report of whoever launched the run.'),
    ], 3, 27, 'footer'),
    chat(L('Combinaciones', 'Combinations'), AG, [
        ['/sprint-development', L('Una historia pasa por planificación y etapa 3', 'A story goes through planning and stage 3'),
         L('Planificación promueve un ADR si pasa las tres puertas. La etapa 3 cierra con el docs follow-through.', 'Planning promotes an ADR if it passes the three gates. Stage 3 closes with the docs follow-through.')],
        ['/project-bootstrap', L('Un cambio de esquema en un proyecto', 'A schema change in a project'),
         L('project-bootstrap y project-adoption siguen db-change-doctrine para el esquema.', 'project-bootstrap and project-adoption follow db-change-doctrine for the schema.')],
        ['/pr-review-lead', L('Revisión de un PR de otro equipo', 'Review of a teammate PR'),
         L('pr-review-lead contrasta el cambio con las capas de GUARD.', 'pr-review-lead checks the change against the GUARD layers.')],
    ], [
        L('/sprint-development cita la doctrina en varias etapas: el briefing al delegar, el ADR al planificar y el docs follow-through al cerrar.',
          '/sprint-development cites the doctrine at several stages: the briefing when delegating, the ADR when planning and the docs follow-through when closing.'),
        L('/project-bootstrap y /project-adoption aplican la doctrina de cambios de base de datos, siempre que la app declare cómo cambia su esquema.',
          '/project-bootstrap and /project-adoption apply the database change doctrine, provided the app declares how its schema changes.'),
        L('/pr-review-lead revisa con GUARD como criterio. Al terminar, el agente informa lo resuelto, lo pendiente y quién usa cada resultado.',
          '/pr-review-lead reviews with GUARD as a criterion. At the end, the agent reports what is resolved, what is pending and who uses each result.'),
    ], 3, 27, L('citas', 'cites')),
    quiz(L('Repaso · Cerrar', 'Checkpoint · Close'), L('Cerrar', 'Close'), 3, [
        [L('Qué va en AGENTS.md?', 'What goes in AGENTS.md?'),
         [L('Cualquier regla nueva', 'Any new rule'), L('Solo lo que obliga en cada turno', 'Only what binds on every turn'), L('Los hechos de la app', 'App facts')], 1,
         L('El resto va a una sección, a una skill, a agent-project.md o a un mapa de contexto.', 'The rest goes to a section, a skill, agent-project.md or a context map.')],
        [L('Qué necesita una fila nueva del router?', 'What does a new router row need?'),
         [L('Un ADR que la decida', 'An ADR that decides it'), L('Solo editar el archivo', 'Just editing the file'), L('Una evaluación nueva', 'A new eval')], 0,
         L('Sin el ADR y la huella, el candado sigue en rojo.', 'Without the ADR and fingerprint, the lock stays red.')],
        [L('Qué hace el barrido de deriva?', 'What does the drift sweep do?'),
         [L('Bloquea el merge', 'Blocks the merge'), L('Informa frases obsoletas y cuenta trailers Docs-Checked', 'Reports stale sentences and counts Docs-Checked trailers'), L('Reescribe los documentos', 'Rewrites the documents')], 1,
         L('Es solo informe: quien hizo el cambio decide cada hallazgo.', 'It is report-only: whoever made the change decides each finding.')],
    ], L('El agente deja las instrucciones, los docs y la evidencia al día, y cierra la etapa leyendo el destino.',
         'The agent leaves instructions, docs and evidence in step, and closes the stage by reading the destination.')),
]

REFS = [
    ('acli-integration.md', 'Jira y Confluence en el flujo dev', 'Jira and Confluence in the dev flow'),
    ('adr-doctrine.md', 'Cuándo una decisión merece un ADR', 'When a decision earns an ADR'),
    ('artifact-lifecycle.md', 'Estados y transiciones de cada artefacto', 'Status and transitions of each artifact'),
    ('behavioral-layer.md', 'Cómo razona y responde el agente', 'How the agent reasons and replies'),
    ('briefing-template.md', 'El briefing de siete componentes', 'The seven-component briefing'),
    ('business-context-maps.md', 'Mapas de negocio dentro de las skills', 'Business maps inside skills'),
    ('db-change-doctrine.md', 'Cambios de esquema por el MCP de base de datos', 'Schema changes through the database MCP'),
    ('decision-elicitation-doctrine.md', 'Cómo preguntar a la persona', 'How to ask the human'),
    ('decision-protocol.md', 'Decidir, escalar o registrar', 'Decide, escalate or record'),
    ('dispatch-patterns.md', 'Único, secuencial, paralelo, segundo plano', 'Single, sequential, parallel, background'),
    ('fleet-launch-seam.md', 'Cómo una skill entrega trabajo a una flota', 'How a skill hands work to a fleet'),
    ('fleet-project-profile.md', 'Perfil del repo para la orquestación', 'Repo profile for orchestration'),
    ('fleet-provisioning.md', 'Qué le falta a un worktree nuevo', 'What a fresh worktree lacks'),
    ('docs-follow-through.md', 'Mantener los docs al día con el cambio', 'Keeping the docs in step with the change'),
    ('guard-architecture.md', 'Capas, puertas y reglas R1 a R6', 'Layers, doors and rules R1 to R6'),
    ('instructions-doctrine.md', 'Dónde va cada frase de las instrucciones', 'Where each instructions sentence goes'),
    ('mcp-capabilities.md', 'Capacidades en lugar de servidores', 'Capabilities instead of servers'),
    ('model-routing.md', 'Modelo por fase', 'Model per phase'),
    ('orchestration-doctrine.md', 'Reglas de orquestación para subagentes', 'Orchestration rules for subagents'),
    ('secret-hygiene.md', 'Credenciales por nombre, nunca por valor', 'Credentials by name, never by value'),
    ('session-footer-contract.md', 'Evidencia, pie y verificador de cierre', 'Evidence, footer and closing verifier'),
    ('session-management.md', 'Retomar, planificar y registrar avance', 'Resume, plan and record progress'),
    ('skill-composition-strategy.md', 'Niveles T1 a T4 y composición', 'Tiers T1 to T4 and composition'),
    ('skill-resolver.md', 'Reglas compactas para subagentes', 'Compact rules for subagents'),
    ('skill-scaffold.md', 'Cómo se escribe una skill', 'How a skill is written'),
    ('topic-key-conventions.md', 'Nombres de claves de memoria', 'Memory topic-key names'),
    ('typescript-patterns.md', 'Convenciones de respaldo para TypeScript', 'Fallback TypeScript conventions'),
    ('volatile-facts.md', 'Prosa que nombra la fuente, no el valor', 'Prose that names the source, not the value'),
]
