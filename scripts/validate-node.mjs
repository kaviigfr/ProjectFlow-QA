import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const mode = process.argv[2];
assert.ok(['playwright', 'postman'].includes(mode), 'Choose playwright or postman.');
function checkSyntax(path) {
  execFileSync(process.execPath, ['--check', path], { stdio: 'inherit' });
}
function json(path) {
  return JSON.parse(readFileSync(path, 'utf8'));
}
if (mode === 'playwright') {
  const root = 'automation/playwright/';
  checkSyntax(root + 'readonly.mjs');
  assert.match(json(root + 'package.json').devDependencies.playwright, /^\d+\.\d+\.\d+$/);
  console.log('Playwright syntax and pinned dependency validated. No application requests sent.');
} else {
  const root = 'api-testing/postman/';
  checkSyntax(root + 'run.mjs');
  const { item } = json(root + 'projectflow.postman_collection.json');
  assert.ok(item.length > 0);
  let sessionGrants = 0;
  for (const { request, event } of item) {
    if (request.method === 'POST') {
      assert.equal(request.url, '{{auth}}/auth/v1/token?grant_type=password');
      sessionGrants++;
    } else {
      assert.equal(request.method, 'GET');
      assert.ok(request.url.startsWith('{{backend}}/api/v1/'));
    }
    assert.ok(event.some(e => e.listen === 'test' && e.script.exec.length));
  }
  assert.equal(sessionGrants, 1);
  const endpoints = { backend: 'http://127.0.0.1:58080', auth: 'http://localhost:58000' };
  for (const { key, value } of json(root + 'projectflow-local.postman_environment.json').values) {
    assert.equal(value, endpoints[key] ?? '');
  }
  console.log(`Postman validated: ${item.length} requests, one isolated Auth grant, blank private values.`);
}
