from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .models import Assessment, Question, Submission, SubmissionAnswer


def assessment_list(request):
    assessments = Assessment.objects.filter(is_active=True)
    return render(request, 'assessments/assessment_list.html', {'assessments': assessments})


@login_required
def take_assessment(request, pk):
    assessment = get_object_or_404(Assessment, pk=pk, is_active=True)
    questions = assessment.questions.all()
    if request.method == 'POST':
        answers = {}
        for q in questions:
            key = f'question_{q.pk}'
            val = request.POST.get(key)
            if val is None:
                answers[q.pk] = None
            else:
                try:
                    answers[q.pk] = int(val)
                except ValueError:
                    answers[q.pk] = None

        submission = Submission.objects.create(assessment=assessment, candidate=request.user)
        correct = 0
        total = questions.count()
        for q in questions:
            selected = answers.get(q.pk)
            if selected is None:
                selected = -1
            SubmissionAnswer.objects.create(submission=submission, question=q, selected=selected)
            if selected == q.correct_choice:
                correct += 1
        score = (correct / total) * 100 if total else 0
        submission.score = score
        submission.save()
        return redirect('assessment_result', pk=submission.pk)

    return render(request, 'assessments/take_assessment.html', {'assessment': assessment, 'questions': questions})


@login_required
def assessment_result(request, pk):
    submission = get_object_or_404(Submission, pk=pk, candidate=request.user)
    return render(request, 'assessments/result.html', {'submission': submission})
