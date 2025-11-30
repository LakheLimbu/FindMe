from django.contrib import admin
from .models import Assessment, Question, Submission, SubmissionAnswer


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('assessment', 'candidate', 'score', 'completed_at')


admin.site.register(Question)
admin.site.register(SubmissionAnswer)
