from django.urls import path
from . import views

urlpatterns = [

    # Login and Logout
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Management Pages
    path('customers/', views.customer_list, name='customers'),
    path('products/', views.product_list, name='products'),
    path('suppliers/', views.supplier_list, name='suppliers'),
    path('purchases/', views.purchase_list, name='purchases'),
    path('orders/', views.order_list, name='orders'),

]