# ProjectFlow Postman and Newman

The [collection](projectflow.postman_collection.json) checks isolated authentication, authorization, tenant boundaries, projects, tasks, sprints, comments, chat and notifications. It uses reviewed Spring controllers and the local Auth password grant. The only POST is the local Auth session request. The application requests are GETs. Negative checks assert HTTP 401, 403, and 404 where the reviewed contract calls for those responses.

Use the [blank local environment template](projectflow-local.postman_environment.json) with the collection. The Newman runner injects endpoint variables, synthetic credentials, and fixture IDs in memory. It reuses the isolated launch configuration's public Auth key. It never exports the runtime environment or token. Keep any desktop Postman values local and avoid syncing fixture credentials.

From the repository root:

```sh
npm --prefix api-testing/postman install
npm --prefix api-testing/postman test
```

When using a separate offline install, set `PROJECTFLOW_NEWMAN_MODULE` to its Newman module directory. The runner calls only the exact isolated addresses, disables redirects, checks backend health, and refuses collection methods beyond the GET checks and one approved Auth POST. It writes request names, status codes, assertion labels, and statuses to a private sanitized JSON report under `fixtures/.local/newman/`. Newman failures produce a nonzero exit code. Raw request and response details are excluded.

The [disposable batch](../../fixtures/disposable-batch.py) handles the one-time approved application writes. The Newman suite uses read-only baseline fixtures so it can run again after that batch.
