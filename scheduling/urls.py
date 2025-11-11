from django.urls import path
from .views import availability_view, book_view

urlpatterns = [
    path('availability', availability_view, name='availability'),
    path('book', book_view, name='book'),
]
