from django.contrib import admin
from .models import Student, Mentor, Mentorship, Meeting, Interest_Form

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'cwid')
    search_fields = ('name', 'email', 'cwid',)

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'photo', 'title', 'research_areas', 'office', 'office_hours', 'phone', 'email')
    search_fields = ('name', 'photo', 'title', 'research_areas', 'office', 'office_hours', 'phone', 'email',)

@admin.register(Mentorship)
class MentorshipAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'faculty')

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('id', 'mentorship', 'meeting_date')
    list_filter = ('meeting_date',)
    search_fields = ('notes',)

@admin.register(Interest_Form)
class Interest_FormAdmin(admin.ModelAdmin):
    list_display = ('id', 'mentorship', 'form_date', 'cwid', 'preferred_name', 'email', 'major', 'minor', 'notes_for_mentor', 'research_areas', 'mentor_mtg_notes',)
    list_filter = ('form_date',)
    search_fields = ('cwid', 'preferred_name', 'email', 'major', 'minor', 'notes_for_mentor', 'research_areas', 'mentor_mtg_notes',)
