from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact_message_view, name='contact-message'),
    path('subscribe/', views.subscribe_email, name='email-subscription'),
]