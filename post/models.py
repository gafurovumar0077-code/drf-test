from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Post:
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    def __str__(self):
        self.title