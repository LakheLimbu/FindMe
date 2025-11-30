from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import User
from .forms import UserCreationForm, LoginForm, ProfileForm, SettingsForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.utils.http import url_has_allowed_host_and_scheme
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
try:
    from social_django.models import UserSocialAuth
except Exception:
    UserSocialAuth = None


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Send verification email
            send_verification_email(user, request)
            login(request, user)
            messages.success(request, 'Registration successful! Check your email to verify your account.')
            return redirect('users:dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            remember_me = form.cleaned_data.get('remember_me', False)
            user = authenticate(request, email=email, password=password)
            if user:
                login(request, user)
                
                # Handle "remember me" - set session to persist for 30 days
                if remember_me:
                    request.session.set_expiry(30 * 24 * 60 * 60)  # 30 days in seconds
                else:
                    request.session.set_expiry(0)  # Browser session (closes when browser closes)
                
                # Track last login
                user.update_last_login()
                
                # Respect `next` parameter if present and safe
                next_url = request.POST.get('next') or request.GET.get('next')
                if next_url and next_url.startswith('/'):
                    return redirect(next_url)
                return redirect('users:dashboard')
            else:
                messages.error(request, 'Invalid credentials')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('jobs:job_list')


@login_required
def dashboard(request):
    # Load dropdown lists; districts now come from DB so they are editable in admin.
    from .models import District
    districts = list(District.objects.order_by('name').values_list('name', flat=True))

    # Keep small defaults for items that are not yet modelled
    municipalities = [
        'Kathmandu Metropolitan', 'Lalitpur Metropolitan', 'Bhaktapur Municipality', 'Pokhara Metropolitan'
    ]
    industries = [
        'IT/Software', 'Healthcare', 'Manufacturing', 'Education', 'Retail', 'Finance'
    ]
    job_types = [
        'Full-time', 'Part-time', 'Contract', 'Internship', 'Temporary'
    ]
    salaries = [
        'Negotiable', 'Below 15,000', '15,000-30,000', '30,000-50,000', '50,000+'
    ]

    context = {
        'districts': districts,
        'municipalities': municipalities,
        'industries': industries,
        'job_types': job_types,
        'salaries': salaries,
    }

    if request.user.role == 'employer':
        return render(request, 'users/dashboard_employer.html', context)

    # Handle form POST on candidate dashboard: validate server-side and save
    if request.method == 'POST':
        from .forms import CandidatePersonalForm
        # ensure profile exists (form.instance)
        profile = getattr(request.user, 'profile', None)
        if profile is None:
            from .models import Profile
            profile = Profile.objects.create(user=request.user)

        form = CandidatePersonalForm(request.POST, instance=profile, user=request.user)
        if form.is_valid():
            form.save(commit=True, user=request.user)
            messages.success(request, 'Personal details saved.')
            return redirect('users:profile_step', step='experience')
        else:
            # validation failed; allow template to render form with errors
            context['form'] = form
            return render(request, 'users/dashboard_candidate.html', context)

    # GET: ensure a CandidatePersonalForm is available for rendering
    from .forms import CandidatePersonalForm
    profile = getattr(request.user, 'profile', None)
    if profile is None:
        from .models import Profile
        profile = Profile.objects.create(user=request.user)
    context['form'] = CandidatePersonalForm(instance=profile, user=request.user)

    return render(request, 'users/dashboard_candidate.html', context)


@login_required
def municipality_list(request):
    """AJAX endpoint: return municipalities for a given district id.

    Query param: `district_id` (int). Returns JSON list of {id, name}.
    """
    from .models import Municipality
    district_id = request.GET.get('district_id')
    if not district_id:
        return JsonResponse({'results': []})
    try:
        qs = Municipality.objects.filter(district_id=int(district_id)).order_by('name')
    except Exception:
        return JsonResponse({'results': []})
    results = [{'id': m.id, 'name': m.name} for m in qs]
    return JsonResponse({'results': results})


@login_required
@require_http_methods(["GET", "POST"])
def profile_view(request):
    """Simple profile view: shows a minimal profile page for the logged-in user.

    For now this only renders a template. If POST data is present we update
    `user.full_name` as a minimal example and redirect back to profile.
    """
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('users:profile')
    else:
        form = ProfileForm(instance=request.user)

    # Fetch connected social accounts if social_django is available
    social_accounts = []
    if UserSocialAuth is not None:
        try:
            social_accounts = list(UserSocialAuth.objects.filter(user=request.user))
        except Exception as e:
            # Could be OperationalError if social_django tables/migrations aren't applied.
            # Log a warning and continue without social accounts so profile still renders.
            import logging
            logging.getLogger(__name__).warning("Unable to load social accounts: %s", e)
            social_accounts = []

    return render(request, 'users/profile.html', {'user': request.user, 'form': form, 'social_accounts': social_accounts})


@login_required
@require_http_methods(["POST"])
def unlink_social(request, provider):
    """Unlink a social account (provider) from the logged-in user.

    This will remove the UserSocialAuth entry for the user/provider.
    """
    if UserSocialAuth is None:
        return redirect('users:profile')
    # find the association
    usa = UserSocialAuth.objects.filter(user=request.user, provider=provider).first()
    if not usa:
        return redirect('users:profile')
    # prevent unlinking the last auth method if the user has no password set
    has_password = request.user.has_usable_password()
    other_socials = UserSocialAuth.objects.filter(user=request.user).exclude(pk=usa.pk).exists()
    if not has_password and not other_socials:
        # cannot unlink the only login method
        from django.contrib import messages
        messages.error(request, 'Cannot unlink the only authentication method. Add a password or another social account first.')
        return redirect('users:profile')
    usa.delete()
    from django.contrib import messages
    messages.success(request, f'{provider.capitalize()} account unlinked.')
    return redirect('users:profile')


@login_required
def switch_account_mode(request):
    """Toggle the logged-in user's `role` between 'candidate' and 'employer'.

    This is a simple convenience endpoint for testing/demo purposes. It
    flips `request.user.role`, saves the user, and redirects to the
    dashboard. Only logged-in users may use it.
    """
    user = request.user
    try:
        if user.role == 'candidate':
            user.role = 'employer'
        else:
            user.role = 'candidate'
        user.save(update_fields=['role'])
        messages.success(request, 'Account mode switched.')
    except Exception:
        messages.error(request, 'Unable to switch account mode.')
    return redirect('users:dashboard')


@login_required
@require_http_methods(["GET", "POST"])
def profile_step(request, step):
    """Render individual profile setup steps.

    Supported steps: personal, experience, education, additional.
    - For `personal` we use `ProfileForm` (saves to the User model).
    - Other steps are scaffolded placeholders and will accept POST and
      redirect to the next step; you can wire real forms later.
    """
    template_map = {
        'personal': 'users/steps/personal.html',
        'experience': 'users/steps/experience.html',
        'education': 'users/steps/education.html',
        'additional': 'users/steps/additional.html',
    }

    if step not in template_map:
        return redirect('users:profile')

    template = template_map[step]
    form = None

    # Next-step flow mapping
    next_map = {
        'personal': 'experience',
        'experience': 'education',
        'education': 'additional',
        'additional': 'profile',
    }

    if step == 'personal':
        if request.method == 'POST':
            form = ProfileForm(request.POST, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Personal details saved.')
                nxt = next_map.get(step)
                if nxt == 'profile':
                    return redirect('users:profile')
                return redirect('users:profile_step', step=nxt)
        else:
            form = ProfileForm(instance=request.user)
    else:
        # Use model forms for experience, education, additional steps
        from .forms import ExperienceForm, EducationForm, AdditionalForm
        from .models import Experience, Education, AdditionalInfo

        if step == 'experience':
            # Try to get an existing experience record for the user (first), else blank
            exp = Experience.objects.filter(user=request.user).first()
            if request.method == 'POST':
                form = ExperienceForm(request.POST, instance=exp)
                if form.is_valid():
                    inst = form.save(commit=False)
                    inst.user = request.user
                    inst.save()
                    messages.success(request, 'Experience saved.')
                    return redirect('users:profile_step', step=next_map.get(step))
            else:
                form = ExperienceForm(instance=exp)

        elif step == 'education':
            edu = Education.objects.filter(user=request.user).first()
            if request.method == 'POST':
                form = EducationForm(request.POST, instance=edu)
                if form.is_valid():
                    inst = form.save(commit=False)
                    inst.user = request.user
                    inst.save()
                    messages.success(request, 'Education saved.')
                    return redirect('users:profile_step', step=next_map.get(step))
            else:
                form = EducationForm(instance=edu)

        elif step == 'additional':
            add = AdditionalInfo.objects.filter(user=request.user).first()
            if request.method == 'POST':
                form = AdditionalForm(request.POST, instance=add)
                if form.is_valid():
                    inst = form.save(commit=False)
                    inst.user = request.user
                    inst.save()
                    messages.success(request, 'Additional information saved.')
                    # final step: redirect to profile
                    return redirect('users:profile')
            else:
                form = AdditionalForm(instance=add)

    # Provide dropdown options used by the personal step template.
    # These are lightweight defaults — replace with database-driven lists if available.
    districts = [
        'Kathmandu', 'Lalitpur', 'Bhaktapur', 'Pokhara', 'Biratnagar', 'Dharan'
    ]
    municipalities = [
        'Kathmandu Metropolitan', 'Lalitpur Metropolitan', 'Bhaktapur Municipality', 'Pokhara Metropolitan'
    ]
    industries = [
        'IT/Software', 'Healthcare', 'Manufacturing', 'Education', 'Retail', 'Finance'
    ]
    job_types = [
        'Full-time', 'Part-time', 'Contract', 'Internship', 'Temporary'
    ]
    salaries = [
        'Negotiable', 'Below 15,000', '15,000-30,000', '30,000-50,000', '50,000+'
    ]

    context = {
        'form': form,
        'districts': districts,
        'municipalities': municipalities,
        'industries': industries,
        'job_types': job_types,
        'salaries': salaries,
    }

    # Ensure a form is available for GET (or if validation failed it was already set)
    if request.method != 'POST' and context.get('form') is None:
        from .forms import CandidatePersonalForm
        profile = getattr(request.user, 'profile', None)
        if profile is None:
            from .models import Profile
            profile = Profile.objects.create(user=request.user)
        context['form'] = CandidatePersonalForm(instance=profile, user=request.user)

    return render(request, template, context)


# ============================================================================
# Candidate Profile Setup Views (Step-based)
# ============================================================================

@login_required(login_url='users:login')
def personal_step(request):
    """Step 1: Personal Details"""
    from .forms import CandidatePersonalForm
    from .models import Profile, District, Municipality, Industry, JobType, Salary
    
    profile, _ = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = CandidatePersonalForm(request.POST, instance=profile, user=request.user)
        if form.is_valid():
            form.save(user=request.user)
            messages.success(request, 'Personal details saved successfully.')
            return redirect('users:experience')
    else:
        form = CandidatePersonalForm(instance=profile, user=request.user)
    
    municipalities = Municipality.objects.filter(district=profile.district) if profile.district else Municipality.objects.none()
    
    context = {
        'user': request.user,
        'form': form,
        'districts': District.objects.all(),
        'municipalities': municipalities,
        'industries': Industry.objects.all() if hasattr(Profile, 'industry') else [],
        'job_types': JobType.objects.all() if hasattr(Profile, 'job_type') else [],
        'salaries': Salary.objects.all() if hasattr(Profile, 'expected_salary') else [],
        'active_step': 1,
    }
    return render(request, 'users/personal.html', context)


@login_required(login_url='users:login')
def experience_step(request):
    """Step 2: Experience"""
    from .forms import ExperienceForm
    from .models import Experience
    
    experience = Experience.objects.filter(user=request.user).first()
    
    if request.method == 'POST':
        form = ExperienceForm(request.POST, instance=experience)
        if form.is_valid():
            exp = form.save(commit=False)
            exp.user = request.user
            exp.save()
            messages.success(request, 'Experience saved successfully.')
            return redirect('users:education')
    else:
        form = ExperienceForm(instance=experience)
    
    context = {
        'user': request.user,
        'form': form,
        'active_step': 2,
    }
    return render(request, 'users/experience.html', context)


@login_required(login_url='users:login')
def education_step(request):
    """Step 3: Education"""
    from .forms import EducationForm
    from .models import Education
    
    education = Education.objects.filter(user=request.user).first()
    
    if request.method == 'POST':
        form = EducationForm(request.POST, instance=education)
        if form.is_valid():
            edu = form.save(commit=False)
            edu.user = request.user
            edu.save()
            messages.success(request, 'Education saved successfully.')
            return redirect('users:additional')
    else:
        form = EducationForm(instance=education)
    
    context = {
        'user': request.user,
        'form': form,
        'active_step': 3,
    }
    return render(request, 'users/education.html', context)


@login_required(login_url='users:login')
def additional_step(request):
    """Step 4: Additional Information"""
    from .forms import AdditionalForm
    from .models import AdditionalInfo
    
    additional = AdditionalInfo.objects.filter(user=request.user).first()
    
    if request.method == 'POST':
        form = AdditionalForm(request.POST, instance=additional)
        if form.is_valid():
            additional = form.save(commit=False)
            additional.user = request.user
            additional.save()
            messages.success(request, 'Profile completed successfully!')
            return redirect('users:dashboard')  # Redirect to profile or completed page
    else:
        form = AdditionalForm(instance=additional)
    
    context = {
        'user': request.user,
        'form': form,
        'active_step': 4,
    }
    return render(request, 'users/additional.html', context)


# Password Reset Views
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.conf import settings
from .forms import ForgotPasswordForm, SetNewPasswordForm


def forgot_password(request):
    """Handle forgot password requests - send reset email"""
    if request.method == 'POST':
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user = authenticate_user_by_email(email)
            if user:
                # Generate token and send email
                token = PasswordResetTokenGenerator().make_token(user)
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                reset_url = request.build_absolute_uri(reverse('users:password_reset_confirm', kwargs={'uidb64': uid, 'token': token}))
                
                # Send email
                send_password_reset_email(user, reset_url)
                messages.success(request, 'Check your email for a password reset link. Link expires in 1 hour.')
                return redirect('users:login')
            else:
                messages.warning(request, 'If an account exists with that email, you will receive a password reset link.')
                return redirect('users:login')
    else:
        form = ForgotPasswordForm()
    
    return render(request, 'users/forgot_password.html', {'form': form})


def password_reset_confirm(request, uidb64, token):
    """Confirm password reset with token"""
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    if user is not None and PasswordResetTokenGenerator().check_token(user, token):
        if request.method == 'POST':
            form = SetNewPasswordForm(request.POST)
            if form.is_valid():
                password = form.cleaned_data['password1']
                user.set_password(password)
                user.save()
                messages.success(request, 'Your password has been reset successfully. Please log in.')
                return redirect('users:login')
        else:
            form = SetNewPasswordForm()
        return render(request, 'users/reset_password_confirm.html', {'form': form, 'valid_link': True})
    else:
        messages.error(request, 'The reset link is invalid or has expired. Please request a new one.')
        return redirect('users:forgot_password')


def authenticate_user_by_email(email):
    """Helper to get user by email"""
    return User.objects.filter(email=email).first()


def send_password_reset_email(user, reset_url):
    """Send password reset email to user"""
    subject = 'Password Reset Request - FindMe'
    context = {
        'user': user,
        'reset_url': reset_url,
        'site_name': 'FindMe',
    }
    
    # Try to use HTML email template, fall back to plain text
    try:
        html_message = render_to_string('users/password_reset_email.html', context)
        send_mail(
            subject,
            f'Click the link to reset your password: {reset_url}',
            settings.DEFAULT_FROM_EMAIL or 'noreply@findme.com',
            [user.email],
            html_message=html_message,
            fail_silently=True,
        )
    except:
        # Fallback: send plain text email
        message = f'Click the link to reset your password:\n\n{reset_url}\n\nThis link expires in 1 hour.'
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL or 'noreply@findme.com',
            [user.email],
            fail_silently=True,
        )


# Email Verification Views
from .models import EmailVerificationToken
import secrets


def send_verification_email(user, request):
    """Send email verification link to user"""
    # Generate secure token
    token = secrets.token_urlsafe(32)
    expires_at = timezone.now() + timedelta(hours=24)
    
    # Save token
    EmailVerificationToken.objects.filter(user=user).delete()
    EmailVerificationToken.objects.create(user=user, token=token, expires_at=expires_at)
    
    # Build verification URL
    verify_url = request.build_absolute_uri(reverse('users:verify_email', kwargs={'token': token}))
    
    # Send email
    subject = 'Verify Your Email - FindMe'
    context = {
        'user': user,
        'verify_url': verify_url,
        'site_name': 'FindMe',
    }
    
    try:
        html_message = render_to_string('users/verification_email.html', context)
        send_mail(
            subject,
            f'Click the link to verify your email: {verify_url}',
            settings.DEFAULT_FROM_EMAIL or 'noreply@findme.com',
            [user.email],
            html_message=html_message,
            fail_silently=True,
        )
    except:
        message = f'Click the link to verify your email:\n\n{verify_url}\n\nThis link expires in 24 hours.'
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL or 'noreply@findme.com',
            [user.email],
            fail_silently=True,
        )


