from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_page, name='root'),
    path('index', views.index_page, name='index'),
    path('index/', views.index_page, name='index_slash'),
    path('login', views.login_page, name='login'),
    path('login/', views.login_page, name='login_slash'),
    path('reset-password', views.reset_password_page, name='reset_password'),
    path('reset-password/', views.reset_password_page, name='reset_password_slash'),
    path('classify-url/', views.classify_url, name='classify_url'),
]
