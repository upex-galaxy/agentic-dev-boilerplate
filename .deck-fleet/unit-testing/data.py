# Data for the unit-testing deck: slides, phases, cover, folder, files. ES and EN keep the same order, ids, reveal counts and correct answers.

PHASE_TARGETS = [3, 8, 13, 18]

COMMON_CARGO = {
    4: '',
    5: 'checkout.ts',
    6: 'test_runner',
    9: '',
    10: 'price.test.ts',
    11: 'fakeDb',
    14: '',
    15: 'price.ts',
    16: 'green',
    19: '',
    20: 'branch 100%',
    21: 'report',
}


def _edit(title, meta, doc, phase, frames, words, cargo):
    return {'kind': 'edit', 'title': title, 'meta': meta, 'frames': frames, 'words': words, 'phase': phase, 'doc': doc, 'cargo': cargo}


def _term(title, meta, doc, phase, frames, words, cargo):
    return {'kind': 'term', 'title': title, 'meta': meta, 'frames': frames, 'words': words, 'phase': phase, 'doc': doc, 'cargo': cargo}


def _chat(title, meta, doc, phase, frames, words, cargo):
    return {'kind': 'chat', 'title': title, 'meta': meta, 'frames': frames, 'words': words, 'phase': phase, 'doc': doc, 'cargo': cargo}


def _diff(title, meta, doc, phase, frames, words, cargo):
    return {'kind': 'diff', 'title': title, 'meta': meta, 'frames': frames, 'words': words, 'phase': phase, 'doc': doc, 'cargo': cargo}


def _quiz(title, name, phase, questions, summary):
    return {'title': title, 'kind': 'quiz', 'name': name, 'phase': phase, 'questions': questions, 'summary': summary}


CODE_CHECKOUT = ['checkout.ts', "import { applyDiscount } from './price'", ' ', 'const total = applyDiscount(cart.total, coupon.percent)', 'charge(total)', ' ', '4']
CODE_SIBLING = ['price.test.ts', "describe('formatPrice', () => {", "  it('formats 5 as $5.00', () => {", "    expect(formatPrice(5)).toBe('$5.00')", '  })', '})', '2']
CODE_CONFIG = ['vitest.config.ts', 'export default defineConfig({', "  test: { environment: 'node', setupFiles: ['./setup.ts'] },", "  resolve: { alias: { '@': './src' } },", '  coverage: { exclude: ["**/*.d.ts"] }', '})', '3']

TEST_BAD = ["describe('applyDiscount', () => {", "  it('test1', () => {", '    expect(applyDiscount(100, 0)).toBe(100)', '  })', '})']
TEST_NAMED = ["describe('applyDiscount', () => {", "  it('returns the original amount when percent is 0', () => {", '    expect(applyDiscount(100, 0)).toBe(100)', '  })', '})']
TEST_AAA = ["  it('returns the original amount when percent is 0', () => {", '    const amount = 100', '    const result = applyDiscount(amount, 0)', '    expect(result).toBe(100)', '  })']

SVC_BEFORE = ['service.ts', "import { db } from './db'", 'export async function getUser(id: string) {', '  return db.users.findOne({ id })', '}', ' ', '3']
SVC_AFTER = ['service.ts', 'export async function getUser(', '  id: string, db = defaultDb', ') {', '  return db.users.findOne({ id })', '}', '2']
SVC_TEST = ['service.test.ts', "it('returns the user', async () => {", "  const user = { id: '1', name: 'A' }", '  const fakeDb = { users: { findOne: async () => user } }', "  expect(await getUser('1', fakeDb)).toEqual(user)", '})', '4']

IMPL_MIN = ['price.ts', 'export function applyDiscount(amount: number, percent: number) {', '  return amount', '}', ' ', ' ', '2']
TEST_SECOND = ['price.test.ts', "it('subtracts a 10% discount', () => {", '  expect(applyDiscount(100, 10)).toBe(90)', '})', ' ', ' ', '2']
IMPL_REAL = ['price.ts', 'export function applyDiscount(amount: number, percent: number) {', '  return amount - (amount * percent) / 100', '}', ' ', ' ', '2']

