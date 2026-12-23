# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import Any

from django.db.models import Model
from django.urls import URLPattern, path
from netbox.views.generic import ObjectChangeLogView, ObjectJournalView

from . import models, views
from .bulk import bulk_for_lists


def _crud(
    slug: str,
    name: str,
    model: type[Model],
    view: Any,
    list_view: Any,
    edit_view: Any,
    delete_view: Any,
    bulk_delete_view: Any,
) -> list[URLPattern]:
    """Standard NetBox object URL set (list/add/bulk-delete/detail/edit/delete/changelog/journal)."""
    return [
        path(f"{slug}/", list_view.as_view(), name=f"{name}_list"),
        path(f"{slug}/add/", edit_view.as_view(), name=f"{name}_add"),
        path(f"{slug}/delete/", bulk_delete_view.as_view(), name=f"{name}_bulk_delete"),
        path(f"{slug}/<int:pk>/", view.as_view(), name=name),
        path(f"{slug}/<int:pk>/edit/", edit_view.as_view(), name=f"{name}_edit"),
        path(f"{slug}/<int:pk>/delete/", delete_view.as_view(), name=f"{name}_delete"),
        path(
            f"{slug}/<int:pk>/changelog/",
            ObjectChangeLogView.as_view(),
            name=f"{name}_changelog",
            kwargs={"model": model},
        ),
        path(
            f"{slug}/<int:pk>/journal/",
            ObjectJournalView.as_view(),
            name=f"{name}_journal",
            kwargs={"model": model},
        ),
    ]


urlpatterns: list[URLPattern] = [
    *_crud(
        "tunnels",
        "cloudflaretunnel",
        models.CloudflareTunnel,
        views.CloudflareTunnelView,
        views.CloudflareTunnelListView,
        views.CloudflareTunnelEditView,
        views.CloudflareTunnelDeleteView,
        views.CloudflareTunnelBulkDeleteView,
    ),
    *_crud(
        "ingress-rules",
        "cloudflareingress",
        models.CloudflareIngress,
        views.CloudflareIngressView,
        views.CloudflareIngressListView,
        views.CloudflareIngressEditView,
        views.CloudflareIngressDeleteView,
        views.CloudflareIngressBulkDeleteView,
    ),
    *_crud(
        "records",
        "cloudflarerecord",
        models.CloudflareRecord,
        views.CloudflareRecordView,
        views.CloudflareRecordListView,
        views.CloudflareRecordEditView,
        views.CloudflareRecordDeleteView,
        views.CloudflareRecordBulkDeleteView,
    ),
    *_crud(
        "waf-rules",
        "cloudflarewafrule",
        models.CloudflareWAFRule,
        views.CloudflareWAFRuleView,
        views.CloudflareWAFRuleListView,
        views.CloudflareWAFRuleEditView,
        views.CloudflareWAFRuleDeleteView,
        views.CloudflareWAFRuleBulkDeleteView,
    ),
    *_crud(
        "zone-settings",
        "cloudflarezonesettings",
        models.CloudflareZoneSettings,
        views.CloudflareZoneSettingsView,
        views.CloudflareZoneSettingsListView,
        views.CloudflareZoneSettingsEditView,
        views.CloudflareZoneSettingsDeleteView,
        views.CloudflareZoneSettingsBulkDeleteView,
    ),
    *_crud(
        "monitors",
        "cloudflaremonitor",
        models.CloudflareMonitor,
        views.CloudflareMonitorView,
        views.CloudflareMonitorListView,
        views.CloudflareMonitorEditView,
        views.CloudflareMonitorDeleteView,
        views.CloudflareMonitorBulkDeleteView,
    ),
    *_crud(
        "lb-pools",
        "cloudflarelbpool",
        models.CloudflareLBPool,
        views.CloudflareLBPoolView,
        views.CloudflareLBPoolListView,
        views.CloudflareLBPoolEditView,
        views.CloudflareLBPoolDeleteView,
        views.CloudflareLBPoolBulkDeleteView,
    ),
    *_crud(
        "lb-origins",
        "cloudflarelborigin",
        models.CloudflareLBOrigin,
        views.CloudflareLBOriginView,
        views.CloudflareLBOriginListView,
        views.CloudflareLBOriginEditView,
        views.CloudflareLBOriginDeleteView,
        views.CloudflareLBOriginBulkDeleteView,
    ),
    *_crud(
        "load-balancers",
        "cloudflareloadbalancer",
        models.CloudflareLoadBalancer,
        views.CloudflareLoadBalancerView,
        views.CloudflareLoadBalancerListView,
        views.CloudflareLoadBalancerEditView,
        views.CloudflareLoadBalancerDeleteView,
        views.CloudflareLoadBalancerBulkDeleteView,
    ),
    *_crud(
        "lb-default-pools",
        "cloudflarelbdefaultpool",
        models.CloudflareLBDefaultPool,
        views.CloudflareLBDefaultPoolView,
        views.CloudflareLBDefaultPoolListView,
        views.CloudflareLBDefaultPoolEditView,
        views.CloudflareLBDefaultPoolDeleteView,
        views.CloudflareLBDefaultPoolBulkDeleteView,
    ),
]
urlpatterns += bulk_for_lists(urlpatterns)
