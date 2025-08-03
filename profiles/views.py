from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from blog.models import Post
from resources.models import Course, Resource

@login_required
def profile_view(request):
    profile = request.user.profile
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    courses = Course.objects.filter(instructor=request.user).order_by('-created_at')
    resources = Resource.objects.filter(uploaded_by=request.user).order_by('-created_at')
    
    return render(request, 'profiles/profile.html', {
        'profile': profile,
        'posts': posts,
        'courses': courses,
        'resources': resources
    })

@login_required
def profile_edit(request):
    profile = request.user.profile
    
    if request.method == 'POST':
        # Update user info
        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')
        request.user.save()
        
        # Update profile info
        profile.bio = request.POST.get('bio')
        profile.position = request.POST.get('position')
        profile.institution = request.POST.get('institution')
        profile.website = request.POST.get('website')
        
        if 'avatar' in request.FILES:
            profile.avatar = request.FILES['avatar']
            
        profile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profiles:profile')
    
    return render(request, 'profiles/profile_edit.html', {'profile': profile})
