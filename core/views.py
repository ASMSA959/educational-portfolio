from django.shortcuts import render
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    context = {
        'title': 'Welcome to My Portfolio'
    }
    return render(request, 'core/home.html', context)

def about(request):
    context = {
        'title': 'About Me'
    }
    return render(request, 'core/about.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        try:
            send_mail(
                f'Contact Form: {subject}',
                f'From: {name} ({email})\n\n{message}',
                email,
                [settings.DEFAULT_FROM_EMAIL],
                fail_silently=False,
            )
            messages.success(request, 'Your message has been sent successfully!')
        except Exception as e:
            messages.error(request, 'An error occurred while sending your message. Please try again.')
        
    context = {
        'title': 'Contact Me'
    }
    return render(request, 'core/contact.html', context)
