from rest_framework import generics
from .models import Skill, SkillCategory
from .serializers import SkillSerializer, SkillCategorySerializer


class SkillCategoryListView(generics.ListAPIView):
    """All skill categories with their skills nested inside."""
    serializer_class = SkillCategorySerializer
    queryset = SkillCategory.objects.prefetch_related('skills').all()


class SkillListView(generics.ListAPIView):
    """Flat list of all skills."""
    serializer_class = SkillSerializer
    queryset = Skill.objects.select_related('category').all()


class FeaturedSkillsView(generics.ListAPIView):
    """Featured skills only."""
    serializer_class = SkillSerializer
    queryset = Skill.objects.filter(is_featured=True)
