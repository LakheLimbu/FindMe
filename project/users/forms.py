from django import forms
from .models import User
from datetime import date


class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Min 8 characters, include letters and numbers'}),
        help_text='At least 8 characters with letters and numbers'
    )
    password2 = forms.CharField(
        label='Confirm password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Re-enter password'}),
    )

    class Meta:
        model = User
        fields = ('email', 'full_name', 'role')
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'your@email.com'}),
            'full_name': forms.TextInput(attrs={'placeholder': 'Your full name'}),
            'role': forms.Select(),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered. Try logging in or use a different email.')
        return email

    def clean_password1(self):
        password = self.cleaned_data.get('password1', '')
        if len(password) < 8:
            raise forms.ValidationError('Password must be at least 8 characters long.')
        if not any(c.isalpha() for c in password):
            raise forms.ValidationError('Password must contain at least one letter.')
        if not any(c.isdigit() for c in password):
            raise forms.ValidationError('Password must contain at least one number.')
        return password

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords don't match. Please try again.")
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'your@email.com',
            'autocomplete': 'email',
        }),
        label='Email address',
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
            'autocomplete': 'current-password',
        }),
        label='Password',
    )
    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'checkbox'}),
        label='Remember me for 30 days',
    )

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')
        
        if email and password:
            user = User.objects.filter(email=email).first()
            if not user or not user.check_password(password):
                raise forms.ValidationError('Email or password is incorrect. Please try again.')
        return cleaned_data


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('full_name', 'github_username')
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Full name'}),
            'github_username': forms.TextInput(attrs={'placeholder': 'GitHub username (optional)'}),
        }

    def clean_github_username(self):
        gh = self.cleaned_data.get('github_username')
        if gh:
            gh = gh.strip()
            # Basic validation: GitHub usernames are 1-39 chars, alphanumeric or hyphen, cannot begin or end with hyphen
            import re
            if not re.match(r'^[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,37}[a-zA-Z0-9])?$', gh):
                raise forms.ValidationError('Enter a valid GitHub username (1-39 chars, no leading/trailing hyphens).')
        return gh


class CandidatePersonalForm(forms.ModelForm):
    """Combined form that edits `User.full_name` and the related `Profile`.

    Use `form.save(user=request.user)` to persist both objects.
    """
    full_name = forms.CharField(required=True, label='Full name')

    class Meta:
        from .models import Profile
        model = Profile
        fields = (
            'middle_name', 'district', 'municipality', 'city', 'dob', 'mobile',
            'license', 'vehicle', 'industry', 'job_type', 'gender', 'expected_salary', 'objective'
        )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        if user is not None:
            # set initial full_name from user
            self.fields['full_name'].initial = getattr(user, 'full_name', '')
        # Set district queryset and leave municipality empty until district selected
        from .models import District, Municipality
        self.fields['district'] = forms.ModelChoiceField(queryset=District.objects.all(), required=False)
        self.fields['municipality'] = forms.ModelChoiceField(queryset=Municipality.objects.none(), required=False)
        # If instance has district set, populate municipalities queryset
        if getattr(self.instance, 'district', None):
            self.fields['municipality'].queryset = Municipality.objects.filter(district=self.instance.district)
        # If instance has a selected municipality, expose its id to the widget
        if getattr(self.instance, 'municipality', None):
            try:
                self.fields['municipality'].widget.attrs['data-selected'] = str(self.instance.municipality.id)
            except Exception:
                pass

    def clean_mobile(self):
        mobile = self.cleaned_data.get('mobile', '').strip()
        if mobile and not mobile.replace('+', '').replace('-', '').isdigit():
            raise forms.ValidationError('Enter a valid phone number (digits, +, - allowed).')
        return mobile

    def clean_expected_salary(self):
        salary = self.cleaned_data.get('expected_salary')
        if salary is not None and salary != '':
            try:
                salary_value = float(salary) if isinstance(salary, str) else salary
                if salary_value < 0:
                    raise forms.ValidationError('Salary cannot be negative. Please enter a valid amount.')
            except (ValueError, TypeError):
                raise forms.ValidationError('Please enter a valid salary amount.')
        return salary

    def save(self, commit=True, user=None):
        # Save profile fields to instance (Profile) and update user's full_name
        profile = super().save(commit=False)
        # determine user to save
        the_user = user or self.user
        if the_user is None:
            raise ValueError('CandidatePersonalForm.save requires a `user` argument or form initialized with user=')
        full_name = self.cleaned_data.get('full_name')
        if full_name is not None:
            the_user.full_name = full_name
            if commit:
                the_user.save()

        profile.user = the_user
        if commit:
            profile.save()
        return profile


class ExperienceForm(forms.ModelForm):
    class Meta:
        from .models import Experience
        model = Experience
        fields = ('company', 'title', 'years')
        widgets = {
            'company': forms.TextInput(attrs={'placeholder': 'Most recent company'}),
            'title': forms.TextInput(attrs={'placeholder': 'Job title'}),
            'years': forms.NumberInput(attrs={'min': 0}),
        }


class EducationForm(forms.ModelForm):
    class Meta:
        from .models import Education
        model = Education
        fields = ('institution', 'degree', 'graduation_date')
        widgets = {
            'institution': forms.TextInput(attrs={'placeholder': 'Institution'}),
            'degree': forms.TextInput(attrs={'placeholder': 'Degree'}),
            'graduation_date': forms.DateInput(attrs={'type': 'date', 'max': date.today().isoformat()}),
        }

    def clean_graduation_date(self):
        gd = self.cleaned_data.get('graduation_date')
        if gd:
            from datetime import date as _date
            if gd > _date.today():
                raise forms.ValidationError('Graduation date cannot be in the future.')
        return gd


class AdditionalForm(forms.ModelForm):
    class Meta:
        from .models import AdditionalInfo
        model = AdditionalInfo
        fields = ('skills', 'bio')
        widgets = {
            'skills': forms.TextInput(attrs={'placeholder': 'Comma separated skills'}),
            'bio': forms.Textarea(attrs={'rows': 4}),
        }


class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your registered email',
            'autocomplete': 'email',
        }),
        label='Email address',
        help_text='We\'ll send you a link to reset your password.'
    )

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if not User.objects.filter(email=email).exists():
            raise forms.ValidationError('No account found with this email address.')
        return email


class SetNewPasswordForm(forms.Form):
    password1 = forms.CharField(
        label='New password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Min 8 characters, include letters and numbers'}),
        help_text='At least 8 characters with letters and numbers'
    )
    password2 = forms.CharField(
        label='Confirm new password',
        widget=forms.PasswordInput(attrs={'placeholder': 'Re-enter password'}),
    )

    def clean_password1(self):
        password = self.cleaned_data.get('password1', '')
        if len(password) < 8:
            raise forms.ValidationError('Password must be at least 8 characters long.')
        if not any(c.isalpha() for c in password):
            raise forms.ValidationError('Password must contain at least one letter.')
        if not any(c.isdigit() for c in password):
            raise forms.ValidationError('Password must contain at least one number.')
        return password

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords don't match. Please try again.")
        return p2


class SettingsForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('full_name', 'email')
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'input-control',
                'placeholder': 'Full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input-control',
                'placeholder': 'Email address'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        # Allow unchanged email, but reject duplicates from other users
        if User.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('This email is already in use by another account.')
        return email
