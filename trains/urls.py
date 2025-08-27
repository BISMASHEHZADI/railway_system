from django.urls import path
from . import views

app_name = 'trains'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_trains, name='search_trains'),
    path('train/<str:train_number>/', views.train_detail, name='train_detail'),
]
