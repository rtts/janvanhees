# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0009_auto_20141009_0903'),
    ]

    operations = [
        migrations.RenameField(
            model_name='category',
            old_name='visible_in_menu',
            new_name='visible',
        ),
    ]
