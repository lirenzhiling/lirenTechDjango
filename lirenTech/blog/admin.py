from django.contrib import admin
from .models import *

# Register your models here.


admin.site.register(Tag)
admin.site.register(Category)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display=[
        "title","img","pub_time","modify_time",
        "look","zan","adv",
        "author_","tag","category_"
    ]
    fieldsets=[
        ("标题/正文",{"fields":['title',"content"]}),
        ("分类/图片",{"fields":['category',"img"]}),
        ("作者/标签",{"fields":['author',"tags"]}),
        ("热度",{"fields":['look',"zan",'adv']}),
        ("时间",{"fields":['pub_time',"modify_time"]}),
    ]
    readonly_fields=["pub_time","modify_time"]
    search_fields=["title","content","tags__name","author__username"]
    list_filter=['category','tags']
    list_per_pages = 5

