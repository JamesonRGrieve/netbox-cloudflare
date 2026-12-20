# SPDX-License-Identifier: AGPL-3.0-or-later
# Edge TLS and response-header posture on CloudflareZoneSettings: minimum TLS version, TLS 1.3,
# cipher suites, Always Use HTTPS, edge HSTS (+ nosniff) and Email Obfuscation. Every new field is
# empty by default, so existing rows leave those zone settings unmanaged; a rollback to 0012 drops
# the columns and nothing else.

from __future__ import annotations

from typing import TYPE_CHECKING

import django.contrib.postgres.fields
from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ('netbox_cloudflare', '0012_record_content_2048'),
    ]

    operations: list[Operation] = [
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='min_tls_version',
            field=models.CharField(blank=True, max_length=3, null=True),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='tls_1_3',
            field=models.CharField(blank=True, max_length=3, null=True),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='cipher_suites',
            field=django.contrib.postgres.fields.ArrayField(
                base_field=models.CharField(max_length=40), blank=True, default=list, size=None
            ),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='always_use_https',
            field=models.BooleanField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='hsts_max_age',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='hsts_include_subdomains',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='hsts_preload',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='hsts_nosniff',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='email_obfuscation',
            field=models.BooleanField(blank=True, null=True),
        ),
    ]
