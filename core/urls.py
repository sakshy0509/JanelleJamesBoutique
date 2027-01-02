
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('collections/', views.collections, name='collections'),
    path('styling-services/', views.styling_services, name='styling_services'),
    path('contact/', views.contact, name='contact'),
    path('boutique-info/', views.boutique_info, name='boutique_info'),
]
