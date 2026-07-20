from django.shortcuts import render
from .forms import InputForm

def home_view(request):
    context = {}
    context['form'] = InputForm()
    return render(request, "polls/home_view.html",context)