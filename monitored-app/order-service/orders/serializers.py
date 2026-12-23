from rest_framework import serializers
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for order records."""

    class Meta:
        model = Order
        fields = [
            'id',
            'product_id',
            'quantity',
            'total_amount',
            'status',
            'payment_ref',
            'failure_reason',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'total_amount',
            'status',
            'payment_ref',
            'failure_reason',
            'created_at',
            'updated_at',
        ]


class CreateOrderSerializer(serializers.Serializer):
    """Validates incoming order creation requests."""

    product_id = serializers.IntegerField(min_value=1)
    quantity = serializers.IntegerField(min_value=1)
    simulate_payment_failure = serializers.BooleanField(required=False, default=False)
