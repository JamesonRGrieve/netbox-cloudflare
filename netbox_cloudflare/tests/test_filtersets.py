# SPDX-License-Identifier: AGPL-3.0-or-later
"""FilterSet tests against a real DB (no mocks): explicit FK `_id` scoping + choice/bool filters
across every model. Real netbox_dns Zone + netbox_pf Alias instances back the FKs.

The load-balancer `pool_id` filter is the one worth pinning: default pools are reached through
the ordered through-model, not a direct FK, so the test asserts a fallback-only pool does NOT
match it."""

from __future__ import annotations

from typing import TYPE_CHECKING

from django.db.models import QuerySet
from django.test import TestCase

from netbox_cloudflare.choices import (
    CloudflareRecordTypeChoices,
    CloudflareWAFActionChoices,
    CloudflareWAFPhaseChoices,
)
from netbox_cloudflare.filtersets import (
    CloudflareIngressFilterSet,
    CloudflareLBDefaultPoolFilterSet,
    CloudflareLBOriginFilterSet,
    CloudflareLBPoolFilterSet,
    CloudflareLoadBalancerFilterSet,
    CloudflareMonitorFilterSet,
    CloudflareRecordFilterSet,
    CloudflareTunnelFilterSet,
    CloudflareWAFRuleFilterSet,
    CloudflareZoneSettingsFilterSet,
)
from netbox_cloudflare.models import (
    CloudflareIngress,
    CloudflareLBDefaultPool,
    CloudflareLBOrigin,
    CloudflareLBPool,
    CloudflareLoadBalancer,
    CloudflareMonitor,
    CloudflareRecord,
    CloudflareTunnel,
    CloudflareWAFRule,
    CloudflareZoneSettings,
)

from .factories import make_alias, make_monitor, make_pool, make_waf_rule, make_zone

if TYPE_CHECKING:
    from netbox_dns.models import Zone
    from netbox_pf.models import Alias


class CloudflareZoneSettingsFilterSetTest(TestCase):
    off: Zone
    on: Zone
    queryset: QuerySet[CloudflareZoneSettings] = CloudflareZoneSettings.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.on = make_zone("on.example")
        cls.off = make_zone("off.example")
        CloudflareZoneSettings.objects.create(
            zone=cls.on, ssl_mode="strict", min_tls_version="1.2", tls_1_3="on", email_obfuscation=False
        )
        CloudflareZoneSettings.objects.create(zone=cls.off, bot_fight_mode=False)

    def test_zone_id(self) -> None:
        qs = CloudflareZoneSettingsFilterSet({"zone_id": [self.off.pk]}, self.queryset).qs
        self.assertEqual(list(qs.values_list("zone__name", flat=True)), ["off.example"])

    def test_bot_fight_mode(self) -> None:
        qs = CloudflareZoneSettingsFilterSet({"bot_fight_mode": False}, self.queryset).qs
        self.assertEqual(list(qs.values_list("zone__name", flat=True)), ["off.example"])

    def test_ssl_mode(self) -> None:
        qs = CloudflareZoneSettingsFilterSet({"ssl_mode": ["strict"]}, self.queryset).qs
        self.assertEqual(list(qs.values_list("zone__name", flat=True)), ["on.example"])

    def test_min_tls_version(self) -> None:
        qs = CloudflareZoneSettingsFilterSet({"min_tls_version": ["1.2"]}, self.queryset).qs
        self.assertEqual(list(qs.values_list("zone__name", flat=True)), ["on.example"])

    def test_tls_1_3_and_email_obfuscation(self) -> None:
        for params in ({"tls_1_3": "on"}, {"email_obfuscation": False}):
            qs = CloudflareZoneSettingsFilterSet(params, self.queryset).qs
            self.assertEqual(list(qs.values_list("zone__name", flat=True)), ["on.example"])

    def test_search(self) -> None:
        self.assertEqual(CloudflareZoneSettingsFilterSet({"q": "on.ex"}, self.queryset).qs.count(), 1)


