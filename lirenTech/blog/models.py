from django.db import models
from DjangoUeditor.models import UEditorField
# from django.contrib.auth.models import User
from users.models import Users

from django.conf import settings
# Create your models here.

class Tag(models.Model):
    name=models.CharField(max_length=20)
    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural="标签"

class Category(models.Model):
    category_name=models.CharField(max_length=20)
    def __str__(self):
        return self.category_name

    class Meta:
        verbose_name_plural="分类"

class Post(models.Model):
    author = models.ForeignKey(Users)
    title=models.CharField("标题",max_length=50)
    # content=UEditorField("内容",width=800,height=600,imagePath='blog/',filePath='blog/files')
    content=UEditorField("内容",width=800,height=600,imagePath='blog/',filePath='blog/files')
    img=models.ImageField("封面",default='./hash.jpg')
    tags = models.ManyToManyField(Tag)
    category = models.ForeignKey(Category)
    pub_time = models.DateTimeField("创建时间", auto_now_add=True)
    modify_time = models.DateTimeField("修改时间", auto_now=True)
    zan=models.IntegerField("点赞",default=0)
    adv = models.BooleanField("广告位", default=False)
    look = models.IntegerField("围观次数", default=0)

    def __str__(self):
        return self.title

    def author_(self):
        return self.author.username
    author_.short_description='作者'
    def tag(self):
        return "/".join([tag.name for tag in self.tags.all()])
    tag.short_description='标签'
    def category_(self):
        return self.category.category_name
    category_.short_description='分类'

    class Meta:
        verbose_name_plural="文章"
