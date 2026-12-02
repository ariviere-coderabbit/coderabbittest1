"""Adapt an authenticated demo request to the report service."""

from collections.abc import Mapping

from demo_access.policy import Principal
from demo_access.service import get_report


def read_report(
    principal: Principal | None,
    tenant_id: str,
    report_id: str,
    reports: Mapping[tuple[str, str], str],
) -> tuple[int, str]:
    if principal is None:
        return 401, "Authentication required"
    try:
        return 200, get_report(principal, tenant_id, report_id, reports)
    except PermissionError:
        return 403, "Report access denied"
    except KeyError:
        return 404, "Report not found"
