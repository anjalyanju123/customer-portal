from django.urls import path
from .views import *
urlpatterns = [
    path('', index, name='home'),    
    path('add_customer/', add_customer, name='add_customer'),
    path('view_customers/', view_customers, name='view_customers'),
]