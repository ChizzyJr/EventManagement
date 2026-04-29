from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('speakers', views.speakers, name='speakers'),
    path('event', views.event, name='event'),
    path('contact', views.contact, name='contact'),
    path('detail/<str:id>/', views.detail, name='detail'),
    path('search', views.search, name='search')
]