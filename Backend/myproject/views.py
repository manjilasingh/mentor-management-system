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
from django.shortcuts import redirect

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
            mentor_notes = data.get('about')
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
                INSERT INTO interest_form (mentorship_id, form_date, cwid, preferred_name, email, major, minor, mentor_notes, research_areas)
                VALUES ('%s', %s, %s, %s, %s, %s, %s, %s, %s) RETURNING id
            """, [mentorship_id, form_date, cwid, preferred_name, email, major, minor, mentor_notes, research_areas])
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
class StudentInterestFormView(APIView):
    def get(self, request, student_id):
        try:
            with connection.cursor() as cursor:
                # Query to get the interest form for the given student ID
                cursor.execute("""
                    SELECT if.id, if.form_date, if.cwid, if.preferred_name, if.email, 
                           if.major, if.minor, if.mentor_notes, if.research_areas
                    FROM interest_form if
                    JOIN mentorships ms ON if.mentorship_id = ms.id
                    WHERE ms.student_id = %s
                    ORDER BY if.form_date DESC
                    LIMIT 1
                """, [student_id])
                form = cursor.fetchone()
            
            if form:
                response_data = {
                    "id": form[0],
                    "form_date": form[1],
                    "cwid": form[2],
                    "preferred_name": form[3],
                    "email": form[4],
                    "major": form[5],
                    "minor": form[6],
                    "mentor_notes": form[7],
                    "research_areas": form[8]
                }
            else:
                response_data = {"error": "Interest form not found for the given student ID"}

            return JsonResponse(response_data)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
            
    def post(self, request, student_id):
        try:
            # Get the data from the request
            data = json.loads(request.body)
            preferred_name = data.get('preferred_name', '')
            email = data.get('email', '')
            major = data.get('major', '')
            minor = data.get('minor', '')
            research_areas = data.get('research_areas', '')
            
            # Format research_areas as a PostgreSQL array
            # If it's a comma-separated string, convert it to a proper PostgreSQL array format
            if research_areas and isinstance(research_areas, str):
                # Split by comma, trim whitespace, and filter out empty strings
                areas_list = [area.strip() for area in research_areas.split(',') if area.strip()]
                # Format as PostgreSQL array literal
                research_areas = '{' + ','.join(f'"{area}"' for area in areas_list) + '}'
            
            # First, get the interest form ID for this student
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT if.id
                    FROM interest_form if
                    JOIN mentorships ms ON if.mentorship_id = ms.id
                    WHERE ms.student_id = %s
                    ORDER BY if.form_date DESC
                    LIMIT 1
                """, [student_id])
                result = cursor.fetchone()
                
                if not result:
                    return JsonResponse({"error": "Interest form not found for the given student ID"}, status=404)
                
                form_id = result[0]
                
                # Update the interest form
                cursor.execute("""
                    UPDATE interest_form
                    SET preferred_name = %s,
                        email = %s,
                        major = %s,
                        minor = %s,
                        research_areas = %s
                    WHERE id = %s
                """, [preferred_name, email, major, minor, research_areas, form_id])
                
            return JsonResponse({"success": True, "message": "Interest form updated successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class UpdateMentorNotesView(APIView):
    def post(self, request, student_id):
        try:
            # Parse JSON data
            data = json.loads(request.body)
            mentor_notes = data.get('mentor_notes')
            
            if not mentor_notes:
                return JsonResponse({"error": "Mentor notes are required."}, status=400)
            
            # Ensure user is logged in
            user = request.session.get('user')
            if not user:
                return JsonResponse({"error": "Not logged in."}, status=401)
            
            mentor_email = user['email']
            
            # Find the mentorship record for this student
            with connection.cursor() as cursor:
                # First verify that the logged-in mentor is actually the mentor for this student
                cursor.execute("""
                    SELECT ms.id 
                    FROM mentorships ms
                    JOIN mentors m ON ms.faculty_id = m.id
                    WHERE ms.student_id = %s AND m.email = %s
                """, [student_id, mentor_email])
                
                mentorship = cursor.fetchone()
                if not mentorship:
                    return JsonResponse({"error": "You are not authorized to update notes for this student."}, status=403)
                
                mentorship_id = mentorship[0]
                
                # Get the latest interest form for this mentorship
                cursor.execute("""
                    SELECT id 
                    FROM interest_form 
                    WHERE mentorship_id = %s 
                    ORDER BY form_date DESC 
                    LIMIT 1
                """, [mentorship_id])
                
                interest_form = cursor.fetchone()
                if not interest_form:
                    return JsonResponse({"error": "No interest form found for this student."}, status=404)
                
                interest_form_id = interest_form[0]
                
                # Update the mentor notes in the interest form
                cursor.execute("""
                    UPDATE interest_form 
                    SET mentor_notes = %s 
                    WHERE id = %s
                """, [mentor_notes, interest_form_id])
                
            return JsonResponse({"message": "Mentor notes updated successfully"})
            
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)