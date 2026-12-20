from django.urls import path
from apps.dataio import portability_views
app_name='dataio'
urlpatterns=[
    path('administration/portabilite/',portability_views.dashboard,name='portability'),
    path('administration/portabilite/<uuid:pk>/',portability_views.download,name='portability_download'),
]
