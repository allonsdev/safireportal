from django.urls import path
from .  import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path

urlpatterns = [
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('case', views.casestudy, name='case'),
    path('blog', views.blog, name='blog'),
    path('contact', views.contact, name='contact'),
    path('events', views.eventslist, name='events'),
    path('gallery', views.gallery, name='gallery'),
    path('team', views.team, name='team'),
    path('strategic', views.strategic, name='strategic'),
    path('event-details/<int:id>', views.eventdetails, name='event-details'),
    ]