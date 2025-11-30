from django.shortcuts import render
from django.http import HttpResponse

def job_list(request):
	"""Display list of jobs"""
	context = {
		'page_title': 'Jobs',
	}
	return render(request, 'jobs/job_list.html', context)
