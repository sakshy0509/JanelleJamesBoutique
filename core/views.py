
from django.shortcuts import render


def home(request):
    return render(request, 'core/home.html')


def about(request):
    return render(request, 'core/about.html')


def collections(request):
    return render(request, 'core/collections.html')


def styling_services(request):
    return render(request, 'core/styling_services.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        return render(request, 'core/contact.html', {
            'success': True
        })

    return render(request, 'core/contact.html')


def boutique_info(request):
    return render(request, 'core/boutique_info.html')
