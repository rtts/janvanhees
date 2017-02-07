# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0005_auto_20141002_1206'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='category',
            name='visible_in_menu',
        ),
        migrations.RemoveField(
            model_name='project',
            name='visible_on_site',
        ),
    ]
