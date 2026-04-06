from rest_framework import serializers
from .models import Skill, SkillCategory


class SkillSerializer(serializers.ModelSerializer):
    level_display = serializers.CharField(source='get_level_display', read_only=True)

    class Meta:
        model = Skill
        fields = ['id', 'name', 'icon', 'level', 'level_display', 'percentage', 'is_featured', 'order']


class SkillCategorySerializer(serializers.ModelSerializer):
    skills = SkillSerializer(many=True, read_only=True)

    class Meta:
        model = SkillCategory
        fields = ['id', 'name', 'order', 'skills']
