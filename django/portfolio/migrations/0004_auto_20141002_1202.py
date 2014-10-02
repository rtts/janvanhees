# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0003_auto_20141002_1141'),
    ]

    operations = [
        migrations.RenameField(
            model_name='category',
            old_name='visible',
            new_name='visible_in_menu',
        ),
        migrations.RenameField(
            model_name='project',
            old_name='visible',
            new_name='visible_on_site',
        ),
    ]
