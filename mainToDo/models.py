from django.db import models

# Create your models here.
class ToDo(models.Model):
    title = models.CharField(max_length=100 , blank=True)
    description = models.TextField(blank=True)
    date = models.DateTimeField(blank=False)
    Completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title