from django.db import models
import os
# Create your models here.


class Users(models.Model):
    username=models.CharField(max_length=16)
    password=models.CharField(max_length=255)
    email=models.EmailField(unique=True)
    is_delete=models.BooleanField(default=False)
    create_time=models.DateTimeField(auto_now=True)
    gender=models.BooleanField(default=False)
    head=models.ImageField('头像',upload_to='head/')
    vip=models.BooleanField(default=False)

    REQUIRED_FIELDS=[]
    USERNAME_FIELD='email'

    # def save(self, force_insert=False, force_update=False, using=None,
    #          update_fields=None):
    #     super(User, self).save()
    #     head_name,ext=os.path.splitext(os.path.basename(self.head.path))
    #     head_path=self.head.path
    #     pix=
