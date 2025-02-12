from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import JsonResponse
from django.db import connection

class StudentListView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            # Include the email field in the SELECT query
            cursor.execute("SELECT id, Name, email FROM Students")
            students = [{"id": row[0], "Name": row[1], "email": row[2]} for row in cursor.fetchall()]
        return JsonResponse(students, safe=False)

class MentorListView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, Name FROM mentors")
            mentors = [{"id": row[0], "Name": row[1]} for row in cursor.fetchall()]
        return JsonResponse(mentors, safe=False)

class MentorByStudentView(APIView):
    def get(self, request, student_id):
        with connection.cursor() as cursor:
            # Query to get the mentor's information for the given student ID
            cursor.execute("""
                SELECT m.id, m.name, m.photo, m.title, m.research_areas, m.office, m.office_hours, m.title, m.phone, m.email
                FROM mentorships ms
                JOIN mentors m ON ms.faculty_id = m.id
                WHERE ms.student_id = %s
            """, [student_id])
            mentor = cursor.fetchone()
        
        if mentor:
            response_data = {"id": mentor[0], "name": mentor[1]}
            response_data = {"id": mentor[0], "name": mentor[1], "photo": mentor[2], "title": mentor[3], "research_areas": mentor[4], "office": mentor[5], "office_hours": mentor[6], "title": mentor[7], "phone": mentor[8], "email": mentor[9]}
        else:
            response_data = {"error": "Mentor not found for the given student ID"}

        return JsonResponse(response_data)

class MentorListView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, photo, title, research_areas, office, office_hours, phone, email
                FROM mentors
            """)
            mentors = [
                {
                    "id": row[0], "name": row[1], "photo": row[2], "title": row[3], 
                    "research_areas": row[4], "office": row[5], "office_hours": row[6], 
                    "phone": row[7], "email": row[8]
                }
                for row in cursor.fetchall()
            ]
        return JsonResponse(mentors, safe=False)