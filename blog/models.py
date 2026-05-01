from django.utils import timezone

from django.db import models
from django.utils.text import slugify


# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=30, blank=True, null=True)
    age=models.SmallIntegerField()

    def __str__(self):
        return self.name

# class Genre(models.Model):
#     name=models.CharField(max_length=100)
#
#     def __str__(self):
#         return self.name

class Post(models.Model):
    objects = None
    title=models.CharField(max_length=250)
    slug=models.SlugField(max_length=260, unique=True, blank=True, null=True)
    content=models.TextField()
    author=models.ForeignKey(Author, null=True, on_delete=models.CASCADE)
    publish=models.DateTimeField(default=timezone.now)
    create=models.DateTimeField(auto_now_add=True)
    update=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.title)
            super().save(*args,**kwargs)