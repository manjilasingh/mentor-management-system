from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import JsonResponse
from django.db import connection

class StudentListView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            cursor.execute("SELECT id, Name FROM Students")
            students = [{"id": row[0], "Name": row[1]} for row in cursor.fetchall()]
        return JsonResponse(students, safe=False)
