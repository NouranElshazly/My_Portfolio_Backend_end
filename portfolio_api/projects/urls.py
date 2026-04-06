from django.urls import path
from .views import (
    ProjectListView,
    ProjectDetailView,
    FeaturedProjectsView,
    TechnologyListView,
)

urlpatterns = [
    path('', ProjectListView.as_view(), name='project-list'),
    path('featured/', FeaturedProjectsView.as_view(), name='featured-projects'),
    path('technologies/', TechnologyListView.as_view(), name='technology-list'),
    path('<slug:slug>/', ProjectDetailView.as_view(), name='project-detail'),
]
