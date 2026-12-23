from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='payment-health'),
    path('api/payments/', views.PaymentListView.as_view(), name='payment-list'),
    path('api/payments/<int:pk>/', views.PaymentDetailView.as_view(), name='payment-detail'),
    path('api/payments/process/', views.process_payment, name='payment-process'),
]
