import logging
import uuid
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Payment
from .serializers import PaymentProcessSerializer, PaymentSerializer

logger = logging.getLogger(__name__)


@api_view(['GET'])
def health_check(request):
    """Return service health status."""
    return Response({'service': 'payment-service', 'status': 'ok'})


class PaymentListView(generics.ListAPIView):
    """List recorded payment transactions."""

    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


class PaymentDetailView(generics.RetrieveAPIView):
    """Retrieve a single payment transaction."""

    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer


@api_view(['POST'])
def process_payment(request):
    """Simulate payment processing and persist the transaction outcome."""
    serializer = PaymentProcessSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    if data['simulate_failure']:
        payment = Payment.objects.create(
            order_id=data['order_id'],
            amount=data['amount'],
            status=Payment.Status.FAILED,
            transaction_ref=str(uuid.uuid4()),
            error_message='Simulated payment gateway failure',
        )
        logger.error(
            'Payment failed for order_id=%s amount=%s ref=%s',
            payment.order_id,
            payment.amount,
            payment.transaction_ref,
        )
        return Response(PaymentSerializer(payment).data, status=status.HTTP_402_PAYMENT_REQUIRED)

    payment = Payment.objects.create(
        order_id=data['order_id'],
        amount=data['amount'],
        status=Payment.Status.SUCCESS,
        transaction_ref=str(uuid.uuid4()),
    )
    logger.info(
        'Payment succeeded for order_id=%s amount=%s ref=%s',
        payment.order_id,
        payment.amount,
        payment.transaction_ref,
    )
    return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)
