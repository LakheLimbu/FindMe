from django import forms
from .models import Job, Application


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'company', 'location', 'description', 'salary', 'employment_type']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter', 'cv']


class JobFilterForm(forms.Form):
    q = forms.CharField(required=False, label='Keyword')
    location = forms.CharField(required=False)
    job_type = forms.ChoiceField(required=False, choices=[('', 'Any'), ('full-time', 'Full Time'), ('part-time', 'Part Time'), ('contract', 'Contract'), ('internship', 'Internship')])
    experience = forms.ChoiceField(required=False, choices=[('', 'Any'), ('fresher', 'Fresher'), ('junior', 'Junior'), ('mid', 'Mid Level'), ('senior', 'Senior')])
    min_salary = forms.IntegerField(required=False, min_value=0)
    max_salary = forms.IntegerField(required=False, min_value=0)
    skills = forms.CharField(required=False, label='Skills (comma-separated)')
