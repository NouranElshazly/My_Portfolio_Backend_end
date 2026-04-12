from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Project, Technology
from .serializers import (
    ProjectListSerializer,
    ProjectDetailSerializer,
    TechnologySerializer,
)


class ProjectListView(generics.ListAPIView):
    """List all projects with optional filtering."""
    serializer_class = ProjectListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'is_featured']
    search_fields = ['title', 'description', 'technologies__name']
    ordering_fields = ['order', 'created_at']

    def get_queryset(self):
        return Project.objects.prefetch_related('technologies', 'images').all()


class ProjectDetailView(generics.RetrieveAPIView):
    """Retrieve a single project by slug."""
    serializer_class = ProjectDetailSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        return Project.objects.prefetch_related('technologies', 'images').all()


class FeaturedProjectsView(generics.ListAPIView):
    """Return only featured projects."""
    serializer_class = ProjectListSerializer

    def get_queryset(self):
        return Project.objects.filter(is_featured=True).prefetch_related('technologies')


class TechnologyListView(generics.ListAPIView):
    """List all technologies."""
    serializer_class = TechnologySerializer
    queryset = Technology.objects.all()
