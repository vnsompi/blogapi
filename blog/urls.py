from django.urls import path
from . import views


urlpatterns =[
    path('', views.home, name='home'),
    path('update/<int:pk>/', views.updateblog, name='updateblog'),
    path('delete/<int:pk>/', views.deleteblog, name='deleteblog'),
]