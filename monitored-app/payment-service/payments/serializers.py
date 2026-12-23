from decimal import Decimal
from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer for payment records."""

    class Meta:
        model = Payment
        fields = [
            'id',
            'order_id',
            'amount',
            'status',
            'transaction_ref',
            'error_message',
            'created_at',
        ]
        read_only_fields = ['id', 'status', 'transaction_ref', 'error_message', 'created_at']


class PaymentProcessSerializer(serializers.Serializer):
    """Validates incoming payment processing requests."""

    order_id = serializers.IntegerField(min_value=1)
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=Decimal('0.01'))
    simulate_failure = serializers.BooleanField(required=False, default=False)
