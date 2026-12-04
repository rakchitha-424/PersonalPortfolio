
from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.save_contact, name='save_contact'),
]
