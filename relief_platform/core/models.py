from django.db import models

# Create your models here.
from django.db import models


class User(models.Model):
            name = models.CharField(max_length=30)
            disaster_type = models.CharField(max_length=50)
            location = models.CharField(max_length=100)
            phone_number = models.CharField(max_length=15)
            description = models.TextField()
      
            objects = models.Manager()

class Message(models.Model):
    sender = models.CharField(max_length=10)
    text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    objects = models.Manager()        
    
    
    
class UserProfile(models.Model):
    #make primary key auto incremented
    user_id=models.AutoField(primary_key=True)
    name= models.CharField(max_length=30)
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)  
    password = models.CharField(max_length=100)

    objects = models.Manager()    
    
class Volunteer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    joined = models.BooleanField(default=False)
    contribution = models.TextField(blank=True, null=True)
    skills = models.CharField(max_length=255, blank=True, help_text="e.g. First aid, logistics, cooking")

    def __str__(self):
        return f"{self.user.username} - {'Joined' if self.joined else 'Not Joined'}"
    