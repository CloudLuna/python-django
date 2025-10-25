from django.urls import path
from . import views

# /products
# /products/1/detail 
# /products/...

urlpatterns = [
    path('',views.index), # map the root url to views.index 
    path('new/', views.newProducts)
]