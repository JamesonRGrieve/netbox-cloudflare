# SPDX-License-Identifier: AGPL-3.0-or-later

from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.api.viewsets import NetBoxModelViewSet

from .. import filtersets
from ..models import (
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
from .serializers import (
    CloudflareIngressSerializer,
    CloudflareLBDefaultPoolSerializer,
    CloudflareLBOriginSerializer,
    CloudflareLBPoolSerializer,
    CloudflareLoadBalancerSerializer,
    CloudflareMonitorSerializer,
    CloudflareRecordSerializer,
    CloudflareTunnelSerializer,
    CloudflareWAFRuleSerializer,
    CloudflareZoneSettingsSerializer,
)

if TYPE_CHECKING:
    from utilities.querysets import RestrictedQuerySet


class CloudflareTunnelViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareTunnel, CloudflareTunnel] = CloudflareTunnel.objects.prefetch_related("tags")
    serializer_class: type[CloudflareTunnelSerializer] = CloudflareTunnelSerializer
    filterset_class = filtersets.CloudflareTunnelFilterSet


class CloudflareIngressViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareIngress, CloudflareIngress] = CloudflareIngress.objects.prefetch_related(
        "tunnel", "tags"
    )
    serializer_class: type[CloudflareIngressSerializer] = CloudflareIngressSerializer
    filterset_class = filtersets.CloudflareIngressFilterSet


class CloudflareRecordViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareRecord, CloudflareRecord] = CloudflareRecord.objects.prefetch_related(
        "zone", "tunnel", "tags"
    )
    serializer_class: type[CloudflareRecordSerializer] = CloudflareRecordSerializer
    filterset_class = filtersets.CloudflareRecordFilterSet


class CloudflareWAFRuleViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareWAFRule, CloudflareWAFRule] = CloudflareWAFRule.objects.prefetch_related(
        "zones", "zone_assignments", "zone_assignments__zone", "ip_alias", "tags"
    )
    serializer_class: type[CloudflareWAFRuleSerializer] = CloudflareWAFRuleSerializer
    filterset_class = filtersets.CloudflareWAFRuleFilterSet


class CloudflareZoneSettingsViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareZoneSettings, CloudflareZoneSettings] = (
        CloudflareZoneSettings.objects.prefetch_related("zone", "tags")
    )
    serializer_class: type[CloudflareZoneSettingsSerializer] = CloudflareZoneSettingsSerializer
    filterset_class = filtersets.CloudflareZoneSettingsFilterSet


class CloudflareMonitorViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareMonitor, CloudflareMonitor] = CloudflareMonitor.objects.prefetch_related(
        "tags"
    )
    serializer_class: type[CloudflareMonitorSerializer] = CloudflareMonitorSerializer
    filterset_class = filtersets.CloudflareMonitorFilterSet


class CloudflareLBPoolViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareLBPool, CloudflareLBPool] = CloudflareLBPool.objects.prefetch_related(
        "monitor", "origins", "tags"
    )
    serializer_class: type[CloudflareLBPoolSerializer] = CloudflareLBPoolSerializer
    filterset_class = filtersets.CloudflareLBPoolFilterSet


class CloudflareLBOriginViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareLBOrigin, CloudflareLBOrigin] = CloudflareLBOrigin.objects.prefetch_related(
        "pool", "tags"
    )
    serializer_class: type[CloudflareLBOriginSerializer] = CloudflareLBOriginSerializer
    filterset_class = filtersets.CloudflareLBOriginFilterSet


class CloudflareLoadBalancerViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareLoadBalancer, CloudflareLoadBalancer] = (
        CloudflareLoadBalancer.objects.prefetch_related("zone", "fallback_pool", "pool_assignments", "tags")
    )
    serializer_class: type[CloudflareLoadBalancerSerializer] = CloudflareLoadBalancerSerializer
    filterset_class = filtersets.CloudflareLoadBalancerFilterSet


class CloudflareLBDefaultPoolViewSet(NetBoxModelViewSet):
    queryset: RestrictedQuerySet[CloudflareLBDefaultPool, CloudflareLBDefaultPool] = (
        CloudflareLBDefaultPool.objects.prefetch_related("load_balancer", "pool", "tags")
    )
    serializer_class: type[CloudflareLBDefaultPoolSerializer] = CloudflareLBDefaultPoolSerializer
    filterset_class = filtersets.CloudflareLBDefaultPoolFilterSet