class CloudflareTunnelFilterSetTest(TestCase):
    queryset: QuerySet[CloudflareTunnel] = CloudflareTunnel.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        CloudflareTunnel.objects.create(name="house", account="acct-1", tunnel_id="u1")
        CloudflareTunnel.objects.create(name="omg", account="acct-2", tunnel_id="u2")

    def test_account(self) -> None:
        self.assertEqual(CloudflareTunnelFilterSet({"account": ["acct-1"]}, self.queryset).qs.count(), 1)

    def test_search(self) -> None:
        self.assertEqual(CloudflareTunnelFilterSet({"q": "omg"}, self.queryset).qs.count(), 1)


class CloudflareIngressFilterSetTest(TestCase):
    t2: CloudflareTunnel
    t1: CloudflareTunnel
    queryset: QuerySet[CloudflareIngress] = CloudflareIngress.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.t1 = CloudflareTunnel.objects.create(name="t1", account="a", tunnel_id="u1")
        cls.t2 = CloudflareTunnel.objects.create(name="t2", account="a", tunnel_id="u2")
        CloudflareIngress.objects.create(tunnel=cls.t1, hostname="a.example", service="http://10.0.0.1:80", order=1)
        CloudflareIngress.objects.create(tunnel=cls.t1, hostname="b.example", service="http://10.0.0.2:80", order=2)
        CloudflareIngress.objects.create(tunnel=cls.t2, hostname="c.example", service="http://10.0.0.3:80", order=1)

    def test_tunnel_id(self) -> None:
        self.assertEqual(CloudflareIngressFilterSet({"tunnel_id": [self.t1.pk]}, self.queryset).qs.count(), 2)

    def test_search(self) -> None:
        self.assertEqual(CloudflareIngressFilterSet({"q": "b.example"}, self.queryset).qs.count(), 1)


class CloudflareRecordFilterSetTest(TestCase):
    z2: Zone
    z1: Zone
    tunnel: CloudflareTunnel
    queryset: QuerySet[CloudflareRecord] = CloudflareRecord.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.z1 = make_zone("z1.example")
        cls.z2 = make_zone("z2.example")
        cls.tunnel = CloudflareTunnel.objects.create(name="t", account="a", tunnel_id="u")
        CloudflareRecord.objects.create(
            zone=cls.z1, name="www", type=CloudflareRecordTypeChoices.A, content="203.0.113.1"
        )
        CloudflareRecord.objects.create(
            zone=cls.z1, name="mail", type=CloudflareRecordTypeChoices.MX, content="mx.z1.example", priority=10
        )
        CloudflareRecord.objects.create(
            zone=cls.z2, name="dyn", type=CloudflareRecordTypeChoices.A, ddns_enabled=True, ddns_source="wan0"
        )
        CloudflareRecord.objects.create(
            zone=cls.z2, name="tun", type=CloudflareRecordTypeChoices.CNAME, tunnel=cls.tunnel
        )

    def test_zone_id(self) -> None:
        self.assertEqual(CloudflareRecordFilterSet({"zone_id": [self.z1.pk]}, self.queryset).qs.count(), 2)

    def test_type(self) -> None:
        self.assertEqual(
            CloudflareRecordFilterSet({"type": [CloudflareRecordTypeChoices.A]}, self.queryset).qs.count(),
            2,
        )

    def test_tunnel_id(self) -> None:
        self.assertEqual(CloudflareRecordFilterSet({"tunnel_id": [self.tunnel.pk]}, self.queryset).qs.count(), 1)

    def test_search_matches_name_content_and_zone_name(self) -> None:
        self.assertEqual(
            list(CloudflareRecordFilterSet({"q": "mail"}, self.queryset).qs.values_list("name", flat=True)), ["mail"]
        )
        self.assertEqual(CloudflareRecordFilterSet({"q": "203.0.113.1"}, self.queryset).qs.count(), 1)
        self.assertEqual(CloudflareRecordFilterSet({"q": "z2.example"}, self.queryset).qs.count(), 2)

    def test_ddns_enabled(self) -> None:
        self.assertEqual(CloudflareRecordFilterSet({"ddns_enabled": True}, self.queryset).qs.count(), 1)

    def test_priority(self) -> None:
        self.assertEqual(CloudflareRecordFilterSet({"priority": [10]}, self.queryset).qs.count(), 1)


