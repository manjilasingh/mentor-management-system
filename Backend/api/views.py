from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Mentorship, Meeting
from .serializers import MentorshipSerializer, MeetingSerializer

class MentorshipViewSet(viewsets.ModelViewSet):
    """
    Allows viewing and editing of Mentorship objects.
    """
    queryset = Mentorship.objects.all()
    serializer_class = MentorshipSerializer
    permission_classes = [IsAuthenticated]

class MeetingViewSet(viewsets.ModelViewSet):
    """
    Allows viewing and editing of Meeting records.
    """
    queryset = Meeting.objects.all()
    serializer_class = MeetingSerializer
    permission_classes = [IsAuthenticated]
