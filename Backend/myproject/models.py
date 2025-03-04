from django.db import models
from django.contrib.postgres.fields import ArrayField

class Student(models.Model):
    name = models.CharField(max_length=1000)
    email = models.CharField(max_length=255)
    cwid = models.CharField(max_length=8)

    class Meta:
        db_table = 'students'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return self.name

class Mentor(models.Model):
    name = models.CharField(max_length=1000)
    photo = models.CharField(max_length=1000)
    title = models.CharField(max_length=1000)
    research_areas = ArrayField(models.CharField(max_length=1000))
    office = models.CharField(max_length=1000)
    office_hours = models.TextField(max_length=1000)
    title = models.CharField(max_length=1000)
    phone = models.CharField(max_length=15)
    email = models.CharField(max_length=255)

    class Meta:
        db_table = 'mentors'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return self.name

class Mentorship(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    faculty = models.ForeignKey(Mentor, on_delete=models.CASCADE)

    class Meta:
        db_table = 'mentorships'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return f"{self.student.name} - {self.faculty.name}"

class Meeting(models.Model):
    mentorship = models.ForeignKey(Mentorship, on_delete=models.CASCADE)
    meeting_date = models.DateField()
    notes = models.TextField()

    class Meta:
        db_table = 'meeting'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return f"Meeting on {self.meeting_date} ({self.mentorship})"

class Interest_Form(models.Model):
    mentorship = models.ForeignKey(Mentorship, on_delete=models.CASCADE)
    form_date = models.DateField()
    cwid = models.CharField(max_length=8)
    preferred_name = models.CharField(max_length=1000)
    email = models.CharField(max_length=255)
    major = models.CharField(max_length=1000)
    minor = models.CharField(max_length=1000)
    notes_for_mentor = models.TextField()
    research_areas = ArrayField(models.CharField(max_length=1000))
    mentor_mtg_notes = models.TextField()

    class Meta:
        db_table = 'interest_form'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return f"Interest_Form on {self.form_date} ({self.mentorship})"
