from abc import ABC,abstractmethod

class payment_method(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
    def generate_receipt(self, amount):
        pass

class CreditCardPayment(payment_method):
    def pay(self, amount):
        print(f"Paid {amount} using credit card")

class PayPalPayment(payment_method):
    def pay(self, amount):
        print(f"Paid {amount} using Paypal Payment")

class BitcoinPayment(payment_method):
    def pay(self, amount):
        print(f"Paid {amount} using Bitcoin Payment")

def process_payment(payment_method, amount):
    payment_method.pay(amount)
cc = CreditCardPayment()
pp = PayPalPayment()
btc = BitcoinPayment()

process_payment(cc, 100)
process_payment(pp, 200)
process_payment(btc, 300)
