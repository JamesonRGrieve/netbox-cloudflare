# SPDX-License-Identifier: AGPL-3.0-or-later

from __future__ import annotations

from typing import ClassVar

from django import forms
from netbox.forms import NetBoxModelFilterSetForm, NetBoxModelForm
from netbox_dns.models import Zone
from netbox_pf.models import Alias
from utilities.forms.fields import (
    DynamicModelChoiceField,
    DynamicModelMultipleChoiceField,
    TagFilterField,
)
from utilities.forms.rendering import FieldSet

from .choices import (
    CloudflareCipherChoices,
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


class CloudflareTunnelForm(NetBoxModelForm):
    fieldsets: tuple[FieldSet, ...] = (FieldSet("name", "account", "tunnel_id", "comment", name="Tunnel"),)

    class Meta:
        model = CloudflareTunnel
        fields: ClassVar[tuple[str, ...]] = ("name", "account", "tunnel_id", "comment", "tags")


class CloudflareTunnelFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareTunnel
    account: forms.CharField = forms.CharField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareTunnel)


class CloudflareIngressForm(NetBoxModelForm):
    tunnel: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareTunnel.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("tunnel", "order", name="Tunnel"),
        FieldSet("hostname", "path", "service", "origin_request", name="Match"),
    )

    class Meta:
        model = CloudflareIngress
        fields: ClassVar[tuple[str, ...]] = ("tunnel", "hostname", "path", "service", "order", "origin_request", "tags")


class CloudflareIngressFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareIngress
    tunnel_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareTunnel.objects.all(), required=False, label="Tunnel"
    )
    tag: TagFilterField = TagFilterField(CloudflareIngress)


class CloudflareRecordForm(NetBoxModelForm):
    zone: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Zone.objects.all())
    tunnel: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareTunnel.objects.all(), required=False)

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("zone", "name", "type", name="Record"),
        FieldSet("content", "priority", "tunnel", name="Static / Tunnel target"),
        FieldSet("ddns_enabled", "ddns_source", name="DDNS"),
        FieldSet("proxied", "ttl", name="Edge"),
        FieldSet("unmanaged", name="Management"),
    )

    class Meta:
        model = CloudflareRecord
        fields: ClassVar[tuple[str, ...]] = (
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
        )


class CloudflareRecordFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareRecord
    zone_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False, label="Zone"
    )
    tunnel_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareTunnel.objects.all(), required=False, label="Tunnel"
    )
    type: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=CloudflareRecordTypeChoices, required=False)
    proxied: forms.NullBooleanField = forms.NullBooleanField(required=False)
    ddns_enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    unmanaged: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareRecord)


class CloudflareWAFRuleForm(NetBoxModelForm):
    zones: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False
    )
    ip_alias: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Alias.objects.all(), required=False)

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("zones", "phase", "order", "enabled", name="Rule"),
        FieldSet("description", "expression", "action", name="Match"),
        FieldSet("ratelimit_threshold", "ratelimit_period", name="Rate limit"),
        FieldSet("ip_alias", name="IP list"),
    )

    class Meta:
        model = CloudflareWAFRule
        fields: ClassVar[tuple[str, ...]] = (
            "zones",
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
        )


class CloudflareWAFRuleFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareWAFRule
    zone_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False, label="Zone"
    )
    ip_alias_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Alias.objects.all(), required=False, label="IP alias"
    )
    phase: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=CloudflareWAFPhaseChoices, required=False)
    action: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=CloudflareWAFActionChoices, required=False)
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareWAFRule)


class CloudflareZoneSettingsForm(NetBoxModelForm):
    zone: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Zone.objects.all())

    cipher_suites: forms.MultipleChoiceField = forms.MultipleChoiceField(
        choices=CloudflareCipherChoices, required=False
    )

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("zone", "bot_fight_mode", "ssl_mode", "dnssec", name="Zone Settings"),
        FieldSet("min_tls_version", "tls_1_3", "cipher_suites", "always_use_https", name="Edge TLS"),
        FieldSet(
            "hsts_max_age",
            "hsts_include_subdomains",
            "hsts_preload",
            "hsts_nosniff",
            "email_obfuscation",
            name="Edge headers",
        ),
    )

    class Meta:
        model = CloudflareZoneSettings
        fields: ClassVar[tuple[str, ...]] = (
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
        )


class CloudflareZoneSettingsFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareZoneSettings
    zone_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False, label="Zone"
    )
    bot_fight_mode: forms.NullBooleanField = forms.NullBooleanField(required=False)
    ssl_mode: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=CloudflareSSLModeChoices, required=False)
    dnssec: forms.NullBooleanField = forms.NullBooleanField(required=False)
    min_tls_version: forms.MultipleChoiceField = forms.MultipleChoiceField(
        choices=CloudflareMinTLSChoices, required=False
    )
    email_obfuscation: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareZoneSettings)


