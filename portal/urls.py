from django.urls import path
from . import views

app_name = 'portal'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('projects/<str:category>/', views.category_view, name='category'),
    path('search/', views.search_view, name='search'),
    path('favicon.ico', views.favicon_view, name='favicon'),
]