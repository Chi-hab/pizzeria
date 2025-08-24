from django.urls import path
from . import views


urlpatterns = [
    path('Home/', views.Home , name='Home'),
    path('Menu/', views.Menu , name='Menu'),
    path('Order/<int:product_id>/', views.Order , name='Order'),
    path('Aboutus/', views.Aboutus , name='About us'),
    path('Search/', views.Search , name='Search'),
    path('order details/<int:order_id>', views.thankyou , name='thankyou'),
]
