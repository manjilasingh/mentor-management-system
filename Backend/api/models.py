from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    """
    Extends the base User with any Student-specific fields.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Student: {self.user.username}"

class Mentor(models.Model):
    """
    Extends the base User with any Mentor-specific fields.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Mentor: {self.user.username}"

class Mentorship(models.Model):
    """
    Defines which Mentor is connected to which Student.
    """
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    mentor = models.ForeignKey(Mentor, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.student.user.username} <--> {self.mentor.user.username}"

class Meeting(models.Model):
    """
    Stores a log/record every time a Student meets with their Mentor.
    """
    mentorship = models.ForeignKey(Mentorship, on_delete=models.CASCADE, related_name='meetings')
    date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Meeting on {self.date.strftime('%Y-%m-%d %H:%M')} for {self.mentorship}"
