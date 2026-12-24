# SPDX-License-Identifier: AGPL-3.0-or-later

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING

import django_tables2 as tables
from netbox.tables import NetBoxTable, columns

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

if TYPE_CHECKING:
    from django.db.models import Model

# An empty list shows the table's dash, like a missing value.
NO_ITEMS = (None, "", list[str]())


class CloudflareTunnelTable(NetBoxTable):
    name: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflaretunnel_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareTunnel
        fields: Sequence[str] = (
            "pk",
            "id",
            "name",
            "account",
            "tunnel_id",
            "comment",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("name", "account", "tunnel_id", "comment")


class CloudflareIngressTable(NetBoxTable):
    tunnel: tables.Column = tables.Column(linkify=True)
    hostname: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflareingress_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareIngress
        fields: Sequence[str] = (
            "pk",
            "id",
            "tunnel",
            "hostname",
            "path",
            "service",
            "order",
            "origin_request",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("tunnel", "hostname", "path", "service", "order")


class CloudflareRecordTable(NetBoxTable):
    zone: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    type: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tunnel: tables.Column = tables.Column(linkify=True)
    proxied: columns.BooleanColumn = columns.BooleanColumn()
    ddns_enabled: columns.BooleanColumn = columns.BooleanColumn()
    unmanaged: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarerecord_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareRecord
        fields: Sequence[str] = (
            "pk",
            "id",
            "zone",
            "name",
            "type",
            "content",
            "priority",
            "proxied",
            "ttl",
            "ddns_enabled",
            "ddns_source",
            "tunnel",
            "unmanaged",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = (
            "zone",
            "name",
            "type",
            "content",
            "proxied",
            "ddns_enabled",
            "unmanaged",
            "tunnel",
        )


class CloudflareWAFRuleTable(NetBoxTable):
    zone_count: tables.Column = tables.Column(accessor="zones__count", verbose_name="Zones", orderable=False)
    phase: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    action: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarewafrule_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareWAFRule
        fields: Sequence[str] = (
            "pk",
            "id",
            "zone_count",
            "phase",
            "description",
            "expression",
            "action",
            "order",
            "enabled",
            "ratelimit_threshold",
            "ratelimit_period",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "zone", "phase", "description", "action", "order", "enabled")


class CloudflareZoneSettingsTable(NetBoxTable):
    zone: tables.Column = tables.Column(linkify=True)
    bot_fight_mode: columns.BooleanColumn = columns.BooleanColumn()
    ssl_mode: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    dnssec: columns.BooleanColumn = columns.BooleanColumn()
    min_tls_version: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tls_1_3: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    always_use_https: columns.BooleanColumn = columns.BooleanColumn()
    email_obfuscation: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarezonesettings_list")
    cipher_suites: columns.ArrayColumn = columns.ArrayColumn(empty_values=NO_ITEMS)

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareZoneSettings
        fields: Sequence[str] = (
            "pk",
            "id",
            "zone",
            "bot_fight_mode",
            "ssl_mode",
            "dnssec",
            "min_tls_version",
            "tls_1_3",
            "cipher_suites",
            "always_use_https",
            "hsts_max_age",
            "hsts_include_subdomains",
            "hsts_preload",
            "hsts_nosniff",
            "email_obfuscation",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "pk", "zone", "bot_fight_mode", "ssl_mode", "dnssec")


class CloudflareMonitorTable(NetBoxTable):
    name: tables.Column = tables.Column(linkify=True)
    type: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflaremonitor_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareMonitor
        fields: Sequence[str] = (
            "pk",
            "id",
            "name",
            "account",
            "type",
            "method",
            "path",
            "port",
            "expected_codes",
            "expected_body",
            "probe_zone",
            "interval",
            "timeout",
            "retries",
            "consecutive_up",
            "consecutive_down",
            "follow_redirects",
            "allow_insecure",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("name", "type", "path", "expected_codes", "interval", "retries")


class CloudflareLBPoolTable(NetBoxTable):
    name: tables.Column = tables.Column(linkify=True)
    monitor: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarelbpool_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareLBPool
        fields: Sequence[str] = (
            "pk",
            "id",
            "name",
            "account",
            "monitor",
            "enabled",
            "minimum_origins",
            "notification_email",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("name", "monitor", "enabled", "minimum_origins", "description")


class CloudflareLBOriginTable(NetBoxTable):
    pool: tables.Column = tables.Column(linkify=True)
    name: tables.Column = tables.Column(linkify=True)
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarelborigin_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareLBOrigin
        fields: Sequence[str] = (
            "pk",
            "id",
            "pool",
            "name",
            "address",
            "enabled",
            "weight",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("pool", "name", "address", "enabled", "weight")


class CloudflareLoadBalancerTable(NetBoxTable):
    name: tables.Column = tables.Column(linkify=True)
    zone: tables.Column = tables.Column(linkify=True)
    fallback_pool: tables.Column = tables.Column(linkify=True)
    steering_policy: columns.ChoiceFieldColumn = columns.ChoiceFieldColumn()
    proxied: columns.BooleanColumn = columns.BooleanColumn()
    enabled: columns.BooleanColumn = columns.BooleanColumn()
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflareloadbalancer_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareLoadBalancer
        fields: Sequence[str] = (
            "pk",
            "id",
            "zone",
            "name",
            "fallback_pool",
            "steering_policy",
            "session_affinity",
            "proxied",
            "enabled",
            "ttl",
            "description",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = (
            "name",
            "zone",
            "steering_policy",
            "fallback_pool",
            "proxied",
            "enabled",
        )


class CloudflareLBDefaultPoolTable(NetBoxTable):
    load_balancer: tables.Column = tables.Column(linkify=True)
    pool: tables.Column = tables.Column(linkify=True)
    tags: columns.TagColumn = columns.TagColumn(url_name="plugins:netbox_cloudflare:cloudflarelbdefaultpool_list")

    class Meta(NetBoxTable.Meta):
        model: type[Model] = CloudflareLBDefaultPool
        fields: Sequence[str] = (
            "pk",
            "id",
            "load_balancer",
            "pool",
            "order",
            "tags",
            "created",
            "last_updated",
        )
        default_columns: Sequence[str] = ("id", "load_balancer", "order", "pool")
