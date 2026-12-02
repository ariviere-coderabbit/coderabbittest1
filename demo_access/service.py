"""Read demo reports through the tenant authorization policy."""

from collections.abc import Mapping

from demo_access.policy import Principal, can_read_report


def get_report(
    principal: Principal,
    tenant_id: str,
    report_id: str,
    reports: Mapping[tuple[str, str], str],
) -> str:
    if not can_read_report(principal, tenant_id):
        raise PermissionError("Report access denied")
    return reports[(tenant_id, report_id)]
