from django.db import models


# Create your models here.
class About(models.Model):
    image = models.TextField()
    name = models.CharField()
    role = models.CharField()
    description = models.TextField()
    
    def __str__(self):
        return self.name

class Category(models.Model):
    image = models.TextField()
    name = models.CharField()
    title = models.CharField()
    author = models.CharField()
    topic = models.CharField()
    description = models.TextField()
    def __str__(self):
        return self.name

class SinglePost(models.Model):
    image = models.TextField()
    name = models.CharField()
    title = models.CharField()
    author = models.CharField()
    topic = models.CharField()
    description = models.TextField()
    def __str__(self):
        return self.name
