from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Event
from .forms import EventForm
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def event_list(request):
    events = Event.objects.all().order_by('start_time')
    return render(request, 'event_list.html', {'events': events})

@login_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            return redirect('event_list')
    else:
        form = EventForm()
    return render(request, 'event_form.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('event_list')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Attendance
from django.contrib.auth.decorators import login_required

def event_detail(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    attendees = [a.user for a in Attendance.objects.filter(event=event)]
    return render(request, 'event_detail.html', {
        'event': event,
        'attendees': attendees
    })

@login_required
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, pk=event_id)
    Attendance.objects.get_or_create(user=request.user, event=event)
    return redirect('event_detail', event_id=event.id)


from django.db.models import Q
from .models import Event, EventCategory


def event_list(request):
    events = Event.objects.all()
    query = request.GET.get('q')
    category = request.GET.get('category')
    start = request.GET.get('start')
    end = request.GET.get('end')

    if query:
        events = events.filter(Q(title__icontains=query) | Q(description__icontains=query))

    if category:
        events = events.filter(category__id=category)

    if start:
        events = events.filter(start_time__gte=start)

    if end:
        events = events.filter(end_time__lte=end)

    categories = EventCategory.objects.all()

    return render(request, 'event_list.html', {
        'events': events,
        'categories': categories
    })

