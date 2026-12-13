from django.urls import path
from apps.documents import views
app_name = 'documents'
urlpatterns = [
    path('configuration/modeles/html/',views.html_layouts,name='html_layouts'),
    path('configuration/imprimantes/',views.workstation,name='workstation'),
    path('configuration/imprimantes/agent.zip',views.helper_download,name='helper_download'),
    path('configuration/impression/',views.appearance,name='appearance'),
    path('configuration/impression/config/',views.configuration,name='print_config'),
    path('configuration/impression/document/<str:code>/<uuid:pk>/',views.document,name='document'),
]