LT_WEAK = ['price.test.ts', "it('subtracts a 10% discount', () => {", '  const result = applyDiscount(100, 10)', '  expect(result).toBeDefined()', '})', ' ', '3']
LT_EXACT = ['price.test.ts', "it('subtracts a 10% discount', () => {", '  const result = applyDiscount(100, 10)', '  expect(result).toBe(90)', '})', ' ', '3']
LT_CALLS = ['service.test.ts', "it('returns the user', async () => {", "  const spy = vi.spyOn(db.users, 'findOne')", "  await getUser('1', db)", '  expect(spy).toHaveBeenCalledTimes(1)', '})', '4']

DIFF = [
    ['export function applyDiscount(amount: number, percent: number) {'],
    ['export function applyDiscount(amount: number, percentOff: number) {'],
    ['  return amount - (amount * percentOff) / 100'],
]


def build_slides(L):
    es = L == 'es'
    t = lambda a, b: a if es else b
    S = []
    S.append({'title': t('La skill', 'The skill'), 'words': [''], 'kind': 'open'})
    S.append({
        'title': t('Invocación', 'Invocation'),
        'words': [
            t('Directa. La persona pide tests de una unidad, TDD de una función, qué mockear, cómo nombrar un test o qué cobertura exigir. El agente identifica la unidad y el tema.',
              'Direct. The person asks for tests of a unit, TDD of a function, what to mock, how to name a test or which coverage to ask for. The agent identifies the unit and the topic.'),
            t('Por encargo. En el Stage 2 de /sprint-development, un tramo de lógica pura, ramas complejas o el reproductor de un bug se delega aquí con las costuras que nombró el plan. Al quedar el tramo en verde, el control vuelve.',
              'By hand-off. In Stage 2 of /sprint-development, a slice of pure logic, complex branching or a bug reproducer is delegated here with the seams the plan named. When the slice is green, control goes back.'),
        ],
        'kind': 'open',
    })
    S.append({
        'title': t('Archivos', 'Files'),
        'words': [
            t('El agente consulta SKILL.md para decidir el flujo: sola sobre el código señalado o a mitad de una historia, y qué referencia abrir.',
              'The agent reads SKILL.md to choose the flow: standalone on the code it is pointed at, or mid-story, and which reference to open.'),
            t('En references/ el agente abre la guía del tema: tdd-workflow.md, test-naming.md, mocking-patterns.md, test-coverage.md y unit-testing.md, la guía general.',
              'In references/ the agent opens the guide for the topic: tdd-workflow.md, test-naming.md, mocking-patterns.md, test-coverage.md and unit-testing.md, the general guide.'),
            t('La carpeta evals/ permite comprobar cuándo debería activarse esta skill. Es independiente de los tests de tu aplicación.',
              'The evals/ folder checks when this skill should activate. It is independent of your application tests.'),
            t('evals.json contiene pedidos y la conducta esperada. Por ejemplo, escribir tests de una función corresponde a esta skill; los tests E2E de un login no.',
              'evals.json holds requests and the expected behavior. For example, writing tests for a function belongs to this skill; E2E tests for a login do not.'),
        ],
        'kind': 'open',
    })
    ph = phases(L)
    S.append({'title': t('Mapa · Entender', 'Map · Understand'), 'kind': 'map', 'phase': 0, 'words': ['', ph[0][2]]})
    # Phase 0
    S.append(_chat(t('Pedido', 'Request'), ['Dev · Chat', '/unit-testing'], 6, 0, [
        [t('Sola', 'Standalone'), '/unit-testing TDD applyDiscount',
         t('Unidad: applyDiscount en src/lib/price.ts. Decide TDD y nombra las costuras.', 'Unit: applyDiscount in src/lib/price.ts. It picks TDD and names the seams.')],
        ['Stage 2', t('Stage 2 → tramo applyDiscount', 'Stage 2 → slice applyDiscount'),
         t('Usa las costuras del plan y devuelve el control en verde.', 'Uses the seams from the plan and hands control back when green.')],
    ], [
        t('Directa. El agente identifica la unidad y decide si va test-first o después. Si el pedido es ambiguo, la confirma antes de escribir; sin nadie que conteste, toma la más probable y lo dice en el reporte.',
          'Direct. The agent identifies the unit and decides test-first or after. If the request is ambiguous it confirms the unit before writing; with nobody to answer, it takes the most likely one and says so in the report.'),
        t('Desde una historia. El agente recibe un tramo de /sprint-development con las costuras que nombró el plan. Esta skill no mueve el ticket, no abre el PR y no hace review.',
          'From a story. The agent receives a slice from /sprint-development with the seams the plan named. This skill does not move the ticket, open the PR or review the code.'),
    ], COMMON_CARGO[4]))
    S.append(_edit(t('Lectura', 'Reading'), ['demo / app', 'src'], 5, 0, [
        CODE_CHECKOUT, CODE_SIBLING, CODE_CONFIG,
    ], [
        t('El agente busca quién llama a la unidad. El llamador muestra la interfaz pública que los tests deben fijar: un monto y un porcentaje entran, un número sale.',
          'The agent looks for who calls the unit. The caller shows the public interface the tests must lock in: an amount and a percent go in, a number comes out.'),
        t('Después abre los tests vecinos. Los extiende en lugar de duplicarlos y copia su convención de nombres.',
          'Then it opens the sibling tests. It extends them instead of duplicating them and copies their naming convention.'),
        t('Por último lee la configuración del runner: entorno, archivos de setup, alias de rutas y exclusiones de cobertura.',
          'Last it reads the runner configuration: environment, setup files, path aliases and coverage exclusions.'),
    ], COMMON_CARGO[5]))
    S.append(_term(t('Runner', 'Runner'), ['demo / app'], 5, 0, [
        ['grep test_runner .agents/project.yaml', 'test_runner: vitest'],
        ['grep "test" package.json', '"test": "vitest run"'],
        ['bun run agents:setup --stack', 'runner: vitest · DECIDED'],
    ], [
        t('El runner sale de stack.test_runner. Con un valor, el agente extiende ese runner: nunca instala un segundo ni cambia el que hay.',
          'The runner comes from stack.test_runner. With a value, the agent extends that runner: it never installs a second one or swaps the existing one.'),
        t('El comando sale de stack.scripts.test. Si es null, el agente lo reporta y no lo inventa: agregar el script es un cambio que aprueba la persona.',
          'The command comes from stack.scripts.test. If it is null, the agent reports it and does not invent one: adding the script is a change a person approves.'),
        t('Rama condicional: con test_runner en null el agente configura el runner primero. Con una persona pregunta cuál; sin nadie lo decide como decisión técnica, lo reporta como DECIDED y lo guarda con este comando.',
          'Conditional branch: with test_runner at null the agent sets up the runner first. With a person it asks which; with nobody it decides as a technical call, reports it as DECIDED and records it with this command.'),
    ], COMMON_CARGO[6]))
    S.append(_quiz(t('Repaso · Entender', 'Review · Understand'), t('Entender', 'Understand'), 0, [
        [t('Cuándo corre el setup del runner?', 'When does runner setup run?'),
         [t('Siempre, al empezar', 'Always, at the start'), t('Solo si stack.test_runner es null', 'Only when stack.test_runner is null'), t('Cuando no hay tests de la unidad', 'When the unit has no tests')], 1,
         t('Con cualquier otro valor la app ya decidió: se extiende su runner y nunca se instala un segundo.', 'With any other value the app has already decided: its runner is extended and a second one is never installed.')],
        [t('Qué tramo conviene hacer test-first?', 'Which slice fits test-first?'),
         [t('Una función de lógica pura con ramas', 'A pure function with branches'), t('Un componente presentacional', 'A presentational component'), t('Un script de una sola vez', 'A one-off script')], 0,
         t('Lógica pura, ramas complejas y reproductores de bug van con TDD. La UI presentacional y el pegamento de integración llevan el test después.',
           'Pure logic, complex branching and bug reproducers go with TDD. Presentational UI and integration glue get the test afterwards.')],
        [t('Qué hace el agente con los tests vecinos?', 'What does the agent do with the sibling tests?'),
         [t('Los reemplaza', 'Replaces them'), t('Los extiende, sin duplicar', 'Extends them without duplicating'), t('Los ignora', 'Ignores them')], 1,
         t('Reutiliza sus costuras y su convención de nombres en lugar de inventar otras paralelas.', 'It reuses their seams and naming convention instead of inventing parallel ones.')],
    ], ph[0][2]))
    # Phase 1
    S.append({'title': t('Mapa · Rojo', 'Map · Red'), 'kind': 'map', 'phase': 1, 'words': [ph[1][2]]})
    S.append(_edit(t('Nombre y test', 'Name and test'), ['demo / app', 'src/lib'], 9, 1, [
        ['price.test.ts'] + TEST_BAD + ['2'],
        ['price.test.ts'] + TEST_NAMED + ['2'],
        ['price.test.ts'] + TEST_AAA + ['4'],
    ], [
        t('El agente escribe primero el nombre, que obliga a decir el comportamiento. "test1" no explica nada cuando falla en un log de CI.',
          'The agent writes the name first, which forces it to state the behavior. "test1" explains nothing when it fails in a CI log.'),
        t('El nombre queda en presente y dice qué es verdad. El describe lleva el contexto y cada it el comportamiento.',
          'The name is in present tense and states what is true. The describe carries the context and each it the behavior.'),
        t('Dentro del test sigue AAA: preparar, invocar, verificar. El valor esperado, 100, sale de un literal y no del código bajo prueba.',
          'Inside the test it follows AAA: arrange, act, assert. The expected value, 100, comes from a literal and not from the code under test.'),
    ], COMMON_CARGO[9]))
    S.append(_term(t('Rojo', 'Red'), ['demo / app'], 9, 1, [
        ['bun run test', t('✕ Cannot find module "./price" · rojo inválido', '✕ Cannot find module "./price" · invalid red')],
        ['bun run test', '✕ returns the original amount when percent is 0 · expected 0 to be 100'],
        ['bun run test', t('✓ 1 passed · pasó en la primera corrida', '✓ 1 passed · passed on the first run')],
    ], [
        t('La primera corrida falla porque el archivo no existe: es un error de preparación, no una aserción. Un rojo así no informa nada.',
          'The first run fails because the file does not exist: a setup error, not an assertion. A red like that tells nothing.'),
        t('Con la firma declarada, la corrida falla en la aserción: esperaba 100 y recibió 0. Ahora el rojo es válido, porque el test puede detectar lo que falta.',
          'With the signature declared, the run fails on the assertion: it expected 100 and got 0. Now the red is valid, because the test can detect what is missing.'),
        t('Si un test nuevo pasa en la primera corrida, o el comportamiento ya existía o el test no ejercita el código nuevo. El agente averigua cuál antes de seguir.',
          'If a new test passes on the first run, either the behavior already exists or the test does not exercise the new code. The agent finds out which before continuing.'),
    ], COMMON_CARGO[10]))
    S.append(_edit(t('Costura', 'Seam'), ['demo / app', 'src/lib'], 10, 1, [SVC_BEFORE, SVC_AFTER, SVC_TEST], [
        t('Sin inyección, la función habla con la base real. Probarla obliga a parchear el módulo, una técnica global, frágil y dependiente del orden.',
          'Without injection the function talks to the real database. Testing it forces patching the module, a technique that is global, fragile and order-dependent.'),
        t('La dependencia entra como argumento, en la costura. Los bordes externos (HTTP, base de datos, filesystem, tiempo y azar) se reemplazan ahí.',
          'The dependency enters as an argument, at the seam. The external edges (HTTP, database, filesystem, time and randomness) are replaced there.'),
        t('El test pasa un fake que funciona, sin jest.mock. vi.mock queda para cuando la costura es inevitable, como un SDK de terceros.',
          'The test passes a working fake, with no jest.mock. vi.mock is left for when the seam is unavoidable, such as a third-party SDK.'),
    ], COMMON_CARGO[11]))
    S.append(_quiz(t('Repaso · Rojo', 'Review · Red'), t('Rojo', 'Red'), 1, [
        [t('Cuál es un rojo válido?', 'Which red is valid?'),
         [t('El archivo no compila', 'The file does not compile'), t('Falla la aserción esperada', 'The expected assertion fails'), t('Falta un import', 'An import is missing')], 1,
         t('Un test rojo por un error de preparación no informa nada: debe fallar por la aserción.', 'A test that is red from a setup error tells nothing: it must fail on the assertion.')],
        [t('Qué se mockea en un test unitario?', 'What is mocked in a unit test?'),
         [t('La unidad bajo prueba', 'The unit under test'), t('Las funciones puras', 'Pure functions'), t('Los bordes externos: HTTP, base de datos, filesystem, tiempo y azar', 'The external edges: HTTP, database, filesystem, time and randomness')], 2,
         t('Mockear la unidad es probar el mock, y una función pura se llama sin más. Primero inyección de dependencias; el mock queda para la costura inevitable.',
           'Mocking the unit tests the mock, and a pure function is simply called. Dependency injection first; the mock is for the unavoidable seam.')],
        [t('De dónde sale el valor esperado?', 'Where does the expected value come from?'),
         [t('De la misma fórmula del código', 'From the same formula as the code'), t('De un literal, un ejemplo resuelto o la especificación', 'From a literal, a worked example or the spec'), t('Del resultado de la primera corrida', 'From the result of the first run')], 1,
         t('Un valor calculado como lo calcula el código pasa por construcción (LT-1).', 'A value computed the way the code computes it passes by construction (LT-1).')],
    ], ph[1][2]))
    # Phase 2
    S.append({'title': t('Mapa · Verde', 'Map · Green'), 'kind': 'map', 'phase': 2, 'words': [ph[2][2]]})
    S.append(_edit(t('Mínimo código', 'Minimum code'), ['demo / app', 'src/lib'], 11, 2, [IMPL_MIN, TEST_SECOND, IMPL_REAL], [
        t('El agente escribe lo mínimo que pasa el primer test: devolver el monto. Un valor fijo vale en esta etapa, y no se escribe código para tests que todavía no existen.',
          'The agent writes the minimum that passes the first test: return the amount. A hardcoded value is fine at this stage, and no code is written for tests that do not exist yet.'),
        t('El segundo ciclo suma un comportamiento y vuelve a empezar en rojo: con 10% se espera 90.',
          'The second cycle adds a behavior and starts red again: with 10% it expects 90.'),
        t('El código cambia lo justo para pasar ambos tests. La implementación real emerge a lo largo de varios ciclos.',
          'The code changes just enough to pass both tests. The real implementation emerges over several cycles.'),
    ], COMMON_CARGO[14]))
    S.append(_term(t('Verde', 'Green'), ['demo / app'], 11, 2, [
        ['bun run test', '✓ 1 passed'],
        ['bun run test', '✕ subtracts a 10% discount · expected 100 to be 90'],
        ['bun run test', '✓ 2 passed'],
    ], [
        t('El primer ciclo queda en verde. Un ciclo dura de 5 a 10 minutos; si pasa de media hora, el tramo es demasiado grande y se parte.',
          'The first cycle is green. A cycle lasts 5 to 10 minutes; past half an hour the slice is too big and gets split.'),
        t('El segundo test arranca en rojo por la aserción, como debe.',
          'The second test starts red on the assertion, as it should.'),
        t('Los dos tests pasan. Verde significa que ya se puede refactorizar, nunca antes.',
          'Both tests pass. Green means refactoring is now allowed, never before.'),
    ], COMMON_CARGO[15]))
    S.append(_diff(t('Refactor', 'Refactor'), ['price.ts', t('Refactor en verde', 'Refactor on green')], 11, 2, [
        DIFF[0] + [t('Antes: percent no dice si es descuento o tasa.', 'Before: percent does not say if it is a discount or a rate.')],
        DIFF[1] + [t('Se renombra con los tests en verde.', 'Renamed with the tests green.')],
        DIFF[2] + [t('Se actualiza el cuerpo y se vuelve a correr.', 'The body is updated and the run repeats.')],
    ], [
        t('Con todo en verde, el agente busca un olor: un nombre que no explica.',
          'With everything green, the agent looks for a smell: a name that explains nothing.'),
        t('Renombra percent a percentOff. Los tests vigilan el comportamiento, no los nombres internos.',
          'It renames percent to percentOff. The tests watch the behavior, not the internal names.'),
        t('Actualiza el cuerpo y corre otra vez: sigue en verde. Refactorizar en rojo sería perder la red de seguridad justo cuando más hace falta.',
          'It updates the body and runs again: still green. Refactoring on red would lose the safety net exactly when it is needed.'),
    ], COMMON_CARGO[16]))
    S.append(_quiz(t('Repaso · Verde', 'Review · Green'), t('Verde', 'Green'), 2, [
        [t('Cuándo se refactoriza?', 'When does refactoring happen?'),
         [t('Con un test en rojo', 'With a test on red'), t('Solo con los tests en verde', 'Only with the tests green'), t('Antes del primer test', 'Before the first test')], 1,
         t('En rojo se pierde la red de seguridad justo cuando hace falta.', 'On red the safety net is lost exactly when it is needed.')],
        [t('Cuánto código escribe el agente para pasar un test?', 'How much code does the agent write to pass a test?'),
         [t('El mínimo que lo pase', 'The minimum that passes'), t('Toda la implementación', 'The whole implementation'), t('El de los siguientes tests', 'The code for the next tests')], 0,
         t('La implementación emerge a lo largo de varios ciclos. Cincuenta líneas para un test indican que el tramo es demasiado grande.',
           'The implementation emerges over several cycles. Fifty lines to pass one test means the slice is too big.')],
        [t('Qué señala un ciclo de más de 30 minutos?', 'What does a cycle longer than 30 minutes signal?'),
         [t('Que el test es demasiado estricto', 'The test is too strict'), t('Que el tramo es demasiado grande', 'The slice is too big'), t('Que falta cobertura', 'Coverage is missing')], 1,
         t('Se parte en pasos de comportamiento más chicos.', 'It is split into smaller behavioral steps.')],
    ], ph[2][2]))
    # Phase 3
    S.append({'title': t('Mapa · Verificar', 'Map · Verify'), 'kind': 'map', 'phase': 3, 'words': [ph[3][2]]})
    S.append(_term(t('Suite y cobertura', 'Suite and coverage'), ['demo / app'], 12, 3, [
        ['bun run test', '✓ 14 passed · 0 failed'],
        ['bun run test --coverage', 'src/lib/price.ts · branches 100% · lines 100%'],
        ['bun run test --coverage', t('✕ src/lib/format.ts · branches 62% · error path sin test', '✕ src/lib/format.ts · branches 62% · error path untested')],
    ], [
        t('El agente corre la suite completa y espera el 100% de aciertos, sin errores de importación ni avisos críticos. Si un test falla, decide si el test o la función está mal.',
          'The agent runs the whole suite and expects a 100% pass rate, with no import errors or critical warnings. If a test fails, it decides whether the test or the function is wrong.'),
        t('Lee la cobertura por ramas, la señal más accionable, contra el objetivo del tipo de código: de 90 a 100% para lógica pura. Es una alarma de humo, no una meta.',
          'It reads branch coverage, the most actionable signal, against the target for the code type: 90 to 100% for pure logic. It is a smoke alarm, not a goal.'),
        t('Si queda un hueco, lista las ramas sin cubrir y agrega tests solo para las que tienen comportamiento propio: nunca relleno para subir el número.',
          'If a gap remains, it lists the uncovered branches and adds tests only for those with behavior of their own: never filler to raise the number.'),
    ], COMMON_CARGO[19]))
    S.append(_edit(t('Tests que mienten', 'Lying tests'), ['demo / app', 'src/lib'], 13, 3, [LT_WEAK, LT_EXACT, LT_CALLS], [
        t('El agente revisa cada aserción nueva con una pregunta: qué cambio en el producto la pondría en rojo? Con toBeDefined() la respuesta es ninguno, así que no puede fallar (LT-2).',
          'The agent checks each new assertion with one question: which product change would turn it red? With toBeDefined() the answer is none, so it cannot fail (LT-2).'),
        t('Se afirma el valor exacto: ahora un descuento mal calculado la rompe. El valor sale de un ejemplo resuelto, no de la fórmula del código (LT-1).',
          'The exact value is asserted: now a wrongly computed discount breaks it. The value comes from a worked example, not from the code formula (LT-1).'),
        t('El conteo de llamadas se rompe con un refactor que conserva el comportamiento (LT-3). El agente afirma lo que ve quien llama: el usuario devuelto.',
          'A call count breaks on a refactor that keeps behavior (LT-3). The agent asserts what the caller sees: the returned user.'),
    ], COMMON_CARGO[20]))
    S.append(_chat(t('Entrega', 'Hand-off'), ['Dev · Chat', t('Agente', 'Agent')], 14, 3, [
        [t('Informe', 'Report'), '3 tests · price.test.ts', t('Archivos agregados, tests que pasan y delta de cobertura.', 'Files added, tests passing and coverage delta.')],
        ['Stage 2', '/sprint-development', t('Retoma en verde: lint, tipos y unit tests.', 'Resumes on green: lint, types and unit tests.')],
        ['Git', '/git-flow-master', t('Tests y comportamiento van en el mismo commit.', 'Tests and behavior go in the same commit.')],
    ], [
        t('El agente cierra con un reporte: los archivos agregados, los tests que pasan y el delta de cobertura. No toca Jira, no despliega y no hace code review.',
          'The agent closes with a report: the files added, the tests passing and the coverage delta. It does not touch Jira, deploy or review code.'),
        t('Si vino de /sprint-development, devuelve el control con el tramo en verde y refactorizado. El Stage 2 sigue con su verificación en paralelo de lint, tipos y unit tests.',
          'If it came from /sprint-development, it hands control back with the slice green and refactored. Stage 2 continues with its parallel check of lint, types and unit tests.'),
        t('Los tests viajan en el mismo commit que el comportamiento que verifican, no en un commit test: aparte, y /git-flow-master gestiona ese commit. Los tests E2E y de integración quedan fuera de esta skill.',
          'The tests travel in the same commit as the behavior they verify, not in a separate test: commit, and /git-flow-master handles that commit. E2E and integration tests are outside this skill.'),
    ], COMMON_CARGO[21]))
    S.append(_quiz(t('Repaso · Verificar', 'Review · Verify'), t('Verificar', 'Verify'), 3, [
        [t('Qué métrica de cobertura es la más accionable?', 'Which coverage metric is the most actionable?'),
         [t('Líneas', 'Lines'), t('Ramas', 'Branches'), t('Funciones', 'Functions')], 1,
         t('Con 90% de líneas y 50% de ramas, la mitad de los condicionales está sin probar.', 'With 90% line coverage and 50% branch coverage, half the conditionals are untested.')],
        [t('Qué hace el agente con un test flaky?', 'What does the agent do with a flaky test?'),
         [t('Lo deja pasar en verde', 'Lets it pass green'), t('Arregla la causa o lo pone en cuarentena con un ticket', 'Fixes the cause or quarantines it with a ticket'), t('Lo borra', 'Deletes it')], 1,
         t('Un flaky nunca se publica en verde: erosiona la confianza en toda la suite.', 'A flaky test never ships green: it erodes trust in the whole suite.')],
        [t('A quién le devuelve el control si vino de una historia?', 'Who gets control back if it came from a story?'),
         ['/git-flow-master', '/sprint-development', '/playwright-cli'], 1,
         t('Devuelve el control a /sprint-development en el Stage 2; los tests viajan luego en el commit que gestiona /git-flow-master.',
           'It hands control back to /sprint-development in Stage 2; the tests then travel in the commit /git-flow-master handles.')],
    ], ph[3][2]))
    return S


