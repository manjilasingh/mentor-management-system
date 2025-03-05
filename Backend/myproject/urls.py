from django.contrib import admin
from django.urls import path, include
from .views import StudentListView, MentorListView, MentorByStudentView, AddInterestFormView, AddMeetingView, StudentInterestFormView, UpdateMentorNotesView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', StudentListView.as_view(), name='student-list'),
    path('api/mentors/', MentorListView.as_view(), name='mentor-list'),
    path('api/student/<int:student_id>/mentor/', MentorByStudentView.as_view(), name='student-mentor'),
    path('authapp/', include('authapp.urls')),
    path('api/interest_form/add_interest_form/', AddInterestFormView.as_view(), name='add_interest_form'),
    path('api/meeting/add/', AddMeetingView.as_view(), name='add_meeting'),
    path('api/student/<int:student_id>/interest_form/', StudentInterestFormView.as_view(), name='student-interest-form'),
    path('api/student/<int:student_id>/update_mentor_notes/', UpdateMentorNotesView.as_view(), name='update-mentor-notes'),
]

