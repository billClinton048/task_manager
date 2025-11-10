from django.urls import path 
from django.views.generic import TemplateView

app_name = 'task'
urlpatterns = [
    path('', TemplateView.as_view(template_name = 'task/home.html'), name = 'home'),
    path('help/', TemplateView.as_view(template_name = '/help.html'), name = 'help'),
]