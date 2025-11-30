from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.book_list, name='book-list'),
    path('book/<int:pk>/', views.book_detail, name='book-detail'),
    path('add/', views.book_create, name='book-create'),
    path('edit/<int:pk>/', views.book_update, name='book-update'),
    path('delete/<int:pk>/', views.book_delete, name='book-delete'),
]
