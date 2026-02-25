from django.db import models

# Create your models here.
# notes/models.py
from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    # Link the note to the user who created it
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    
    title = models.CharField(max_length=255)
    content = models.TextField()
    
    # Automatically track when the note was created and last updated
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
