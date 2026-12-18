from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="profile")
    bio=models.CharField(max_length=180,blank=True)
    avatar=models.URLField(blank=True)
    website=models.URLField(blank=True)
    def __str__(self): return self.user.username

@receiver(post_save,sender=User)
def create_profile(sender,instance,created,**kwargs):
    if created: Profile.objects.get_or_create(user=instance)

class Post(models.Model):
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    caption=models.TextField(max_length=1200)
    image=models.URLField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    likes=models.ManyToManyField(User,blank=True,related_name="liked_posts")
    class Meta: ordering=["-created_at"]
    def __str__(self): return f"Post by {self.author.username}"

class Comment(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name="comments")
    author=models.ForeignKey(User,on_delete=models.CASCADE)
    body=models.CharField(max_length=400)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["created_at"]

class Follow(models.Model):
    follower=models.ForeignKey(User,on_delete=models.CASCADE,related_name="following")
    following=models.ForeignKey(User,on_delete=models.CASCADE,related_name="followers")
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["follower","following"],name="unique_follow")]
