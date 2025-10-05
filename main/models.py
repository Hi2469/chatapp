from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    icon = models.ImageField(null=True, blank=True)

class Talk(models.Model):
    message = models.CharField(max_length=500)
    sender = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="sent_talk"
    )
    receiver = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="received_talk"
    )
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} -> {self.receiver}" 
    