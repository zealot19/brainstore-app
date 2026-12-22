from django.urls import path
from . import setup_views

urlpatterns = [path('', setup_views.home, name='agency-setup-home'),
               path('setup/', setup_views.setup, name='agency-local-setup')]
