from django.urls import path

from .views import (
    TeacherCreateView,
    TeacherDeleteView,
    TeacherListView,
    TeacherUpdateView,
)


urlpatterns = [
    path('', TeacherListView.as_view(), name='teacher_list'),
    path('create/', TeacherCreateView.as_view(), name='teacher_create'),
    path('<int:pk>/edit/', TeacherUpdateView.as_view(), name='teacher_update'),
    path('<int:pk>/delete/', TeacherDeleteView.as_view(), name='teacher_delete'),
]
