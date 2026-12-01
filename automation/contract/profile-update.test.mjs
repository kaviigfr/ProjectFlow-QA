import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { test } from 'node:test';
import { pathToFileURL } from 'node:url';

const app = process.env.PROJECTFLOW_SOURCE_DIR;
assert.ok(app, 'Set PROJECTFLOW_SOURCE_DIR to a verified ProjectFlow source checkout.');
const adapter = resolve(app, 'frontend/src/lib/profile-provisioning.ts');
const { updateProfile } = await import(pathToFileURL(adapter));

const siteUrl = 'http://localhost:3000';
const userId = '11111111-1111-4111-8111-111111111111';

function patch(body) {
  return new Request(siteUrl + '/api/users/me', {
    method: 'PATCH',
    headers: { origin: siteUrl, 'content-type': 'application/json' },
    body: JSON.stringify(body),
  });
}

function fixture() {
  const upstream = [];
  const deps = {
    siteUrl,
    apiUrl: 'http://127.0.0.1:8080',
    verifiedSession: async () => ({ user: { id: userId }, accessToken: 'fixture-session' }),
    fetch: async (url, options) => {
      upstream.push({ url, options });
      return Response.json({
        id: userId,
        fullName: JSON.parse(options.body).fullName,
        createdAt: '2026-01-01T00:00:00Z',
        updatedAt: '2026-01-01T00:00:00Z',
      });
    },
  };
  return { upstream, deps };
}

test('display-name update rejects blank, non-string and oversized names before any upstream request', async () => {
  const { upstream, deps } = fixture();
  for (const fullName of ['', '   ', 42, 'A'.repeat(151)]) {
    assert.equal((await updateProfile(patch({ fullName }), deps)).status, 400);
  }
  assert.deepEqual(upstream, []);
});

test('display-name update does not accept an alternate account', async () => {
  const { upstream, deps } = fixture();
  assert.equal((await updateProfile(patch({ fullName: 'New name', userId: 'other' }), deps)).status, 400);
  assert.deepEqual(upstream, []);
});

test('display-name update accepts exactly 150 characters on the authenticated self endpoint', async () => {
  const { upstream, deps } = fixture();
  const fullName = 'A'.repeat(150);
  const response = await updateProfile(patch({ fullName }), deps);
  assert.equal(response.status, 200);
  assert.equal((await response.json()).fullName, fullName);
  assert.equal(upstream.length, 1);
  assert.equal(upstream[0].url, deps.apiUrl + '/api/v1/users/me/profile');
  assert.equal(upstream[0].options.method, 'PATCH');
});
