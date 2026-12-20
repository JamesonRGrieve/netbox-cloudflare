# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any, ClassVar

from netbox.api.serializers import NetBoxModelSerializer
from netbox_dns.api.serializers import ZoneSerializer
from netbox_pf.api.serializers import AliasSerializer
from rest_framework import serializers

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
    CloudflareWAFRuleZone,
    CloudflareZoneSettings,
)


class CloudflareTunnelSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflaretunnel-detail"
    )

    class Meta:
        model = CloudflareTunnel
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "name",
            "account",
            "tunnel_id",
            "comment",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "name", "account", "tunnel_id")


class CloudflareIngressSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflareingress-detail"
    )
    tunnel: CloudflareTunnelSerializer = CloudflareTunnelSerializer(nested=True)

    class Meta:
        model = CloudflareIngress
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "tunnel",
            "hostname",
            "path",
            "service",
            "order",
            "origin_request",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "tunnel", "hostname", "service", "order")


class CloudflareRecordSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarerecord-detail"
    )
    zone: ZoneSerializer = ZoneSerializer(nested=True)
    tunnel: CloudflareTunnelSerializer = CloudflareTunnelSerializer(nested=True, required=False, allow_null=True)

    class Meta:
        model = CloudflareRecord
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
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
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "zone", "name", "type")


def _zone_enabled_map(assignments: list[dict[str, Any]]) -> dict[Any, Any]:
    """Validated nested assignments -> {zone: enabled}, the shape set_zone_assignments takes."""
    return {a["zone"]: a.get("enabled") for a in assignments}


class CloudflareWAFRuleZoneSerializer(serializers.ModelSerializer):
    """One zone assignment nested in a WAF rule. A plain ModelSerializer: the rule FK is set by
    the parent on save, so NetBox's full_clean-on-validate would reject every assignment."""

    zone: ZoneSerializer = ZoneSerializer(nested=True)

    class Meta:
        model = CloudflareWAFRuleZone
        fields: ClassVar[tuple[str, ...]] = ("id", "zone", "enabled")


class CloudflareWAFRuleSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarewafrule-detail"
    )
    zones: ZoneSerializer = ZoneSerializer(nested=True, many=True, read_only=True)
    zone_assignments: CloudflareWAFRuleZoneSerializer = CloudflareWAFRuleZoneSerializer(many=True, required=False)
    ip_alias: AliasSerializer = AliasSerializer(nested=True, required=False, allow_null=True)

    def create(self, validated_data: dict[str, Any]) -> CloudflareWAFRule:
        assignments = validated_data.pop("zone_assignments", None)
        instance = super().create(validated_data)
        if assignments is not None:
            instance.set_zone_assignments(_zone_enabled_map(assignments))
        return instance

    def update(self, instance: CloudflareWAFRule, validated_data: dict[str, Any]) -> CloudflareWAFRule:
        assignments = validated_data.pop("zone_assignments", None)
        instance = super().update(instance, validated_data)
        if assignments is not None:
            instance.set_zone_assignments(_zone_enabled_map(assignments))
        return instance

    class Meta:
        model = CloudflareWAFRule
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "zones",
            "zone_assignments",
            "phase",
            "description",
            "expression",
            "action",
            "order",
            "enabled",
            "ratelimit_threshold",
            "ratelimit_period",
            "ip_alias",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "description", "phase", "action", "order")


class CloudflareZoneSettingsSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarezonesettings-detail"
    )
    zone: ZoneSerializer = ZoneSerializer(nested=True)

    class Meta:
        model = CloudflareZoneSettings
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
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
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("bot_fight_mode", "display", "id", "ssl_mode", "url", "zone")


class CloudflareMonitorSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflaremonitor-detail"
    )

    class Meta:
        model = CloudflareMonitor
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "name",
            "account",
            "type",
            "method",
            "path",
            "port",
            "expected_codes",
            "expected_body",
            "header",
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
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "name", "type")


class CloudflareLBPoolSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarelbpool-detail"
    )
    monitor: CloudflareMonitorSerializer = CloudflareMonitorSerializer(nested=True, required=False, allow_null=True)

    class Meta:
        model = CloudflareLBPool
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "name",
            "account",
            "monitor",
            "enabled",
            "minimum_origins",
            "notification_email",
            "description",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "name", "enabled")


class CloudflareLBOriginSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarelborigin-detail"
    )
    pool: CloudflareLBPoolSerializer = CloudflareLBPoolSerializer(nested=True)

    class Meta:
        model = CloudflareLBOrigin
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "pool",
            "name",
            "address",
            "enabled",
            "weight",
            "header",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "pool", "name", "address")


class CloudflareLoadBalancerSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflareloadbalancer-detail"
    )
    zone: ZoneSerializer = ZoneSerializer(nested=True)
    fallback_pool: CloudflareLBPoolSerializer = CloudflareLBPoolSerializer(nested=True, required=False, allow_null=True)

    class Meta:
        model = CloudflareLoadBalancer
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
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
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "zone", "name", "enabled")


class CloudflareLBDefaultPoolSerializer(NetBoxModelSerializer):
    url: Any = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_cloudflare-api:cloudflarelbdefaultpool-detail"
    )
    load_balancer: CloudflareLoadBalancerSerializer = CloudflareLoadBalancerSerializer(nested=True)
    pool: CloudflareLBPoolSerializer = CloudflareLBPoolSerializer(nested=True)

    class Meta:
        model = CloudflareLBDefaultPool
        fields: ClassVar[tuple[str, ...]] = (
            "id",
            "url",
            "display",
            "load_balancer",
            "pool",
            "order",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields: ClassVar[tuple[str, ...]] = ("id", "url", "display", "load_balancer", "pool", "order")
