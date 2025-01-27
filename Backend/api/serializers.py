from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Student, Mentor, Mentorship, Meeting

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)  # or allow creating user here if needed

    class Meta:
        model = Student
        fields = ['id', 'user']

class MentorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Mentor
        fields = ['id', 'user']

class MentorshipSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    mentor  = MentorSerializer(read_only=True)

    class Meta:
        model = Mentorship
        fields = ['id', 'student', 'mentor']

class MeetingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meeting
        fields = ['id', 'mentorship', 'date', 'notes']
        read_only_fields = ['date']
