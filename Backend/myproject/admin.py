from django.contrib import admin
from .models import Student, Mentor, Mentorship, MeetingLog

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'cwid', 'preferred_name', 'major', 'minor')
    search_fields = ('name', 'email', 'cwid', 'preferred_name', 'major', 'minor')

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'photo', 'title', 'research_areas', 'office', 'office_hours', 'phone', 'email')
    search_fields = ('name', 'photo', 'title', 'research_areas', 'office', 'office_hours', 'phone', 'email',)

@admin.register(Mentorship)
class MentorshipAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'faculty')

@admin.register(MeetingLog)
class MeetingLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'mentorship', 'meeting_date', 'interest_summary', 'student_notes', 'mentor_notes')
    list_filter = ('meeting_date',)
    search_fields = ('interest_summary', 'student_notes', 'mentor_notes',)
