# SPDX-License-Identifier: AGPL-3.0-or-later
"""Choice sets for the Cloudflare intent models. Values match exactly what the
``cloudflare/cloudflare`` terraform provider applies (record ``type``, ruleset ``phase``,
rule ``action``) so the tofu module reads them back verbatim."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any, ClassVar

from utilities.choices import ChoiceSet


class CloudflareRecordTypeChoices(ChoiceSet):
    """DNS record type. Cloudflare proxies only A/AAAA/CNAME; the rest are DNS-only."""

    A = "A"
    AAAA = "AAAA"
    CNAME = "CNAME"
    TXT = "TXT"
    MX = "MX"
    SRV = "SRV"
    CAA = "CAA"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (A, "A", "blue"),
        (AAAA, "AAAA", "indigo"),
        (CNAME, "CNAME", "cyan"),
        (TXT, "TXT", "gray"),
        (MX, "MX", "orange"),
        (SRV, "SRV", "purple"),
        (CAA, "CAA", "green"),
    )


class CloudflareMinTLSChoices(ChoiceSet):
    """Zone minimum TLS version at the edge (the provider's zone ``min_tls_version`` setting)."""

    TLS_1_0 = "1.0"
    TLS_1_1 = "1.1"
    TLS_1_2 = "1.2"
    TLS_1_3 = "1.3"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (TLS_1_0, "TLS 1.0", "red"),
        (TLS_1_1, "TLS 1.1", "orange"),
        (TLS_1_2, "TLS 1.2", "green"),
        (TLS_1_3, "TLS 1.3", "blue"),
    )


class CloudflareOnOffChoices(ChoiceSet):
    """A Cloudflare zone setting that is \"on\" or \"off\" (e.g. ``tls_1_3``)."""

    ON = "on"
    OFF = "off"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = ((ON, "On", "green"), (OFF, "Off", "red"))


class CloudflareCipherChoices(ChoiceSet):
    """Cipher suites Cloudflare's edge accepts in a zone's ``ciphers`` setting (BoringSSL names). The
    first six are the AEAD suites (AES-GCM, ChaCha20-Poly1305); the rest are CBC or legacy."""

    CHOICES: ClassVar[Any] = [
        (c, c)
        for c in (
            "ECDHE-ECDSA-AES128-GCM-SHA256",
            "ECDHE-ECDSA-CHACHA20-POLY1305",
            "ECDHE-RSA-AES128-GCM-SHA256",
            "ECDHE-RSA-CHACHA20-POLY1305",
            "ECDHE-ECDSA-AES256-GCM-SHA384",
            "ECDHE-RSA-AES256-GCM-SHA384",
            "ECDHE-ECDSA-AES128-SHA256",
            "ECDHE-RSA-AES128-SHA256",
            "ECDHE-ECDSA-AES128-SHA",
            "ECDHE-RSA-AES128-SHA",
            "AES128-GCM-SHA256",
            "AES128-SHA256",
            "AES128-SHA",
            "ECDHE-ECDSA-AES256-SHA384",
            "ECDHE-RSA-AES256-SHA384",
            "ECDHE-RSA-AES256-SHA",
            "AES256-GCM-SHA384",
            "AES256-SHA256",
            "AES256-SHA",
            "DES-CBC3-SHA",
        )
    ]


class CloudflareSSLModeChoices(ChoiceSet):
    """Zone SSL/TLS encryption mode (edge -> origin), as the provider's zone `ssl` setting.

    ``strict`` needs the origin to present a valid certificate for the hostname; ``flexible``
    reaches the origin over plain http, which loops against an origin that redirects to https."""

    OFF = "off"
    FLEXIBLE = "flexible"
    FULL = "full"
    STRICT = "strict"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (OFF, "Off", "red"),
        (FLEXIBLE, "Flexible", "orange"),
        (FULL, "Full", "blue"),
        (STRICT, "Full (strict)", "green"),
    )


class CloudflareWAFPhaseChoices(ChoiceSet):
    """Cloudflare ruleset phase the rule deploys into."""

    CUSTOM = "http_request_firewall_custom"
    RATELIMIT = "http_ratelimit"
    MANAGED = "http_request_firewall_managed"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (CUSTOM, "Custom firewall (http_request_firewall_custom)", "blue"),
        (RATELIMIT, "Rate limit (http_ratelimit)", "orange"),
        (MANAGED, "Managed firewall (http_request_firewall_managed)", "purple"),
    )


class CloudflareWAFActionChoices(ChoiceSet):
    """Action a matched WAF rule takes."""

    BLOCK = "block"
    CHALLENGE = "challenge"
    JS_CHALLENGE = "js_challenge"
    MANAGED_CHALLENGE = "managed_challenge"
    SKIP = "skip"
    LOG = "log"
    ALLOW = "allow"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (BLOCK, "Block", "red"),
        (CHALLENGE, "Challenge", "orange"),
        (JS_CHALLENGE, "JS challenge", "yellow"),
        (MANAGED_CHALLENGE, "Managed challenge", "cyan"),
        (SKIP, "Skip", "gray"),
        (LOG, "Log", "blue"),
        (ALLOW, "Allow", "green"),
    )


class CloudflareMonitorTypeChoices(ChoiceSet):
    """Probe protocol a load-balancer health monitor speaks."""

    HTTP = "http"
    HTTPS = "https"
    TCP = "tcp"
    UDP_ICMP = "udp_icmp"
    ICMP_PING = "icmp_ping"
    SMTP = "smtp"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (HTTPS, "HTTPS", "green"),
        (HTTP, "HTTP", "blue"),
        (TCP, "TCP", "cyan"),
        (UDP_ICMP, "UDP-ICMP", "gray"),
        (ICMP_PING, "ICMP ping", "gray"),
        (SMTP, "SMTP", "orange"),
    )


class CloudflareMonitorMethodChoices(ChoiceSet):
    """HTTP method an http/https monitor probes with."""

    GET = "GET"
    HEAD = "HEAD"
    POST = "POST"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (GET, "GET", "blue"),
        (HEAD, "HEAD", "gray"),
        (POST, "POST", "orange"),
    )


class CloudflareLBSteeringChoices(ChoiceSet):
    """How a load balancer selects among its default pools.

    ``off`` is the failover policy: pools are tried in their configured order and the first
    healthy one serves. Everything else distributes traffic, which is not what an
    active-passive origin pair wants."""

    OFF = "off"
    GEO = "geo"
    RANDOM = "random"
    DYNAMIC_LATENCY = "dynamic_latency"
    PROXIMITY = "proximity"
    LEAST_OUTSTANDING_REQUESTS = "least_outstanding_requests"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (OFF, "Off (ordered failover)", "green"),
        (GEO, "Geo", "blue"),
        (RANDOM, "Random", "gray"),
        (DYNAMIC_LATENCY, "Dynamic latency", "cyan"),
        (PROXIMITY, "Proximity", "indigo"),
        (LEAST_OUTSTANDING_REQUESTS, "Least outstanding requests", "purple"),
    )


class CloudflareLBSessionAffinityChoices(ChoiceSet):
    """Session affinity (stickiness) mode."""

    NONE = "none"
    COOKIE = "cookie"
    IP_COOKIE = "ip_cookie"
    HEADER = "header"
    CHOICES: ClassVar[Sequence[tuple[str, str, str]]] = (
        (NONE, "None", "gray"),
        (COOKIE, "Cookie", "blue"),
        (IP_COOKIE, "IP + cookie", "cyan"),
        (HEADER, "Header", "purple"),
    )
