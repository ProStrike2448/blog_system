from django.http import HttpRequest
from django.shortcuts import render

from .models import Post


# Create your views here.
def posts_list(request: HttpRequest):
    posts = Post.objects.all()
    return render(request, "posts/post_list.html", {"posts": posts})
