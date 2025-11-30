from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Q

from .models import Job, Application
from .forms import JobForm, ApplicationForm, JobFilterForm
from .github_client import list_user_repos, recent_activity
from django.views.decorators.cache import cache_page

def job_list(request):
    # Use a filter form to validate and access GET params
    form = JobFilterForm(request.GET)
    jobs = Job.objects.filter(is_active=True)
    q = ''
    location = ''
    job_type = ''
    skills = ''
    experience = ''
    min_salary = None
    max_salary = None
    if form.is_valid():
        q = form.cleaned_data.get('q') or ''
        location = form.cleaned_data.get('location') or ''
        job_type = form.cleaned_data.get('job_type') or ''
        skills = form.cleaned_data.get('skills') or ''

        if q:
            jobs = jobs.filter(Q(title__icontains=q) | Q(company__icontains=q) | Q(description__icontains=q))
        if location:
            jobs = jobs.filter(location__icontains=location)
        if job_type:
            jobs = jobs.filter(employment_type=job_type)
        if experience:
            jobs = jobs.filter(experience_level=experience)
        min_salary = form.cleaned_data.get('min_salary')
        max_salary = form.cleaned_data.get('max_salary')
        if min_salary is not None:
            jobs = jobs.filter(salary_min__gte=min_salary) | jobs.filter(salary_max__gte=min_salary)
        if max_salary is not None:
            jobs = jobs.filter(salary_max__lte=max_salary) | jobs.filter(salary_min__lte=max_salary)
        if skills:
            # allow comma-separated skills, match any skill token in description
            skill_list = [s.strip() for s in skills.split(',') if s.strip()]
            if skill_list:
                skill_q = Q()
                for s in skill_list:
                    skill_q |= Q(description__icontains=s) | Q(title__icontains=s)
                jobs = jobs.filter(skill_q)
    # Pagination
    from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
    page = request.GET.get('page', 1)
    paginator = Paginator(jobs.order_by('-created_at'), 10)
    try:
        jobs_page = paginator.page(page)
    except PageNotAnInteger:
        jobs_page = paginator.page(1)
    except EmptyPage:
        jobs_page = paginator.page(paginator.num_pages)

    context = {
        'jobs': jobs_page,
        'q': q,
        'location': location,
        'form': form,
        'job_type': job_type,
        'skills': skills,
        'experience': experience,
        'min_salary': min_salary,
        'max_salary': max_salary,
        'paginator': paginator,
    }
    return render(request, 'jobs/job_list.html', context)


def home(request):
    """Simple homepage showing a hero and recent jobs."""
    q = request.GET.get('q', '')
    location = request.GET.get('location', '')
    jobs = Job.objects.filter(is_active=True)[:9]
    return render(request, 'home.html', {'jobs': jobs, 'q': q, 'location': location})


def job_detail(request, pk):
    # Fetch job regardless of active state so we can show a friendly message
    job = get_object_or_404(Job, pk=pk)

    # If job is inactive, render an archived/expired page instead of 404
    if not getattr(job, 'is_active', True):
        return render(request, 'jobs/job_archived.html', {'job': job})

    applied = False
    if request.user.is_authenticated and request.user.role == 'candidate':
        applied = job.applications.filter(candidate=request.user).exists()
        if request.method == 'POST':
            form = ApplicationForm(request.POST, request.FILES)
            if form.is_valid():
                application = form.save(commit=False)
                application.job = job
                application.candidate = request.user
                application.save()
                return redirect('jobs:job_detail', pk=job.pk)
        else:
            form = ApplicationForm()
    else:
        form = None

    return render(request, 'jobs/job_detail.html', {'job': job, 'form': form, 'applied': applied})


@login_required
def job_create(request):
    if request.user.role != 'employer':
        return redirect('jobs:job_list')
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            return redirect('jobs:job_detail', pk=job.pk)
    else:
        form = JobForm()
    return render(request, 'jobs/job_form.html', {'form': form})


@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.user != job.posted_by:
        return redirect('jobs:job_detail', pk=pk)
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('jobs:job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)
    return render(request, 'jobs/job_form.html', {'form': form, 'job': job})


@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.user == job.posted_by:
        job.delete()
    return redirect('jobs:job_list')


@login_required
def my_jobs(request):
    jobs = Job.objects.filter(posted_by=request.user)
    return render(request, 'jobs/my_jobs.html', {'jobs': jobs})


@login_required
def applications_list(request):
    """Show applications for the logged-in user.

    - Employers see all applications for jobs they posted.
    - Candidates see their own applications.
    """
    if request.user.role == 'employer':
        applications = Application.objects.filter(job__posted_by=request.user).select_related('job', 'candidate')
    else:
        # candidates and other users see only their applications
        applications = Application.objects.filter(candidate=request.user).select_related('job', 'candidate')
    return render(request, 'jobs/applications.html', {'applications': applications})


@staff_member_required
def admin_approve_job(request, pk):
    """Approve a pending job (set is_active=True). Staff only."""
    job = get_object_or_404(Job, pk=pk)
    if request.method == 'POST':
        job.is_active = True
        job.save(update_fields=['is_active', 'updated_at'])
        messages.success(request, f'Job "{job.title}" approved.')
    return redirect('admin-dashboard')


@staff_member_required
def admin_reject_job(request, pk):
    """Reject a pending job (mark as inactive). Staff only."""
    job = get_object_or_404(Job, pk=pk)
    if request.method == 'POST':
        job.is_active = False
        job.save(update_fields=['is_active', 'updated_at'])
        messages.info(request, f'Job "{job.title}" rejected.')
    return redirect('admin-dashboard')


@cache_page(60 * 10)  # cache per-URL for 10 minutes
def employer_repos(request, username):
    """Fetch public repos and recent activity for a GitHub username and render.

    - Uses `GITHUB_TOKEN` from environment for higher rate limits if set.
    - Falls back to unauthenticated calls (rate-limited) if token not present.
    """
    repos = []
    activity = []
    try:
        repos = list_user_repos(username, max_repos=30)
        activity = recent_activity(username, max_events=30)
    except Exception as e:
        # Keep errors light in the UI; pass message via context
        context = {"error": str(e), "username": username}
        return render(request, 'jobs/employer_repos.html', context)

    context = {"repos": repos, "activity": activity, "username": username}
    return render(request, 'jobs/employer_repos.html', context)
