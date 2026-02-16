from django.urls import path
from grocery import views

urlpatterns = [
    
    path('', views.cornflour),
    path('grocery/', views.carrot),
    path('vegies/', views.vegies),
]
