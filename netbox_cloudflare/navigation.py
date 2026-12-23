# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

from .menuperms import guarded


def _item(name: str, label: str) -> PluginMenuItem:
    return PluginMenuItem(
        link=f"plugins:netbox_cloudflare:{name}_list",
        link_text=label,
        buttons=[PluginMenuButton(f"plugins:netbox_cloudflare:{name}_add", "Add", "mdi mdi-plus-thick")],
    )


menu: PluginMenu = PluginMenu(
    label="Cloudflare",
    groups=(
        (
            "DNS",
            (
                _item("cloudflarerecord", "Records"),
                _item("cloudflarewafrule", "WAF Rules"),
                _item("cloudflarezonesettings", "Zone Settings"),
            ),
        ),
        (
            "Tunnels",
            (
                _item("cloudflaretunnel", "Tunnels"),
                _item("cloudflareingress", "Ingress Rules"),
            ),
        ),
        (
            "Load Balancing",
            (
                _item("cloudflareloadbalancer", "Load Balancers"),
                _item("cloudflarelbdefaultpool", "Default Pools"),
                _item("cloudflarelbpool", "Pools"),
                _item("cloudflarelborigin", "Origins"),
                _item("cloudflaremonitor", "Monitors"),
            ),
        ),
    ),
    icon_class="mdi mdi-cloud",
)
menu = guarded(menu)
