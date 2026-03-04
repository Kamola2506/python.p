from django.contrib.auth.models import User
from django.db import models

class Fedback(models.Model):
    name = models.CharField(max_length=25)
    email = models.EmailField(unique=True)
    question = models.TextField()
    answer = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    answered_by = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
# Create your models here.
