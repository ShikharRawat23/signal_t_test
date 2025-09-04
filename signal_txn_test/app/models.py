from django.db import models

class Main(models.Model):
    name = models.CharField(max_length=50)

class Log(models.Model):
    message = models.CharField(max_length=100)