from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView,
    ProductListCreateView, ProductDetailView,
    SaleListCreateView, SaleDetailView,
    ActionLogListView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
    path('sales/', SaleListCreateView.as_view(), name='sale-list-create'),
    path('sales/<int:pk>/', SaleDetailView.as_view(), name='sale-detail'),
    path('logs/', ActionLogListView.as_view(), name='log-list'),
]
