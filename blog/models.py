from django.db import models
from django.contrib.auth.models import User
from django.db.models import Index

class Categori(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name
    
class Post(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField()  
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    category = models.ManyToManyField(Categori, related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return self.title
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    author = models.ForeignKey(User,on_delete=models.CASCADE, related_name='coments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"comment by {self.author.username} on {self.post}"