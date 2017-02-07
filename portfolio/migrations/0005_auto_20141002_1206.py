# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0004_auto_20141002_1202'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='project',
            options={'ordering': ['order']},
        ),
        migrations.RenameField(
            model_name='project',
            old_name='modified',
            new_name='last_modified',
        ),
        migrations.RemoveField(
            model_name='project',
            name='finished',
        ),
        migrations.AddField(
            model_name='project',
            name='order',
            field=models.PositiveIntegerField(editable=False, db_index=True, default=1),
            preserve_default=True,
        ),
    ]
