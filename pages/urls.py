from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('testpage/', views.testpage, name='testpage'),
    path('greet/', views.greet, name='greet'),
    path('submit/', views.submit_data, name='submit_data'),
    path('submit/<int:item_id>/', views.submit_dynamic, name='submit_dynamic'),
    path('rapid-dev/', views.rapid_dev, name='rapid_dev'),
    path('secure/', views.secure_dev, name='secure_dev'),
    path('secure/add/', views.add_security_log, name='add_security_log'),
]
