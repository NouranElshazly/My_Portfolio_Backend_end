from django.db import models


class AboutProfile(models.Model):
    """Single profile record for the portfolio owner."""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, help_text="e.g. Full Stack Developer")
    bio = models.TextField()
    bio_short = models.CharField(max_length=300, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=100, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    resume_url = models.URLField(blank=True)
    avatar = models.ImageField(upload_to='avatar/', blank=True, null=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True, help_text="Available for hire")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'About Profile'

    def __str__(self):
        return self.name
