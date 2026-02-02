from django.contrib import admin
from django.urls import path
from bank import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('invest/', views.invest_page, name='invest_page'),
    path('loans/', views.loans_page, name='loans_page'),
    path('mortgage/', views.mortgage_page, name='mortgage_page'),
    path('archive/', views.youth_card_page, name='youth_card_page'),
    path('api/v1/add-bonus/', views.add_bonus_api, name='add_bonus_api'),
]