import assert from 'node:assert/strict';
import { mkdir, readFile, stat, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const frontend = 'http://localhost:53000';
const backend = 'http://127.0.0.1:58080';
const auth = 'http://localhost:58000';
const mail = 'http://127.0.0.1:58025';
const namespace = 'pfqa-202611270001';
const root = fileURLToPath(new URL('../../', import.meta.url));
const privateRoot = resolve(root, 'fixtures/.local');
const run = new Date().toISOString().replaceAll(/[:.]/g, '-');
const output = resolve(privateRoot, 'playwright', run);
const results = [];
const settings = {
  PROJECTFLOW_FRONTEND_URL: frontend, PROJECTFLOW_BACKEND_URL: backend,
  PROJECTFLOW_AUTH_URL: auth, PROJECTFLOW_MAILPIT_URL: mail,
};
for (const [name, value] of Object.entries(settings)) {
  assert.equal(process.env[name] ?? value, value, 'Isolated URL policy rejected the environment.');
}

const local = Object.fromEntries(await Promise.all(
  [`${namespace}-credentials.json`, `${namespace}.json`].map(async (name) => {
    const path = resolve(privateRoot, name);
    assert.equal((await stat(path)).mode & 0o077, 0, 'Private fixture file permissions are too broad.');
    return [name, JSON.parse(await readFile(path, 'utf8'))];
  }),
));
const credentials = local[`${namespace}-credentials.json`];
const journal = local[`${namespace}.json`];
const disposableNamespace = 'pfqa-202611270002';
const disposablePath = resolve(privateRoot, `${disposableNamespace}-batch.json`);
const disposable = await readFile(disposablePath, 'utf8').then(JSON.parse).catch(error => {
  if (error.code === 'ENOENT') return null;
  throw error;
});
if (disposable) {
  assert.equal((await stat(disposablePath)).mode & 0o077, 0);
  assert.ok(disposable.namespace === disposableNamespace && disposable.complete
    && disposable.baseline_preserved, 'Disposable batch is unresolved.');
  for (const key of ['work', 'sole-owner', 'project', 'task']) {
    assert.match(disposable.records[key], /^[0-9a-f-]{36}$/i);
  }
}

assert.equal(Object.keys(credentials).length, 6);
assert.equal(journal.pending, null);
for (const [alias, account] of Object.entries(credentials)) {
  assert.ok(account.state === 'confirmed' && account.email === `${namespace}-${alias}@example.test`
    && journal.subjects[alias] === account.id, 'Fixture account metadata mismatch.');
}
for (const key of ['org-a', 'org-b', 'a1', 'a2']) {
  assert.match(journal.records[key], /^[0-9a-f-]{36}$/i, 'Invalid fixture ID.');
}
const coveragePath = resolve(privateRoot, 'pfqa-202611270003-batch.json');
const coverageBatch = await readFile(coveragePath, 'utf8').then(JSON.parse).catch(error => {
  if (error.code === 'ENOENT') return null;
  throw error;
});
if (coverageBatch) {
  assert.equal((await stat(coveragePath)).mode & 0o077, 0);
  assert.ok(coverageBatch.namespace === 'pfqa-202611270003' && coverageBatch.complete
    && coverageBatch.previous_preserved, 'Batch 4 coverage state is unresolved.');
  assert.match(coverageBatch.records.organization, /^[0-9a-f-]{36}$/i);
}
async function probe(url, status) {
  const response = await fetch(url, { redirect: 'manual', signal: AbortSignal.timeout(6000) });
  assert.equal(response.status, status, 'Isolated preflight HTTP status differs.');
  return response;
}
assert.equal((await probe(`${frontend}/`, 307)).headers.get('location'), '/login');
assert.equal((await (await probe(`${backend}/actuator/health`, 200)).json()).status, 'UP');
await probe(`${backend}/api/v1/users/me`, 401);
assert.ok((await (await probe(`${auth}/auth/v1/.well-known/jwks.json`, 200)).json()).keys.some(k => k.alg === 'ES256'));
await probe(`${mail}/readyz`, 200);

const dependency = process.env.PROJECTFLOW_PLAYWRIGHT_MODULE;
const { chromium } = await import(dependency ? pathToFileURL(resolve(dependency)).href : 'playwright');
process.umask(0o077);
await mkdir(output, { recursive: true, mode: 0o700 });
const browser = await chromium.launch(process.env.PROJECTFLOW_CHROMIUM_PATH
  ? { executablePath: process.env.PROJECTFLOW_CHROMIUM_PATH } : {});
const browserVersion = browser.version();
const sessions = new Map();

async function signIn(alias) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 960 }, serviceWorkers: 'block' });
  let loginSubmissions = 0;
  await context.route('**/*', async route => {
    const request = route.request();
    const target = new URL(request.url());
    if (target.origin !== frontend) return route.abort();
    if (['GET', 'HEAD'].includes(request.method())) return route.continue();
    if (request.method() === 'POST' && target.pathname === '/login'
      && request.headers()['next-action'] && loginSubmissions === 0) {
      loginSubmissions += 1;
      return route.continue();
    }
    return route.abort();
  });
  const page = await context.newPage();
  page.setDefaultTimeout(6500);
  await page.goto(`${frontend}/login`);
  await page.getByLabel('Email address').fill(credentials[alias].email);
  await page.locator('input[name="password"]').fill(credentials[alias].password);
  await page.getByRole('button', { name: 'Sign in', exact: true }).click();
  await page.waitForURL(url => url.origin === frontend && url.pathname === '/dashboard');
  await page.getByText('Authenticated', { exact: true }).waitFor();
  assert.equal(loginSubmissions, 1, 'Expected one local sign-in action.');
  return { page, context };
}