def phases(L):
    es = L == 'es'
    t = lambda a, b: a if es else b
    return [
        [t('Entender', 'Understand'), t('Unidad y costuras', 'Unit and seams'),
         t('El agente identifica la unidad, lee su entorno, confirma el runner y decide si va test-first o después.',
           'The agent identifies the unit, reads its surroundings, confirms the runner and decides test-first or after.'), PHASE_TARGETS[0]],
        [t('Rojo', 'Red'), t('Test que falla', 'Failing test'),
         t('El agente escribe el test más chico que fija un comportamiento y comprueba que falla por la razón correcta.',
           'The agent writes the smallest test that locks in a behavior and checks that it fails for the right reason.'), PHASE_TARGETS[1]],
        [t('Verde', 'Green'), t('Código y refactor', 'Code and refactor'),
         t('El agente escribe el mínimo código que pasa, refactoriza solo en verde y repite con el siguiente comportamiento.',
           'The agent writes the minimum code that passes, refactors only on green and repeats with the next behavior.'), PHASE_TARGETS[2]],
        [t('Verificar', 'Verify'), t('Suite y cobertura', 'Suite and coverage'),
         t('El agente corre la suite, lee la cobertura por ramas y revisa que ningún test mienta antes de devolver el control.',
           'The agent runs the suite, reads branch coverage and checks that no test lies before handing control back.'), PHASE_TARGETS[3]],
    ]


