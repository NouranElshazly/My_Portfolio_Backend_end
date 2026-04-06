from django.urls import path
from .about_views import AboutProfileView

urlpatterns = [
    path('', AboutProfileView.as_view(), name='about-profile'),
]
