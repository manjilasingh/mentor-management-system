from django.contrib import admin, messages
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

                rows = list(ws.iter_rows(min_row=2, values_only=True))

                if not rows or all(row is None or all(cell is None for cell in row) for row in rows):
                    messages.error(request, "The uploaded XLSX file is empty.")
                    return redirect(request.path)

                missing_mentors = set()
                for row in rows:
                    if row is None or all(cell is None for cell in row):
                        continue

                    mentor_name = row[7]
                    if not mentor_name:
                        continue

                    if not Mentor.objects.filter(name=mentor_name).exists():
                        missing_mentors.add(mentor_name)

                if missing_mentors:
                    messages.error(
                        request,
                        f"Upload failed. The following mentor(s) do not exist in the database: {', '.join(missing_mentors)}"
                    )
                    return redirect(request.path)

                for row in rows:
                    if row is None or all(cell is None for cell in row):
                        continue

                    cwid = row[0]
                    last_name = row[1]
                    first_name = row[2]
                    middle_name = row[3]
                    pref_name = row[4]
                    email = row[5]
                    mentor_name = row[7]
                    major = row[10]
                    minor = row[11] if row[11] else ''

                    if not all([cwid, first_name, last_name, email, mentor_name]):
                        continue 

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

                    mentor = Mentor.objects.get(name=mentor_name)
                    Mentorship.objects.get_or_create(student=student, faculty=mentor)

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
