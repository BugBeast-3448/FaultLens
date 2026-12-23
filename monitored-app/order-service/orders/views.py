import logging
from decimal import Decimal
import requests
from django.conf import settings
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Order
from .serializers import CreateOrderSerializer, OrderSerializer

logger = logging.getLogger(__name__)
REQUEST_TIMEOUT = 5


def _release_reserved_stock(product_id: int, quantity: int) -> None:
    """Best-effort compensation to release reserved inventory if payment fails."""
    release_url = f'{settings.PRODUCT_SERVICE_URL}/api/products/{product_id}/release/'
    try:
        resp = requests.post(release_url, json={'quantity': quantity}, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
    except requests.RequestException as exc:
        logger.error(
            'Failed to release stock for product_id=%s quantity=%s: %s',
            product_id,
            quantity,
            exc,
        )


@api_view(['GET'])
def health_check(request):
    """Return service health status."""
    return Response({'service': 'order-service', 'status': 'ok'})


class OrderDetailView(generics.RetrieveAPIView):
    """Retrieve a single order by ID."""

    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderListCreateView(generics.ListCreateAPIView):
    """List orders or create a new order by coordinating Product and Payment services."""

    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    def create(self, request, *args, **kwargs):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        product_id = serializer.validated_data['product_id']
        quantity = serializer.validated_data['quantity']
        simulate_failure = serializer.validated_data['simulate_payment_failure']

        reserve_url = f'{settings.PRODUCT_SERVICE_URL}/api/products/{product_id}/reserve/'
        try:
            product_resp = requests.post(
                reserve_url,
                json={'quantity': quantity},
                timeout=REQUEST_TIMEOUT,
            )
        except requests.RequestException as exc:
            logger.error('Product service unavailable during order creation: %s', exc)
            return Response(
                {'detail': 'Product service unavailable'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        if product_resp.status_code == status.HTTP_404_NOT_FOUND:
            return Response({'detail': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
        if product_resp.status_code == status.HTTP_409_CONFLICT:
            return Response(product_resp.json(), status=status.HTTP_409_CONFLICT)
        if not product_resp.ok:
            logger.error('Unexpected product service response (%s): %s', product_resp.status_code, product_resp.text)
            return Response(
                {'detail': 'Failed to reserve product inventory'},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        product_data = product_resp.json()
        total_amount = Decimal(str(product_data['price'])) * quantity

        order = Order.objects.create(
            product_id=product_id,
            quantity=quantity,
            total_amount=total_amount,
            status=Order.Status.PENDING,
        )

        payment_url = f'{settings.PAYMENT_SERVICE_URL}/api/payments/process/'
        try:
            payment_resp = requests.post(
                payment_url,
                json={
                    'order_id': order.id,
                    'amount': str(total_amount),
                    'simulate_failure': simulate_failure,
                },
                timeout=REQUEST_TIMEOUT,
            )
        except requests.RequestException as exc:
            logger.error('Payment service unavailable for order_id=%s: %s', order.id, exc)
            _release_reserved_stock(product_id, quantity)
            order.status = Order.Status.FAILED
            order.failure_reason = 'Payment service unavailable'
            order.save(update_fields=['status', 'failure_reason', 'updated_at'])
            return Response(OrderSerializer(order).data, status=status.HTTP_503_SERVICE_UNAVAILABLE)

        if not payment_resp.ok:
            payment_data = payment_resp.json() if payment_resp.content else {}
            _release_reserved_stock(product_id, quantity)
            order.status = Order.Status.FAILED
            order.payment_ref = payment_data.get('transaction_ref', '')
            order.failure_reason = payment_data.get('error_message', 'Payment processing failed')
            order.save(update_fields=['status', 'payment_ref', 'failure_reason', 'updated_at'])
            logger.warning('Order %s failed due to payment error: %s', order.id, order.failure_reason)
            return Response(OrderSerializer(order).data, status=status.HTTP_402_PAYMENT_REQUIRED)

        payment_data = payment_resp.json()
        order.status = Order.Status.CONFIRMED
        order.payment_ref = payment_data.get('transaction_ref', '')
        order.save(update_fields=['status', 'payment_ref', 'updated_at'])
        logger.info('Order %s confirmed (payment_ref=%s)', order.id, order.payment_ref)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
