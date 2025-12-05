from django.shortcuts import render
from .models import Post
# Create your views here.
def posts_list(request):
    all_posts=Post.objects.all()

    for i in all_posts:
        print(i.id, i.caption)
    return render(request,'posts.html', {"Post_objects":all_posts})