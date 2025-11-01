
from django.shortcuts import render
from .models import Contact  # Contact model import karo

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Validation check
        if not name or not email or not subject or not message:
            return render(request, 'portfolio/index.html', {'error': 'All fields are required!'})
        
        # Save to database
        Contact.objects.create(name=name, email=email, subject=subject, message=message)

        # Show success message
        return render(request, 'portfolio/index.html', {'success': True})

    return render(request, 'portfolio/index.html')

# def index(request):
#     return render(request, 'portfolio/index.html')