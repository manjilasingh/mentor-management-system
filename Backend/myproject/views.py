from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import JsonResponse
from django.db import connection
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.db import IntegrityError
import json
from django.shortcuts import render
from django.http import HttpResponse
from .forms import InterestForm
from datetime import date
import io
import openpyxl
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student, Mentor, Mentorship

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

@method_decorator(csrf_exempt, name='dispatch')
class AddInterestFormView(APIView):
    def post(self, request):
        try:
            # data = json.loads(request.body)
            # meeting_date = data.get('meeting_date')
            # notes = data.get('notes')
            data = json.loads(request.body)
            cwid = data.get('cwid')
            preferred_name = data.get('preferredName')
            email = data.get('email')
            major = data.get('primaryMajor')
            minor = data.get('minor')
            notes_for_mentor = data.get('about')
            raw_research_areas = data.get('interests')
            rawDate = date.today()
            form_date = rawDate.strftime("%Y-%m-%d")
            raw_research_areas = raw_research_areas.replace("'", '"')
            research_areas = "{" + raw_research_areas + "}"
        except Exception as e:
            return JsonResponse({"error": "Invalid data format."}, status=400)
        # Ensure user is logged in (similar to get_mentor_details)
        user = request.session.get('user')
        if not user:
            return JsonResponse({"error": "Not logged in."}, status=401)
        #email = user['email']

        #OLD CODE vvv
        #if request.method == 'POST':
         #   form = InterestForm(request.POST)
          #  if form.is_valid():
            #a = 1
            #if a is 1:
                # Process the valid data
                # cwid = form.cleaned_data['cwid']
                # preferred_name = form.cleaned_data['preferredName']
                # email = form.cleaned_data['email']
                # major = form.cleaned_data['primaryMajor']
                # minor = form.cleaned_data['minor']
                # notes_for_mentor = form.cleaned_data['about']
                # raw_research_areas = form.cleaned_data['interests']
                # rawDate = date.today()
                # form_date = rawDate.strftime("%Y-%m-%d")
                # raw_research_areas = raw_research_areas.replace("'", '"')
                # research_areas = "{" + raw_research_areas + "}"

        with connection.cursor() as findStudentCursor:
            findStudentCursor.execute("""
                SELECT st.id 
                FROM students st
                WHERE st.email = %s
            """, [email])
            student_id = findStudentCursor.fetchone()[0]

        with connection.cursor() as findMentorshipCursor:
            findMentorshipCursor.execute("""
                SELECT ms.id 
                FROM mentorships ms
                WHERE ms.student_id = %s
            """, [student_id])
            mentorship_id = findMentorshipCursor.fetchone()[0]
                
        # ... save to database or perform other actions
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO interest_form (mentorship_id, form_date, cwid, preferred_name, email, major, minor, notes_for_mentor, research_areas)
                VALUES ('%s', %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id
            """, [mentorship_id, form_date, cwid, preferred_name, email, major, minor, notes_for_mentor, research_areas])
            form_id = cursor.fetchone()[0]
        #return HttpResponse("Data submitted successfully!")
        # return redirect('http://localhost:3000')
        return JsonResponse({"message": "Meeting added successfully", "form_id": form_id})
            # else:
            #     # Handle form errors
            #     return HttpResponse("Form is invalid.")
        # else:
        #   return HttpResponse("Method not allowed")
        
@method_decorator(csrf_exempt, name='dispatch')
class AddMeetingView(APIView):
    def post(self, request):
        # Parse JSON data
        try:
            data = json.loads(request.body)
            meeting_date = data.get('meeting_date')
            notes = data.get('notes')
        except Exception as e:
            return JsonResponse({"error": "Invalid data format."}, status=400)
        
        # Ensure user is logged in (similar to get_mentor_details)
        user = request.session.get('user')
        if not user:
            return JsonResponse({"error": "Not logged in."}, status=401)
        email = user['email']
        
        # Find the student record for this email
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE email = %s", [email])
            student = cursor.fetchone()
            if not student:
                return JsonResponse({"error": "Student not found."}, status=404)
            student_id = student[0]
            
            # Get the mentorship record associated with this student
            cursor.execute("SELECT id FROM mentorships WHERE student_id = %s", [student_id])
            mentorship = cursor.fetchone()
            if not mentorship:
                return JsonResponse({"error": "Mentorship not found."}, status=404)
            mentorship_id = mentorship[0]
            
            # Insert the new meeting into the meeting table (see Meeting model in :contentReference[oaicite:2]{index=2})
            cursor.execute("""
                INSERT INTO meeting (mentorship_id, meeting_date, notes)
                VALUES (%s, %s, %s) RETURNING id
            """, [mentorship_id, meeting_date, notes])
            meeting_id = cursor.fetchone()[0]
        
        return JsonResponse({"message": "Meeting added successfully", "meeting_id": meeting_id})
    
@csrf_exempt
def upload_csv(request):
    if request.method == "POST" and request.FILES.get("file"):
        file = request.FILES["file"]
        print(f"Received file: {file.name}, size: {file.size} bytes")
        try:
            wb = openpyxl.load_workbook(io.BytesIO(file.read()))
            sheet = wb.active  # Get the first sheet

            errors = []
            success_count = 0

            # Skip the header row
            for row in sheet.iter_rows(min_row=2, values_only=True):
                try:
                    cwid, student_name, student_email, mentor_name = row

                    # Create or get the student
                    student, created = Student.objects.get_or_create(
                        cwid=str(cwid).strip(),
                        defaults={"name": student_name.strip(), "email": student_email.strip()},
                    )
                    # Ensure the mentor exists
                    mentor = Mentor.objects.filter(name=mentor_name).first()
                    if not mentor:
                        errors.append(f"Mentor '{mentor_name}' not found. Skipping student '{student_name}'.")
                        continue


                    # Create mentorship relation
                    Mentorship.objects.get_or_create(student=student, faculty=mentor)

                    success_count += 1

                except Exception as e:
                    errors.append(str(e))

            response_data = {"message": f"Processed {success_count} students.", "errors": errors}
            return JsonResponse(response_data)

        except Exception as e:
            return JsonResponse({"error": f"Invalid XLSX file: {str(e)}"}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)