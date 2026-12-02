import { createServer } from "node:http";
import { handleReport } from "./report-route.mjs";

/** The host supplies its existing session authenticator and tenant report store. */
export function createReportServer({ authenticate, reports, onError }) {
  return createServer((request, response) => {
    const path = request.url?.split("?")[0] ?? "";
    const route = /^\/reports\/([a-zA-Z0-9_-]+)$/.exec(path);
    if (request.method !== "GET" || !route) {
      response.writeHead(404).end();
      return;
    }

    void handleReport(request, response, { authenticate, reports, reportId: route[1] })
      .catch((error) => {
        onError(error);
        response.writeHead(500).end();
      });
  });
}
