from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='product-health'),
    path('api/products/', views.ProductListCreateView.as_view(), name='product-list-create'),
    path('api/products/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('api/products/<int:pk>/reserve/', views.reserve_stock, name='product-reserve'),
    path('api/products/<int:pk>/release/', views.release_stock, name='product-release'),
]
