"""Simple traffic generator for the FaultLens monitored e-commerce services."""

import argparse
import random
import time
import requests

ORDER_SERVICE_URL = 'http://127.0.0.1:8001'
PRODUCT_SERVICE_URL = 'http://127.0.0.1:8002'

SAMPLE_PRODUCTS = [
    {'name': 'Mechanical Keyboard', 'sku': 'KEY-001', 'price': '79.99', 'stock': 100},
    {'name': 'Wireless Mouse', 'sku': 'MSE-002', 'price': '39.50', 'stock': 150},
    {'name': 'USB-C Hub', 'sku': 'HUB-003', 'price': '49.00', 'stock': 120},
]


def ensure_sample_products() -> list[int]:
    """Fetch existing products or seed sample products if the catalog is empty."""
    resp = requests.get(f'{PRODUCT_SERVICE_URL}/api/products/', timeout=5)
    resp.raise_for_status()
    products = resp.json()
    if products:
        return [p['id'] for p in products]

    created_ids = []
    for item in SAMPLE_PRODUCTS:
        create_resp = requests.post(f'{PRODUCT_SERVICE_URL}/api/products/', json=item, timeout=5)
        create_resp.raise_for_status()
        created_ids.append(create_resp.json()['id'])
    print(f'Seeded sample products: {created_ids}')
    return created_ids


def run_traffic(count: int, delay: float, failure_rate: float) -> None:
    """Send normal (and optionally failing) order requests."""
    product_ids = ensure_sample_products()
    for idx in range(1, count + 1):
        product_id = random.choice(product_ids)
        quantity = random.randint(1, 3)
        simulate_failure = random.random() < failure_rate

        resp = requests.post(
            f'{ORDER_SERVICE_URL}/api/orders/',
            json={
                'product_id': product_id,
                'quantity': quantity,
                'simulate_payment_failure': simulate_failure,
            },
            timeout=10,
        )
        print(f'[{idx}/{count}] status={resp.status_code} body={resp.json()}')
        if idx < count and delay > 0:
            time.sleep(delay)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate baseline traffic for monitored-app.')
    parser.add_argument('--count', type=int, default=10, help='Number of orders to send')
    parser.add_argument('--delay', type=float, default=0.5, help='Delay in seconds between orders')
    parser.add_argument('--failure-rate', type=float, default=0.0, help='Fraction of simulated payment failures (0.0 - 1.0)')
    args = parser.parse_args()
    run_traffic(args.count, args.delay, args.failure_rate)
