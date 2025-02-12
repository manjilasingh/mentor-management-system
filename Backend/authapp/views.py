from django.core.mail import send_mail
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import OTP
import random

@api_view(['POST'])
def generate_otp(request):
    email = request.data.get('email')
    if not email.endswith('@crimson.ua.edu'):
        return Response({'error': 'Only crimson.ua.edu emails are allowed'}, status=400)

    # Generate a 6-digit OTP
    otp_code = str(random.randint(100000, 999999))

    # Save OTP to the database
    OTP.objects.update_or_create(email=email, defaults={'otp': otp_code})

    # Send OTP via email
    send_mail(
        'Your OTP for Login',
        f'Your OTP is: {otp_code}',
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )

    return Response({'message': 'OTP sent successfully'})

@api_view(['POST'])
def verify_otp(request):
    email = request.data.get('email')
    otp = request.data.get('otp')

    try:
        otp_record = OTP.objects.get(email=email, otp=otp)
         # Debugging print statements
        print(f"Email: {email}, OTP: {otp}")
        print(f"Stored OTP: {otp_record.otp}, Created At: {otp_record.created_at}")

        if otp_record.is_expired():
            otp_record.delete() 
            return Response({'error': 'OTP hhhas expired'}, status=400)

        # Log the user in (e.g., generate a token or session)
        otp_record.delete()  # Clear the OTP after successful verification
        return Response({'message': 'Login successful'})

    except OTP.DoesNotExist:
        return Response({'error': 'Invalid OTP'}, status=400)