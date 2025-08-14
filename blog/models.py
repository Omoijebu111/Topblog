from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Blog(models.Model):
    title = models.CharField(max_length = 200)
    body = models.TextField(null=True)
    date = models.DateField(auto_now_add = True)
    image = models.ImageField(null=True, upload_to='media/image')
    timetoread = models.IntegerField(null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog', null=True)

    def __str__(self):
        return self.title
    
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='media/image', null=True)

    def __str__(self):
        return self.user.username