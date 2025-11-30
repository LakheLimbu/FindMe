from django.db import models
from django.conf import settings


class Job(models.Model):
    EMPLOYMENT_CHOICES = (
        ('full-time', 'Full Time'),
        ('part-time', 'Part Time'),
        ('contract', 'Contract'),
    )

    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    # Add numeric salary fields for filtering (nullable for backward compatibility)
    salary = models.CharField(max_length=100, blank=True)
    salary_min = models.IntegerField(null=True, blank=True)
    salary_max = models.IntegerField(null=True, blank=True)
    EXPERIENCE_LEVELS = (
        ('', 'Any'),
        ('fresher', 'Fresher'),
        ('junior', 'Junior'),
        ('mid', 'Mid Level'),
        ('senior', 'Senior'),
    )
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS, blank=True)
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_CHOICES, default='full-time')
    posted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='jobs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['company']),
        ]

    def __str__(self):
        return f"{self.title} at {self.company}"


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    candidate = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    cover_letter = models.TextField(blank=True)
    cv = models.FileField(upload_to='cvs/')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Application by {self.candidate} for {self.job}"
