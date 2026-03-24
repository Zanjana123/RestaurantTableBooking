from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('restaurants/', views.restaurants, name='restaurants'),
    path('restaurant/<int:id>/', views.restaurant_detail, name='restaurant_detail'),
    path('reserve/<int:id>/',views.reserve_table, name='reserve_table'),
    path('menu/<int:id>/', views.menu, name='menu'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('contact/', views.contact, name='contact'),
]
