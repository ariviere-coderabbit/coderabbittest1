"""Authorization for reading a tenant's demo reports."""

from dataclasses import dataclass


REPORT_READ_PERMISSION = "reports:read"


@dataclass(frozen=True)
class Principal:
    tenant_id: str
    permissions: frozenset[str]


def can_read_report(principal: Principal, report_tenant_id: str) -> bool:
    """Require the report's tenant and the read permission."""
    if principal.tenant_id != report_tenant_id:
        return False
    return REPORT_READ_PERMISSION in principal.permissions
