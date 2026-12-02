import { readReportForTenant } from "./report-store.mjs";

export async function handleReport(request, response, { authenticate, reports, reportId }) {
  const subject = await authenticate(request);
  if (!subject) {
    response.writeHead(401).end();
    return;
  }

  const report = readReportForTenant(reports, subject, reportId);
  if (report === null) {
    response.writeHead(404).end();
    return;
  }

  response.writeHead(200, {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "private, no-store",
  }).end(JSON.stringify(report));
}
