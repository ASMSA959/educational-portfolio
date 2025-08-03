from django.urls import path
from . import views

app_name = 'resources'

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<slug:slug>/', views.course_detail, name='course_detail'),
    path('course/create/', views.course_create, name='course_create'),
    path('course/<slug:slug>/edit/', views.course_edit, name='course_edit'),
    path('course/<slug:slug>/delete/', views.course_delete, name='course_delete'),
    path('resource/create/', views.resource_create, name='resource_create'),
    path('resource/<slug:slug>/', views.resource_detail, name='resource_detail'),
    path('resource/<slug:slug>/edit/', views.resource_edit, name='resource_edit'),
    path('resource/<slug:slug>/delete/', views.resource_delete, name='resource_delete'),
    path('assignment/create/', views.assignment_create, name='assignment_create'),
    path('assignment/<int:pk>/', views.assignment_detail, name='assignment_detail'),
]