class CloudflareMonitorForm(NetBoxModelForm):
    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("name", "account", "type", "description", name="Monitor"),
        FieldSet(
            "method",
            "path",
            "port",
            "expected_codes",
            "expected_body",
            "header",
            "probe_zone",
            name="Probe",
        ),
        FieldSet(
            "interval",
            "timeout",
            "retries",
            "consecutive_up",
            "consecutive_down",
            name="Timing",
        ),
        FieldSet("follow_redirects", "allow_insecure", name="TLS / redirects"),
    )

    class Meta:
        model = CloudflareMonitor
        fields: ClassVar[tuple[str, ...]] = (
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
        )


class CloudflareMonitorFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareMonitor
    account: forms.CharField = forms.CharField(required=False)
    type: forms.MultipleChoiceField = forms.MultipleChoiceField(choices=CloudflareMonitorTypeChoices, required=False)
    tag: TagFilterField = TagFilterField(CloudflareMonitor)


class CloudflareLBPoolForm(NetBoxModelForm):
    monitor: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareMonitor.objects.all(), required=False)

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("name", "account", "description", name="Pool"),
        FieldSet("monitor", "enabled", "minimum_origins", "notification_email", name="Health"),
    )

    class Meta:
        model = CloudflareLBPool
        fields: ClassVar[tuple[str, ...]] = (
            "name",
            "account",
            "monitor",
            "enabled",
            "minimum_origins",
            "notification_email",
            "description",
            "tags",
        )


class CloudflareLBPoolFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareLBPool
    monitor_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareMonitor.objects.all(), required=False, label="Monitor"
    )
    account: forms.CharField = forms.CharField(required=False)
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareLBPool)


class CloudflareLBOriginForm(NetBoxModelForm):
    pool: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareLBPool.objects.all())

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("pool", "name", "address", name="Origin"),
        FieldSet("enabled", "weight", "header", name="Behaviour"),
    )

    class Meta:
        model = CloudflareLBOrigin
        fields: ClassVar[tuple[str, ...]] = ("pool", "name", "address", "enabled", "weight", "header", "tags")


class CloudflareLBOriginFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareLBOrigin
    pool_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareLBPool.objects.all(), required=False, label="Pool"
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareLBOrigin)


class CloudflareLoadBalancerForm(NetBoxModelForm):
    zone: DynamicModelChoiceField = DynamicModelChoiceField(queryset=Zone.objects.all())
    fallback_pool: DynamicModelChoiceField = DynamicModelChoiceField(
        queryset=CloudflareLBPool.objects.all(), required=False
    )

    fieldsets: tuple[FieldSet, ...] = (
        FieldSet("zone", "name", "description", name="Load balancer"),
        FieldSet("steering_policy", "session_affinity", "fallback_pool", name="Steering"),
        FieldSet("proxied", "enabled", "ttl", name="Edge"),
    )

    class Meta:
        model = CloudflareLoadBalancer
        fields: ClassVar[tuple[str, ...]] = (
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
        )


class CloudflareLoadBalancerFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareLoadBalancer
    zone_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=Zone.objects.all(), required=False, label="Zone"
    )
    pool_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareLBPool.objects.all(), required=False, label="Default pool"
    )
    steering_policy: forms.MultipleChoiceField = forms.MultipleChoiceField(
        choices=CloudflareLBSteeringChoices, required=False
    )
    enabled: forms.NullBooleanField = forms.NullBooleanField(required=False)
    tag: TagFilterField = TagFilterField(CloudflareLoadBalancer)


class CloudflareLBDefaultPoolForm(NetBoxModelForm):
    load_balancer: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareLoadBalancer.objects.all())
    pool: DynamicModelChoiceField = DynamicModelChoiceField(queryset=CloudflareLBPool.objects.all())

    fieldsets: tuple[FieldSet, ...] = (FieldSet("load_balancer", "pool", "order", name="Failover priority"),)

    class Meta:
        model = CloudflareLBDefaultPool
        fields: ClassVar[tuple[str, ...]] = ("load_balancer", "pool", "order", "tags")


class CloudflareLBDefaultPoolFilterForm(NetBoxModelFilterSetForm):
    model = CloudflareLBDefaultPool
    load_balancer_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareLoadBalancer.objects.all(), required=False, label="Load balancer"
    )
    pool_id: DynamicModelMultipleChoiceField = DynamicModelMultipleChoiceField(
        queryset=CloudflareLBPool.objects.all(), required=False, label="Pool"
    )
    tag: TagFilterField = TagFilterField(CloudflareLBDefaultPool)
