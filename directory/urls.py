from django.urls import path
from directory import views

urlpatterns = [
    path('', views.home, name='home'),
    path('businesses/', views.business_list, name='business_list'),
    path('businesses/<int:pk>/', views.business_detail, name='business_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-business/', views.add_business, name='add_business'),
]