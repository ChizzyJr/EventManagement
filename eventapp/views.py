from django.shortcuts import render
from .models import *
from django.db.models import Q
# Create your views here.
def index(request):
    events = Event.objects.all()[:1]
    context = {
        'events': events
    }
    return render(request, 'Apps/index.html', context)

def about(request):
    return render(request, 'Apps/about.html')

def speakers(request):
    return render(request, 'Apps/speakers.html' )

def event(request):
    events = Event.objects.all()
    context = {
        'events': events
    }
    return render(request, 'Apps/event.html', context)

def contact(request):
    return render(request, 'Apps/contact.html')

def detail(request,id):
    detail = Event.objects.get(id=id)
    context = {
        'detail': detail
    }
    return render(request, 'Apps/detail.html',context)

def search(request):
    if request.method == 'GET':
        keyword = request.GET ['keyword']
        search_results = Event.objects.filter(Q(name__icontains = keyword) | Q(description__icontains = keyword))

        context = {
            'results':search_results
        }


    return render(request, 'Apps/search.html', context)