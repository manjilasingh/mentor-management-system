from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='frontend-login'),
    path('logout/', views.logout_view, name='frontend-logout'),
    path('', views.home_redirect, name='frontend-home'),
    path('unauthorized/', views.unauthorized_view, name='frontend-unauthorized'),

    # Student routes
    path('student/getting-started/', views.student_getting_started, name='student-getting-started'),
    path('student/meet-my-mentor/', views.student_meet_my_mentor, name='student-meet-my-mentor'),
    path('student/mentor-directory/', views.student_mentor_directory, name='student-mentor-directory'),
    path('student/meeting-log/', views.student_meeting_log, name='student-meeting-log'),
    path('student/my-profile/', views.student_my_profile, name='student-my-profile'),

    # Mentor routes
    path('mentor/', views.mentor_dashboard, name='mentor-dashboard'),
    path('mentor/getting-started/', views.mentor_getting_started, name='mentor-getting-started'),
    path('mentor/mentor-directory/', views.mentor_all_students, name='mentor-all-students'),
    path('mentor/meet-my-mentor/', views.mentor_my_students, name='mentor-my-students'),
    path('mentor/profile/', views.mentor_profile, name='mentor-profile'),
]
