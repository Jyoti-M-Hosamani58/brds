
from django.contrib import messages

from django.shortcuts import render, redirect 

from .models import CommitteeMember, ContactMessage

def committee(request):

    # 🔴 HANDLE FORM SUBMIT
    if request.method == 'POST':
        CommitteeMember.objects.create(
            name=request.POST.get('name'),
            designation=request.POST.get('designation'),
            photo=request.FILES.get('photo')
        )
        return redirect('committee')  # refresh page

    # 🟢 SHOW MEMBERS
    members = CommitteeMember.objects.all()
    return render(request, 'committee.html', {'members': members})

# Create your views here.
def home(request):
    members = CommitteeMember.objects.all()
    return render(request, 'home.html', {'members': members})

def about(request):
    return render(request, 'about.html')

def course(request):
    return render(request, 'course.html')

def services(request):
    return render(request, 'service.html')

def contact(request):
    return render(request, 'contact.html')

def image(request):
    return render(request, 'galler_image.html')

def video(request):
    return render(request, 'gallery_video.html')

def top_institute(request):
    return render(request, 'top_institute.html')

def certification(request):
    return render(request, 'certification.html')

def verification(request):
    return render(request, 'verfiaction.html')



def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )
        messages.success(request, "Message sent successfully!")
        return redirect('contact')

    return render(request, 'contact.html')