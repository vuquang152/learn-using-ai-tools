import { spawnSync } from 'node:child_process';

const run = spawnSync(process.execPath, ['--test', 'label-ticket.test.mjs'], {
  cwd: new URL('.', import.meta.url),
  encoding: 'utf8',
  timeout: 10_000,
});

if (run.error || run.status !== 0) {
  process.stderr.write(run.stderr || run.stdout || String(run.error || run.signal));
  process.exitCode = 2;
} else {
  process.stdout.write('Ticket Labels tests passed.\n');
}
