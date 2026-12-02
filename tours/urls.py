from django.urls import path
from . import views

app_name = 'tours'

urlpatterns = [
    path('', views.tour_list, name='tour_list'),
    path('booking/<int:tour_id>/', views.booking_create, name='booking_create'),
]