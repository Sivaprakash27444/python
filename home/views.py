from django.shortcuts import render, redirect
from .models import Job

def home(request):
    jobs = Job.objects.all()
    return render(request, 'home/Index.html', {'jobs': jobs})

def add_job(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        company = request.POST.get('company')
        salary = request.POST.get('salary')

        Job.objects.create(title=title, company=company, salary=salary)
        return redirect('/')

    return render(request, 'home/add_job.html')

# Create your views here.

