import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { homedir } from 'node:os';
import { mkdir, readFile, stat, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const privateRoot = resolve(here, '../../fixtures/.local');
const backend = 'http://127.0.0.1:58080';
const auth = 'http://localhost:58000';
const namespace = 'pfqa-202611270001';
for (const [key, expected] of [['PROJECTFLOW_BACKEND_URL', backend], ['PROJECTFLOW_AUTH_URL', auth]]) {
  assert.equal(process.env[key] ?? expected, expected, 'Only the isolated URL is allowed.');
}
async function privateJson(name) {
  const path = resolve(privateRoot, name);
  assert.equal((await stat(path)).mode & 0o077, 0, 'Private fixture file permissions are too broad.');
  return JSON.parse(await readFile(path, 'utf8'));
}
const localEnv = await readFile(resolve(homedir(), '.local/share/projectflow/pfchat-local-v1/frontend.env'), 'utf8');
function config(key) {
  return localEnv.split('\n').find(line => line.startsWith(`${key}=`))?.slice(key.length + 1).trim().replace(/^['"]|['"]$/g, '');
}
assert.equal(config('NEXT_PUBLIC_SUPABASE_URL'), auth, 'The local Auth configuration differs.');
assert.ok(config('NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY'), 'Local Auth public key is missing.');
const journal = await privateJson(`${namespace}.json`);
const account = (await privateJson(`${namespace}-credentials.json`))['member-a1'];
assert.ok(account.state === 'confirmed' && account.email === `${namespace}-member-a1@example.test`
  && journal.subjects['member-a1'] === account.id, 'Synthetic identity mismatch.');
const vars = {
  backend, auth, publishable_key: config('NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY'),
  member_email: account.email, member_password: account.password, member_id: account.id,
  org_a: journal.records['org-a'], org_b: journal.records['org-b'],
  project_a1: journal.records.a1, task_a1: journal.records['a1-t1'], sprint_a1: journal.records['a1-s1'],
};
for (const key of ['member_id', 'org_a', 'org_b', 'project_a1', 'task_a1', 'sprint_a1']) {
  assert.match(vars[key], /^[0-9a-f-]{36}$/i);
}
const response = await fetch(`${backend}/actuator/health`, { redirect: 'manual', signal: AbortSignal.timeout(5000) });
assert.equal(response.status, 200);
assert.equal((await response.json()).status, 'UP');
const environment = JSON.parse(await readFile(resolve(here, 'projectflow-local.postman_environment.json'), 'utf8'));
for (const variable of environment.values) {
  if (Object.hasOwn(vars, variable.key)) variable.value = vars[variable.key];
}
const collection = JSON.parse(await readFile(resolve(here, 'projectflow.postman_collection.json'), 'utf8'));
const authorizedGrant = '{{auth}}/auth/v1/token?grant_type=password';
for (const { request } of collection.item) {
  assert.ok((request.method === 'GET' && request.url.startsWith('{{backend}}/api/v1/'))
    || (request.method === 'POST' && request.url === authorizedGrant), 'Collection exceeded the read-only policy.');
}
assert.equal(collection.item.filter(x => x.request.method === 'POST').length, 1);

const require = createRequire(import.meta.url);
const newman = require(process.env.PROJECTFLOW_NEWMAN_MODULE || 'newman');
const started = new Date().toISOString();
const dir = resolve(privateRoot, 'newman', started.replaceAll(/[:.]/g, '-'));
process.umask(0o077);
await mkdir(dir, { recursive: true, mode: 0o700 });
const summary = await new Promise((done, fail) => newman.run({
  collection,
  environment,
  ignoreRedirects: true, timeoutRequest: 6000, timeoutScript: 4000, reporters: [],
}, (error, result) => error ? fail(new Error('Newman could not complete.')) : done(result)));
const checks = summary.run.executions.map(item => ({
  name: item.item.name, http: item.response?.code ?? null,
  assertions: (item.assertions ?? []).map(x => ({ name: x.assertion, status: x.error ? 'FAIL' : 'PASS' })),
  status: item.requestError || !item.response || !item.assertions?.length || item.assertions.some(x => x.error) ? 'FAIL' : 'PASS',
}));
const output = { started, checks, failures: summary.run.failures.length };
await writeFile(resolve(dir, 'results.json'), JSON.stringify(output, null, 2) + '\n', { mode: 0o600 });
console.log(JSON.stringify(output, null, 2));
if (output.failures || checks.some(check => check.status !== 'PASS')) process.exitCode = 1;
