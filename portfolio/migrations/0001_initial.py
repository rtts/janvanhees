# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations
import ckeditor.fields
import portfolio.models


class Migration(migrations.Migration):

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.AutoField(primary_key=True, auto_created=True, verbose_name='ID', serialize=False)),
                ('order', models.PositiveIntegerField(editable=False, default=1, db_index=True)),
                ('name', models.CharField(max_length=255)),
                ('short_name', models.SlugField(unique=True)),
                ('visible', models.BooleanField(default=True)),
                ('description', ckeditor.fields.RichTextField()),
            ],
            options={
                'abstract': False,
                'verbose_name_plural': 'categories',
                'ordering': ['order'],
            },
            bases=(models.Model,),
        ),
        migrations.CreateModel(
            name='Photo',
            fields=[
                ('id', models.AutoField(primary_key=True, auto_created=True, verbose_name='ID', serialize=False)),
                ('order', models.PositiveIntegerField(editable=False, default=1, db_index=True)),
                ('src', models.ImageField(upload_to=portfolio.models.photopath)),
            ],
            options={
                'abstract': False,
                'ordering': ['order'],
            },
            bases=(models.Model,),
        ),
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.AutoField(primary_key=True, auto_created=True, verbose_name='ID', serialize=False)),
                ('created', models.DateTimeField(auto_now_add=True)),
                ('modified', models.DateTimeField(auto_now=True)),
                ('date', models.DateField()),
                ('visible', models.BooleanField(default=True)),
                ('title', models.CharField(max_length=255)),
                ('short_name', models.SlugField(unique=True)),
                ('icon', models.ImageField(upload_to=portfolio.models.iconpath)),
                ('description', ckeditor.fields.RichTextField()),
                ('categories', models.ManyToManyField(to='portfolio.Category', blank=True)),
            ],
            options={
                'abstract': False,
                'ordering': ['-date'],
            },
            bases=(models.Model,),
        ),
        migrations.AddField(
            model_name='photo',
            name='project',
            field=models.ForeignKey(to='portfolio.Project', on_delete=models.CASCADE),
            preserve_default=True,
        ),
    ]
