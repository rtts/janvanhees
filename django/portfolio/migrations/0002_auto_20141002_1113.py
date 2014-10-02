# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='project',
            options={'ordering': ['-finished']},
        ),
        migrations.RenameField(
            model_name='photo',
            old_name='src',
            new_name='source',
        ),
        migrations.RenameField(
            model_name='project',
            old_name='date',
            new_name='finished',
        ),
        migrations.AlterField(
            model_name='project',
            name='categories',
            field=models.ManyToManyField(to='portfolio.Category', blank=True, related_name='projects'),
        ),
    ]
