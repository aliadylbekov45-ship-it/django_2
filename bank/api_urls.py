
from django.urls import path
from . import views  # Бул сапты сөзсүз кошуңуз!

urlpatterns = [
    path('', views.home, name='home'),
    # башка коддор...
]
