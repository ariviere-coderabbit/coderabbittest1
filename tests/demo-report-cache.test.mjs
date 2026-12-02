import assert from "node:assert/strict";
import { test } from "node:test";
import { handleReport } from "../src/demo-reports/report-route.mjs";

const reports = new Map([["studio", new Map([["report-1", { name: "Studio report" }]])]]);

async function requestReport(subject) {
  const result = {};
  const response = {
    writeHead(status, headers) {
      Object.assign(result, { status, headers });
      return this;
    },
    end(body) {
      result.body = body;
    },
  };

  await handleReport({}, response, {
    authenticate: () => Promise.resolve(subject),
    reports,
    reportId: "report-1",
  });
  return result;
}

test("serves an authenticated tenant report only to a principal with permission", async () => {
  const principal = { tenantId: "studio", permissions: ["reports:read"] };
  const allowed = await requestReport(principal);
  assert.equal(allowed.status, 200);
  assert.equal(allowed.headers["Cache-Control"], "private, no-store");
  assert.deepEqual(JSON.parse(allowed.body), { name: "Studio report" });

  assert.equal((await requestReport(null)).status, 401);
  assert.equal((await requestReport({ ...principal, tenantId: "outside" })).status, 404);
  assert.equal((await requestReport({ ...principal, permissions: [] })).status, 404);
});
