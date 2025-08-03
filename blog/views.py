from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post, Category
from django.utils.text import slugify

def post_list(request):
    posts = Post.objects.filter(status='published').order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'categories': categories
    })

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, status='published')
    return render(request, 'blog/post_detail.html', {'post': post})

def category_posts(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, status='published')
    return render(request, 'blog/category_posts.html', {
        'category': category,
        'posts': posts
    })

@login_required
def post_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        featured_image = request.FILES.get('featured_image')
        
        category = get_object_or_404(Category, id=category_id)
        post = Post.objects.create(
            title=title,
            content=content,
            category=category,
            author=request.user,
            featured_image=featured_image,
            status='draft'
        )
        messages.success(request, 'Post created successfully!')
        return redirect('blog:post_detail', slug=post.slug)
    
    categories = Category.objects.all()
    return render(request, 'blog/post_form.html', {'categories': categories})

@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        category_id = request.POST.get('category')
        post.category = get_object_or_404(Category, id=category_id)
        
        if 'featured_image' in request.FILES:
            post.featured_image = request.FILES['featured_image']
        
        post.save()
        messages.success(request, 'Post updated successfully!')
        return redirect('blog:post_detail', slug=post.slug)
    
    categories = Category.objects.all()
    return render(request, 'blog/post_form.html', {
        'post': post,
        'categories': categories
    })

@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully!')
        return redirect('blog:post_list')
    
    return render(request, 'blog/post_confirm_delete.html', {'post': post})