def verify_email(request, token):
    """Handle email verification with token"""
    try:
        email_token = EmailVerificationToken.objects.get(token=token)
    except EmailVerificationToken.DoesNotExist:
        messages.error(request, 'Invalid verification link.')
        return redirect('users:login')
    
    if not email_token.is_valid():
        messages.error(request, 'Verification link has expired. Request a new one.')
        email_token.delete()
        return redirect('users:login')
    
    # Mark email as verified
    user = email_token.user
    user.mark_email_verified()
    email_token.delete()
    
    messages.success(request, 'Email verified successfully! You can now use all features.')
    return redirect('users:login')


def resend_verification_email(request):
    """Resend verification email to user"""
    if request.user.is_authenticated:
        if request.user.is_email_verified:
            messages.info(request, 'Your email is already verified.')
            return redirect('users:dashboard')
        
        send_verification_email(request.user, request)
        messages.success(request, 'Verification email sent. Check your inbox.')
        return redirect('users:dashboard')
    else:
        messages.warning(request, 'Please log in first.')
        return redirect('users:login')


@login_required(login_url='users:login')
def profile_completion(request):
    """Display user's profile completion status with breakdown"""
    completion_percentage = request.user.get_profile_completion_percentage()
    completion_details = request.user.get_profile_completion_details()
    
    context = {
        'user': request.user,
        'completion_percentage': completion_percentage,
        'completion_details': completion_details,
    }
    return render(request, 'users/profile_completion.html', context)


@login_required
def settings_view(request):
    """Account settings view for updating first_name, last_name, email."""
    if request.method == 'POST':
        form = SettingsForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account settings updated successfully.')
            return redirect('users:settings')
    else:
        form = SettingsForm(instance=request.user)
    
    context = {
        'form': form,
    }
    return render(request, 'users/settings.html', context)


@login_required
@require_http_methods(["POST"])
def delete_account(request):
    """Delete user account permanently."""
    user = request.user
    email = user.email
    user.delete()
    messages.success(request, 'Your account has been deleted successfully.')
    return redirect('users:login')
