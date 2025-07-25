import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

# Users model
class User(AbstractUser):
    pass


# Task Model
class Task(models.Model):
    # Priority Choices
    class priorityChoices(models.IntegerChoices):
        HIGH = 1, 'high'
        MEDIUM = 2,  'medium'
        lOW = 3, 'high'

    # Status Choices
    class taskStatusChoices(models.TextChoices):
        PENDING =  'pending'
        IN_PROGRESS = 'in_progress'
        DONE = 'done'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField(blank= True, blank = True)
    created_at = models.DateTimeField(auto_now_add= True)
    owner = models.ForeignKey(User, on_delete= models.CASCADE)
    updated_at = models.DateTimeField(auto_now= True)
    priority = models.IntegerChoices(
        choices = priorityChoices.choices,
        default = priorityChoices.MEDIUM
    )
    status = models.CharField(
        max_length=15,
        choices = taskStatusChoices.choices,
        default= taskStatusChoices.PENDING
    )

# Comments Model
class Comment(models.Model):
    comment_id = models.UUIDField(primary_key=True, default= uuid.uuid4)
    task = models.ForeignKey(Task, on_delete= models.CASCADE)
    user = models.ForeignKey(User, on_delete= models.CASCADE)
    content = models.CharField()
    created_at = models.DateTimeField(auto_now_add= True)