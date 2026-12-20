# SPDX-License-Identifier: AGPL-3.0-or-later
from __future__ import annotations

from typing import TYPE_CHECKING

from netbox.views import generic

from . import filtersets, forms, models, tables
from .detail import GenericDetailView

if TYPE_CHECKING:
    from utilities.querysets import RestrictedQuerySet


class CloudflareTunnelView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareTunnel, models.CloudflareTunnel] = (
        models.CloudflareTunnel.objects.all()
    )


class CloudflareTunnelListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareTunnel, models.CloudflareTunnel] = (
        models.CloudflareTunnel.objects.all()
    )
    table = tables.CloudflareTunnelTable
    filterset = filtersets.CloudflareTunnelFilterSet
    filterset_form = forms.CloudflareTunnelFilterForm


class CloudflareTunnelEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareTunnel, models.CloudflareTunnel] = (
        models.CloudflareTunnel.objects.all()
    )
    form = forms.CloudflareTunnelForm


class CloudflareTunnelDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareTunnel, models.CloudflareTunnel] = (
        models.CloudflareTunnel.objects.all()
    )


class CloudflareTunnelBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareTunnel, models.CloudflareTunnel] = (
        models.CloudflareTunnel.objects.all()
    )
    table = tables.CloudflareTunnelTable


class CloudflareIngressView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareIngress, models.CloudflareIngress] = (
        models.CloudflareIngress.objects.all()
    )


class CloudflareIngressListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareIngress, models.CloudflareIngress] = (
        models.CloudflareIngress.objects.all()
    )
    table = tables.CloudflareIngressTable
    filterset = filtersets.CloudflareIngressFilterSet
    filterset_form = forms.CloudflareIngressFilterForm


class CloudflareIngressEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareIngress, models.CloudflareIngress] = (
        models.CloudflareIngress.objects.all()
    )
    form = forms.CloudflareIngressForm


class CloudflareIngressDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareIngress, models.CloudflareIngress] = (
        models.CloudflareIngress.objects.all()
    )


class CloudflareIngressBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareIngress, models.CloudflareIngress] = (
        models.CloudflareIngress.objects.all()
    )
    table = tables.CloudflareIngressTable


class CloudflareRecordView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareRecord, models.CloudflareRecord] = (
        models.CloudflareRecord.objects.all()
    )


class CloudflareRecordListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareRecord, models.CloudflareRecord] = (
        models.CloudflareRecord.objects.all()
    )
    table = tables.CloudflareRecordTable
    filterset = filtersets.CloudflareRecordFilterSet
    filterset_form = forms.CloudflareRecordFilterForm


class CloudflareRecordEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareRecord, models.CloudflareRecord] = (
        models.CloudflareRecord.objects.all()
    )
    form = forms.CloudflareRecordForm


class CloudflareRecordDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareRecord, models.CloudflareRecord] = (
        models.CloudflareRecord.objects.all()
    )


class CloudflareRecordBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareRecord, models.CloudflareRecord] = (
        models.CloudflareRecord.objects.all()
    )
    table = tables.CloudflareRecordTable


class CloudflareWAFRuleView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareWAFRule, models.CloudflareWAFRule] = (
        models.CloudflareWAFRule.objects.all()
    )


class CloudflareWAFRuleListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareWAFRule, models.CloudflareWAFRule] = (
        models.CloudflareWAFRule.objects.all()
    )
    table = tables.CloudflareWAFRuleTable
    filterset = filtersets.CloudflareWAFRuleFilterSet
    filterset_form = forms.CloudflareWAFRuleFilterForm


class CloudflareWAFRuleEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareWAFRule, models.CloudflareWAFRule] = (
        models.CloudflareWAFRule.objects.all()
    )
    form = forms.CloudflareWAFRuleForm


class CloudflareWAFRuleDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareWAFRule, models.CloudflareWAFRule] = (
        models.CloudflareWAFRule.objects.all()
    )


class CloudflareWAFRuleBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareWAFRule, models.CloudflareWAFRule] = (
        models.CloudflareWAFRule.objects.all()
    )
    table = tables.CloudflareWAFRuleTable


class CloudflareZoneSettingsView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareZoneSettings, models.CloudflareZoneSettings] = (
        models.CloudflareZoneSettings.objects.all()
    )


class CloudflareZoneSettingsListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareZoneSettings, models.CloudflareZoneSettings] = (
        models.CloudflareZoneSettings.objects.all()
    )
    table = tables.CloudflareZoneSettingsTable
    filterset = filtersets.CloudflareZoneSettingsFilterSet
    filterset_form = forms.CloudflareZoneSettingsFilterForm


class CloudflareZoneSettingsEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareZoneSettings, models.CloudflareZoneSettings] = (
        models.CloudflareZoneSettings.objects.all()
    )
    form = forms.CloudflareZoneSettingsForm


class CloudflareZoneSettingsDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareZoneSettings, models.CloudflareZoneSettings] = (
        models.CloudflareZoneSettings.objects.all()
    )


class CloudflareZoneSettingsBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareZoneSettings, models.CloudflareZoneSettings] = (
        models.CloudflareZoneSettings.objects.all()
    )
    table = tables.CloudflareZoneSettingsTable


class CloudflareMonitorView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareMonitor, models.CloudflareMonitor] = (
        models.CloudflareMonitor.objects.all()
    )


class CloudflareMonitorListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareMonitor, models.CloudflareMonitor] = (
        models.CloudflareMonitor.objects.all()
    )
    table = tables.CloudflareMonitorTable
    filterset = filtersets.CloudflareMonitorFilterSet
    filterset_form = forms.CloudflareMonitorFilterForm


class CloudflareMonitorEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareMonitor, models.CloudflareMonitor] = (
        models.CloudflareMonitor.objects.all()
    )
    form = forms.CloudflareMonitorForm


class CloudflareMonitorDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareMonitor, models.CloudflareMonitor] = (
        models.CloudflareMonitor.objects.all()
    )


class CloudflareMonitorBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareMonitor, models.CloudflareMonitor] = (
        models.CloudflareMonitor.objects.all()
    )
    table = tables.CloudflareMonitorTable


class CloudflareLBPoolView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareLBPool, models.CloudflareLBPool] = (
        models.CloudflareLBPool.objects.all()
    )


class CloudflareLBPoolListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareLBPool, models.CloudflareLBPool] = (
        models.CloudflareLBPool.objects.all()
    )
    table = tables.CloudflareLBPoolTable
    filterset = filtersets.CloudflareLBPoolFilterSet
    filterset_form = forms.CloudflareLBPoolFilterForm


class CloudflareLBPoolEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareLBPool, models.CloudflareLBPool] = (
        models.CloudflareLBPool.objects.all()
    )
    form = forms.CloudflareLBPoolForm


class CloudflareLBPoolDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBPool, models.CloudflareLBPool] = (
        models.CloudflareLBPool.objects.all()
    )


class CloudflareLBPoolBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBPool, models.CloudflareLBPool] = (
        models.CloudflareLBPool.objects.all()
    )
    table = tables.CloudflareLBPoolTable


class CloudflareLBOriginView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareLBOrigin, models.CloudflareLBOrigin] = (
        models.CloudflareLBOrigin.objects.all()
    )


class CloudflareLBOriginListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareLBOrigin, models.CloudflareLBOrigin] = (
        models.CloudflareLBOrigin.objects.all()
    )
    table = tables.CloudflareLBOriginTable
    filterset = filtersets.CloudflareLBOriginFilterSet
    filterset_form = forms.CloudflareLBOriginFilterForm


class CloudflareLBOriginEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareLBOrigin, models.CloudflareLBOrigin] = (
        models.CloudflareLBOrigin.objects.all()
    )
    form = forms.CloudflareLBOriginForm


class CloudflareLBOriginDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBOrigin, models.CloudflareLBOrigin] = (
        models.CloudflareLBOrigin.objects.all()
    )


class CloudflareLBOriginBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBOrigin, models.CloudflareLBOrigin] = (
        models.CloudflareLBOrigin.objects.all()
    )
    table = tables.CloudflareLBOriginTable


class CloudflareLoadBalancerView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareLoadBalancer, models.CloudflareLoadBalancer] = (
        models.CloudflareLoadBalancer.objects.all()
    )


class CloudflareLoadBalancerListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareLoadBalancer, models.CloudflareLoadBalancer] = (
        models.CloudflareLoadBalancer.objects.all()
    )
    table = tables.CloudflareLoadBalancerTable
    filterset = filtersets.CloudflareLoadBalancerFilterSet
    filterset_form = forms.CloudflareLoadBalancerFilterForm


class CloudflareLoadBalancerEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareLoadBalancer, models.CloudflareLoadBalancer] = (
        models.CloudflareLoadBalancer.objects.all()
    )
    form = forms.CloudflareLoadBalancerForm


class CloudflareLoadBalancerDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLoadBalancer, models.CloudflareLoadBalancer] = (
        models.CloudflareLoadBalancer.objects.all()
    )


class CloudflareLoadBalancerBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLoadBalancer, models.CloudflareLoadBalancer] = (
        models.CloudflareLoadBalancer.objects.all()
    )
    table = tables.CloudflareLoadBalancerTable


class CloudflareLBDefaultPoolView(GenericDetailView):
    queryset: RestrictedQuerySet[models.CloudflareLBDefaultPool, models.CloudflareLBDefaultPool] = (
        models.CloudflareLBDefaultPool.objects.all()
    )


class CloudflareLBDefaultPoolListView(generic.ObjectListView):
    queryset: RestrictedQuerySet[models.CloudflareLBDefaultPool, models.CloudflareLBDefaultPool] = (
        models.CloudflareLBDefaultPool.objects.all()
    )
    table = tables.CloudflareLBDefaultPoolTable
    filterset = filtersets.CloudflareLBDefaultPoolFilterSet
    filterset_form = forms.CloudflareLBDefaultPoolFilterForm


class CloudflareLBDefaultPoolEditView(generic.ObjectEditView):
    queryset: RestrictedQuerySet[models.CloudflareLBDefaultPool, models.CloudflareLBDefaultPool] = (
        models.CloudflareLBDefaultPool.objects.all()
    )
    form = forms.CloudflareLBDefaultPoolForm


class CloudflareLBDefaultPoolDeleteView(generic.ObjectDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBDefaultPool, models.CloudflareLBDefaultPool] = (
        models.CloudflareLBDefaultPool.objects.all()
    )


class CloudflareLBDefaultPoolBulkDeleteView(generic.BulkDeleteView):
    queryset: RestrictedQuerySet[models.CloudflareLBDefaultPool, models.CloudflareLBDefaultPool] = (
        models.CloudflareLBDefaultPool.objects.all()
    )
    table = tables.CloudflareLBDefaultPoolTable
