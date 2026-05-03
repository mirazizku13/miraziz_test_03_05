from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from accounts.utls import is_moderator, is_poster
from comment.models import CommentPost
from post.forms import PostForm
from post.models import Post


# Create your views here.
@login_required
def list(request):
    posts = Post.objects.all()
    return render(request, 'post/list.html', {'posts': posts})

@login_required
def detail(request, pk):
    # post = Post.objects.filter(author=request.user)
    post = Post.objects.get(pk=pk)
    return render(request, 'post/detail.html', {'post': post})
@is_poster
def create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'post/create.html', {'form': form})

@is_poster
def update(request, pk):
    post = Post.objects.get(pk=pk)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm(instance=post)
    return render(request, 'post/update.html', {'form': form})

@is_poster
def delete(request, pk):
    post = Post.objects.get(pk=pk)
    if  request.user == post.author:
        Post.objects.filter(author=request.user).delete()
        return redirect('post_list')

@is_moderator
def post_publish(request, id):
    post = Post.objects.get(id=id)
    post.status = 'published'
    post.save()
    return redirect('post_list')

def add_comment(request, post_pk):
    if request.method == 'POST':
        text = request.POST.get('text')
        post = get_object_or_404(Post, pk=post_pk)

        CommentPost.objects.create(
            post=post,
            author=request.user,
            text=text
        )

    return redirect('post_detail', pk=post.id)