
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Contact


def home(request):
    return render(request, 'main/home.html')


def contact_submit(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if name and email and subject and message:

            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )

            messages.success(
                request,
                "Your message has been submitted successfully!"
            )

        else:
            messages.error(
                request,
                "Please fill in all the fields."
            )

    return redirect('home')
