from django.db import models


# Create your models here.
class Datas(models.Model):
    name=models.CharField(max_length=20,default="")
    email=models.CharField(max_length=20,default="")
    phonenumber=models.IntegerField(default="")
    textarea=models.CharField(max_length=100,default="")
