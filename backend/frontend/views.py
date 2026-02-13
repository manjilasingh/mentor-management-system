import json
from datetime import datetime
from django.shortcuts import render, redirect
from django.db import connection
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


# ---------- helpers ----------

def _get_user_role_and_id(email):
    """Return (role, id) tuple for the given email."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT id FROM students WHERE email = %s", [email])
        row = cursor.fetchone()
        if row:
            return 'student', row[0]
        cursor.execute("SELECT id FROM mentors WHERE email = %s", [email])
        row = cursor.fetchone()
        if row:
            return 'mentor', row[0]
    return None, None


# ---------- auth pages ----------

def login_view(request):
    return render(request, 'frontend/login.html', {
        'error': request.GET.get('error', ''),
        'message': request.GET.get('message', ''),
    })


def logout_view(request):
    request.session.flush()
    return render(request, 'frontend/logout.html')


def home_redirect(request):
    user = request.session.get('user')
    if not user:
        return redirect('/login/')

    email = user.get('email')
    role, _ = _get_user_role_and_id(email)

    if role == 'mentor':
        return redirect('/mentor/getting-started/')
    elif role == 'student':
        return redirect('/student/getting-started/')
    else:
        return redirect('/login/')


def unauthorized_view(request):
    message = request.GET.get('message', 'Please contact Dr. Anderson')
    return render(request, 'frontend/unauthorized.html', {'message': message})


# ---------- student views ----------

def student_getting_started(request):
    return render(request, 'frontend/student/getting_started.html')


def student_meet_my_mentor(request):
    user = request.session.get('user')
    email = user['email']

    mentor = None
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT m.id, m.name, m.photo, m.title, m.research_areas,
                   m.office, m.office_hours, m.phone, m.email
            FROM students s
            JOIN mentorships ms ON ms.student_id = s.id
            JOIN mentors m ON ms.faculty_id = m.id
            WHERE s.email = %s
        """, [email])
        row = cursor.fetchone()
        if row:
            mentor = {
                'id': row[0], 'name': row[1], 'photo': row[2],
                'title': row[3], 'research_areas': row[4],
                'office': row[5], 'office_hours': row[6],
                'phone': row[7], 'email': row[8],
            }

    return render(request, 'frontend/student/meet_my_mentor.html', {'mentor': mentor})


def student_mentor_directory(request):
    mentors = []
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, photo, title, research_areas, office, office_hours, phone, email
            FROM mentors
        """)
        for row in cursor.fetchall():
            mentors.append({
                'id': row[0], 'name': row[1], 'photo': row[2],
                'title': row[3], 'research_areas': row[4] or [],
                'office': row[5], 'office_hours': row[6],
                'phone': row[7], 'email': row[8],
            })

    return render(request, 'frontend/student/mentor_directory.html', {'mentors': mentors})


def student_meeting_log(request):
    user = request.session.get('user')
    email = user['email']

    # Fetch student details to pre-populate the form
    student = None
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, email, cwid, preferred_name, major, minor
            FROM students WHERE email = %s
        """, [email])
        row = cursor.fetchone()
        if row:
            student = {
                'id': row[0], 'name': row[1], 'email': row[2],
                'cwid': row[3], 'preferred_name': row[4],
                'major': row[5], 'minor': row[6],
            }

    return render(request, 'frontend/student/meeting_log.html', {
        'student': student,
    })


def student_my_profile(request):
    user = request.session.get('user')
    email = user['email']

    student = None
    student_id = None
    with connection.cursor() as cursor:
        cursor.execute("SELECT id FROM students WHERE email = %s", [email])
        row = cursor.fetchone()
        if row:
            student_id = row[0]

        if student_id:
            cursor.execute("""
                SELECT id, name, email, cwid, preferred_name, major, minor
                FROM students WHERE id = %s
            """, [student_id])
            row = cursor.fetchone()
            if row:
                student = {
                    'id': row[0], 'name': row[1], 'email': row[2],
                    'cwid': row[3], 'preferred_name': row[4],
                    'major': row[5], 'minor': row[6],
                }

    return render(request, 'frontend/student/my_profile.html', {
        'student': student,
        'student_id': student_id,
    })


# ---------- mentor views ----------

def mentor_dashboard(request):
    return render(request, 'frontend/mentor/dashboard.html')


def mentor_getting_started(request):
    return render(request, 'frontend/mentor/getting_started.html')


def mentor_all_students(request):
    students = []
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT s.id, s.name, s.email, s.cwid, s.preferred_name, s.major, s.minor,
                   m.name as mentor_name
            FROM students s
            LEFT JOIN mentorships ms ON ms.student_id = s.id
            LEFT JOIN mentors m ON ms.faculty_id = m.id
        """)
        for row in cursor.fetchall():
            students.append({
                'id': row[0], 'name': row[1], 'email': row[2],
                'cwid': row[3], 'preferred_name': row[4],
                'major': row[5], 'minor': row[6],
                'mentor_name': row[7] or 'No mentor assigned',
            })

    return render(request, 'frontend/mentor/all_students.html', {
        'students': students,
        'students_json': json.dumps(students),
    })


def mentor_my_students(request):
    user = request.session.get('user')
    email = user['email']

    students = []
    with connection.cursor() as cursor:
        # Get students assigned to this mentor (by mentor email)
        cursor.execute("""
            SELECT s.id, s.name, s.email, s.cwid, s.preferred_name, s.major, s.minor
            FROM students s
            JOIN mentorships ms ON ms.student_id = s.id
            JOIN mentors m ON ms.faculty_id = m.id
            WHERE m.email = %s
        """, [email])
        for row in cursor.fetchall():
            students.append({
                'id': row[0], 'name': row[1], 'email': row[2],
                'cwid': row[3], 'preferred_name': row[4],
                'major': row[5], 'minor': row[6],
            })

    return render(request, 'frontend/mentor/my_students.html', {
        'students': students,
        'students_json': json.dumps(students),
    })


def mentor_profile(request):
    user = request.session.get('user')
    email = user['email']

    mentor = None
    mentor_id = None
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, name, photo, title, research_areas, office, office_hours, phone, email
            FROM mentors WHERE email = %s
        """, [email])
        row = cursor.fetchone()
        if row:
            mentor_id = row[0]
            mentor = {
                'id': row[0], 'name': row[1], 'photo': row[2],
                'title': row[3], 'research_areas': row[4] or [],
                'office': row[5], 'office_hours': row[6],
                'phone': row[7], 'email': row[8],
            }

    return render(request, 'frontend/mentor/profile.html', {
        'mentor': mentor,
        'mentor_id': mentor_id,
        'mentor_json': json.dumps(mentor) if mentor else 'null',
    })
