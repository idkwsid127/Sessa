from django.db import models
from django.db import models

class Habit(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
