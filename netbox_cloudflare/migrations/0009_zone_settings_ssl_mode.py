# SPDX-License-Identifier: AGPL-3.0-or-later

from __future__ import annotations

from typing import TYPE_CHECKING

from django.db import migrations, models

if TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation


class Migration(migrations.Migration):

    dependencies: list[tuple[str, str]] = [
        ('netbox_cloudflare', '0008_zone_settings'),
    ]

    operations: list[Operation] = [
        migrations.AddField(
            model_name='cloudflarezonesettings',
            name='ssl_mode',
            field=models.CharField(blank=True, max_length=10, null=True),
        ),
    ]
