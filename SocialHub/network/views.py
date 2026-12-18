from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db.models import Count
from .models import Post,Comment,Follow
from .forms import SignUpForm,PostForm,CommentForm,ProfileForm

def feed(request):
    posts=Post.objects.select_related("author","author__profile").prefetch_related("likes","comments","comments__author")
    following_ids=[]
    if request.user.is_authenticated:
        following_ids=list(Follow.objects.filter(follower=request.user).values_list("following_id",flat=True))
    people=User.objects.exclude(id=request.user.id if request.user.is_authenticated else None).annotate(
        followers_count=Count("followers",distinct=True)).order_by("-date_joined")[:5]
    return render(request,"network/feed.html",{"posts":posts,"post_form":PostForm(),"comment_form":CommentForm(),
        "following_ids":following_ids,"people":people})

def signup(request):
    if request.method=="POST":
        form=SignUpForm(request.POST)
        if form.is_valid():
            user=form.save(); login(request,user); messages.success(request,"Welcome to SocialHub!")
            return redirect("feed")
    else: form=SignUpForm()
    return render(request,"registration/signup.html",{"form":form})

@login_required
def create_post(request):
    if request.method=="POST":
        form=PostForm(request.POST)
        if form.is_valid():
            post=form.save(commit=False); post.author=request.user; post.save()
            messages.success(request,"Your post is live!")
        else: messages.error(request,"Please check your post details.")
    return redirect("feed")

@login_required
@require_POST
def toggle_like(request,post_id):
    post=get_object_or_404(Post,id=post_id)
    if post.likes.filter(id=request.user.id).exists(): post.likes.remove(request.user)
    else: post.likes.add(request.user)
    return redirect(request.META.get("HTTP_REFERER","feed"))

@login_required
@require_POST
def add_comment(request,post_id):
    post=get_object_or_404(Post,id=post_id); form=CommentForm(request.POST)
    if form.is_valid():
        comment=form.save(commit=False); comment.post=post; comment.author=request.user; comment.save()
    return redirect(request.META.get("HTTP_REFERER","feed"))

@login_required
@require_POST
def toggle_follow(request,username):
    person=get_object_or_404(User,username=username)
    if person==request.user: return redirect("profile",username=username)
    relation=Follow.objects.filter(follower=request.user,following=person)
    if relation.exists(): relation.delete()
    else: Follow.objects.create(follower=request.user,following=person)
    return redirect(request.META.get("HTTP_REFERER","feed"))

def profile(request,username):
    person=get_object_or_404(User,username=username)
    posts=person.posts.select_related("author","author__profile").prefetch_related("likes","comments")
    is_following=request.user.is_authenticated and Follow.objects.filter(follower=request.user,following=person).exists()
    return render(request,"network/profile.html",{"person":person,"posts":posts,"is_following":is_following,
        "followers_count":person.followers.count(),"following_count":person.following.count()})

@login_required
def edit_profile(request):
    if request.method=="POST":
        form=ProfileForm(request.POST,instance=request.user.profile)
        if form.is_valid(): form.save(); messages.success(request,"Profile updated."); return redirect("profile",username=request.user.username)
    else: form=ProfileForm(instance=request.user.profile)
    return render(request,"network/edit_profile.html",{"form":form})

@login_required
@require_POST
def delete_post(request,post_id):
    post=get_object_or_404(Post,id=post_id,author=request.user); post.delete()
    messages.success(request,"Post deleted."); return redirect("feed")