function session(alias) {
  if (!sessions.has(alias)) sessions.set(alias, signIn(alias));
  return sessions.get(alias);
}

async function screenshot(page, id) {
  await page.screenshot({
    path: resolve(output, `${id}.png`),
    mask: [page.locator('.sidebar-account'), page.locator('#profile-settings'), page.locator('.project-identifier')],
    timeout: 6500,
  });
}
async function browserCase(id, mapped, alias, expected, check) {
  const started = new Date().toISOString();
  const outcome = { id, mapped, type: 'browser', alias, started, expected, status: 'BLOCKED', observed: 'Local session setup failed.' };
  let active;
  try {
    active = await session(alias);
    await active.context.tracing.start({ screenshots: true, snapshots: true, sources: false });
    try {
      await check(active.page);
      outcome.status = 'PASS';
      outcome.observed = expected;
    } catch (error) {
      outcome.status = 'FAIL';
      outcome.observed = error instanceof assert.AssertionError ? 'An expected state assertion failed.' : 'Expected browser state did not become available.';
      await writeFile(resolve(output, `${id}-diagnostic.txt`), String(error.stack ?? error), { mode: 0o600 });
    }
    try {
      await screenshot(active.page, id);
      outcome.screenshot = `${id}.png`;
    } catch {
      outcome.screenshot = 'unavailable';
    }
    await active.context.tracing.stop({ path: resolve(output, `${id}.zip`) });
    outcome.trace = `${id}.zip`;
  } catch {
    if (!active) outcome.observed = 'Local browser session setup failed. Authentication inputs were not logged.';
    else outcome.artifactError = 'Trace could not be saved.';
  }
  results.push(outcome);
}
async function apiCase(id, mapped, alias, expected, check) {
  const result = { id, mapped, type: 'GET API', alias, started: new Date().toISOString(), expected };
  try {
    const { context } = await session(alias);
    const get = async (path, status = 200) => {
      assert.ok(path.startsWith('/api/organizations') || path === '/api/users/me');
      const response = await context.request.get(`${frontend}${path}`, { maxRedirects: 0, timeout: 6000 });
      assert.equal(response.status(), status, 'Fixture API status differs.');
      return status === 200 ? response.json() : null;
    };
    try {
      await check(get);
      Object.assign(result, { status: 'PASS', observed: expected });
    } catch {
      Object.assign(result, { status: 'FAIL', observed: 'HTTP status or fixture response assertion failed.' });
    }
  } catch {
    Object.assign(result, { status: 'BLOCKED', observed: 'Local browser session setup failed.' });
  }
  results.push(result);
}
const tenantA = journal.records['org-a'];
const tenantB = journal.records['org-b'];
const scope = `/api/organizations/${tenantA}`;
const label = value => `${namespace}-${value}`;
const sidebar = page => page.locator('.dashboard-sidebar');
const nav = (page, name) => sidebar(page).getByRole('link', { name, exact: true }).click();
const visible = locator => locator.waitFor({ state: 'visible' });

