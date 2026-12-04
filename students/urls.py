from django.urls import path    
from . import views

urlpatterns = [
    # path('home/', views.home, name='home'),
    # path('about/', views.about, name='about'),
    path('list/', views.student_list, name='student_list'),
    path('create/', views.student_create, name='student_create'),
    path('update/<int:pk>/', views.student_update, name='student_update'),
    path('delete/<int:pk>/', views.student_delete, name='student_delete'),
]