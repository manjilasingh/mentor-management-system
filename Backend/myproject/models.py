from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=1000)

    class Meta:
        db_table = 'students'
        managed = False  # Prevent Django from creating this table

    def __str__(self):
        return self.name

class Mentor(models.Model):
    name = models.CharField(max_length=1000)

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
