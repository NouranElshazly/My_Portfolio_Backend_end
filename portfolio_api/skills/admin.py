from django.contrib import admin
from .models import Skill, SkillCategory


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    inlines = [SkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'percentage', 'is_featured', 'order')
    list_filter = ('category', 'level', 'is_featured')
    list_editable = ('order', 'is_featured', 'percentage')
