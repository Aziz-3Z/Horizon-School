from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('contact/', views.contact, name='contact'),
    path('grades/', views.grade_list, name='grade_list'),
    path('grades/add/', views.grade_create, name='grade_create'),
    path('grades/<int:id>/', views.grade_detail, name='grade_detail'),
    path('grades/<int:id>/edit/', views.grade_update, name='grade_update'),
    path('grades/<int:id>/delete/', views.grade_delete, name='grade_delete'),
    path('dashboard/', views.dashboard, name='dashboard'),
]