from django.urls import path
from . import views

urlpatterns = [
    path('microsoft/logout/', views.logout, name='logout'),
    path('microsoft/login/', views.microsoft_login, name='microsoft_login'),
    path('microsoft/callback/', views.microsoft_callback, name='microsoft_callback'),
    path('api/mentor/', views.get_mentor_details, name='get_mentor_details'),
    path('debug-session/', views.debug_session, name='debug_session'),
    path('api/check-student-exists/', views.check_student_exists, name='check_student_exists'),
    path('api/check-user-role/', views.check_user_role, name='check_user_role'),
    path('api/current-mentor/', views.get_current_mentor, name='get_current_mentor'),
]