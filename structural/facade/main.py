class InventorySystem:
    def check_availability(self, product_id: int, quantity: int) -> bool:
        print(
            f"Checking availability for product {product_id}, "
            f"quantity {quantity}"
        )
        return True


class PaymentSystem:
    def process_payment(self, payment_details, amount):
        print(f'Processing payment of ${amount:.2f}')

        return True


class ShippingSystem:
    def schedule_delivery(self, product_id, quantity, address):
        print(
            f"Scheduling delivery for product {product_id}, "
            f"quantity {quantity}, address: {address}"
        )
        return 'TRACK_123456'


class NotificationSystem:
    def send_confirmation(self, email, order_details):
        print(f'Sending confirmation to {email}')
        print(f'Order details: {order_details}')


class OrderFacade:
    def __init__(self):
        self.inventory_system = InventorySystem()
        self.payment_system = PaymentSystem()
        self.shipping_system = ShippingSystem()
        self.notification_system = NotificationSystem()

    def place_order(
        self,
        product_id,
        quantity,
        payment_details,
        email,
        shipping_address
    ):
        print('=== starting order processing ===')

        if not self.inventory_system.check_availability(product_id, quantity):
            raise Exception('Product not available')

        amount = quantity * 20
        if not self.payment_system.process_payment(payment_details, amount):
            raise Exception('Payment failed')

        tracking_number = self.shipping_system.schedule_delivery(
            product_id,
            quantity,
            shipping_address
        )

        order_details = {
            'product_id': product_id,
            'quantity': quantity,
            'amount': amount,
            'tracking_number': tracking_number
        }
        self.notification_system.send_confirmation(email, order_details)
        print('\n=== order processed successfully ===')
        return tracking_number


if __name__ == '__main__':
    order_facade = OrderFacade()

    try:
        tracking_num = order_facade.place_order(
            product_id='product-12345',
            quantity=10,
            payment_details={
                'card': '1111-1111-1111-1111'
            },
            email='test@gmail.com',
            shipping_address='Tehran - Shariati'
        )
        print(f'Your tracking number is {tracking_num}')
    except Exception as e:
        print(f'Order failed: {str(e)}')
