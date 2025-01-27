from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MentorshipViewSet, MeetingViewSet

router = DefaultRouter()
router.register(r'mentorships', MentorshipViewSet, basename='mentorship')
router.register(r'meetings', MeetingViewSet, basename='meeting')

urlpatterns = [
    path('', include(router.urls)),
]
