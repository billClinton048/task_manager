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
        PENDING =  'pending','Pending'
        IN_PROGRESS = 'in_progress', 'In_progress'
        DONE = 'done', 'Done'

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateField(null = True, blank = True)
    created_at = models.DateTimeField(auto_now_add= True)
    owner = models.ForeignKey(User, on_delete= models.CASCADE)
    updated_at = models.DateTimeField(auto_now= True)
    priority = models.IntegerField(
        choices = priorityChoices.choices,
        default = priorityChoices.MEDIUM
    )
    status = models.CharField(
        max_length= 20,
        choices = taskStatusChoices.choices,
        default= taskStatusChoices.PENDING
    )

# Comments Model
class Comment(models.Model):
    comment_id = models.UUIDField(primary_key=True, default= uuid.uuid4)
    task = models.ForeignKey(Task, on_delete= models.CASCADE)
    user = models.ForeignKey(User, on_delete= models.CASCADE)
    content = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add= True)