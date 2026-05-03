from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from post.models import Post
class CommentPost(models.Model):
 post = models.ForeignKey(Post,on_delete=models.CASCADE)
 author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
 text = models.TextField()
 created_at = models.DateTimeField(auto_now_add=True)
 def __str__(self):
     return self.text