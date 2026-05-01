from django.http import HttpResponse
from django.shortcuts import render
from .models import Post
# Create your views here.
def blog(request):
    posts=Post.objects.all()
    post_list=""
    for i in posts:
        post_list+=f"<li>{i}</li>"
    return HttpResponse(f"<ul>{post_list}</ul>")