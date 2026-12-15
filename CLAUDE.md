# netbox-cloudflare — Agent Operating Guide

Adapted from `../netbox-load-balancing-acl`'s `CLAUDE.md` (same engineering + test discipline),
re-targeted from load-balancer routing ACLs to **Cloudflare intent**.

`netbox-cloudflare` is an **AGPL-3.0** NetBox 4.6 Django plugin that is the native source of truth
for Cloudflare intent: **DNS records (incl. DDNS), cloudflared tunnels + ingress rulesets, and WAF
security rules**. It replaces the unstructured `config_context.apps` app-fabric and the global
`cloudflare` config-context that the tofu module `opentofu/net/cloud/cloudflare/` reads today,
turning each piece of Cloudflare intent into a real, choice-validated, REST/GraphQL-exposed row.

It **depends on `netbox_dns` and `netbox_pf`** (both declared via `required_plugins`):
`CloudflareRecord` and `CloudflareWAFRule` FK `netbox_dns`'s `Zone`, and `CloudflareWAFRule.ip_alias`
FKs `netbox_pf`'s `Alias` — the same named-list primitive the firewall uses — for its WAF IP list.

---

## Key Directives / Rules

### DO, ALWAYS:
- If functionality won't work without a parameter, make it a **required positional** parameter —
  never an optional one with an inline presence check.
- Any time you modify a source file, ensure its accompanying test under `netbox_cloudflare/tests/`
  contains **comprehensive tests for the change WITHOUT MOCKS**, so `manage.py test
  netbox_cloudflare` discovers them, and update any `.md` in the same directory that references the
  changed code.
- Write concise code (avoid obvious comments; use one-liners where possible).
- Critically analyze requirements and ask all necessary clarifying questions before implementing
  or refactoring.
- Phrase documentation for yourself (AI) and for autistic/ADHD humans: a clear architectural
  summary you could reconstruct the code from with 95% accuracy, with minimal snippets — **not**
  usage examples (the browsable REST/GraphQL schema is the usage reference).

### DO NOT, EVER, UNDER ANY CIRCUMSTANCE:
- Make assumptions, or answer with "is likely", "probably", or "might be".
- Use frame-local or thread-local state instead of passing data via parameters.
- Skip a failing test instead of fixing the root cause.
- Fix broken functionality while keeping the broken path as a fallback.
- Re-implement existing functionality in a second location to bypass the original.
- Use bandaid fixes instead of fixing the core functionality.
- **Mock the database, the ORM, the NetBox API test client, or any integration path.** Tests run
  against a **real test database** via NetBox's Django test framework — use real model instances
  (including real `netbox_dns` `Zone`/`NameServer` and `netbox_pf` `Alias`) and real API
  requests. Only pure utility functions may use mocks for isolation.

### Python / Django Guidelines:
- Import children of `datetime`: `from datetime import date` — **never** `import datetime` then
  `datetime.date`.
- Imports are package-relative inside `netbox_cloudflare` (`from .models import CloudflareRecord`),
  never `from netbox_cloudflare.models import ...`. Imports of upstream plugins/core use their real
  package paths (`from netbox_dns.models import Zone`, `from netbox_pf.models import Alias`).
- Models inherit `netbox.models.NetBoxModel` (custom fields, tags, journaling, change logging,
  GraphQL — for free).
- **SPDX header on every source file**: `# SPDX-License-Identifier: AGPL-3.0-or-later`.

### Documentation Guidelines:
- Markdown docs are concise: reconstruct-the-code-with-95%-accuracy architectural summaries with
  minimal snippets, not usage tutorials.

---

## Architecture (NetBox 4.6 plugin)

| File | Responsibility |
|------|----------------|
| `__init__.py` | `PluginConfig` — name `netbox_cloudflare`, `base_url='cloudflare'`, `required_plugins=["netbox_dns", "netbox_pf"]`, min/max NetBox version |
| `choices.py` | `CloudflareRecordTypeChoices` (A/AAAA/CNAME/TXT/MX/SRV/CAA; CAA content is `<flags> <tag> "<value>"`), `CloudflareWAFPhaseChoices`, `CloudflareWAFActionChoices` — values match the `cloudflare/cloudflare` provider |
| `models.py` | The four models (see §Models) |
| `migrations/` | hand-authored (NetBox disables `makemigrations` in prod); verify with `makemigrations --check --dry-run` on an ephemeral NetBox |
| `api/serializers.py`, `api/views.py`, `api/urls.py` | REST API (`NetBoxModelViewSet`) — endpoints `tunnels`, `ingress-rules`, `records`, `waf-rules`, `zone-settings` under `/api/plugins/cloudflare/` |
| `filtersets.py` | `NetBoxModelFilterSet`: explicit `zone_id` / `tunnel_id` / `ip_alias_id` FK filters + `type`/`phase`/`action`/`proxied`/`ddns_enabled` choice/bool filters |
| `tables.py`, `forms.py`, `navigation.py`, `views.py`, `urls.py` | UI layer |
| `graphql/` | GraphQL types (none shipped yet — `NetBoxModel` still exposes auto GraphQL) |

