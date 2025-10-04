from django.shortcuts import render
from django.shortcuts import redirect
from core.forms import ContactForm

def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:home')  
    form = ContactForm()         

    context = {
        'form': form,
    }
    return render(request, 'index.html', context=context)
