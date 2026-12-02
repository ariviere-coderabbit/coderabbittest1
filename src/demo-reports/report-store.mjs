export function readReportForTenant(reports, subject, reportId) {
  if (!subject.permissions.includes("reports:read")) {
    return null;
  }

  const tenantReports = reports.get(subject.tenantId);
  return tenantReports?.get(reportId) ?? null;
}
