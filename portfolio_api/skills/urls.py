from django.urls import path
from .views import SkillCategoryListView, SkillListView, FeaturedSkillsView

urlpatterns = [
    path('', SkillListView.as_view(), name='skill-list'),
    path('categories/', SkillCategoryListView.as_view(), name='skill-categories'),
    path('featured/', FeaturedSkillsView.as_view(), name='featured-skills'),
]
