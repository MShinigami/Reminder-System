from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.db import models
from django.utils import timezone
from datetime import timedelta

class User_table(models.Model):
        
    name = models.CharField(max_length=255)
    username = models.CharField(max_length=255, unique=True)
    email = models.EmailField(max_length=255)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=255)
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Prefer not to say'),
    ]
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        default='O',  # This sets 'Prefer not to say' as default
    )

    def __str__(self):
        return self.name
    

class Task(models.Model):
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        null=True,  # Allow null temporarily
        blank=True  # Allow blank in forms temporarily
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    started_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField(default=timezone.now)
    completed = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title
    
    @property
    def is_overdue(self):
        return not self.completed and self.end_date < timezone.now()
    
    @property
    def due_soon(self):
        return not self.completed and (self.end_date - timezone.now().date()) <= timedelta(days=3)  