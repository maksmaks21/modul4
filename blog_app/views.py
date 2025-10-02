from django.shortcuts import render
from .models import Post, Author

def post_list(request):
    return render(request, 'post_list.html', {'posts': Post.objects.all()})    