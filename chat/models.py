from django.db import models
from django.conf import settings
# Create your models here.


class Message(models.Model):
    room = models.SlugField(max_length=50,db_index=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField(max_length=500)
    created = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created']
        
    def __str__(self):
        return f'{self.user} : {self.content[:30]}'
    