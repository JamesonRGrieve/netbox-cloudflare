# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any, ClassVar

import django_filters
from django.db.models import Q, QuerySet
from netbox.filtersets import NetBoxModelFilterSet
from netbox_dns.models import Zone
from netbox_pf.models import Alias

from .choices import (
    CloudflareLBSteeringChoices,
    CloudflareMinTLSChoices,
    CloudflareMonitorTypeChoices,
    CloudflareRecordTypeChoices,
    CloudflareSSLModeChoices,
    CloudflareWAFActionChoices,
    CloudflareWAFPhaseChoices,
)
from .models import (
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


# Explicit FK filters: django-filter does NOT derive `<fk>_id` from a bare FK in Meta.fields,
# so a bare `zone`/`tunnel` would be silently ignored. NetBox convention is `<fk>_id`.
class CloudflareTunnelFilterSet(NetBoxModelFilterSet):
    class Meta:
        model = CloudflareTunnel
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "account", "tunnel_id")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(name__icontains=value) | Q(account__icontains=value) | Q(tunnel_id__icontains=value))


class CloudflareIngressFilterSet(NetBoxModelFilterSet):
    tunnel_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="tunnel", queryset=CloudflareTunnel.objects.all(), label="Tunnel (ID)"
    )

    class Meta:
        model = CloudflareIngress
        fields: ClassVar[tuple[str, ...]] = ("id", "hostname", "path", "service", "order")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(hostname__icontains=value) | Q(service__icontains=value))


class CloudflareRecordFilterSet(NetBoxModelFilterSet):
    zone_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zone", queryset=Zone.objects.all(), label="Zone (ID)"
    )
    tunnel_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="tunnel", queryset=CloudflareTunnel.objects.all(), label="Tunnel (ID)"
    )
    type: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=CloudflareRecordTypeChoices)

    class Meta:
        model = CloudflareRecord
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "name",
            "content",
            "priority",
            "proxied",
            "ttl",
            "ddns_enabled",
            "ddns_source",
            "unmanaged",
        )

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(name__icontains=value) | Q(content__icontains=value) | Q(zone__name__icontains=value))


class CloudflareWAFRuleFilterSet(NetBoxModelFilterSet):
    zone_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zones", queryset=Zone.objects.all(), label="Zone (ID)"
    )
    ip_alias_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="ip_alias", queryset=Alias.objects.all(), label="IP alias (ID)"
    )
    phase: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(choices=CloudflareWAFPhaseChoices)
    action: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=CloudflareWAFActionChoices
    )

    class Meta:
        model = CloudflareWAFRule
        fields: ClassVar[tuple[str, ...]] = ("id", "description", "order", "enabled")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(
            Q(description__icontains=value) | Q(expression__icontains=value) | Q(zones__name__icontains=value)
        ).distinct()


class CloudflareZoneSettingsFilterSet(NetBoxModelFilterSet):
    zone_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zone", queryset=Zone.objects.all(), label="Zone (ID)"
    )

    ssl_mode: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=CloudflareSSLModeChoices, null_value=None
    )
    min_tls_version: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=CloudflareMinTLSChoices, null_value=None
    )

    class Meta:
        model = CloudflareZoneSettings
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "bot_fight_mode",
            "dnssec",
            "tls_1_3",
            "always_use_https",
            "email_obfuscation",
        )

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(zone__name__icontains=value)


class CloudflareMonitorFilterSet(NetBoxModelFilterSet):
    type: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=CloudflareMonitorTypeChoices
    )

    class Meta:
        model = CloudflareMonitor
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "account", "path", "probe_zone", "interval", "retries")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(
            Q(name__icontains=value) | Q(probe_zone__icontains=value) | Q(description__icontains=value)
        )


class CloudflareLBPoolFilterSet(NetBoxModelFilterSet):
    monitor_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="monitor", queryset=CloudflareMonitor.objects.all(), label="Monitor (ID)"
    )

    class Meta:
        model = CloudflareLBPool
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "account", "enabled", "minimum_origins")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(name__icontains=value) | Q(description__icontains=value))


class CloudflareLBOriginFilterSet(NetBoxModelFilterSet):
    pool_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="pool", queryset=CloudflareLBPool.objects.all(), label="Pool (ID)"
    )

    class Meta:
        model = CloudflareLBOrigin
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "address", "enabled")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(name__icontains=value) | Q(address__icontains=value) | Q(pool__name__icontains=value))


class CloudflareLoadBalancerFilterSet(NetBoxModelFilterSet):
    zone_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="zone", queryset=Zone.objects.all(), label="Zone (ID)"
    )
    fallback_pool_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="fallback_pool",
        queryset=CloudflareLBPool.objects.all(),
        label="Fallback pool (ID)",
    )
    # The default pools are reached through the ordered through-model, not a direct FK.
    pool_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="pool_assignments__pool",
        queryset=CloudflareLBPool.objects.all(),
        label="Default pool (ID)",
        distinct=True,
    )
    steering_policy: django_filters.MultipleChoiceFilter = django_filters.MultipleChoiceFilter(
        choices=CloudflareLBSteeringChoices
    )

    class Meta:
        model = CloudflareLoadBalancer
        fields: ClassVar[tuple[str, ...]] = ("id", "name", "proxied", "enabled")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(
            Q(name__icontains=value) | Q(zone__name__icontains=value) | Q(description__icontains=value)
        )


class CloudflareLBDefaultPoolFilterSet(NetBoxModelFilterSet):
    load_balancer_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="load_balancer",
        queryset=CloudflareLoadBalancer.objects.all(),
        label="Load balancer (ID)",
    )
    pool_id: django_filters.ModelMultipleChoiceFilter = django_filters.ModelMultipleChoiceFilter(
        field_name="pool", queryset=CloudflareLBPool.objects.all(), label="Pool (ID)"
    )

    class Meta:
        model = CloudflareLBDefaultPool
        fields: ClassVar[tuple[str, ...]] = ("id", "order")

    def search(self, queryset: QuerySet[Any], name: str, value: str) -> QuerySet[Any]:
        return queryset.filter(Q(load_balancer__name__icontains=value) | Q(pool__name__icontains=value))
