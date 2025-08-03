from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Resource, Assignment
from django.utils.text import slugify

def course_list(request):
    courses = Course.objects.all().order_by('-created_at')
    return render(request, 'resources/course_list.html', {'courses': courses})

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    resources = Resource.objects.filter(course=course)
    assignments = Assignment.objects.filter(course=course)
    return render(request, 'resources/course_detail.html', {
        'course': course,
        'resources': resources,
        'assignments': assignments
    })

@login_required
def course_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        course = Course.objects.create(
            name=name,
            description=description,
            instructor=request.user
        )
        messages.success(request, 'Course created successfully!')
        return redirect('resources:course_detail', slug=course.slug)
    
    return render(request, 'resources/course_form.html')

@login_required
def course_edit(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    
    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.description = request.POST.get('description')
        course.save()
        messages.success(request, 'Course updated successfully!')
        return redirect('resources:course_detail', slug=course.slug)
    
    return render(request, 'resources/course_form.html', {'course': course})

@login_required
def course_delete(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('resources:course_list')
    
    return render(request, 'resources/course_confirm_delete.html', {'course': course})

@login_required
def resource_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        course_id = request.POST.get('course')
        resource_type = request.POST.get('resource_type')
        file = request.FILES.get('file')
        
        course = get_object_or_404(Course, id=course_id)
        resource = Resource.objects.create(
            title=title,
            description=description,
            course=course,
            resource_type=resource_type,
            file=file,
            uploaded_by=request.user
        )
        messages.success(request, 'Resource uploaded successfully!')
        return redirect('resources:resource_detail', slug=resource.slug)
    
    courses = Course.objects.filter(instructor=request.user)
    return render(request, 'resources/resource_form.html', {'courses': courses})

def resource_detail(request, slug):
    resource = get_object_or_404(Resource, slug=slug)
    return render(request, 'resources/resource_detail.html', {'resource': resource})

@login_required
def resource_edit(request, slug):
    resource = get_object_or_404(Resource, slug=slug, uploaded_by=request.user)
    
    if request.method == 'POST':
        resource.title = request.POST.get('title')
        resource.description = request.POST.get('description')
        resource.resource_type = request.POST.get('resource_type')
        
        if 'file' in request.FILES:
            resource.file = request.FILES['file']
        
        resource.save()
        messages.success(request, 'Resource updated successfully!')
        return redirect('resources:resource_detail', slug=resource.slug)
    
    courses = Course.objects.filter(instructor=request.user)
    return render(request, 'resources/resource_form.html', {
        'resource': resource,
        'courses': courses
    })

@login_required
def resource_delete(request, slug):
    resource = get_object_or_404(Resource, slug=slug, uploaded_by=request.user)
    
    if request.method == 'POST':
        resource.delete()
        messages.success(request, 'Resource deleted successfully!')
        return redirect('resources:course_detail', slug=resource.course.slug)
    
    return render(request, 'resources/resource_confirm_delete.html', {'resource': resource})

@login_required
def assignment_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        course_id = request.POST.get('course')
        due_date = request.POST.get('due_date')
        file = request.FILES.get('file')
        
        course = get_object_or_404(Course, id=course_id)
        assignment = Assignment.objects.create(
            title=title,
            description=description,
            course=course,
            due_date=due_date,
            file=file
        )
        messages.success(request, 'Assignment created successfully!')
        return redirect('resources:course_detail', slug=course.slug)
    
    courses = Course.objects.filter(instructor=request.user)
    return render(request, 'resources/assignment_form.html', {'courses': courses})

def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    return render(request, 'resources/assignment_detail.html', {'assignment': assignment})