class CloudflareWAFRuleFilterSetTest(TestCase):
    alias: Alias
    z2: Zone
    z1: Zone
    queryset: QuerySet[CloudflareWAFRule] = CloudflareWAFRule.objects.all()

    @classmethod
    def setUpTestData(cls) -> None:
        cls.z1 = make_zone("w1.example")
        cls.z2 = make_zone("w2.example")
        cls.alias = make_alias("exempt", "198.51.100.0/24")
        make_waf_rule(
            [cls.z1],
            phase=CloudflareWAFPhaseChoices.CUSTOM,
            expression="a",
            action=CloudflareWAFActionChoices.BLOCK,
            order=1,
            ip_alias=cls.alias,
        )
        make_waf_rule(
            [cls.z1],
            phase=CloudflareWAFPhaseChoices.RATELIMIT,
            expression="b",
            action=CloudflareWAFActionChoices.LOG,
            order=2,
        )
        make_waf_rule(
            [cls.z2],
            phase=CloudflareWAFPhaseChoices.CUSTOM,
            expression="c",
            action=CloudflareWAFActionChoices.BLOCK,
            order=1,
        )
        make_waf_rule(
            [cls.z1, cls.z2],
            phase=CloudflareWAFPhaseChoices.CUSTOM,
            expression="shared",
            action=CloudflareWAFActionChoices.LOG,
            order=3,
            description="shared-rule",
        )

    def test_zone_id(self) -> None:
        self.assertEqual(CloudflareWAFRuleFilterSet({"zone_id": [self.z1.pk]}, self.queryset).qs.count(), 3)

    def test_zone_id_multi_is_distinct(self) -> None:
        # The shared rule is assigned to both zones; filtering on both must not duplicate it.
        self.assertEqual(
            CloudflareWAFRuleFilterSet({"zone_id": [self.z1.pk, self.z2.pk]}, self.queryset).qs.count(),
            4,
        )

    def test_search_by_zone_name(self) -> None:
        self.assertEqual(CloudflareWAFRuleFilterSet({"q": "w2.example"}, self.queryset).qs.count(), 2)

    def test_phase(self) -> None:
        self.assertEqual(
            CloudflareWAFRuleFilterSet({"phase": [CloudflareWAFPhaseChoices.RATELIMIT]}, self.queryset).qs.count(),
            1,
        )

    def test_action(self) -> None:
        self.assertEqual(
            CloudflareWAFRuleFilterSet({"action": [CloudflareWAFActionChoices.BLOCK]}, self.queryset).qs.count(),
            2,
        )

    def test_ip_alias_id(self) -> None:
        self.assertEqual(CloudflareWAFRuleFilterSet({"ip_alias_id": [self.alias.pk]}, self.queryset).qs.count(), 1)


