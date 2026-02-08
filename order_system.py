from abc import ABC, abstractmethod

# PAYMENT (DIP, OCP)
class IPayment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(IPayment):
    def process_payment(self, amount):
        print(f"Оплата картой: {amount} тг")


class PayPalPayment(IPayment):
    def process_payment(self, amount):
        print(f"Оплата через PayPal: {amount} тг")


class BankTransferPayment(IPayment):
    def process_payment(self, amount):
        print(f"Банковский перевод: {amount} тг")




# DELIVERY (DIP, OCP)
class IDelivery(ABC):
    @abstractmethod
    def deliver_order(self, order):
        pass


class CourierDelivery(IDelivery):
    def deliver_order(self, order):
        print("Доставка курьером")


class PostDelivery(IDelivery):
    def deliver_order(self, order):
        print("Доставка почтой")


class PickUpPointDelivery(IDelivery):
    def deliver_order(self, order):
        print("Самовывоз из пункта выдачи")



# NOTIFICATION (ISP, DIP)
class INotification(ABC):
    @abstractmethod
    def send_notification(self, message):
        pass


class EmailNotification(INotification):
    def send_notification(self, message):
        print("Email:", message)


class SmsNotification(INotification):
    def send_notification(self, message):
        print("SMS:", message)



# DISCOUNT (SRP, OCP)
class IDiscount(ABC):
    @abstractmethod
    def apply_discount(self, total_price):
        pass


class PercentageDiscount(IDiscount):
    def apply_discount(self, total_price):
        return total_price * 0.9


class DiscountCalculator:
    def __init__(self, discounts):
        self.discounts = discounts

    def calculate(self, total_price):
        for discount in self.discounts:
            total_price = discount.apply_discount(total_price)
        return total_price



# ORDER (SRP)
class Order:
    def __init__(self, payment: IPayment, delivery: IDelivery):
        self.items = []
        self.payment = payment
        self.delivery = delivery

    def add_item(self, name, price, quantity):
        self.items.append((name, price, quantity))

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item[1] * item[2]
        return total


payment = CreditCardPayment()
delivery = CourierDelivery()
notification = EmailNotification()

order = Order(payment, delivery)
order.add_item("Телефон", 200000, 1)
order.add_item("Чехол", 5000, 2)

discounts = [PercentageDiscount()]
discount_calculator = DiscountCalculator(discounts)

total_price = order.calculate_total()
final_price = discount_calculator.calculate(total_price)

order.payment.process_payment(final_price)
order.delivery.deliver_order(order)
notification.send_notification("Ваш заказ успешно оформлен!")
