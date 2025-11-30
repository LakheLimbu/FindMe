from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone


class UserManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError('The given email must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('candidate', 'Candidate'),
        ('employer', 'Employer'),
    )

    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, blank=True)
    github_username = models.CharField(max_length=39, blank=True, null=True,
                                       help_text="Optional GitHub username for profile verification")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='candidate')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    
    # Email verification
    is_email_verified = models.BooleanField(default=False, help_text='Has user verified their email?')
    email_verified_at = models.DateTimeField(null=True, blank=True)
    
    # Last login tracking
    last_login = models.DateTimeField(null=True, blank=True, help_text='Track last successful login')

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

    # Backwards-compatible properties for code/templates that expect first_name/last_name
    @property
    def first_name(self):
        if self.full_name:
            return self.full_name.split()[0]
        return ''

    @first_name.setter
    def first_name(self, value):
        # Preserve existing last name when setting first_name where possible
        parts = (self.full_name or '').split()
        last = ' '.join(parts[1:]) if len(parts) > 1 else ''
        self.full_name = f"{value} {last}".strip()

    @property
    def last_name(self):
        if self.full_name:
            parts = self.full_name.split()
            return ' '.join(parts[1:]) if len(parts) > 1 else ''
        return ''

    @last_name.setter
    def last_name(self, value):
        first = self.first_name or ''
        self.full_name = f"{first} {value}".strip()
    
    def mark_email_verified(self):
        """Mark email as verified"""
        self.is_email_verified = True
        self.email_verified_at = timezone.now()
        self.save(update_fields=['is_email_verified', 'email_verified_at'])
    
    def update_last_login(self):
        """Update last login timestamp"""
        self.last_login = timezone.now()
        self.save(update_fields=['last_login'])
    
    def get_profile_completion_percentage(self):
        """
        Calculate profile completion percentage (0-100).
        Checks: email verified, full name, profile fields, experience, education, skills.
        """
        completion_items = []
        
        # 1. Email verification (important - 15%)
        completion_items.append({
            'weight': 15,
            'completed': self.is_email_verified
        })
        
        # 2. Full name (10%)
        completion_items.append({
            'weight': 10,
            'completed': bool(self.full_name and len(self.full_name.strip()) > 0)
        })
        
        # 3. Profile information (25%)
        profile = getattr(self, 'profile', None)
        profile_fields = ['mobile', 'dob', 'gender', 'city']
        profile_completed = 0
        if profile:
            for field in profile_fields:
                if getattr(profile, field, None):
                    profile_completed += 1
        profile_score = (profile_completed / len(profile_fields)) * 25 if profile else 0
        completion_items.append({
            'weight': 25,
            'completed': profile_completed > 0,
            'score': profile_score
        })
        
        # 4. Experience (20%)
        has_experience = self.experiences.filter(
            company__isnull=False,
            title__isnull=False,
            years__isnull=False
        ).exists()
        completion_items.append({
            'weight': 20,
            'completed': has_experience
        })
        
        # 5. Education (20%)
        has_education = self.educations.filter(
            institution__isnull=False,
            degree__isnull=False,
            year_graduated__isnull=False
        ).exists()
        completion_items.append({
            'weight': 20,
            'completed': has_education
        })
        
        # 6. Skills/Bio (10%)
        additional_info = getattr(self, 'additional_info', None)
        has_skills = additional_info and (
            bool(additional_info.skills and additional_info.skills.strip()) or 
            bool(additional_info.bio and additional_info.bio.strip())
        )
        completion_items.append({
            'weight': 10,
            'completed': bool(has_skills)
        })
        
        # Calculate total
        total_percentage = 0
        for item in completion_items:
            if 'score' in item:
                total_percentage += item['score']
            elif item['completed']:
                total_percentage += item['weight']
        
        return int(min(total_percentage, 100))
    
    def get_profile_completion_details(self):
        """
        Get detailed breakdown of profile completion.
        Returns dict with completion status for each section.
        """
        profile = getattr(self, 'profile', None)
        additional_info = getattr(self, 'additional_info', None)
        
        return {
            'email_verified': self.is_email_verified,
            'full_name': bool(self.full_name and len(self.full_name.strip()) > 0),
            'profile_info': bool(profile and (profile.mobile or profile.dob or profile.gender or profile.city)),
            'experience': self.experiences.filter(
                company__isnull=False,
                title__isnull=False,
                years__isnull=False
            ).exists(),
            'education': self.educations.filter(
                institution__isnull=False,
                degree__isnull=False,
                year_graduated__isnull=False
            ).exists(),
            'skills': bool(additional_info and (additional_info.skills or additional_info.bio)),
        }


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    middle_name = models.CharField(max_length=150, blank=True)
    district = models.ForeignKey('District', null=True, blank=True, on_delete=models.SET_NULL, related_name='profiles')
    municipality = models.ForeignKey('Municipality', null=True, blank=True, on_delete=models.SET_NULL, related_name='profiles')
    city = models.CharField(max_length=150, blank=True)
    dob = models.DateField(null=True, blank=True)
    mobile = models.CharField(max_length=30, blank=True)
    license = models.CharField(max_length=10, blank=True)
    vehicle = models.CharField(max_length=10, blank=True)
    industry = models.CharField(max_length=100, blank=True)
    job_type = models.CharField(max_length=50, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    expected_salary = models.CharField(max_length=50, blank=True)
    objective = models.TextField(blank=True)

    def __str__(self):
        return f"Profile for {self.user.email}"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def ensure_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


class Experience(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=200, blank=True)
    title = models.CharField(max_length=200, blank=True)
    years = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} @ {self.company} ({self.user.email})"


class Education(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=250, blank=True)
    degree = models.CharField(max_length=200, blank=True)
    year_graduated = models.PositiveIntegerField(null=True, blank=True)
    # New: store full graduation date (optional). Keep `year_graduated` for compatibility.
    graduation_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institution} ({self.user.email})"

    def save(self, *args, **kwargs):
        """Ensure `year_graduated` stays in sync with `graduation_date` when provided."""
        if self.graduation_date and (not self.year_graduated or self.year_graduated != self.graduation_date.year):
            try:
                self.year_graduated = self.graduation_date.year
            except Exception:
                pass
        super().save(*args, **kwargs)


class AdditionalInfo(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='additional_info')
    skills = models.CharField(max_length=500, blank=True, help_text='Comma separated skills')
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"AdditionalInfo for {self.user.email}"


class Province(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class District(models.Model):
    name = models.CharField(max_length=120, unique=True)
    province = models.ForeignKey(Province, null=True, blank=True, on_delete=models.SET_NULL, related_name='districts')

    def __str__(self):
        return self.name


class Municipality(models.Model):
    name = models.CharField(max_length=150)
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='municipalities')

    class Meta:
        unique_together = ('name', 'district')

    def __str__(self):
        return f"{self.name} ({self.district.name})"


class EmailVerificationToken(models.Model):
    """Store email verification tokens with expiry"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='email_verification_token')
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    def is_valid(self):
        """Check if token is still valid"""
        return timezone.now() < self.expires_at
    
    def __str__(self):
        return f"Verification token for {self.user.email}"

