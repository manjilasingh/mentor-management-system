import requests
import os
from django.shortcuts import redirect
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse
from django.db import connection
from django.utils.decorators import method_decorator


@api_view(['GET'])
def microsoft_login(request):
    request.session.flush()
    auth_url = (
        f"https://login.microsoftonline.com/{settings.MICROSOFT_TENANT_ID}/oauth2/v2.0/authorize?"
        f"client_id={settings.MICROSOFT_CLIENT_ID}&" 
        f"response_type=code&"
        f"redirect_uri={settings.MICROSOFT_REDIRECT_URI}&"
        f"response_mode=query&"
        f"scope=openid profile email User.Read"
    )
    return redirect(auth_url)

@api_view(['GET'])
def microsoft_callback(request):
    code = request.GET.get('code')
    if not code:
        return redirect(f'https://{os.getenv("IP")}:3000/login?error=missing_code')

    token_url = f"https://login.microsoftonline.com/{settings.MICROSOFT_TENANT_ID}/oauth2/v2.0/token"
    data = {
        "client_id": settings.MICROSOFT_CLIENT_ID,
        "client_secret": settings.MICROSOFT_CLIENT_SECRET,
        "code": code,
        "redirect_uri": settings.MICROSOFT_REDIRECT_URI,
        "grant_type": "authorization_code",
    }

    try:
        # Exchange authorization code for an access token
        response = requests.post(token_url, data=data)
        response.raise_for_status()
        token_data = response.json()
        access_token = token_data.get('access_token')

        if not access_token:
            return redirect(f'https://{os.getenv("IP")}:3000/login?error=no_access_token')

    except requests.exceptions.RequestException as e:
        print(f"Token exchange error: {str(e)}")
        return redirect(f'https://{os.getenv("IP")}:3000/login?error=token_exchange')

    try:
        # Fetch user profile from Microsoft Graph API
        profile_response = requests.get(
            "https://graph.microsoft.com/v1.0/me",
            headers={"Authorization": f"Bearer {access_token}"},
        )
        profile_response.raise_for_status()
        user_profile = profile_response.json()
         # Store user information in the session
        request.session['user'] = {
            'email': user_profile.get('mail'),
            'name': user_profile.get('displayName'),
            'access_token': access_token,  # Optional: Store the access token if needed
        }
        # Save the session
        request.session.save()

        # Get the user's email
        email = user_profile.get('mail')
        
        # Check if the email is in the students table
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE email = %s", [email])
            student = cursor.fetchone()
            
            if student:
                # Redirect students to the student dashboard
                return redirect(f'https://{os.getenv("IP")}:3000/student/getting-started')
            
            # Check if the email is in the mentors table
            cursor.execute("SELECT id FROM mentors WHERE email = %s", [email])
            mentor = cursor.fetchone()
            
            if mentor:
                # Redirect mentors to the getting-started page
                return redirect(f'https://{os.getenv("IP")}:3000/mentor/getting-started')
            
            # If not found in either table, log out and redirect to login page with warning
            # Clear the session
            request.session.flush()
            return redirect(f'https://{os.getenv("IP")}:3000/login?error=unauthorized&message=Your%20email%20is%20not%20registered%20in%20our%20system.%20Please%20contact%20Dr.%20Anderson.')

    except requests.exceptions.RequestException as e:
        print(f"Profile fetch error: {str(e)}")
        return redirect(f'https://{os.getenv("IP")}:3000/login?error=profile_fetch')

    # Fallback redirect to frontend application
    return redirect(f'https://{os.getenv("IP")}:3000/')

@api_view(['GET'])
def get_mentor_details(request):
    # Check if the user is logged in
    user = request.session.get('user')
    if not user:
        return JsonResponse({"error": "Not logged in."}, status=401)

    email = user['email']

    try:
        # Fetch the list of students
        students_response = requests.get(f'https://{os.getenv("IP")}:8000/api/students/', verify=False) # development only!!!
        if not students_response.ok:
            return JsonResponse({"error": "Failed to fetch students."}, status=500)

        students = students_response.json()

        # Find the student with the matching email
        student = next((s for s in students if s['email'] == email), None)
        if not student:
            return JsonResponse({"error": "Student not found."}, status=404)

        # Fetch the mentor details for the student
        mentor_response = requests.get(f'https://{os.getenv("IP")}:8000/api/student/{student["id"]}/mentor/', verify=False) # development only!!!
        if not mentor_response.ok:
            return JsonResponse({"error": "Failed to fetch mentor details."}, status=500)

        mentor = mentor_response.json()
        return JsonResponse(mentor)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@api_view(['GET'])
def check_student_exists(request):
    # Check if the user is logged in
    user = request.session.get('user')
    if not user:
        return JsonResponse({"error": "Not logged in."}, status=401)

    email = user['email']

    try:
        # Fetch the list of students
        students_response = requests.get(f'https://{os.getenv("IP")}:8000/api/students/', verify=False) # development only!!!
        if not students_response.ok:
            return JsonResponse({"error": "Failed to fetch students."}, status=500)

        students = students_response.json()

        # Find the student with the matching email
        student = next((s for s in students if s['email'] == email), None)
        
        # Return true if the student is found
        return JsonResponse({"exists": bool(student)})

    except Exception as e:
        return JsonResponse({"exists": False, "error": str(e)}, status=500)

@api_view(['GET'])
def logout(request):
    # Clear the session
    request.session.flush()
    return redirect(f'https://{os.getenv("IP")}:3000/login')

@api_view(['GET'])
def debug_session(request):
    return Response({"session": request.session.get('user')})

@api_view(['GET'])
def check_user_role(request):
    # Check if the user is logged in
    user = request.session.get('user')
    if not user:
        return JsonResponse({"error": "Not logged in."}, status=401)

    email = user['email']

    try:
        # Check if the email is in the students table
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE email = %s", [email])
            student = cursor.fetchone()
            
            if student:
                return JsonResponse({"role": "student", "id": student[0]})
            
            # Check if the email is in the mentors table
            cursor.execute("SELECT id FROM mentors WHERE email = %s", [email])
            mentor = cursor.fetchone()
            
            if mentor:
                return JsonResponse({"role": "mentor", "id": mentor[0]})
            
            # If not found in either table
            return JsonResponse({"role": "unauthorized", "message": "Please contact Dr. Anderson"})
            
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

@api_view(['GET'])
def get_current_mentor(request):
    # Check if the user is logged in
    user = request.session.get('user')
    if not user:
        return JsonResponse({"error": "Not logged in."}, status=401)

    email = user['email']

    try:
        # Check if the email is in the mentors table
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM mentors WHERE email = %s", [email])
            mentor = cursor.fetchone()
            
            if mentor:
                mentor_id = mentor[0]
                # Fetch the mentor's details
                mentor_response = requests.get(f'https://{os.getenv("IP")}:8000/api/mentor/{mentor_id}/details/', verify=False)
                if not mentor_response.ok:
                    return JsonResponse({"error": "Failed to fetch mentor details."}, status=500)

                return JsonResponse(mentor_response.json())
            else:
                return JsonResponse({"error": "User is not a mentor."}, status=403)
            
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)