#!/usr/bin/env node
import type { Args } from './args.ts';

import { existsSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

import figuresModule from 'figures';
import pc from 'picocolors';

import pkg from '../package.json' with { type: 'json' };

import { DEFAULT_TEMPLATE_REPO, parseArgs, printHelp } from './args.ts';
import { isAgenticDevRepo, isDirectoryEmpty } from './detect.ts';
import { runDoctor } from './doctor.ts';
import { downloadTemplate } from './download.ts';
import { CliError } from './errors.ts';
import { runInspect } from './inspect.ts';
import { log } from './log.ts';
import { runMenu } from './menu.ts';
import { installState } from './preflight.ts';
import {
  copyGuardExample,
  initGitRepo,
  pruneBootstrapExcludes,
  resetGitStrategyMeta,
  rewritePackageJson,
  rewriteProjectYaml,
  sanitizeProjectName,
  scrubGitHistory,
  seedProjectInstructions,
  seedProjectYamlFromSchema,
} from './prepare.ts';
import { rollback } from './rollback.ts';
import { ensureBunAvailable, ensureGitAvailable, installUpdaterDeps, runAdoptUpdater, runBunInstall, runBunSetup } from './runners.ts';
import * as tui from './tui.ts';

const figures = figuresModule as unknown as Record<string, string>;

const VERSION = (pkg as { version: string }).version;

async function main(): Promise<number> {
  const args = parseArgs(process.argv.slice(2));

  if (args.help) {
    printHelp();
    return 0;
  }
  if (args.version) {
    process.stdout.write(`create-agentic-dev v${VERSION}\n`);
    return 0;
  }

  // Print logo unless suppressed
  if (!args.noBanner) {
    process.stdout.write(`${tui.logo()}\n`);
  }

  if (args.doctor) {
    const { allPassed } = await runDoctor({ preflightDir: args.preflight ? process.cwd() : undefined });
    return allPassed ? 0 : 1;
  }

  if (args.adopt) {
    return runAdopt(args);
  }

  // -----------------------------------------------------------------------
  // Interactive menu — show when no project name + not --here, or --menu forced.
  // -----------------------------------------------------------------------
  if ((!args.projectName && !args.here) || args.menu) {
    let menuDone = false;
    while (!menuDone) {
      const result = await runMenu();

      if (result.kind === 'quit') {
        tui.outro('See you next time.');
        return 0;
      }

      if (result.kind === 'doctor') {
        await runDoctor();
        tui.breathe();
        // Loop back to menu
        continue;
      }

      if (result.kind === 'inspect') {
        await runInspect();
        tui.breathe();
        // Loop back to menu
        continue;
      }

      // scaffold
      args.projectName = result.projectName;
      menuDone = true;
    }
  }

  ensureBunAvailable();
  if (!args.noGit) { ensureGitAvailable(); }

  const cwd = process.cwd();

  // ------------------------------------------------------------------
  // Decide mode: in-repo vs bootstrap.
  // ------------------------------------------------------------------
  let projectDir: string;
  let runStageA = true; // stage A = download + scrub + rewrite + git init

  if (args.here) {
    projectDir = cwd;
    if (isAgenticDevRepo(cwd, args.templateRepo)) {
      log.success('Existing agentic-dev project detected. Skipping bootstrap.');
      runStageA = false;
    }
    else if (!isDirectoryEmpty(cwd)) {
      throw new CliError(
        'CONFLICT',
        `Current directory is not empty and is not an agentic-dev project: ${cwd}`,
        'Move to an empty directory, or run without --here and pass a project name.',
      );
    }
  }
  else {
    const safeName = sanitizeProjectName(args.projectName!);
    if (!safeName) {
      throw new CliError('USAGE', `Invalid project name: "${args.projectName}".`);
    }
    projectDir = resolve(cwd, safeName);

    if (existsSync(projectDir)) {
      if (isAgenticDevRepo(projectDir, args.templateRepo)) {
        log.success(`Existing agentic-dev project at ${projectDir}. Skipping bootstrap.`);
        runStageA = false;
      }
      else if (!isDirectoryEmpty(projectDir)) {
        throw new CliError(
          'CONFLICT',
          `Target directory exists and is not empty: ${projectDir}`,
          'Choose a different name, or remove the directory.',
        );
      }
    }
  }

  // ------------------------------------------------------------------
  // Stage A — bootstrap from template (only when not already in-repo)
  // ------------------------------------------------------------------
  if (runStageA) {
    const projectName = args.here
      ? sanitizeProjectName(args.projectName ?? deriveNameFromPath(projectDir))
      : sanitizeProjectName(args.projectName!);

    // Step 1 — Download template
    const s1 = tui.spinner();
    s1.start(`Downloading template (${args.templateRepo}@${args.template})…`);
    const dirExistedBefore = existsSync(projectDir);
    try {
      await downloadTemplate({
        repo: args.templateRepo,
        ref: args.template,
        targetDir: projectDir,
      });
      s1.stop('Template downloaded');
    }
    catch (err) {
      s1.error(`Failed to download template: ${(err as Error).message}`);
      throw err;
    }
    if (!dirExistedBefore) { rollback.trackCreatedDir(projectDir); }

    // Step 2 — Prepare project
    const s2 = tui.spinner();
    s2.start('Preparing project (scrub history + rewrite metadata)…');
    try {
      await scrubGitHistory(projectDir);
      await copyGuardExample(projectDir);
      await pruneBootstrapExcludes(projectDir);
      await seedProjectInstructions(projectDir);
      await rewritePackageJson(projectDir, projectName);
      const seeded = await seedProjectYamlFromSchema(projectDir);
      await rewriteProjectYaml(projectDir, {
        projectName,
        projectKey: args.projectKey,
      });
      if (!seeded) { await resetGitStrategyMeta(projectDir); }
      s2.stop('Project prepared');
    }
    catch (err) {
      s2.error(`Failed to prepare project: ${(err as Error).message}`);
      throw err;
    }

    if (!args.noGit) {
      // Step 3 — git init
      const s3 = tui.spinner();
      s3.start('Initializing fresh git repository…');
      try {
        initGitRepo(projectDir);
        rollback.trackGitInit();
        s3.stop('Git repository initialized');
      }
      catch (err) {
        s3.error(`Failed to initialize git: ${(err as Error).message}`);
        throw err;
      }
    }
    else {
      log.dim('  --no-git: skipping git init.');
    }

    // Stage A complete — stop tracking rollback (next failures should NOT
    // delete user files; project is in a usable state).
    rollback.forget();
  }

  // ------------------------------------------------------------------
  // Stage B — delegate to the boilerplate's own installer.
  // ------------------------------------------------------------------
  if (!args.noInstall) {
    const s4 = tui.spinner();
    s4.start('Installing dependencies (bun install)…');
    try {
      runBunInstall(projectDir);
      s4.stop('Dependencies installed');
    }
    catch (err) {
      s4.error(`Failed to install dependencies: ${(err as Error).message}`);
      throw err;
    }
  }

  if (!args.noSetup) {
    tui.section('Running boilerplate installer');
    runBunSetup(projectDir, { nonInteractive: args.nonInteractive });
  }
  else {
    log.dim('--no-setup: skipping `bun setup`. Run it manually when ready.');
  }

  // ------------------------------------------------------------------
  // Final success box
  // ------------------------------------------------------------------
  const cdCmd = args.here ? '' : `cd ${args.projectName}`;
  const steps = [
    ...(cdCmd ? [pc.cyan(cdCmd)] : []),
    ...(args.noSetup ? [`${pc.cyan('bun setup')}  ${pc.dim('# the installer this run skipped')}`] : []),
    `${pc.cyan('claude')}     ${pc.dim('# or: opencode, codex, pi, agy, copilot')}`,
  ];
  const nextLines = [
    pc.green(`${figures.tick ?? '✔'}  Project ready at ${projectDir}`),
    '',
    pc.bold('Next steps (in order):'),
    ...steps.map((s, i) => `  ${i + 1}.  ${s}`),
    '',
    pc.dim('Full guide: README.md → "Getting started"'),
    pc.dim('Pull later boilerplate updates: bun sync'),
  ];
  process.stdout.write(`${tui.successBox(nextLines)}\n`);

  return 0;
}

/**
 * `--adopt`: install the agentic layer into the EXISTING app in the current
 * directory. No download into the app, no scrub, no rename, no `git init`:
 * the template goes to a temp dir and its own updater runs `--adopt` with the
 * app as its working directory. Understanding the app is the next step, the
 * `project-adoption` skill, inside an agent session.
 */
async function runAdopt(args: Args): Promise<number> {
  ensureBunAvailable();
  ensureGitAvailable();
  const appDir = process.cwd();

  if (installState(appDir) === 'adopted') {
    log.success('This repo is already adopted: nothing to install. To update it: bun sync');
    return 0;
  }

  tui.section('Adoption preflight');
  const { allPassed } = await runDoctor({ preflightDir: appDir });
  if (!allPassed) {
    throw new CliError(
      'PREFLIGHT',
      'Adoption preflight failed: nothing was installed.',
      'Fix the failed rows above, then run --adopt again (--doctor --preflight re-checks without installing).',
    );
  }

  const updaterDir = mkdtempSync(join(tmpdir(), 'create-agentic-dev-adopt-'));
  try {
    const s1 = tui.spinner();
    s1.start(`Downloading template (${args.templateRepo}@${args.template})…`);
    try {
      await downloadTemplate({ repo: args.templateRepo, ref: args.template, targetDir: updaterDir });
      s1.stop('Template downloaded (temp dir, outside the app)');
    }
    catch (err) {
      s1.error(`Failed to download template: ${(err as Error).message}`);
      throw err;
    }

    const s2 = tui.spinner();
    s2.start('Installing the updater\'s dependencies (temp dir)…');
    try {
      installUpdaterDeps(updaterDir);
      s2.stop('Updater ready');
    }
    catch (err) {
      s2.error(`Failed to prepare the updater: ${(err as Error).message}`);
      throw err;
    }

    tui.section('Running the boilerplate updater (--adopt)');
    runAdoptUpdater(appDir, {
      updaterDir,
      nonInteractive: args.nonInteractive,
      templateRepo: args.templateRepo,
      defaultTemplateRepo: DEFAULT_TEMPLATE_REPO,
    });
  }
  finally {
    rmSync(updaterDir, { recursive: true, force: true });
  }

  const nextLines = [
    pc.green(`${figures.tick ?? '✔'}  Agentic layer installed into ${appDir}`),
    pc.dim('   Nothing of the app was overwritten; collisions are rows in the table above.'),
    '',
    pc.bold('Next steps (in order):'),
    `  1.  Review the parity table (${pc.cyan('.agents/prompts/parity-plan.md')} when it saved one)`,
    `  2.  ${pc.cyan('bun install')}     ${pc.dim('# the tooling devDependencies it appended')}`,
    '  3.  Commit the adoption as one change',
    `  4.  ${pc.cyan('claude')}      ${pc.dim('# or: opencode, codex')}, then load the ${pc.cyan('project-adoption')} skill`,
    '',
    pc.dim('Full guide: README.md → "Adopt an existing app"'),
  ];
  process.stdout.write(`${tui.successBox(nextLines)}\n`);
  return 0;
}

function deriveNameFromPath(p: string): string {
  const parts = p.split(/[\\/]/).filter(Boolean);
  return parts[parts.length - 1] ?? 'agentic-dev-app';
}

main()
  .then(code => process.exit(code))
  .catch(async (err) => {
    if (err && typeof err === 'object' && (err as { name?: string }).name === 'ExitPromptError') {
      tui.cancel('Cancelled.');
      await rollback.run('user cancelled');
      process.exit(130);
    }
    if (err instanceof CliError) {
      process.stderr.write(pc.red(`${figures.cross ?? '✘'}  ${err.message}\n`));
      if (err.hint) { log.dim(err.hint); }
      await rollback.run(err.message);
      process.exit(err.exitCode);
    }
    process.stderr.write(pc.red(`${figures.cross ?? '✘'}  Unexpected error: ${(err as Error).message}\n`));
    if (process.env.DEBUG === '1' && err instanceof Error && err.stack) {
      log.dim(err.stack);
    }
    await rollback.run('unexpected error');
    process.exit(1);
  });
