from django.contrib.auth.models import User
from django.db import models


# Create your models here.

class TestTask(models.Model):
    STATUS_CHOICES = [
        ('pending', 'pending'),
        ('in_progress', 'in_progress'),
        ('completed', 'completed'),
    ]
    name = models.CharField(max_length=255)
    description = models.TextField()
    assigned_to = models.ForeignKey(User,on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class TestReport(models.Model):
    task = models.ForeignKey(TestTask, on_delete=models.CASCADE)
    result = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report for {self.task.name}"
