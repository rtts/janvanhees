# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations
import portfolio.models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0007_auto_20141002_1213'),
    ]

    operations = [
        migrations.AlterField(
            model_name='project',
            name='icon',
            field=models.ImageField(upload_to=portfolio.models.iconpath, blank=True),
        ),
    ]
