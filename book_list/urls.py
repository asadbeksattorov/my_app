from django.urls import path
from .views import book_list,about_book

urlpatterns=[
    path('', book_list, name="book_list"),
    path('<str:book>/', about_book, name="about_book")
]