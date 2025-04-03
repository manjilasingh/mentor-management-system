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
from datetime import datetime
from django.shortcuts import redirect

class StudentListView(APIView):
    def get(self, request):
        with connection.cursor() as cursor:
            # Include all student fields in the SELECT query
            cursor.execute("SELECT id, name, email, cwid, preferred_name, major, minor FROM Students")
            students = [
                {
                    "id": row[0], 
                    "name": row[1], 
                    "email": row[2], 
                    "cwid": row[3],
                    "preferred_name": row[4],
                    "major": row[5],
                    "minor": row[6]
                } 
                for row in cursor.fetchall()
            ]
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
            cursor.execute("""
                SELECT m.id, m.name, m.photo, m.title, m.research_areas, m.office, m.office_hours, m.title, m.phone, m.email
                FROM mentorships ms
                JOIN mentors m ON ms.faculty_id = m.id
                WHERE ms.student_id = %s
            """, [student_id])
            mentor = cursor.fetchone()
            
            if mentor:
                response_data = {"id": mentor[0], "name": mentor[1], "photo": mentor[2], "title": mentor[3], "research_areas": mentor[4], "office": mentor[5], "office_hours": mentor[6], "title": mentor[7], "phone": mentor[8], "email": mentor[9]}
                return Response(response_data)
            else:
                return Response({"error": "No mentor found for this student"}, status=404)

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
class AddMeetingLogView(APIView):
    # def post(self, request):
    #     try:
    #         data = json.loads(request.body)
    #         mentorship_id = data.get('mentorship_id')
    #         student_notes = data.get('student_notes')
    #         mentor_notes = data.get('mentor_notes')
    #         meeting_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    #     except Exception as e:
    #         return JsonResponse({"error": "Invalid data format."}, status=400)
        
    #     # Ensure user is logged in
    #     user = request.session.get('user')
    #     if not user:
    #         return JsonResponse({"error": "Not logged in."}, status=401)
                
    #     # Save to database
    #     with connection.cursor() as cursor:
    #         cursor.execute("""
    #             INSERT INTO meeting_log (mentorship_id, meeting_date, student_notes, mentor_notes)
    #             VALUES (%s, %s, %s, %s) RETURNING id
    #         """, [mentorship_id, meeting_date, student_notes, mentor_notes])
    #         meeting_id = cursor.fetchone()[0]
        
    #     return JsonResponse({"message": "Meeting log added successfully", "meeting_id": meeting_id})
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
            student_notes = data.get('about')
            raw_interest_summary = data.get('interests')
            # rawDate = date.today()
            # form_date = rawDate.strftime("%Y-%m-%d")
            form_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            raw_interest_summary = raw_interest_summary.replace("'", '"')
            interest_summary = "{" + raw_interest_summary + "}"
        except Exception as e:
            return JsonResponse({"error": "Invalid data format."}, status=400)
        # Ensure user is logged in (similar to get_mentor_details)
        user = request.session.get('user')
        if not user:
            return JsonResponse({"error": "Not logged in."}, status=401)
        
        with connection.cursor() as findStudentCursor:
            findStudentCursor.execute("""
                SELECT st.id 
                FROM students st
                WHERE st.email = %s
            """, [email])
            student = findStudentCursor.fetchone()
            if student is None:
                return JsonResponse({"error":"student is not in database"}, status=400)
            # student_id = findStudentCursor.fetchone()[0]
            student_id = student[0]
            # if student_id is None:
            #     return JsonResponse({"error":"student is not in database"}, status=400)

        with connection.cursor() as findMentorshipCursor:
            findMentorshipCursor.execute("""
                SELECT ms.id 
                FROM mentorships ms
                WHERE ms.student_id = %s
            """, [student_id])
            mentorship = findMentorshipCursor.fetchone()
            if mentorship is None:
                return JsonResponse({"error":"student does not have an assigned mentor"}, status=400)
            mentorship_id = mentorship[0]
            # mentorship_id = findMentorshipCursor.fetchone()[0]
            # if mentorship_id is None:
            #     return JsonResponse({"error":"student does not have an assigned mentor"}, status=400)
        
        # fetch the most recent meeting log
        # if another form was submitted the same day, do not allow submission. do this to prevent overloading the server

        # FIXME: add recent meeting form check


        # update the student entry in the database 
        # should we check to see if anything has changed first? 
        # right now cwid and email is in the form, should I not let them update that? 

        with connection.cursor() as studentUpdateCursor:
                studentUpdateCursor.execute("""
                    UPDATE students
                    SET preferred_name = COALESCE(%s, preferred_name),
                        cwid = COALESCE(%s, cwid),
                        email = COALESCE(%s, email),
                        major = COALESCE(%s, major),
                        minor = COALESCE(%s, minor)
                    WHERE id = %s
                """, [preferred_name, cwid, email, major, minor, student_id])

        # add meeting log to database
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO meeting_log (mentorship_id, meeting_date, interest_summary, student_notes)
                VALUES ('%s', %s, %s, %s) RETURNING id
            """, [mentorship_id, form_date, interest_summary, student_notes])
            form_id = cursor.fetchone()[0]
        #return HttpResponse("Data submitted successfully!")
        # return redirect('http://34.170.92.44:3000')
        # return redirect('http://localhost:3000')
        return JsonResponse({"message": "Meeting added successfully", "form_id": form_id})
        
@method_decorator(csrf_exempt, name='dispatch')
class StudentDetailsView(APIView):
    def get(self, request, student_id):
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT s.id, s.name, s.email, s.cwid, s.preferred_name, s.major, s.minor
                FROM students s
                WHERE s.id = %s
            """, [student_id])
            student = cursor.fetchone()
            
            if student:
                student_data = {
                    "id": student[0],
                    "name": student[1],
                    "email": student[2],
                    "cwid": student[3],
                    "preferred_name": student[4],
                    "major": student[5],
                    "minor": student[6]
                }
                return Response(student_data)
            else:
                return Response({"error": "Student not found"}, status=404)
                
    def post(self, request, student_id):
        try:
            data = json.loads(request.body)
            preferred_name = data.get('preferred_name', '')
            major = data.get('major', '')
            minor = data.get('minor', '')
            
            # Update the student record
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE students
                    SET preferred_name = %s,
                        major = %s,
                        minor = %s
                    WHERE id = %s
                """, [preferred_name, major, minor, student_id])
                
            return JsonResponse({"success": True, "message": "Student details updated successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
            
    def put(self, request, student_id):
        try:
            data = json.loads(request.body)
            preferred_name = data.get('preferred_name', '')
            major = data.get('major', '')
            minor = data.get('minor', '')
            
            # Update the student record
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE students
                    SET preferred_name = %s,
                        major = %s,
                        minor = %s
                    WHERE id = %s
                """, [preferred_name, major, minor, student_id])
                
            return JsonResponse({"success": True, "message": "Student details updated successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class MeetingLogListView(APIView):
    def get(self, request, mentorship_id):
        try:
            with connection.cursor() as cursor:
                # Query to get all meeting logs for a mentorship
                cursor.execute("""
                    SELECT id, meeting_date, interest_summary, student_notes, mentor_notes
                    FROM meeting_log
                    WHERE mentorship_id = %s
                    ORDER BY meeting_date DESC
                """, [mentorship_id])
                meetings = [
                    {
                        "id": row[0],
                        "meeting_date": row[1],
                        "interest_summary": row[2],
                        "student_notes": row[3],
                        "mentor_notes": row[4]
                    }
                    for row in cursor.fetchall()
                ]
            
            return JsonResponse(meetings, safe=False)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class UpdateMeetingLogView(APIView):
    def post(self, request, meeting_id):
        try:
            # Parse JSON data
            data = json.loads(request.body)
            student_notes = data.get('student_notes')
            mentor_notes = data.get('mentor_notes')
            
            if not mentor_notes and not student_notes:
                return JsonResponse({"error": "Student notes or mentor notes are required."}, status=400)
            
            # Ensure user is logged in
            user = request.session.get('user')
            if not user:
                return JsonResponse({"error": "Not logged in."}, status=401)
            
            # Update the meeting log
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE meeting_log
                    SET student_notes = COALESCE(%s, student_notes),
                        mentor_notes = COALESCE(%s, mentor_notes)
                    WHERE id = %s
                """, [student_notes, mentor_notes, meeting_id])
                
            return JsonResponse({"success": True, "message": "Meeting log updated successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class StudentMentorshipView(APIView):
    def get(self, request, student_id):
        try:
            with connection.cursor() as cursor:
                # Query to get the mentorship ID for the given student ID
                cursor.execute("""
                    SELECT id
                    FROM mentorships
                    WHERE student_id = %s
                """, [student_id])
                mentorship = cursor.fetchone()
            
            if mentorship:
                response_data = {
                    "id": mentorship[0]
                }
            else:
                response_data = {"error": "Mentorship not found for the given student ID"}

            return JsonResponse(response_data)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class MentorDetailsView(APIView):
    def get(self, request, mentor_id):
        try:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, name, photo, title, research_areas, office, office_hours, phone, email
                    FROM mentors
                    WHERE id = %s
                """, [mentor_id])
                mentor = cursor.fetchone()
                
                if mentor:
                    mentor_data = {
                        "id": mentor[0],
                        "name": mentor[1],
                        "photo": mentor[2],
                        "title": mentor[3],
                        "research_areas": mentor[4],
                        "office": mentor[5],
                        "office_hours": mentor[6],
                        "phone": mentor[7],
                        "email": mentor[8]
                    }
                    return Response(mentor_data)
                else:
                    return Response({"error": "Mentor not found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=500)
                
    def post(self, request, mentor_id):
        try:
            data = json.loads(request.body)
            title = data.get('title', '')
            research_areas = data.get('research_areas', [])
            office = data.get('office', '')
            office_hours = data.get('office_hours', '')
            phone = data.get('phone', '')
            
            # Update the mentor record
            with connection.cursor() as cursor:
                cursor.execute("""
                    UPDATE mentors
                    SET title = %s,
                        research_areas = %s,
                        office = %s,
                        office_hours = %s,
                        phone = %s
                    WHERE id = %s
                """, [title, research_areas, office, office_hours, phone, mentor_id])
                
            return JsonResponse({"success": True, "message": "Mentor details updated successfully"})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)