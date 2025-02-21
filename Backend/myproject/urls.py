"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from .views import StudentListView, MentorListView, MentorByStudentView, MentorListView, AddInterestFormView  
    

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', StudentListView.as_view(), name='student-list'),
    path('api/mentors/', MentorListView.as_view(), name='mentor-list'),  # Add this line
    path('api/student/<int:student_id>/mentor/', MentorByStudentView.as_view(), name='student-mentor'),  # Add this line
    path('api/mentors/', MentorListView.as_view(), name='mentor-list'),
    path('authapp/', include('authapp.urls')),
    path('api/interest_form/add_interest_form/', AddInterestFormView.as_view(), name='add_interest_form')
]