try {
  await browserCase('AUT-ROLE-001', 'TC-ROLE-001', 'admin-a',
    'Tenant A shows ADMIN, Member A1 is visible as MEMBER, and their row has no Change role control.', async page => {
      await visible(page.getByText('ADMIN', { exact: true }).first());
      await nav(page, 'Team');
      await visible(page.getByRole('heading', { name: 'Members & invitations' }));
      await page.getByRole('searchbox', { name: 'Search members' }).fill(label('member-a1'));
      const row = page.locator('.team-members li').filter({ hasText: label('member-a1') });
      await visible(row.getByText('MEMBER', { exact: true }));
      assert.equal(await row.getByRole('button', { name: /change role/i }).count(), 0);
      assert.equal(new URL(page.url()).searchParams.get('organizationId'), tenantA);
    });

  await browserCase('AUT-MYT-001', 'TC-MYT-001', 'member-a1',
    'My Tasks shows assigned work across both Tenant A projects, excludes Member A2’s task, and filters to A1.', async page => {
      await sidebar(page).locator('a[href*="view=tasks"]').click();
      const panel = page.getByRole('region', { name: `My Tasks in ${label('a')}` });
      for (const id of ['a1-t1', 'a2-t1']) await visible(panel.getByText(label(id), { exact: true }));
      assert.equal(await panel.getByText(label('a1-t2'), { exact: true }).count(), 0);
      const projectFilter = panel.getByRole('combobox').filter({
        has: page.getByRole('option', { name: 'All projects', exact: true }),
      });
      await projectFilter.selectOption({ label: label('a1') });
      await panel.getByText(label('a2-t1'), { exact: true }).waitFor({ state: 'hidden' });
      await visible(panel.getByText(label('a1-t1'), { exact: true }));
    });

  await browserCase('AUT-ACT-001', 'TC-ACT-001', 'owner-a',
    'Workspace Activity shows fixture events and actor attribution. Selecting task creation returns task-created events.', async page => {
      const activity = page.getByRole('region', { name: `Activity in ${label('a')}` });
      await visible(activity.locator('ol li').first());
      await activity.getByLabel('Activity type').selectOption('TASK_CREATED');
      const rows = activity.locator('ol li');
      await visible(rows.first());
      await page.waitForFunction(() => {
        const rows = Array.from(document.querySelectorAll('.organization-activity-list li'));
        return rows.length > 0 && rows.every(row => row.textContent.includes('created a task'));
      });
      assert.ok((await rows.allTextContents()).some(text => text.includes(label('owner-a'))));
    });

  await browserCase('AUT-UI-002', 'TC-UI-002', 'member-a1',
    'Light and Dark selections survive reload; System follows dark and light device emulation.', async page => {
      await nav(page, 'Settings');
      const options = page.getByRole('group', { name: 'Color theme' });
      for (const value of ['light', 'dark']) {
        await options.locator(`input[value="${value}"]`).check({ force: true });
        await page.reload();
        assert.equal(await options.locator(`input[value="${value}"]`).isChecked(), true);
      }
      await options.locator('input[value="system"]').check({ force: true });
      for (const value of ['dark', 'light']) {
        await page.emulateMedia({ colorScheme: value });
        await page.waitForFunction(v => document.documentElement.dataset.theme === v, value);
      }
    });

  await browserCase('AUT-UI-001-LAYOUT', 'TC-UI-001 subset', 'member-a1',
    'Overview remains accessible at 375 and 1440 CSS px without document-wide horizontal overflow.', async page => {
      await page.goto(`${frontend}/dashboard`);
      for (const width of [375, 1440]) {
        await page.setViewportSize({ width, height: 900 });
        await visible(page.getByRole('heading', { name: 'Overview', exact: true }));
        if (width === 375) await visible(page.getByLabel('Toggle workspace navigation'));
        else await visible(page.locator('.dashboard-sidebar').getByRole('link', { name: 'Projects', exact: true }));
        assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
        await screenshot(page, `AUT-UI-001-${width}`);
      }
    });

  await browserCase('AUT-SEC-002', 'TC-SEC-002', 'member-a1',
    'Opening Tenant B’s fixture project link from Tenant A does not render Tenant B project data.', async page => {
      const { page: tenantBPage } = await session('member-b');
      const link = await sidebar(tenantBPage).getByRole('link', { name: 'Projects', exact: true }).getAttribute('href');
      const target = new URL(link, frontend);
      assert.equal(target.origin, frontend);
      assert.equal(target.searchParams.get('organizationId'), tenantB);
      await page.goto(target.href);
      await page.waitForFunction(() => {
        const main = document.querySelector('main');
        return main && (main.textContent.includes('linked workspace is unavailable')
          || main.textContent.includes('Selected workspace unavailable')
          || main.textContent.includes('No workspace selected'));
      });
      assert.equal(await page.locator('main').getByText(label('b1'), { exact: true }).count(), 0);
    });

  for (const [alias, own] of [['member-a1', tenantA], ['member-b', tenantB]]) {
    await apiCase(`AUT-SEC-001-${alias}`, 'TC-SEC-001 subset', alias,
      'Workspace listings contain only the approved memberships and the baseline project list is unchanged.', async get => {
        const organizations = await get('/api/organizations');
        const expectedMemberships = [own];
        if (disposable && own === tenantA) expectedMemberships.push(disposable.records.work);
        if (coverageBatch && own === tenantA) expectedMemberships.push(coverageBatch.records.organization);
        assert.deepEqual(organizations.items.map(x => x.id).sort(), expectedMemberships.sort());
        const projects = await get(`/api/organizations/${own}/projects`);
        const expected = own === tenantA ? ['a1', 'a2'] : ['b1'];
        assert.deepEqual(projects.items.map(x => x.name).sort(), expected.map(label));
      });
  }
  await apiCase('AUT-DM-READ', 'TC-DM-001 subset', 'member-a1',
    'Existing Owner A DM has three persisted fixture messages and Admin A’s DM is absent.', async get => {
      const chats = await get(`${scope}/chats`);
      const directs = chats.filter(x => x.kind === 'DIRECT');
      assert.equal(directs.length, 1);
      const messages = await get(`${scope}/chats/${directs[0].id}/messages`);
      assert.deepEqual(messages.map(x => x.body).sort(), ['001', '002', '003'].map(n => `QA fixture message ${n}`));
    });
  await apiCase('AUT-CHN-DISCOVERY', 'TC-CHN-001 subset', 'member-a2',
    'Member A2 can discover the public channel and the private channel is absent, without joining.', async get => {
      const chats = await get(`${scope}/chats?browse=true`);
      assert.ok(chats.some(x => x.name === label('public-a') && x.visibility === 'PUBLIC'));
      assert.ok(!chats.some(x => x.name === label('private-a')));
    });
  if (disposable) {
    const org = disposable.records.work;
    const project = disposable.records.project;
    const workspace = (page, view, id = org) => page.goto(
      `${frontend}/dashboard?${new URLSearchParams({ view, organizationId: id })}`,
    );
    await browserCase('AUT-B2-ORG-001', 'TC-ORG-001 result', 'owner-a',
      'Both disposable organizations are available to Owner A and show the OWNER role.', async page => {
        for (const key of ['work', 'sole-owner']) {
          await workspace(page, 'overview', disposable.records[key]);
          const main = page.locator('main');
          await visible(main.locator('.workspace-page-header').getByText(`${disposableNamespace}-${key}`, { exact: true }));
          await visible(main.getByText('OWNER', { exact: true }).first());
        }
      });
    await browserCase('AUT-B2-PRJ-001', 'TC-PRJ-001 result', 'member-a1',
      'Member A1 sees the renamed disposable project and no project-creation action.', async page => {
        await workspace(page, 'projects');
        const main = page.locator('main');
        await visible(main.getByRole('heading', { name: 'Project library' }));
        await visible(main.getByRole('button', { name: `Open ${disposableNamespace}-functional-renamed task board` }));
        assert.equal(await main.getByRole('button', { name: 'New Project' }).count(), 0);
      });
    await browserCase('AUT-B2-TASK-002', 'TC-TASK-001 and TC-TASK-002 result', 'member-a1',
      'My Tasks shows the assigned disposable task with the saved In Review status.', async page => {
        await workspace(page, 'tasks');
        const taskName = `${disposableNamespace}-default-task`;
        await visible(page.getByText(taskName, { exact: true }));
        const status = page.locator('.my-task-row').filter({ hasText: taskName }).locator('.my-task-status select');
        assert.equal(await status.inputValue(), 'IN_REVIEW');
      });
    await browserCase('AUT-B2-COL-001', 'TC-COL-001 permission subset', 'member-a2',
      'Member A2 reads the edited comment, and its row offers no Edit or Delete controls.', async page => {
        await page.goto(`${frontend}/dashboard?${new URLSearchParams({
          view: 'projects', organizationId: org, projectId: project, taskId: disposable.records.task,
        })}`);
        const discussion = page.getByRole('region', { name: 'Task discussion and activity' });
        await visible(discussion.getByText('Disposable QA comment edited', { exact: true }));
        assert.equal(await discussion.getByRole('button', { name: /^(edit|delete)( comment)?$/i }).count(), 0);
      });
    await browserCase('AUT-B2-SPR-003', 'TC-SPR-001 and TC-SPR-003 result', 'owner-a',
      'The first disposable sprint is shown as COMPLETED and the second as PLANNED.', async page => {
        await workspace(page, 'projects');
        await page.getByRole('button', { name: `Open ${disposableNamespace}-functional-renamed task board` }).click();
        const planning = page.getByRole('region', { name: 'Sprint planning' });
        const selector = planning.getByLabel('Board view');
        for (const [name, status] of [['first', 'COMPLETED'], ['second', 'PLANNED']]) {
          const option = selector.locator('option').filter({ hasText: `${disposableNamespace}-${name}` });
          await option.waitFor({ state: 'attached' });
          const value = await option.getAttribute('value');
          assert.ok(value);
          assert.match(await option.textContent(), new RegExp(`[·] ${status}$`));
          await selector.selectOption(value);
          const summary = planning.locator('.sprint-summary');
          await visible(summary.getByText(status, { exact: true }));
          assert.ok((await summary.locator('h4').first().textContent()).includes(`${disposableNamespace}-${name}`));
        }
      });
  }

} finally {
  await browser.close();
  await writeFile(resolve(output, 'results.json'), JSON.stringify({ run, browserVersion, results }, null, 2) + '\n', { mode: 0o600 });
  console.log(JSON.stringify({ run, browserVersion, results }, null, 2));
}
if (results.some(result => result.status !== 'PASS')) process.exitCode = 1;
