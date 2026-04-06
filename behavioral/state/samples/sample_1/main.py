from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional

# region state


class OrderState(ABC):
    @abstractmethod
    def pay(self, order: 'Order') -> None:
        pass

    @abstractmethod
    def cancel(self, order: 'Order', reason: str) -> None:
        pass

    @abstractmethod
    def ship(self, order: 'Order', tracking_number: str) -> None:
        pass

    @abstractmethod
    def deliver(self, order: 'Order') -> None:
        pass

    @abstractmethod
    def return_items(self, order: 'Order', reason: str) -> None:
        pass

    @abstractmethod
    def get_status(self) -> str:
        pass


# endregion

# region concrete states

class PendingPaymentState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('Processing payment ...')
        order.payment_date = datetime.now()
        order.state = PaidState()
        print('Payment successful, order is now paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print(f'cancelling order before payment. reason: {reason}')
        order.cancel_date = datetime.now()
        order.cancellation_reason = reason
        order.state = CancelledState()

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print('cannot ship order before payment')

    def deliver(self, order: 'Order') -> None:
        print('cannot deliver order before payment')

    def return_items(self, order: 'Order', reason: str) -> None:
        print('cannot return items before payment')

    def get_status(self) -> str:
        return 'Pending Payment'


class PaidState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('order is already paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print(f'cancelling paid order. reason: {reason}')
        print('initiating refund process ...')
        order.cancellation_date = datetime.now()
        order.cancellation_reason = reason
        order.state = CancelledState()

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print(f'shipping order with tracking number: {tracking_number}')
        order.shipping_date = datetime.now()
        order.tracking_number = tracking_number
        order.state = ShippedState()

    def deliver(self, order: 'Order') -> None:
        print("cannot deliver order that hasn't been shipped")

    def return_items(self, order: 'Order', reason: str) -> None:
        print("cannot return items from order that hasn't been shipped")

    def get_status(self) -> str:
        return 'Paid - awaiting shipment'


class ShippedState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('order is already paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print('cannot cancel order that has already been shipped')

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print('order is already shipped')

    def deliver(self, order: 'Order') -> None:
        print('marking order as delivered')
        order.delivery_date = datetime.now()
        order.state = DeliveredState()

    def return_items(self, order: 'Order', reason: str) -> None:
        print('cannot return order that has not been delivered')

    def get_status(self) -> str:
        return 'Shipped - in transit'


class DeliveredState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('order is already paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print('cannot cancel order that has been delivered')

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print('order is already shipped')

    def deliver(self, order: 'Order') -> None:
        print('order is already delivered')

    def return_items(self, order: 'Order', reason: str) -> None:
        print(f'Processing return request. reason: {reason}')
        order.return_date = datetime.now()
        order.return_reason = reason
        order.state = ReturnedState()

    def get_status(self) -> str:
        return 'Delivered'


class CancelledState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('order is already paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print('order is already canceled')

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print('cannot ship cancelled order')

    def deliver(self, order: 'Order') -> None:
        print('cannot deliver cancelled order')

    def return_items(self, order: 'Order', reason: str) -> None:
        print('cannot return cancelled order')

    def get_status(self) -> str:
        return 'Cancelled'


class ReturnedState(OrderState):
    def pay(self, order: 'Order') -> None:
        print('order is already paid')

    def cancel(self, order: 'Order', reason: str) -> None:
        print('cannot cancel returned order')

    def ship(self, order: 'Order', tracking_number: str) -> None:
        print('cannot ship returned order')

    def deliver(self, order: 'Order') -> None:
        print('cannot deliver returned order')

    def return_items(self, order: 'Order', reason: str) -> None:
        print('order is already returned')

    def get_status(self) -> str:
        return 'Returned'


# endregion

# region context

class Order:
    def __init__(self, order_id: str, items: list[str], customer: str):
        self.order_id = order_id
        self.items = items
        self.customer = customer
        self.state = PendingPaymentState()
        self.payment_date: Optional[datetime] = None
        self.shipping_date: Optional[datetime] = None
        self.delivery_date: Optional[datetime] = None
        self.cancellation_date: Optional[datetime] = None
        self.return_date: Optional[datetime] = None
        self.tracking_number: Optional[str] = None
        self.cancellation_reason: Optional[str] = None
        self.return_reason: Optional[str] = None

    def pay(self) -> None:
        self.state.pay(self)

    def cancel(self, reason: str) -> None:
        self.state.cancel(self, reason)

    def ship(self, tracking_number: str) -> None:
        self.state.ship(self, tracking_number)

    def deliver(self) -> None:
        self.state.deliver(self)

    def return_items(self, reason: str) -> None:
        self.state.return_items(self, reason)

    def get_status(self):
        print(f'Order #{self.order_id} status:')
        print(f'customer: {self.customer}')
        print(f'items: {",".join(self.items)}')
        print(f'current status: {self.state.get_status()}')

        if self.payment_date:
            print(f'paid on {self.payment_date}')
        if self.shipping_date:
            print(f'shipped on {self.shipping_date}')
            print(f'tracking number: {self.tracking_number}')
        if self.delivery_date:
            print(f'delivered on {self.delivery_date}')
        if self.cancellation_date:
            print(f'cancelled on {self.cancellation_date}')
            print(f'reason: {self.cancellation_reason}')
        if self.return_date:
            print(f'returned on {self.return_date}')
            print(f'return reason: {self.return_reason}')

        print('---------------------------------------------')


# endregion

# region client code

if __name__ == '__main__':
    order_1 = Order(
        order_id='ord_0001',
        items=['Phone', 'T-Shirt'],
        customer='Mohammad'
    )
    order_1.get_status()

    order_1.pay()
    order_1.get_status()

    order_1.ship(tracking_number='shipping-1244523')
    order_1.get_status()

    order_1.deliver()
    order_1.get_status()

    order_1.return_items('Not interested')
    order_1.get_status()

# endregion
