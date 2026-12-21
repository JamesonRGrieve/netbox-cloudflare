# SPDX-License-Identifier: AGPL-3.0-or-later
"""Global search: NetBox's search box finds these records by name first, then by their other text."""

from __future__ import annotations

from netbox.search import SearchIndex

from .models import (
    CloudflareIngress,
    CloudflareLBOrigin,
    CloudflareLBPool,
    CloudflareLoadBalancer,
    CloudflareMonitor,
    CloudflareRecord,
    CloudflareTunnel,
    CloudflareWAFRule,
)


class CloudflareIngressIndex(SearchIndex):
    model = CloudflareIngress
    fields: tuple[tuple[str, int], ...] = (("hostname", 100), ("service", 300))
    display_attrs: tuple[str, ...] = ()


class CloudflareLBOriginIndex(SearchIndex):
    model = CloudflareLBOrigin
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("address", 150))
    display_attrs: tuple[str, ...] = ()


class CloudflareLBPoolIndex(SearchIndex):
    model = CloudflareLBPool
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class CloudflareLoadBalancerIndex(SearchIndex):
    model = CloudflareLoadBalancer
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class CloudflareMonitorIndex(SearchIndex):
    model = CloudflareMonitor
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("description", 500))
    display_attrs: tuple[str, ...] = ("description",)


class CloudflareRecordIndex(SearchIndex):
    model = CloudflareRecord
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("content", 150))
    display_attrs: tuple[str, ...] = ()


class CloudflareTunnelIndex(SearchIndex):
    model = CloudflareTunnel
    fields: tuple[tuple[str, int], ...] = (("name", 100), ("tunnel_id", 150), ("comment", 5000))
    display_attrs: tuple[str, ...] = ()


class CloudflareWAFRuleIndex(SearchIndex):
    model = CloudflareWAFRule
    fields: tuple[tuple[str, int], ...] = (("description", 100), ("expression", 300))
    display_attrs: tuple[str, ...] = ("description",)


indexes: tuple[type[SearchIndex], ...] = (
    CloudflareIngressIndex,
    CloudflareLBOriginIndex,
    CloudflareLBPoolIndex,
    CloudflareLoadBalancerIndex,
    CloudflareMonitorIndex,
    CloudflareRecordIndex,
    CloudflareTunnelIndex,
    CloudflareWAFRuleIndex,
)
