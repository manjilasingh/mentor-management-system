from django.contrib import admin
from django import forms
from django.shortcuts import render, redirect
from django.urls import path
from django.http import HttpResponseRedirect
from openpyxl import load_workbook
from .models import Student, Mentor, Mentorship, MeetingLog

class XLSXUploadForm(forms.Form):
    xlsx_file = forms.FileField(label="", required=True) 
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'cwid', 'preferred_name', 'major', 'minor')
    search_fields = ('name', 'email', 'cwid', 'preferred_name', 'major', 'minor')
    change_list_template = 'admin/student_change_list.html'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('upload-xlsx/', self.upload_xlsx),
        ]
        return custom_urls + urls

    def upload_xlsx(self, request):
        if request.method == 'POST':
            form = XLSXUploadForm(request.POST, request.FILES)
            if form.is_valid():
                xlsx_file = request.FILES['xlsx_file']
                wb = load_workbook(xlsx_file)
                ws = wb.active

                for row in ws.iter_rows(min_row=2, values_only=True): 
                    # Extract data for Student
                    last_name = row[1]
                    first_name = row[2]
                    middle_name = row[3]
                    pref_name = row[4]
                    email = row[5]
                    cwid = row[0]  
                    major = row[10]  
                    minor = row[11] if row[11] else '' 

                    student, created = Student.objects.get_or_create(
                        cwid=cwid,
                        defaults={
                            'name': f"{first_name} {last_name}",
                            'email': email,
                            'preferred_name': pref_name,
                            'major': major,
                            'minor': minor,
                        }
                    )

                    mentor_name = row[7]  
                    mentor_email = row[12] 

                    mentor, created = Mentor.objects.get_or_create(
                        name=mentor_name,
                        defaults={
                            'email': '',
                            'photo': '',  
                            'title': '', 
                            'research_areas': [],  
                            'office': '',  
                            'office_hours': '',  
                            'phone': '', 
                        }
                    )

                    Mentorship.objects.get_or_create(
                        student=student,
                        faculty=mentor,
                    )

                self.message_user(request, "Students and Mentorships uploaded successfully!")
                return HttpResponseRedirect("../")
        else:
            form = XLSXUploadForm()

        context = {
            'form': form,
            'opts': self.model._meta,
        }
        return render(request, 'admin/xlsx_upload.html', context)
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
