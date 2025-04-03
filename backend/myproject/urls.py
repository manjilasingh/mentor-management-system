from django.contrib import admin
from django.urls import path, include
from .views import (
    StudentListView, MentorListView, MentorByStudentView, 
    StudentDetailsView, MeetingLogListView, AddMeetingLogView, 
    UpdateMeetingLogView, StudentMentorshipView, MentorDetailsView
)
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', StudentListView.as_view(), name='student-list'),
    path('api/mentors/', MentorListView.as_view(), name='mentor-list'),
    path('api/student/<int:student_id>/mentor/', MentorByStudentView.as_view(), name='mentor-by-student'),
    path('api/student/<int:student_id>/details/', StudentDetailsView.as_view(), name='student-details'),
    path('api/student/<int:student_id>/update/', StudentDetailsView.as_view(), name='student-update'),
    path('api/student/<int:student_id>/mentorship/', StudentMentorshipView.as_view(), name='student-mentorship'),
    path('api/mentorship/<int:mentorship_id>/meetings/', MeetingLogListView.as_view(), name='meeting-log-list'),
    path('api/meeting/add/', AddMeetingLogView.as_view(), name='add-meeting-log'),
    path('api/meeting/<int:meeting_id>/update/', UpdateMeetingLogView.as_view(), name='update-meeting-log'),
    path('api/mentor/<int:mentor_id>/details/', MentorDetailsView.as_view(), name='mentor-details'),
    path('api/mentor/<int:mentor_id>/update/', MentorDetailsView.as_view(), name='mentor-update'),
    path('authapp/', include('authapp.urls')),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
