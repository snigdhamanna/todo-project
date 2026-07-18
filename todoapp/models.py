from django.db import models
from django.contrib.auth.models import User   # Django's built-in User model

# todoapp/models.py

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)   # <-- new field
    title = models.CharField(max_length=200)
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title