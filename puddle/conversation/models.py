from django.db import models

from item.models import Item
from django.contrib.auth.models import User

# Create your models here.
class Conversation(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='conversations')
    members = models.ManyToManyField(User, related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('-modified_at',)

    #def __str__(self):
    #    return f"Conversation about {self.item.title} between {self.members.first().username} and {self.item.seller.username}"
    
class ConversationMessage(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    #sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, )
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_messages')
    #modified_at = models.DateTimeField(auto_now=True)

    #class Meta:
    #    ordering = ('created_at',)

    #def __str__(self):
    #    return f"Message from {self.sender.username} at {self.created_at}"   