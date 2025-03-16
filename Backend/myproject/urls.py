from django.contrib import admin
from django.urls import path, include
from .views import upload_csv, StudentListView, MentorListView, MentorByStudentView, AddInterestFormView, AddMeetingView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', StudentListView.as_view(), name='student-list'),
    path('api/mentors/', MentorListView.as_view(), name='mentor-list'),
    path('api/student/<int:student_id>/mentor/', MentorByStudentView.as_view(), name='student-mentor'),
    path('authapp/', include('authapp.urls')),
    path('api/interest_form/add_interest_form/', AddInterestFormView.as_view(), name='add_interest_form'),
    path('api/meeting/add/', AddMeetingView.as_view(), name='add_meeting'),
    path('api/upload-csv/', upload_csv, name='upload-csv'),
]

