from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='order-health'),
    path('api/orders/', views.OrderListCreateView.as_view(), name='order-list-create'),
    path('api/orders/<int:pk>/', views.OrderDetailView.as_view(), name='order-detail'),
]
