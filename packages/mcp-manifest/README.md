# MCP manifest (boilerplate maintenance only)

`mcp-manifest.json` is the one declaration of which MCP servers this boilerplate ships, which ones a project opts into and which variables the installer asks for. `check.ts` fails when the project MCP files, the installer constants, the doctor, `.env.example` or the docs drift from it.

It is **maintenance tooling for this repository and never reaches a project**. It lives under `packages/` on purpose: the scaffold prunes `packages/` wholesale (`TEMPLATE_EXCLUDES`), no updater component covers it, its CI step lives in `.github/workflows/ci.yml` (pruned too), and no root script or `scripts/` file refers to it. `packages/create-agentic-dev/tests/mcp-manifest-boundary.test.ts` and the consumer fixture (`packages/consumer-fixture/run-leg.ts`) prove it.

Run it: `bun packages/mcp-manifest/check.ts`. Test it: `bun test packages/mcp-manifest`.
