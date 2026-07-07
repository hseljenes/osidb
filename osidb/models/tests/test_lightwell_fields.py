import pytest

from osidb.models import Affect, Flaw
from osidb.tests.factories import AffectFactory, FlawFactory

pytestmark = pytest.mark.unit


class TestFlawVulnerabilityId:
    def test_flaw_with_vulnerability_id(self):
        flaw = FlawFactory(vulnerability_id="VULN-2026-001")
        flaw = Flaw.objects.get(uuid=flaw.uuid)
        assert flaw.vulnerability_id == "VULN-2026-001"

    def test_flaw_without_vulnerability_id(self):
        flaw = FlawFactory()
        flaw = Flaw.objects.get(uuid=flaw.uuid)
        assert flaw.vulnerability_id is None

    def test_flaw_vulnerability_id_blank(self):
        flaw = FlawFactory(vulnerability_id="")
        flaw = Flaw.objects.get(uuid=flaw.uuid)
        assert flaw.vulnerability_id == ""


class TestAffectCid:
    def test_affect_with_cid(self):
        affect = AffectFactory(
            cid=["customer-id-1", "customer-id-2"],
            affectedness=Affect.AffectAffectedness.NEW,
            resolution=Affect.AffectResolution.NOVALUE,
        )
        affect = Affect.objects.get(uuid=affect.uuid)
        assert affect.cid == ["customer-id-1", "customer-id-2"]

    def test_affect_default_cid(self):
        affect = AffectFactory(
            affectedness=Affect.AffectAffectedness.NEW,
            resolution=Affect.AffectResolution.NOVALUE,
        )
        affect = Affect.objects.get(uuid=affect.uuid)
        assert affect.cid == []

    def test_affect_cid_single_value(self):
        affect = AffectFactory(
            cid=["550e8400-e29b-41d4-a716-446655440000"],
            affectedness=Affect.AffectAffectedness.NEW,
            resolution=Affect.AffectResolution.NOVALUE,
        )
        affect = Affect.objects.get(uuid=affect.uuid)
        assert affect.cid == ["550e8400-e29b-41d4-a716-446655440000"]
