from django.urls import path
from .views import blog,two_page


urlpatterns = [
    path('', blog, name='blog'),
    path('2page/', two_page, name='two_page')
]