from django.shortcuts import render
from .forms import JobSeekerForm
from .models import JobseekerProfile

def jobseekerhomepage(request):
    return render(request, 'jobseekerapp/jobseekerhomepage.html')


def addprofile(request):

    if request.method == 'POST':
        form = JobSeekerForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            form = JobSeekerForm()   # clear form after save

    else:
        form = JobSeekerForm()

    return render(request, 'jobseekerapp/addprofile.html', {'form': form})


def profilelist(request):
    profiles = JobseekerProfile.objects.all()
    return render(request, 'jobseekerapp/profilelist.html', {'profiles': profiles})