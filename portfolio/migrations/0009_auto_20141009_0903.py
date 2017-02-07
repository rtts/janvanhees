# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations
import ckeditor.fields


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0008_auto_20141004_0912'),
    ]

    operations = [
        migrations.AddField(
            model_name='category',
            name='sidebar',
            field=ckeditor.fields.RichTextField(default='', blank=True),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='category',
            name='visible_in_menu',
            field=models.BooleanField(default=True),
            preserve_default=True,
        ),
    ]
