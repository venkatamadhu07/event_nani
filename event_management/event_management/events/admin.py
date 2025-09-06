from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Event, EventCategory, Venue, Attendee

admin.site.register(Event)
admin.site.register(EventCategory)
admin.site.register(Venue)
admin.site.register(Attendee)
