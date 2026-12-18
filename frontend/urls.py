
from django.urls import path
from . import views


urlpatterns = [
    path('', views.navigation, name='navigation'),
    path('home/', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('lamine/', views.lamine, name='lamine'),
    path('navigation/', views.navigation, name='navigation'),
    path('detail_view/<int:id>/', views.detail_view, name='detail_view'),
    path('detail/<int:id>/', views.detail_view, name='detail'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('yangiliklar/', views.yangiliklar, name='yangiliklar'),
    path('yangiliklar/<int:id>/', views.yangiliklar_detail, name='yangiliklar_detail'),
]
