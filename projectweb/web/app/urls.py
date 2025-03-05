from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.show_courses, name='show_courses'),
    path('courses/search/code/', views.search_by_code, name='search_by_code'),
    path('courses/search/name/', views.search_by_name, name='search_by_name'),
    path('courses/edit/<str:code>/', views.edit_course, name='edit_course'),
    path('courses/delete/<str:code>/', views.delete_course, name='delete_course'),
]
