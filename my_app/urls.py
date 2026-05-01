from django.urls import path
from .views import first_view, second_view,pages

urlpatterns=[
    path('',first_view, name='birinchi'),
    path('second/',second_view, name='ikkinchi'),
    path('pages/<str:page>',pages, name='pages'),
]