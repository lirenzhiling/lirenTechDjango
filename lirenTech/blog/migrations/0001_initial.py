# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import models, migrations
import DjangoUeditor.models


class Migration(migrations.Migration):

    dependencies = [
        ('users', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('category_name', models.CharField(max_length=20)),
            ],
            options={
                'verbose_name_plural': '分类',
            },
        ),
        migrations.CreateModel(
            name='Post',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('title', models.CharField(verbose_name='标题', max_length=50)),
                ('content', DjangoUeditor.models.UEditorField(verbose_name='内容')),
                ('img', models.ImageField(verbose_name='封面', upload_to='')),
                ('pub_time', models.DateTimeField(verbose_name='创建时间', auto_now_add=True)),
                ('modify_time', models.DateTimeField(verbose_name='修改时间', auto_now=True)),
                ('zan', models.IntegerField(verbose_name='点赞', default=0)),
                ('adv', models.BooleanField(verbose_name='广告位', default=False)),
                ('look', models.IntegerField(verbose_name='围观次数', default=0)),
                ('author', models.ForeignKey(to='users.Users')),
                ('category', models.ForeignKey(to='blog.Category')),
            ],
            options={
                'verbose_name_plural': '文章',
            },
        ),
        migrations.CreateModel(
            name='Tag',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('name', models.CharField(max_length=20)),
            ],
            options={
                'verbose_name_plural': '标签',
            },
        ),
        migrations.AddField(
            model_name='post',
            name='tags',
            field=models.ManyToManyField(to='blog.Tag'),
        ),
    ]
