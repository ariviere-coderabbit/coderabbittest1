import unittest

from demo_access.endpoint import read_report
from demo_access.policy import Principal, REPORT_READ_PERMISSION


class ReportAccessTests(unittest.TestCase):
    def test_only_authorized_principals_can_read_reports_in_their_tenant(self):
        reports = {("studio", "r1"): "Example report"}
        authorized = Principal("studio", frozenset({REPORT_READ_PERMISSION}))
        wrong_tenant = Principal("outside", frozenset({REPORT_READ_PERMISSION}))
        wrong_permission = Principal("studio", frozenset({"reports:list"}))

        for principal, expected in (
            (None, (401, "Authentication required")),
            (wrong_tenant, (403, "Report access denied")),
            (wrong_permission, (403, "Report access denied")),
            (authorized, (200, "Example report")),
        ):
            with self.subTest(principal=principal):
                self.assertEqual(
                    read_report(principal, "studio", "r1", reports), expected
                )
