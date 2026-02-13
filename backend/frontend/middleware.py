from django.shortcuts import redirect
from django.db import connection


class LoginRequiredMiddleware:
    """Check that request.session['user'] exists for protected paths."""

    EXEMPT_PREFIXES = (
        '/login/',
        '/logout/',
        '/static/',
        '/admin/',
        '/api/',
        '/authapp/',
        '/unauthorized/',
    )

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        # Allow exempt paths
        if any(path.startswith(prefix) for prefix in self.EXEMPT_PREFIXES):
            return self.get_response(request)

        # Allow the exact login path (without trailing slash too)
        if path == '/login' or path == '/login/':
            return self.get_response(request)

        # Check session
        user = request.session.get('user')
        if not user:
            return redirect('/login/')

        return self.get_response(request)


class RoleMiddleware:
    """Enforce role-based access: students can only access /student/ paths,
    mentors can only access /mentor/ paths."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        # Only check role for /student/ and /mentor/ paths
        if not (path.startswith('/student/') or path.startswith('/mentor/')):
            return self.get_response(request)

        user = request.session.get('user')
        if not user:
            return redirect('/login/')

        email = user.get('email')
        if not email:
            return redirect('/login/')

        # Determine user role
        role = None
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM students WHERE email = %s", [email])
            if cursor.fetchone():
                role = 'student'
            else:
                cursor.execute("SELECT id FROM mentors WHERE email = %s", [email])
                if cursor.fetchone():
                    role = 'mentor'

        if role is None:
            return redirect('/login/?error=unauthorized&message=Your+email+is+not+registered+in+our+system.+Please+contact+Dr.+Anderson.')

        # Enforce access
        if role == 'student' and path.startswith('/mentor/'):
            from django.shortcuts import render
            return render(request, 'frontend/unauthorized.html', {
                'message': 'As a student, you do not have access to mentor pages.'
            }, status=403)

        if role == 'mentor' and path.startswith('/student/'):
            from django.shortcuts import render
            return render(request, 'frontend/unauthorized.html', {
                'message': 'As a mentor, you do not have access to student pages.'
            }, status=403)

        # Store role in request for use in views
        request.user_role = role
        request.user_email = email

        return self.get_response(request)