class CloudflareLoadBalancingFilterSetTest(TestCase):
    other_zone: Zone
    zone: Zone
    other_lb: CloudflareLoadBalancer
    lb: CloudflareLoadBalancer
    orphan: CloudflareLBPool
    house: CloudflareLBPool
    omg: CloudflareLBPool
    tcp: CloudflareMonitor
    https: CloudflareMonitor

    @classmethod
    def setUpTestData(cls) -> None:
        cls.zone = make_zone("tolleytire.com")
        cls.other_zone = make_zone("parkerplumbing.ca")
        cls.https = make_monitor("wp-https-f")
        cls.tcp = make_monitor("mail-tcp-f", type="tcp", path="", expected_codes="")

        cls.omg = make_pool("omg-origin-f", monitor=cls.https)
        cls.house = make_pool("house-origin-f", monitor=cls.https)
        cls.orphan = make_pool("orphan-f", enabled=False)

        CloudflareLBOrigin.objects.create(pool=cls.omg, name="omg-wan", address="203.0.113.100")
        CloudflareLBOrigin.objects.create(pool=cls.house, name="house-wan", address="198.18.0.100")

        cls.lb = CloudflareLoadBalancer.objects.create(zone=cls.zone, name="tolleytire.com")
        cls.other_lb = CloudflareLoadBalancer.objects.create(
            zone=cls.other_zone, name="parkerplumbing.ca", fallback_pool=cls.orphan
        )
        CloudflareLBDefaultPool.objects.create(load_balancer=cls.lb, pool=cls.omg, order=1)
        CloudflareLBDefaultPool.objects.create(load_balancer=cls.lb, pool=cls.house, order=2)

    def test_monitor_type(self) -> None:
        self.assertEqual(
            CloudflareMonitorFilterSet({"type": ["tcp"]}, CloudflareMonitor.objects.all()).qs.count(),
            1,
        )

    def test_pool_by_monitor(self) -> None:
        self.assertEqual(
            CloudflareLBPoolFilterSet({"monitor_id": [self.https.pk]}, CloudflareLBPool.objects.all()).qs.count(),
            2,
        )

    def test_pool_enabled(self) -> None:
        self.assertEqual(
            CloudflareLBPoolFilterSet({"enabled": False}, CloudflareLBPool.objects.all()).qs.count(),
            1,
        )

    def test_origin_by_pool(self) -> None:
        self.assertEqual(
            CloudflareLBOriginFilterSet({"pool_id": [self.omg.pk]}, CloudflareLBOrigin.objects.all()).qs.count(),
            1,
        )

    def test_lb_by_zone(self) -> None:
        self.assertEqual(
            CloudflareLoadBalancerFilterSet(
                {"zone_id": [self.zone.pk]}, CloudflareLoadBalancer.objects.all()
            ).qs.count(),
            1,
        )

    def test_lb_by_default_pool_traverses_the_through_model(self) -> None:
        self.assertEqual(
            CloudflareLoadBalancerFilterSet(
                {"pool_id": [self.house.pk]}, CloudflareLoadBalancer.objects.all()
            ).qs.count(),
            1,
        )
        # The fallback pool is NOT a default pool, so it must not match.
        self.assertEqual(
            CloudflareLoadBalancerFilterSet(
                {"pool_id": [self.orphan.pk]}, CloudflareLoadBalancer.objects.all()
            ).qs.count(),
            0,
        )

    def test_lb_by_fallback_pool(self) -> None:
        self.assertEqual(
            CloudflareLoadBalancerFilterSet(
                {"fallback_pool_id": [self.orphan.pk]}, CloudflareLoadBalancer.objects.all()
            ).qs.count(),
            1,
        )

    def test_default_pool_by_lb(self) -> None:
        self.assertEqual(
            CloudflareLBDefaultPoolFilterSet(
                {"load_balancer_id": [self.lb.pk]}, CloudflareLBDefaultPool.objects.all()
            ).qs.count(),
            2,
        )

    def test_search_lb_by_zone_name(self) -> None:
        self.assertEqual(
            CloudflareLoadBalancerFilterSet({"q": "parkerplumbing"}, CloudflareLoadBalancer.objects.all()).qs.count(),
            1,
        )

    def test_search_monitor(self) -> None:
        qs = CloudflareMonitorFilterSet({"q": "mail-tcp"}, CloudflareMonitor.objects.all()).qs
        self.assertEqual(list(qs.values_list("name", flat=True)), ["mail-tcp-f"])

    def test_search_pool(self) -> None:
        qs = CloudflareLBPoolFilterSet({"q": "orphan"}, CloudflareLBPool.objects.all()).qs
        self.assertEqual(list(qs.values_list("name", flat=True)), ["orphan-f"])

    def test_search_origin_by_name_address_and_pool_name(self) -> None:
        origins = CloudflareLBOrigin.objects.all()
        self.assertEqual(CloudflareLBOriginFilterSet({"q": "omg-wan"}, origins).qs.count(), 1)
        self.assertEqual(CloudflareLBOriginFilterSet({"q": "198.18.0.100"}, origins).qs.count(), 1)
        self.assertEqual(CloudflareLBOriginFilterSet({"q": "house-origin-f"}, origins).qs.count(), 1)

    def test_search_default_pool_by_lb_and_pool_name(self) -> None:
        default_pools = CloudflareLBDefaultPool.objects.all()
        self.assertEqual(CloudflareLBDefaultPoolFilterSet({"q": "tolleytire"}, default_pools).qs.count(), 2)
        self.assertEqual(CloudflareLBDefaultPoolFilterSet({"q": "house-origin-f"}, default_pools).qs.count(), 1)