### Models — the Cloudflare-intent SoT
- **CloudflareTunnel** (`NetBoxModel`): `name` (unique), `account`, `tunnel_id` (blank), `comment`.
  The cloudflared daemon's tunnel.
- **CloudflareIngress**: FK `CloudflareTunnel` (CASCADE, `ingress_rules`), `hostname` (blank for
  catch-all), `path` (blank), `service`, `order`, `origin_request` (JSON). `UniqueConstraint(tunnel,
  order)`. The ordered cloudflared ingress list; last entry is the `http_status:404` catch-all.
- **CloudflareRecord**: FK `netbox_dns.Zone` (PROTECT, `cloudflare_records`), `name`, `type`,
  `content` (blank, up to 2048 chars: Cloudflare's limit, fits a DKIM TXT), `proxied`, `ttl`, `ddns_enabled`, `ddns_source` (blank), `tunnel`
  (SET_NULL, null). `clean()` enforces **exactly one** of static `content` / `tunnel` / `ddns`
  drives the target, and that DDNS records carry a `ddns_source`. `UniqueConstraint(zone, name,
  type, content)`.
- **CloudflareWAFRule**: FK `netbox_dns.Zone` (CASCADE, `waf_rules`), `phase`, `description`,
  `expression` (text), `action`, `order`, `enabled`, `ratelimit_threshold`/`ratelimit_period`
  (null), FK `netbox_pf.Alias` (`ip_alias`, PROTECT, null — the named IP list, the same primitive
  the firewall uses, referenced as `$<alias name>` in the expression). `UniqueConstraint(zone,
  order)`.
- **CloudflareZoneSettings**: OneToOne `netbox_dns.Zone` (CASCADE, `cloudflare_settings`),
  `bot_fight_mode` (default True), `ssl_mode` (null = keep live), `dnssec` (default False). One row of
  zone-wide toggles per zone. Edge TLS and header posture (migration 0013), every field empty = keep
  live: `min_tls_version` (1.0–1.3), `tls_1_3` (on/off), `cipher_suites` (ArrayField of BoringSSL
  names; empty list = keep live), `always_use_https`, `email_obfuscation` (nullable booleans),
  `hsts_max_age` (null = HSTS unmanaged, 0 = off) with `hsts_include_subdomains`, `hsts_preload`,
  `hsts_nosniff`.

`zone` is PROTECT on records (a referenced zone can't be deleted out from under a record) and
CASCADE on WAF rules (drop the zone, its rules go); `tunnel` CASCADEs ingress and SET_NULLs records;
`ip_alias` is PROTECT (a referenced alias can't be deleted out from under a rule).
The migration depends on netbox_dns's **latest** migration
(`0030_dnsseckeytemplate_comments_dnsseckeytemplate_owner_and_more`) and netbox_pf's **latest**
migration (`0003_gateways`, the `Alias` table) plus `extras 0001_initial`, so every referenced
table exists before the CreateModels run.

### How this maps back to the tofu cloudflare module
The tofu module (`opentofu/net/cloud/cloudflare/`) consumes this plugin's REST API instead of the
old config-context reads:
- **DNS** — `CloudflareRecord` rows feed `cloudflare_record`. A row with `tunnel` set becomes the
  proxied CNAME to `<tunnel_id>.cfargotunnel.com` (was the `apps.<x>.tunnel` branch in `netbox.tf`).
  A row with `ddns_enabled` becomes a `cloudflare_record` in the `dns_ddns` pool whose `content` is
  `ignore_changes`d (the DDNS updater owns it; `ddns_source` tells the updater where the live WAN IP
  is) — replacing `app_fabric.ddns`. A static-`content` row is a plain managed record.
- **Tunnels/ingress** — `CloudflareTunnel` + ordered `CloudflareIngress` rows feed
  `cloudflare_zero_trust_tunnel_cloudflared_config` (hostname→service ingress list with the
  `http_status:404` catch-all last) — replacing the `_tunnel_ingress` derivation in `tunnels.tf`.
- **WAF** — `CloudflareWAFRule` rows feed `cloudflare_ruleset` (per-zone, per-`phase`) with
  `expression`/`action`/`enabled`; `ratelimit_*` drive `http_ratelimit` rules; `ip_alias` (a
  `netbox_pf.Alias`) sources the account-level `cloudflare_list` the expression references via
  `$<alias name>` — replacing the `security.custom_rules` / `exemption_ips` config-context keys in
  `cloudflare.tf`.
- **Zone toggles** — `CloudflareZoneSettings.bot_fight_mode` feeds `cloudflare_bot_management`
  (`fight_mode`) per zone; `dnssec` feeds `cloudflare_zone_dnssec` (the zone's DS record is an output for
  the registrar); `ssl_mode` and the edge fields feed `cloudflare_zone_settings_override` (`ssl`,
  `min_tls_version`, `tls_1_3`, `ciphers`, `always_use_https`, `email_obfuscation`, and a
  `security_header` block when `hsts_max_age` is set). On an account adopted DNS-only the module
  manages only zones whose row sets an edge field, and only those fields. Every active pipeline-owned zone carries a row; the module fails the plan
  on a missing one rather than leave the zone's live setting unmanaged.

---

## Testing (NO MOCKS — real DB, NetBox test framework)

- Tests live in `netbox_cloudflare/tests/` (inside the package, so `manage.py test
  netbox_cloudflare` discovers them and they ship with the plugin), one module per source module
  (`test_models.py`, `test_api.py`, `test_filtersets.py`) plus `factories.py`.
- Build real upstream objects via `factories.make_zone()` / `make_alias()`: a `Zone` needs a
  `NameServer` for its `soa_mname` and an `soa_rname` — its `view`, TTL and numeric SOA fields
  auto-fill from netbox_dns plugin defaults in `Zone.clean_fields` (run by `Zone.save()`). An
  `Alias` needs a unique `name` and a `type` (`AliasTypeChoices`); `content` holds its members.
- Use NetBox's base classes from `utilities.testing`: `APIViewTestCases.APIViewTestCase` (composed
  CRUD mixins).
- **Test isolation**: Django wraps each test in a transaction against a per-run test database with
  automatic teardown.
- **Never skip a failing test** — fix the root cause; repair deficiencies starting with the
  lowest-hanging fruit.
- **Run**: `python /opt/netbox/app/netbox/manage.py test netbox_cloudflare --keepdb -v2`
  (or `pytest` with `pytest-django` + `DJANGO_SETTINGS_MODULE=netbox.settings`).
- **Coverage bar**: every model, serializer, filterset, and view has tests — including each
  uniqueness constraint, the `CloudflareRecord.clean()` one-driver rule, the `ip_alias` FK, and
  the FK delete behaviors (zone PROTECT on records, zone CASCADE on WAF rules, tunnel CASCADE on
  ingress, tunnel SET_NULL on records, alias PROTECT on WAF rules).

---

## Licensing
- **AGPL-3.0-or-later**, SPDX header in every file (SOP → *Code Quality and Testing*).

## Gate and ratchets

Never run lint, type checks or tests on the desktop. The gate runs on a build runner under a Chief of Staff GO, on an
ephemeral NetBox at prod's release with every SI 186 plugin loaded (SOP *Testing a NetBox Plugin on a Build Runner*),
in two tiers; the slow tier runs only once the fast tier is green at that SHA.

- **Fast:** `tools/test_ratchet.py`, `ruff format --check` (zero diff, hard), then the measured metrics: `ruff check`,
  `basedpyright --strict` (app and tests counted apart), `--verifytypes` (needs `netbox_cloudflare/py.typed`), `vulture
  --min-confidence 80` and `tools/ratchet.py scan`; then `tools/ratchet.py check fast`.
- **Slow:** `makemigrations netbox_cloudflare --check --dry-run`, the suite under coverage (`[tool.coverage]` in
  `pyproject.toml`), then `tools/ratchet.py check slow` and `final`.

`.ratchet-baseline.json` holds every metric; a metric may improve and never regress. The gate never writes the
baseline: a seed or an improvement fails the run with the whole baseline printed between `RATCHET_BASELINE_BEGIN` and
`RATCHET_BASELINE_END`, and that block is committed as the new baseline. `tools/ratchet.py` and `tools/test_ratchet.py`
are byte-identical copies of netbox-host's reference (checked by md5); change them there first.
