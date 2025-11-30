from django.shortcuts import render, redirect
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone
from django.contrib.auth import get_user_model, login
from django.contrib.admin.views.decorators import staff_member_required

from project.jobs.models import Job


def homepage(request):
    """Homepage view with featured jobs and latest jobs"""
    
    # Sample featured jobs (if Job model doesn't exist yet)
    featured_jobs = [
        {
            'id': 1,
            'title': 'Senior Software Engineer',
            'company': 'TechCorp',
            'job_type': 'Full-time',
            'location': 'Kathmandu',
            'salary': '150,000 - 200,000',
            'posted_date': timezone.now() - timedelta(days=2),
        },
        {
            'id': 2,
            'title': 'Product Manager',
            'company': 'StartupXYZ',
            'job_type': 'Full-time',
            'location': 'Pokhara',
            'salary': '120,000 - 150,000',
            'posted_date': timezone.now() - timedelta(days=5),
        },
        {
            'id': 3,
            'title': 'UI/UX Designer',
            'company': 'DesignHub',
            'job_type': 'Remote',
            'location': 'Nepal',
            'salary': '80,000 - 120,000',
            'posted_date': timezone.now() - timedelta(days=1),
        },
        {
            'id': 4,
            'title': 'Data Analyst',
            'company': 'DataSys',
            'job_type': 'Full-time',
            'location': 'Kathmandu',
            'salary': '100,000 - 130,000',
            'posted_date': timezone.now() - timedelta(days=3),
        },
    ]
    
    # Newspaper/latest jobs
    newspaper_jobs = [
        {
            'id': 5,
            'title': 'Frontend Developer (React)',
            'company': 'WebStudio',
            'location': 'Kathmandu',
            'description': 'Experienced React developer needed for high-traffic e-commerce platform.',
            'source': 'Republica',
        },
        {
            'id': 6,
            'title': 'DevOps Engineer',
            'company': 'CloudTech',
            'location': 'Remote',
            'description': 'Looking for DevOps engineer with Kubernetes and AWS expertise.',
            'source': 'Kathmandu Post',
        },
        {
            'id': 7,
            'title': 'Business Analyst',
            'company': 'ConsultPro',
            'location': 'Lalitpur',
            'description': 'Business analyst for financial services consulting firm.',
            'source': 'Himalayan Times',
        },
        {
            'id': 8,
            'title': 'Content Writer',
            'company': 'MediaHub',
            'location': 'Nepal',
            'description': 'Creative content writer for digital marketing campaigns.',
            'source': 'My Republica',
        },
        {
            'id': 9,
            'title': 'Graphic Designer',
            'company': 'CreativeStudio',
            'location': 'Kathmandu',
            'description': 'Graphic designer for branding and marketing collateral.',
            'source': 'Ekantipur',
        },
        {
            'id': 10,
            'title': 'Sales Executive',
            'company': 'SalesForce',
            'location': 'Bhaktapur',
            'description': 'Sales executive for B2B software solutions.',
            'source': 'Nepal News',
        },
    ]
    
    # Try to load from database if Job model exists
    try:
        from users.models import Job
        featured_jobs = Job.objects.all()[:4]
        newspaper_jobs = Job.objects.all()[4:10]
        total_jobs = Job.objects.count()
        companies = Job.objects.values('company').distinct().count()
        cities = Job.objects.values('location').distinct().count()
    except:
        total_jobs = len(featured_jobs) + len(newspaper_jobs)
        companies = len(set(j['company'] for j in featured_jobs + newspaper_jobs))
        cities = len(set(j['location'] for j in featured_jobs + newspaper_jobs))
    
    context = {
        'featured_jobs': featured_jobs,
        'newspaper_jobs': newspaper_jobs,
        'total_jobs': total_jobs,
        'companies': companies,
        'cities': cities,
    }
    return render(request, 'index.html', context)


@staff_member_required
def admin_dashboard(request):
    """Admin dashboard view with basic metrics and pending jobs.

    Accessible only to staff users.
    """
    today = timezone.now().date()
    User = get_user_model()

    total_users = User.objects.count()
    total_employers = User.objects.filter(role='employer').count()
    jobs_count = Job.objects.count()
    pending_count = Job.objects.filter(is_active=False).count()

    pending_jobs = Job.objects.filter(is_active=False).order_by('-created_at')[:50]
    
    # Get list of other staff accounts for account switching
    other_staff = User.objects.filter(is_staff=True).exclude(id=request.user.id).order_by('email')[:10]

    context = {
        'today': today,
        'total_users': total_users,
        'total_employers': total_employers,
        'jobs_count': jobs_count,
        'pending_count': pending_count,
        'pending_jobs': pending_jobs,
        'other_staff': other_staff,
    }
    return render(request, 'admin_dashboard.html', context)


@staff_member_required
def admin_switch_account(request, user_id):
    """Switch to another staff account (for testing only). No permissions change."""
    User = get_user_model()
    target_user = User.objects.get(id=user_id, is_staff=True)
    
    # Log in as target user (no password required for staff testing)
    login(request, target_user, backend='django.contrib.auth.backends.ModelBackend')
    
    return redirect('admin-dashboard')