COVER = {
    'es': {
        'title': '/unit-testing · Cómo funciona',
        'lede': 'El agente diseña y escribe tests unitarios: TDD, nombres, mocks y cobertura.',
        'second_source': '/sprint-development',
        'implicit': 'Escribe los unit tests de applyDiscount con TDD: primero el test que falla',
        'via': 'El agente reconoce el pedido por la descripción de la skill. Otras skills también la activan así, por ejemplo /sprint-development cuando un tramo del Stage 2 conviene hacerlo test-first.',
        'map_title': 'De la unidad a los <span>tests que protegen</span>',
        'map_overview': 'El agente sigue esta ruta para cada unidad. Una consulta sobre nombres, mocks o cobertura responde desde la referencia correspondiente, sin escribir código.',
    },
    'en': {
        'title': '/unit-testing · How it works',
        'lede': 'The agent designs and writes unit tests: TDD, naming, mocking and coverage.',
        'second_source': '/sprint-development',
        'implicit': 'Write the unit tests for applyDiscount with TDD: failing test first',
        'via': "The agent recognizes the request from the skill's description. Other skills trigger it this way too, for example /sprint-development when a Stage 2 slice fits test-first.",
        'map_title': 'From the unit to <span>tests that protect it</span>',
        'map_overview': 'The agent follows this path for each unit. A question about naming, mocking or coverage is answered from its reference, with no code written.',
    },
}

FILES = {
    'es': [
        ('tdd-workflow.md', 'Ciclo rojo, verde y refactor; tests que mienten'),
        ('test-naming.md', 'Nombres, AAA y Given-When-Then'),
        ('mocking-patterns.md', 'Qué mockear y cómo inyectar'),
        ('test-coverage.md', 'Cobertura por ramas y objetivos por tipo de código'),
        ('unit-testing.md', 'Guía general: entradas, setup, pasos y reporte'),
    ],
    'en': [
        ('tdd-workflow.md', 'Red-green-refactor cycle; lying tests'),
        ('test-naming.md', 'Names, AAA and Given-When-Then'),
        ('mocking-patterns.md', 'What to mock and how to inject'),
        ('test-coverage.md', 'Branch coverage and targets by code type'),
        ('unit-testing.md', 'General guide: inputs, setup, steps and report'),
    ],
}
